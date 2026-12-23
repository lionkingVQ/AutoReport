#!/usr/bin/env python3
"""taskreg — đăng ký / gỡ lịch Task Scheduler của Autopilot cho NGƯỜI DÙNG HIỆN TẠI (dùng chung UAC + ASA) + sổ cài
đặt của máy `.autopilot-runtime/installed.json` (gitignore).

Kiểu task (D8): `New-ScheduledTaskPrincipal -UserId <người dùng hiện tại> -LogonType Interactive -RunLevel Limited` —
KHÔNG mật khẩu, KHÔNG quyền admin (chạy khi người dùng đang đăng nhập); settings `-StartWhenAvailable -MultipleInstances
IgnoreNew -ExecutionTimeLimit 2h -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries`. Lệnh chạy qua
`conhost.exe --headless` (thư mục System32 của Windows) với `"<python>" <đối số>` (E2E-REAL-2): console ẨN — không bật ~50 cửa sổ/ngày
giành tiêu điểm trên màn hình người dùng, không ai lỡ tay đóng / Ctrl+C giết lượt chạy giữa chừng; tiến trình con
(git, powershell) dùng chung console ẩn đó. Giờ trong sổ lịch là giờ `runner.schedule_tz` (Asia/Ho_Chi_Minh) — plan()
ĐỔI sang giờ đồng hồ của máy lúc cài (E2E-REAL-4: máy để UTC / đang công tác vẫn chạy đúng giờ ICT); độ lệch đi vào dấu
vân tay lịch nên đổi múi giờ máy = lịch lệch (autoupdate --check / health() báo, --apply đăng ký lại). Nền được hỗ trợ
cài lịch tự động: Windows (Task Scheduler) và macOS (launchd, M-a) — platform_supported(); máy khác (Linux): install trả
unsupported, KHÔNG ghi installed.json. Python < 3.11 cũng bị từ chối (H6: Python 3.9 của Command Line Tools trên Mac;
MAC-REAL-3: 3.10 thiếu datetime.UTC / fromisoformat("…Z")). macOS còn từ chối repo trên ổ ngoài (/Volumes) và — trên đúng
máy đang cài — python thiếu thư viện của lượt, LaunchAgents không ghi được (sandbox), không có phiên launchd (SSH).
Tên task giữ như cũ
(schedule.task_name) để `-Force` thay đúng task đã cài. Gỡ = `Unregister-ScheduledTask -Confirm:$false` đúng các task
đã ghi — đây là gỡ LỊCH trên máy, không đụng gì tới quảng cáo.

macOS (M-a/M-b, 16/11/2026): mỗi task = một LaunchAgent của NGƯỜI DÙNG HIỆN TẠI (không sudo), plist
`~/Library/LaunchAgents/<LAUNCHD_PREFIX>.<net>.<mã>.<job>.plist` (chữ thường — schedule.launchd_label) dựng bằng
plistlib, quyền 0644: ProgramArguments = [python, launch.py, --label, …, --, python, script, đối số…] (launch.py: khoá
chống chạy chồng theo job + trần 2 giờ theo NHÓM tiến trình + log xoay vòng — thay IgnoreNew / ExecutionTimeLimit của
Task Scheduler), WorkingDirectory = gốc repo, StartCalendarInterval [{Hour, Minute[, Weekday T2=1…T7=6, CN=0]}] theo GIỜ
MÁY (như Windows), EnvironmentVariables (PATH chốt lúc cài: thư mục python + git + claude (+ node) +
/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin — launchd chỉ cho /usr/bin:/bin:/usr/sbin:/sbin, H4; LANG/PYTHONUTF8),
log trong .autopilot-runtime/logs/, ProcessType = LAUNCHD_PROCESS_TYPE. RunAtLoad (darwin v2, MAC-REAL-7), không
KeepAlive. Máy ngủ lỡ giờ → launchd chạy bù MỘT lần khi thức; máy tắt lỡ giờ → lúc đăng nhập lại (nạp lịch) launch.py
--slots chạy bù mốc HÔM NAY đã lỡ (qua ngày thì lỡ). Cài: ghi plist → `launchctl bootout gui/<uid>/<nhãn>` (không có
= ABSENT) → `launchctl bootstrap gui/<uid> <plist>` (lỗi 5/37 → thử lại một lần; macOS cũ → `load -w`). Gỡ: bootout rồi
xoá ĐÚNG plist của các nhãn đã ghi. bootout GIẾT job đang chạy (H5) → nhãn đang chạy (khoá job của launch.py bận) KHÔNG
bị bootout: plist mới ghi sẵn, nhãn vào `.autopilot-runtime/launchd_pending.json`, launch.py nạp lại khi lượt đó xong
(reload_pending). Chốt chặn selftest: runner mặc định (launchctl thật) + gốc repo trong thư mục tạm → từ chối.
Thư mục LaunchAgents / uid tiêm được (LAUNCH_AGENTS_DIR_OVERRIDE / UID_OVERRIDE — chỉ trong tiến trình).

PowerShell / launchctl luôn gọi qua `runner(argv, timeout) -> obj{returncode, stdout, stderr}` TIÊM ĐƯỢC (selftest dùng
runner giả, không bao giờ đăng ký task / LaunchAgent thật). Script PowerShell ghi ra file .ps1 tạm (UTF-8 BOM) rồi
`powershell -File` (đường dẫn có dấu cách / dấu nháy / chữ có dấu vẫn đúng; không vướng trần độ dài dòng lệnh).

installed.json: {"schema":1, "entries": {"<NET>:<MÃ>": {network, product, tasks[], specs[], fingerprint, python, root,
workdir, branch, platform, taskreg_version, installed_at, updated_at [, macOS: env (PATH… chốt lúc cài — autoupdate dùng
lại, KHÔNG lấy PATH của hook), labels[], plists[]]}}} — autoupdate.py (hook sau `git pull`) so dấu vân tay lịch với bản
code mới, lệch thì đăng ký lại. Không có file = máy không chạy hệ thống (hook thoát ngay). Phiên bản kiểu task theo nền
(TASKREG_VERSIONS) — thêm nền mới không bắt máy Windows đăng ký lại.

API:
    plan(root, network, code, *, python=None, workdir=None, quality=None, tz_delta=None) -> list[TaskSpec]
    tz_status(root) -> dict · platform_supported(platform=None, *, root=None) -> (bool, lý do)
    fingerprint(specs, *, platform=None, env=None) -> str · describe(specs) -> list[str] · crontab_lines(specs)
    register_script(specs) -> str · unregister_script(names) -> str · plist_for(spec, *, env, root) -> dict
    register(specs, *, runner=None, platform=None, env=None, root=None) -> RegResult
    unregister(names, *, runner=None, platform=None, root=None) -> RegResult
    install(root, network, code, *, python=None, workdir=None, specs=None, runner=None, git_hooks=True) -> dict
    uninstall(root, network, code, *, runner=None) -> dict
    load_installed(root) · record_install(...) · forget_install(root, network, code) · ensure_hooks_path(root)
    macOS: launchd_env(python) · launchd_problems(root, entry) · reload_pending(root) · job_lock_path(root, nhãn)

    python scripts/autopilot_core/taskreg.py --selftest
"""
from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import json
import os
import plistlib
import re
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import asdict, dataclass, field, replace
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Optional

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from autopilot_core import runner as _RN  # noqa: E402
    from autopilot_core import schedule as _SCH  # noqa: E402
    from autopilot_core.networks import check_network  # noqa: E402
else:
    from . import runner as _RN
    from . import schedule as _SCH
    from .networks import check_network

REPO = Path(__file__).resolve().parents[2]
TASKREG_VERSION = 2          # Windows: tăng khi đổi kiểu task (principal/settings/launcher) → autoupdate đăng ký lại
#                              v2 (15/11/2026): conhost --headless (E2E-REAL-2) + giờ đổi sang giờ máy (E2E-REAL-4)
TASKREG_VERSIONS = {"win32": TASKREG_VERSION, "darwin": 2}   # theo nền: đổi kiểu LaunchAgent không đụng máy Windows
#                              darwin v2 (16/11/2026): RunAtLoad + launch.py --slots (chạy BÙ lượt lỡ khi tắt máy — MAC-REAL-7)
SUPPORTED_PLATFORMS = ("win32", "darwin")
MIN_PYTHON = (3, 11)         # H6 + MAC-REAL-3: 3.9 của Command Line Tools hỏng SELFCHECK; 3.10 thiếu datetime.UTC và
#                              fromisoformat("…Z") (engine + script kéo số dùng) — bản đã chạy thật là 3.12
# MAC-REAL-2: thư viện mọi lượt lịch cần (kéo số / gửi thư / ghi) — thiếu thì lượt hỏng mà không có thư báo (send_email cũng
# cần requests). Kiểm bằng CHÍNH python sẽ ghi vào lịch, TRƯỚC khi xin khoá (macOS: python Homebrew trơn vs .venv).
REQUIRED_MODULES = ("requests", "pandas", "jwt")
REQUIRED_MODULES_NET = {"ASA": ("cryptography", "numpy")}   # ASA: jwt ES256 cần cryptography; KHÔNG scipy — stats.py chỉ
#                              dùng thư viện chuẩn (MAC-REAL-1), Mac cài theo requirements.txt không bị từ chối oan
SCHEDULER_NAME = {"win32": "Task Scheduler", "darwin": "launchd (LaunchAgent)"}
# ---- macOS (launchd) — M-a / M-b
LAUNCH_AGENTS_DIR_OVERRIDE: Optional[str] = None   # selftest: thư mục LaunchAgents tạm (chỉ trong tiến trình)
UID_OVERRIDE: Optional[int] = None                 # selftest trên máy không có os.getuid (Windows)
LAUNCHCTL = "/bin/launchctl"
LAUNCHCTL_TIMEOUT = 60.0
# ProcessType: DESIGN2 M-a chốt Background (macOS hạ ưu tiên CPU/IO để không làm chậm máy người dùng). Lượt kéo dài nhất
# ~20 phút + khoá kéo chung 45 phút (runner.PULL_LOCK_TIMEOUT_S): nếu đo thấy lượt Mac trễ vì bị bóp IO → đổi "Standard"
# (đổi ở đây = dấu vân tay darwin đổi → autoupdate đăng ký lại mọi máy Mac sau pull).
LAUNCHD_PROCESS_TYPE = "Background"
LAUNCH_TIMEOUT_S = 7200      # như -ExecutionTimeLimit 2h của Task Scheduler (launch.py áp)
LAUNCHD_EXIT_TIMEOUT_S = 60  # launchd chờ sau SIGTERM (bootout / tắt máy) rồi mới SIGKILL — launch.py chuyển SIGTERM xuống con
LAUNCH_SCRIPT = "scripts/autopilot_core/launch.py"
BASE_PATH = ("/opt/homebrew/bin", "/usr/local/bin", "/usr/bin", "/bin", "/usr/sbin", "/sbin")
LAUNCHD_ENV_FIXED = {"LANG": "en_US.UTF-8", "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}
RUNTIME_DIR = ".autopilot-runtime"
LOGS_REL = (RUNTIME_DIR, "logs")
LOCKS_REL = (RUNTIME_DIR, "locks")
PENDING_REL = (RUNTIME_DIR, "launchd_pending.json")
PYTHON_REL = (RUNTIME_DIR, "python")            # python đã cài (POSIX) — hook git dùng trước python3 trên PATH
PENDING_STALE_H = 3.0        # nhãn chờ nạp lại lâu hơn → health báo P2 (lượt đang chạy không thể quá 2 giờ)
PROBE_PREFIX = ".autopilot-launchagents-probe."   # file thử quyền ghi LaunchAgents (darwin_preflight; tạo rồi xoá ngay)
TCC_DIRS = ("Desktop", "Documents", "Downloads", "Library/Mobile Documents", "Library/CloudStorage")
PREFLIGHT_PROBE: Optional[bool] = None   # selftest: ép bật / tắt phép thử máy thật của platform_supported (None = tự quyết)
DEPS_FIND: Optional[Callable[[str], bool]] = None   # selftest: hàm "module có cài không" thay importlib
SLEEP: Callable[[float], Any] = time.sleep     # selftest đặt hàm không ngủ
HEADLESS = True              # chạy python qua conhost --headless (không cửa sổ) — selftest đặt False để thử lệnh thẳng
TZ_DELTA_OVERRIDE = None     # phút; selftest của engine đặt 0 để giờ task không phụ thuộc múi giờ máy chạy thử (chỉ trong
#                              tiến trình — không có đường tắt bằng file / biến môi trường)
ENGINE_SCRIPT = {"GG": "scripts/uac_autopilot/run.py", "ASA": "scripts/asa_autopilot/run.py"}
INSTALLED_REL = (".autopilot-runtime", "installed.json")
PS_TIMEOUT = 300.0
SETTINGS_PS = ("New-ScheduledTaskSettingsSet -StartWhenAvailable -MultipleInstances IgnoreNew "
               "-ExecutionTimeLimit (New-TimeSpan -Hours 2) -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries")
PRINCIPAL_PS = ("New-ScheduledTaskPrincipal -UserId ([System.Security.Principal.WindowsIdentity]::GetCurrent().Name) "
                "-LogonType Interactive -RunLevel Limited")
_DOW = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
_GIT_ENV_DROP = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX", "GIT_OBJECT_DIRECTORY",
                 "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR", "GIT_NAMESPACE", "GIT_CONFIG_PARAMETERS",
                 "GIT_CONFIG_COUNT")

Runner = Callable[..., Any]


@dataclass(frozen=True)
class TaskSpec:
    name: str
    execute: str                     # python.exe
    arguments: tuple[str, ...]       # argv sau python (script, --product, MÃ, lệnh…)
    workdir: str
    times: tuple[str, ...]           # HH:MM — GIỜ MÁY (đã đổi từ schedule_tz)
    weekday: Optional[str] = None    # "Monday"… ; None = hằng ngày
    job: str = ""
    days: tuple[str, ...] = ()       # job tuần mà đổi múi giờ làm các mốc rơi vào thứ KHÁC nhau: thứ của từng mốc

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["arguments"] = list(self.arguments)
        d["times"] = list(self.times)
        if self.days:
            d["days"] = list(self.days)
        else:
            d.pop("days", None)
        return d

    def day_of(self, i: int) -> Optional[str]:
        return self.days[i] if self.days else self.weekday

    @classmethod
    def from_dict(cls, d: dict) -> "TaskSpec":
        return cls(name=str(d["name"]), execute=str(d["execute"]), arguments=tuple(str(x) for x in d["arguments"]),
                   workdir=str(d["workdir"]), times=tuple(str(x) for x in d["times"]),
                   weekday=d.get("weekday") or None, job=str(d.get("job") or ""),
                   days=tuple(str(x) for x in (d.get("days") or [])))


@dataclass
class RegResult:
    ok: bool
    done: list[str] = field(default_factory=list)       # đã đăng ký / đã gỡ
    absent: list[str] = field(default_factory=list)     # (gỡ) task không có sẵn
    errors: list[str] = field(default_factory=list)
    skipped: bool = False                               # nền không hỗ trợ (Linux) — không làm gì
    output: str = ""
    deferred: list[str] = field(default_factory=list)   # macOS: job đang chạy — plist mới đã ghi, nạp lại khi lượt xong


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _env() -> dict[str, str]:
    return {k: v for k, v in os.environ.items() if k not in _GIT_ENV_DROP}


# ============================================================================================ múi giờ / nền tảng
def scheduler_name(platform: Optional[str] = None) -> str:
    """Tên bộ lập lịch của nền (để in): Task Scheduler / launchd (LaunchAgent)."""
    return SCHEDULER_NAME.get(platform or sys.platform, "lịch hệ điều hành")


LAUNCHD_PREFIX = _SCH.LAUNCHD_PREFIX     # tiền tố nhãn LaunchAgent (một nguồn: schedule.LAUNCHD_PREFIX)


def py_cmd(platform: Optional[str] = None, *, root: Optional[Path] = None) -> str:
    """Lệnh python để IN trong hướng dẫn: Windows `python`; macOS / Linux: python ĐÃ CÀI cho lịch (.autopilot-runtime/
    python; nằm trong repo → `.venv/bin/python`), không có thì `python3` — một nguồn: autopilot_core.runner.py_cmd
    (MAC-REAL-2: lệnh sửa máy in ra phải chạy bằng đúng python có thư viện)."""
    return _RN.py_cmd(platform, root=root)


def taskreg_version(platform: Optional[str] = None) -> int:
    return int(TASKREG_VERSIONS.get(platform or sys.platform, TASKREG_VERSION))


def _under(path: Path, base: Path) -> bool:
    """path nằm trong base? So từng phần, không phân biệt hoa/thường (APFS mặc định)."""
    a = [x.casefold() for x in Path(path).parts]
    b = [x.casefold() for x in Path(base).parts]
    return len(a) >= len(b) and a[:len(b)] == b


def _external_volume(root: Path) -> str:
    """macOS (MAC-REAL-8): repo trên ổ ngoài / ổ mạng (/Volumes/…) — TCC chặn tiến trình nền đọc "Removable Volumes" /
    "Network Volumes" → mọi lượt launchd 'Operation not permitted'. "" = ổn. Ổ khởi động truy cập qua
    /Volumes/Macintosh HD (symlink về /) thì realpath không còn /Volumes → ổn."""
    raw = str(root).replace("\\", "/")
    if not raw.startswith("/Volumes/"):
        return ""
    if sys.platform == "darwin":
        with contextlib.suppress(OSError):
            if not os.path.realpath(raw).startswith("/Volumes/"):
                return ""
    return (f"repo đang nằm trên ổ ngoài / ổ mạng ({raw.split('/')[2] if raw.count('/') >= 2 else raw}) — macOS chặn "
            "(quyền riêng tư TCC: Removable / Network Volumes) tiến trình chạy nền đọc ổ này, lịch sẽ hỏng mỗi lượt: "
            f"chép repo về ổ máy (vd `git clone … ~/Code/<thư mục repo>` hoặc `cp -R \"{root}\" ~/Code/`) rồi "
            "chạy `install --yes` TỪ thư mục mới — không xin khoá, không cài")


def tcc_problem(root: Path, *, home: Optional[Path] = None) -> str:
    """macOS (H3): repo trong ~/Desktop, ~/Documents, ~/Downloads, iCloud Drive, ~/Library/CloudStorage → TCC chặn tiến
    trình chạy nền ('Operation not permitted'). "" = ổn."""
    vol = _external_volume(root)
    if vol:
        return vol
    h = Path(home) if home is not None else Path.home()
    cands = [Path(root)]
    with contextlib.suppress(OSError):
        cands.append(Path(root).resolve())
    for d in TCC_DIRS:
        bases = [h / d]
        with contextlib.suppress(OSError):
            bases.append((h / d).resolve())
        if any(_under(c, b) for c in cands for b in bases):
            return (f"repo đang nằm trong ~/{d} — macOS chặn (quyền riêng tư TCC) tiến trình chạy nền đọc thư mục này "
                    "('Operation not permitted'), lịch sẽ hỏng mỗi lượt: chuyển repo ra ngoài (vd `mv "
                    f"\"{root}\" ~/Code/`) rồi chạy `install --yes` TỪ thư mục mới — không xin khoá, không cài")
    return ""


def platform_supported(platform: Optional[str] = None, *, root: Optional[Path] = None,
                       version_info: Optional[tuple] = None, home: Optional[Path] = None,
                       network: Optional[str] = None, python: Optional[str] = None, probe: Optional[bool] = None,
                       runner: Optional[Runner] = None) -> tuple[bool, str]:
    """(được hỗ trợ?, lý do). Cài lịch tự động trên Windows (Task Scheduler) và macOS (launchd). Engine gọi TRƯỚC khi
    xin khoá — máy không cài được lịch thì không giữ khoá (E2E-REAL-6). Kèm: Python ≥ MIN_PYTHON (H6, MAC-REAL-3) và —
    macOS, khi biết `root` — repo không nằm trong thư mục TCC chặn / ổ ngoài (H3, MAC-REAL-8) và, trên đúng máy Mac
    đang cài, darwin_preflight (thư viện của `python` [+ `network`], quyền ghi LaunchAgents, phiên launchd)."""
    plat = platform or sys.platform
    if plat not in SUPPORTED_PLATFORMS:
        return False, ("Autopilot chỉ cài lịch tự động trên Windows (Task Scheduler) và macOS (launchd) — máy này "
                       f"({plat}) chưa được hỗ trợ: không xin khoá, không cài")
    vi = tuple(version_info if version_info is not None else sys.version_info)[:2]
    if vi < MIN_PYTHON:
        return False, (f"Python {vi[0]}.{vi[1]} quá cũ — Autopilot cần Python ≥ {MIN_PYTHON[0]}.{MIN_PYTHON[1]}"
                       + (" (Mac: KHÔNG dùng /usr/bin/python3 của Command Line Tools; cài Python từ python.org hoặc "
                          "Homebrew rồi chạy lại bằng python3 đó)" if plat == "darwin" else "")
                       + ": không xin khoá, không cài")
    if plat == "darwin" and root is not None:
        why = tcc_problem(Path(root), home=home)
        if why:
            return False, why
        if _probe_enabled(plat, Path(root), probe):
            why = darwin_preflight(Path(root), network=network, python=python, runner=runner)
            if why:
                return False, why
    return True, ""


def _probe_enabled(plat: str, root: Path, probe: Optional[bool]) -> bool:
    """Phép thử máy thật (thư viện, quyền ghi LaunchAgents, phiên launchctl) chỉ chạy trên ĐÚNG máy Mac đang cài, gốc
    repo thật (không phải thư mục tạm của selftest). `probe` / PREFLIGHT_PROBE (selftest) ép bật / tắt."""
    if probe is not None:
        return bool(probe)
    if PREFLIGHT_PROBE is not None:
        return bool(PREFLIGHT_PROBE)
    return plat == "darwin" == sys.platform and not _temp_root_guard(root, None)


def missing_modules(network: Optional[str] = None, *, python: Optional[str] = None) -> list[str]:
    """Thư viện bắt buộc của lượt lịch mà python đó KHÔNG import được (MAC-REAL-2). `python` khác python đang chạy →
    hỏi bằng tiến trình con (`<python> -c …`, chỉ find_spec, không import thật)."""
    mods = list(REQUIRED_MODULES) + list(REQUIRED_MODULES_NET.get(str(network or "").upper(), ()))
    if DEPS_FIND is not None:
        return [m for m in mods if not DEPS_FIND(m)]
    if python and os.path.abspath(str(python)) != os.path.abspath(sys.executable or ""):
        code = ("import importlib.util as u,sys\n"
                "print(' '.join(m for m in sys.argv[1:] if u.find_spec(m) is None))")
        try:
            cp = subprocess.run([str(python), "-c", code, *mods], capture_output=True, text=True, timeout=60,
                                env=_env())
            if cp.returncode == 0:
                return cp.stdout.split()
            return mods
        except Exception:  # noqa: BLE001 — python không chạy được = thiếu hết
            return mods
    out = []
    for m in mods:
        try:
            if importlib.util.find_spec(m) is None:
                out.append(m)
        except (ImportError, ValueError):
            out.append(m)
    return out


def darwin_preflight(root: Path, *, network: Optional[str] = None, python: Optional[str] = None,
                     runner: Optional[Runner] = None) -> str:
    """macOS — thử TRƯỚC khi xin khoá (MAC-REAL-2 / MAC-REAL-5): (1) python sẽ ghi vào lịch import được thư viện của
    lượt; (2) ghi + xoá được một file trong ~/Library/LaunchAgents (sandbox của Claude Code chặn); (3) có phiên launchd
    của người dùng (`launchctl print gui/<uid>` = 0 — qua SSH không có). Hỏng → lý do + cách sửa ("" = ổn). Không xin
    khoá thì không có cảnh giữ khoá mà không có lịch."""
    py = str(python or sys.executable or "python3")
    miss = missing_modules(network, python=python)
    if miss:
        venv = Path(root) / ".venv" / "bin" / "python"
        how = ("chạy bằng python của .venv: `.venv/bin/python scripts/<engine>/run.py --product <MÃ> install --yes`"
               if venv.exists() and os.path.abspath(str(venv)) != os.path.abspath(py)
               else "chạy `python3 setup.py` (tự tạo .venv + cài thư viện), rồi cài bằng `.venv/bin/python "
                    "scripts/<engine>/run.py --product <MÃ> install --yes`")
        return (f"python {py} thiếu thư viện lượt lịch cần ({', '.join(miss)}) — lịch sẽ hỏng mỗi lượt mà không có thư "
                f"báo lỗi: {how} — không xin khoá, không cài")
    d = launch_agents_dir()
    try:
        d.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(prefix=PROBE_PREFIX, suffix=".tmp", dir=str(d))
        os.close(fd)
        os.unlink(tmp)
    except OSError as e:
        return (f"không ghi được vào {d} ({type(e).__name__}) — đang chạy trong sandbox (vd Claude Code bật sandbox) hoặc "
                "thư mục bị khoá quyền: chạy `install --yes` trong ứng dụng Terminal ngay trên máy Mac, ngoài sandbox "
                "— không xin khoá, không cài")
    rc, out = run_launchctl(["print", gui_domain()], runner=runner)
    if rc != 0 and not _legacy(out):
        return (f"không có phiên đăng nhập launchd của người dùng ({gui_domain()}: mã {rc})" + _ssh_hint()
                + " — không xin khoá, không cài")
    return ""


def _schedule_tz(root: Path) -> str:
    """runner.schedule_tz của config/autopilot_core.json; không có file chung (gốc giả) → "" (không đổi giờ)."""
    try:
        raw = json.loads(Path(root).joinpath("config", "autopilot_core.json").read_text(encoding="utf-8-sig"))
        return str(((raw or {}).get("runner") or {}).get("schedule_tz") or "")
    except Exception:  # noqa: BLE001
        return ""


def tz_status(root: Path, *, now: Optional[datetime] = None) -> dict[str, Any]:
    """{schedule_tz, local_offset_min, schedule_offset_min, delta_min, note}. delta = giờ máy − giờ lịch (phút): giờ
    task = giờ lịch + delta. Không đọc được múi giờ → delta 0 + note."""
    tzname = _schedule_tz(Path(root))
    n = now or datetime.now(timezone.utc)
    local = n.astimezone().utcoffset() or timedelta(0)
    out: dict[str, Any] = {"schedule_tz": tzname, "local_offset_min": int(local.total_seconds() // 60),
                           "schedule_offset_min": None, "delta_min": 0, "note": ""}
    if not tzname:
        return out
    try:
        from zoneinfo import ZoneInfo  # noqa: WPS433
        sched = n.astimezone(ZoneInfo(tzname)).utcoffset() or timedelta(0)
    except Exception as e:  # noqa: BLE001
        out["note"] = f"không đọc được múi giờ lịch {tzname} ({type(e).__name__}) — giữ giờ như sổ lịch"
        return out
    out["schedule_offset_min"] = int(sched.total_seconds() // 60)
    out["delta_min"] = out["local_offset_min"] - out["schedule_offset_min"]
    if out["delta_min"]:
        def _fmt(m: int) -> str:
            return f"UTC{'+' if m >= 0 else '-'}{abs(m) // 60}" + (f":{abs(m) % 60:02d}" if m % 60 else "")
        out["note"] = (f"đồng hồ máy {_fmt(out['local_offset_min'])} khác múi giờ lịch {tzname} "
                       f"({_fmt(out['schedule_offset_min'])}) — giờ task đã đổi sang giờ máy (vd 10:00 lịch = "
                       f"{_shift('10:00', None, out['delta_min'])[0]} giờ máy); đổi múi giờ máy → chạy "
                       f"`{py_cmd()} scripts/autopilot_core/autoupdate.py --apply`")
    return out


def _shift(t: str, weekday: Optional[str], delta: int) -> tuple[str, Optional[str]]:
    """Giờ lịch 'HH:MM' (+ thứ) → giờ máy (+ thứ, có thể sang ngày trước/sau)."""
    h, m = (int(x) for x in str(t).split(":"))
    tot = h * 60 + m + int(delta)
    carry, mins = divmod(tot, 1440)
    day = weekday
    if weekday and carry:
        day = _DOW[(_DOW.index(weekday) + carry) % 7]
    return f"{mins // 60:02d}:{mins % 60:02d}", day


# ============================================================================================ kế hoạch
def plan(root: Path, network: str, code: str, *, python: Optional[str] = None, workdir: Optional[Path] = None,
         quality: Optional[tuple[str, str]] = None, tz_delta: Optional[int] = None) -> list[TaskSpec]:
    """Các task của (network, sản phẩm) từ sổ lịch chung (schedule.product_jobs: giờ QUALITY theo policy trên đĩa,
    hoặc `quality` = (thứ, 'HH:MM') engine đã tính). workdir = thư mục task chạy (mặc định root). Giờ đổi từ
    runner.schedule_tz sang giờ máy (`tz_delta` phút tiêm được cho kiểm thử; None = tính theo đồng hồ máy)."""
    net = check_network(network)
    code = str(code).strip().upper()
    root = Path(root)
    wd = Path(workdir) if workdir else root
    py = str(python or sys.executable or "python")
    jobs = _SCH.jobs(net, quality=quality) if quality else _SCH.product_jobs(root, net, code)
    if tz_delta is None and TZ_DELTA_OVERRIDE is not None:
        tz_delta = int(TZ_DELTA_OVERRIDE)
    delta = int(tz_delta) if tz_delta is not None else int(tz_status(root)["delta_min"])
    out = []
    for j in jobs:
        script = wd / (j.get("script") or ENGINE_SCRIPT[net])
        args = (str(script), "--product", code, *[str(x) for x in j["args"]])
        wk = j.get("weekday") or None
        shifted = [_shift(t, wk, delta) for t in _SCH.times_of(j)]
        times = tuple(t for t, _ in shifted)
        dset = [d for _, d in shifted]
        days: tuple[str, ...] = ()
        if wk:
            if len(set(dset)) > 1:
                days = tuple(str(d) for d in dset)
            wk = dset[0]
        out.append(TaskSpec(name=_SCH.task_name(net, code, j["name"]), execute=py, arguments=args, workdir=str(wd),
                            times=times, weekday=wk, job=j["name"], days=days))
    return out


def collisions(root: Path, network: str, code: str) -> list[str]:
    """Trùng phút XUYÊN ENGINE (và trùng mới trong engine) của lịch (network, sản phẩm) theo policy trên đĩa — rỗng =
    sạch. Lịch trùng thì KHÔNG đăng ký (hai engine cùng kéo / cùng gửi thư một lúc)."""
    net = check_network(network)
    try:
        return _SCH.check_runner_plan(Path(root), network=net, quality=_SCH.product_quality(Path(root), net, code))
    except Exception as e:  # noqa: BLE001
        return [f"không kiểm được lịch: {type(e).__name__}: {e}"]


def fingerprint(specs: Iterable[TaskSpec], *, platform: Optional[str] = None, env: Optional[dict] = None) -> str:
    """Dấu vân tay lịch: sha256 của danh sách task (tên, lệnh, thư mục, giờ, thứ) + phiên bản kiểu task CỦA NỀN.
    Windows (và nền khác): công thức cũ (v=TASKREG_VERSION) — máy Windows không phải đăng ký lại. macOS: thêm nền, phiên
    bản kiểu LaunchAgent, môi trường (PATH…) đã chốt lúc cài, ProcessType, trần thời gian."""
    tasks = sorted((s.to_dict() for s in specs), key=lambda d: d["name"])
    if (platform or sys.platform) == "darwin":
        body: dict[str, Any] = {"v": TASKREG_VERSIONS["darwin"], "platform": "darwin", "tasks": tasks,
                                "env": {str(k): str(v) for k, v in sorted((env or {}).items())},
                                "process_type": LAUNCHD_PROCESS_TYPE, "timeout": LAUNCH_TIMEOUT_S}
    else:
        body = {"v": TASKREG_VERSION, "tasks": tasks}
    return hashlib.sha256(json.dumps(body, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


_DOW_VI = {"Monday": "thứ Hai", "Tuesday": "thứ Ba", "Wednesday": "thứ Tư", "Thursday": "thứ Năm",
           "Friday": "thứ Sáu", "Saturday": "thứ Bảy", "Sunday": "Chủ nhật"}


def describe(specs: Iterable[TaskSpec]) -> list[str]:
    out = []
    for s in specs:
        if s.days:
            when = ", ".join(f"{_DOW_VI.get(d) or d} {t}" for d, t in zip(s.days, s.times))
        else:
            day = (_DOW_VI.get(s.weekday) or f"thứ {s.weekday}") if s.weekday else "hằng ngày"
            when = day + " lúc " + ", ".join(s.times)
        out.append(f"  {s.name}: {when} (giờ máy) → {Path(s.arguments[0]).name} {' '.join(s.arguments[1:])}")
    return out


def crontab_lines(specs: Iterable[TaskSpec]) -> list[str]:
    import shlex
    out = []
    for s in specs:
        for i, t in enumerate(s.times):
            wd_ = s.day_of(i)
            dow = str((_DOW.index(wd_) + 1) % 7) if wd_ in _DOW else "*"
            hh, mm = t.split(":")
            out.append(f"{int(mm)} {int(hh)} * * {dow} cd {shlex.quote(s.workdir)} && {shlex.quote(s.execute)} "
                       + " ".join(shlex.quote(a) for a in s.arguments))
    return out


# ============================================================================================ PowerShell
def _q(s: str) -> str:
    """Chuỗi PowerShell nháy đơn (nháy đơn bên trong nhân đôi) — không nội suy biến."""
    return "'" + str(s).replace("'", "''") + "'"


def conhost_path() -> str:
    return str(Path(os.environ.get("SystemRoot") or r"C:\Windows") / "System32" / "conhost.exe")


def launcher(spec: TaskSpec) -> tuple[str, str]:
    """(Execute, Argument) của task: `conhost.exe --headless "<python>" <đối số>` — console ẨN (E2E-REAL-2). HEADLESS
    tắt → python thẳng (có cửa sổ)."""
    if HEADLESS:
        return conhost_path(), subprocess.list2cmdline(["--headless", spec.execute, *spec.arguments])
    return spec.execute, subprocess.list2cmdline(list(spec.arguments))


def register_script(specs: Iterable[TaskSpec]) -> str:
    lines = ["$ErrorActionPreference = 'Stop'", "$fail = 0",
             f"$p = {PRINCIPAL_PS}", f"$s = {SETTINGS_PS}"]
    for s in specs:
        exe, arg = launcher(s)
        trigs = []
        for i, t in enumerate(s.times):
            wd_ = s.day_of(i)
            if wd_:
                if wd_ not in _DOW:
                    raise ValueError(f"thứ `{wd_}` sai")
                trigs.append(f"(New-ScheduledTaskTrigger -Weekly -DaysOfWeek {wd_} -At {_q(t)})")
            else:
                trigs.append(f"(New-ScheduledTaskTrigger -Daily -At {_q(t)})")
        trig = ", ".join(trigs)
        lines += [
            "try {",
            f"  $a = New-ScheduledTaskAction -Execute {_q(exe)} -Argument {_q(arg)} -WorkingDirectory {_q(s.workdir)}",
            f"  $t = @({trig})",
            f"  Register-ScheduledTask -TaskName {_q(s.name)} -Action $a -Trigger $t -Settings $s -Principal $p -Force"
            " | Out-Null",
            f"  Write-Output ('OK ' + {_q(s.name)})",
            "} catch {",
            f"  Write-Output ('ERR ' + {_q(s.name)} + ' :: ' + $_.Exception.Message); $fail++",
            "}"]
    lines.append("if ($fail -gt 0) { exit 1 } else { exit 0 }")
    return "\r\n".join(lines) + "\r\n"


def unregister_script(names: Iterable[str]) -> str:
    arr = ", ".join(_q(n) for n in names)
    return "\r\n".join([
        "$fail = 0",
        f"foreach ($n in @({arr})) {{",
        "  try {",
        "    $t = Get-ScheduledTask -TaskName $n -ErrorAction SilentlyContinue",
        "    if ($t) { Unregister-ScheduledTask -TaskName $n -Confirm:$false -ErrorAction Stop; "
        "Write-Output ('REMOVED ' + $n) }",
        "    else { Write-Output ('ABSENT ' + $n) }",
        "  } catch { Write-Output ('ERR ' + $n + ' :: ' + $_.Exception.Message); $fail++ }",
        "}",
        "if ($fail -gt 0) { exit 1 } else { exit 0 }"]) + "\r\n"


def _default_runner(argv: list[str], timeout: float) -> Any:
    return subprocess.run(argv, capture_output=True, timeout=timeout, env=_env())


def _txt(b: Any) -> str:
    if isinstance(b, bytes):
        for enc in ("utf-8", "cp1258", "cp1252"):
            try:
                return b.decode(enc)
            except UnicodeDecodeError:
                continue
        return b.decode("utf-8", "replace")
    return str(b or "")


def run_powershell(script: str, *, runner: Optional[Runner] = None, timeout: float = PS_TIMEOUT) -> tuple[int, str]:
    """Ghi script ra .ps1 tạm (UTF-8 BOM) rồi chạy `powershell -NoProfile -NonInteractive -ExecutionPolicy Bypass
    -File`. → (mã thoát, stdout+stderr). Lỗi gọi → (255, lỗi)."""
    fd, path = tempfile.mkstemp(prefix="autopilot-task-", suffix=".ps1")
    try:
        with os.fdopen(fd, "w", encoding="utf-8-sig", newline="") as fh:
            fh.write(script)
        argv = ["powershell", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-File", path]
        try:
            r = (runner or _default_runner)(argv, timeout)
        except Exception as e:  # noqa: BLE001 — hết giờ / không có powershell
            return 255, f"{type(e).__name__}: {e}"
        return int(getattr(r, "returncode", 1)), (_txt(getattr(r, "stdout", b"")) + "\n"
                                                    + _txt(getattr(r, "stderr", b""))).strip()
    finally:
        try:
            os.unlink(path)
        except OSError:
            pass


def _parse(out: str) -> tuple[list[str], list[str], list[str], list[str]]:
    ok, removed, absent, err = [], [], [], []
    for ln in out.splitlines():
        ln = ln.strip()
        if ln.startswith("OK "):
            ok.append(ln[3:])
        elif ln.startswith("REMOVED "):
            removed.append(ln[8:])
        elif ln.startswith("ABSENT "):
            absent.append(ln[7:])
        elif ln.startswith("ERR "):
            err.append(ln[4:])
    return ok, removed, absent, err


# ============================================================================================ launchd (macOS)
def spec_label(spec_or_name: Any) -> str:
    """Nhãn launchd của một task (TaskSpec hoặc tên task Task Scheduler) — schedule.launchd_label. Tên lạ → ValueError."""
    name = spec_or_name.name if isinstance(spec_or_name, TaskSpec) else str(spec_or_name)
    parsed = _SCH.parse_task_name(name)
    if parsed is None:
        raise ValueError(f"tên task `{name}` không theo sổ lịch (schedule.task_name) — không suy ra được nhãn launchd")
    return _SCH.launchd_label(*parsed)


def launch_agents_dir() -> Path:
    return Path(LAUNCH_AGENTS_DIR_OVERRIDE) if LAUNCH_AGENTS_DIR_OVERRIDE else Path.home() / "Library" / "LaunchAgents"


def plist_path(label: str) -> Path:
    return launch_agents_dir() / f"{label}.plist"


def _uid() -> int:
    if UID_OVERRIDE is not None:
        return int(UID_OVERRIDE)
    getuid = getattr(os, "getuid", None)
    return int(getuid()) if getuid else 501


def gui_domain() -> str:
    return f"gui/{_uid()}"


def job_lock_path(root: Path, label: str) -> Path:
    """Khoá chống chạy chồng của MỘT job launchd (launch.py giữ suốt lượt; đăng ký lại giữ khi bootout/bootstrap)."""
    return Path(root).joinpath(*LOCKS_REL, f"{label}.lock")


@contextlib.contextmanager
def _job_lock(root: Path, label: str, wait: float = 0.0) -> Iterator[bool]:
    """→ True nếu lấy được khoá job (job KHÔNG chạy), False nếu job đang chạy (launch.py giữ)."""
    try:
        with _RN.exclusive_lock(job_lock_path(root, label), timeout=max(0.0, float(wait))):
            yield True
    except _RN.LockTimeout:
        yield False


def job_running(root: Path, label: str) -> bool:
    with _job_lock(root, label) as got:
        return not got


def _is_node_script(path: str) -> bool:
    try:
        with open(path, "rb") as fh:
            first = fh.readline(200)
        return first.startswith(b"#!") and b"node" in first
    except OSError:
        return False


def stable_python(python: str, *, platform: Optional[str] = None) -> str:
    """macOS + Homebrew: python dưới /Cellar/<formula>/<phiên bản>/ bị xoá sau `brew upgrade` → đổi sang đường dẫn opt
    ổn định (<prefix>/opt/<formula>/bin/<tên>, rồi <prefix>/bin/<tên>) nếu có. venv / python.org giữ nguyên."""
    py = str(python or "")
    if (platform or sys.platform) != "darwin" or "/Cellar/" not in py:
        return py
    m = re.match(r"^(.*)/Cellar/([^/]+)/[^/]+/.*?([^/]+)$", py)
    if not m:
        return py
    prefix, formula, exe = m.groups()
    for cand in (f"{prefix}/opt/{formula}/bin/{exe}", f"{prefix}/bin/{exe}"):
        if os.path.exists(cand):
            return cand
    return py


def launchd_env(python: str, *, which: Callable[[str], Optional[str]] = shutil.which) -> dict[str, str]:
    """Môi trường của LaunchAgent (H4 — launchd chỉ cho PATH=/usr/bin:/bin:/usr/sbin:/sbin): PATH = thư mục của python
    (KHÔNG resolve symlink — giữ venv) + git + claude (+ node nếu `claude` là script npm) tìm thấy LÚC CÀI + đường chuẩn
    Homebrew / hệ thống; LANG / PYTHONUTF8 / PYTHONIOENCODING = UTF-8. Ghi vào installed.json — autoupdate dùng lại
    (hook sau pull từ app git GUI có PATH tối thiểu)."""
    dirs: list[str] = []

    def add(d: Optional[str]) -> None:
        if d and d not in dirs:
            dirs.append(d)
    if python and ("/" in str(python)):
        add(os.path.dirname(str(python)))
    for tool in ("git", "claude"):
        p = which(tool)
        if p:
            add(os.path.dirname(p))
            if tool == "claude" and _is_node_script(p):
                add(os.path.dirname(which("node") or ""))
    for d in BASE_PATH:
        add(d)
    return {"PATH": ":".join(dirs), **LAUNCHD_ENV_FIXED}


def plist_for(spec: TaskSpec, *, env: dict[str, str], root: Optional[Path] = None) -> dict[str, Any]:
    """Nội dung plist của một task (dict cho plistlib). Weekday: thứ Hai=1 … thứ Bảy=6, Chủ nhật=0 (launchd)."""
    label = spec_label(spec)
    rt = Path(root) if root is not None else Path(spec.workdir)
    log = str(rt.joinpath(*LOGS_REL, f"{label}.launchd.log"))
    cal = []
    for i, t in enumerate(spec.times):
        hh, mm = (int(x) for x in str(t).split(":"))
        item: dict[str, int] = {"Hour": hh, "Minute": mm}
        wd_ = spec.day_of(i)
        if wd_:
            if wd_ not in _DOW:
                raise ValueError(f"thứ `{wd_}` sai")
            item["Weekday"] = (_DOW.index(wd_) + 1) % 7
        cal.append(item)
    # RunAtLoad + --slots (MAC-REAL-7): launchd chỉ chạy bù lượt lỡ vì NGỦ, không bù lượt lỡ vì TẮT MÁY / đăng xuất
    # (Windows: -StartWhenAvailable). Lúc nạp (đăng nhập, cài, nạp lại) launch.py chỉ chạy khi một mốc HÔM NAY đã qua mà
    # chưa có lượt nào từ mốc đó (last.json); lần nạp đầu (chưa từng chạy) không chạy; đúng giờ lịch → như cũ.
    slots = ",".join(f"{c['Hour']:02d}:{c['Minute']:02d}" + (f"/{c['Weekday']}" if "Weekday" in c else "") for c in cal)
    prog = [spec.execute, str(rt / LAUNCH_SCRIPT), "--label", label, "--root", str(rt),
            "--timeout", str(LAUNCH_TIMEOUT_S), "--slots", slots, "--", spec.execute, *spec.arguments]
    return {"Label": label, "ProgramArguments": prog, "WorkingDirectory": spec.workdir,
            "StartCalendarInterval": cal, "EnvironmentVariables": {str(k): str(v) for k, v in env.items()},
            "StandardOutPath": log, "StandardErrorPath": log, "ProcessType": LAUNCHD_PROCESS_TYPE,
            "ExitTimeOut": LAUNCHD_EXIT_TIMEOUT_S, "RunAtLoad": True}


def _write_plist(path: Path, data: bytes) -> None:
    """Ghi nguyên tử + quyền 0644 (launchd từ chối plist ghi được bởi nhóm / người khác khi umask 002)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except Exception:
        with contextlib.suppress(OSError):
            os.unlink(tmp)
        raise


def run_launchctl(args: list[str], *, runner: Optional[Runner] = None,
                  timeout: float = LAUNCHCTL_TIMEOUT) -> tuple[int, str]:
    """`launchctl <args>` qua runner tiêm được → (mã thoát, stdout+stderr). Lỗi gọi → (255, lỗi)."""
    argv = [LAUNCHCTL, *[str(a) for a in args]]
    try:
        r = (runner or _default_runner)(argv, timeout)
    except Exception as e:  # noqa: BLE001 — hết giờ / không có launchctl
        return 255, f"{type(e).__name__}: {e}"
    return int(getattr(r, "returncode", 1)), (_txt(getattr(r, "stdout", b"")) + "\n"
                                               + _txt(getattr(r, "stderr", b""))).strip()


def _absent(rc: int, out: str) -> bool:
    low = out.lower()
    return rc in (3, 113) or "no such process" in low or "could not find" in low or "not loaded" in low


def _legacy(out: str) -> bool:
    low = out.lower()
    return "unrecognized subcommand" in low or "unknown subcommand" in low


def _ssh_hint() -> str:
    if os.environ.get("SSH_CONNECTION") or os.environ.get("SSH_TTY"):
        return (" — đang chạy qua SSH (không có phiên đăng nhập màn hình): chạy `install --yes` trong Terminal NGAY TRÊN "
                "máy Mac")
    return " — chạy `install --yes` trong ứng dụng Terminal của máy Mac (đã đăng nhập)"


def _bootout(label: str, plist: Path, runner: Optional[Runner]) -> tuple[str, str]:
    """→ ("removed" | "absent" | "error", chữ)."""
    rc, out = run_launchctl(["bootout", f"{gui_domain()}/{label}"], runner=runner)
    if rc == 0:
        return "removed", out
    if _legacy(out):
        rc, out = run_launchctl(["unload", str(plist)], runner=runner)
        if rc == 0:
            return "removed", out
    if _absent(rc, out):
        return "absent", out
    return "error", f"launchctl bootout mã {rc}: {out[-200:]}"


def _disabled_out(rc: int, out: str) -> bool:
    return rc == 119 or "disabled" in out.lower()


def _bootstrap(label: str, plist: Path, runner: Optional[Runner], *, enable: bool = False) -> tuple[bool, str]:
    """`launchctl bootstrap`. `enable` (người dùng CHỦ ĐỘNG install / --apply — MAC-REAL-6): `launchctl enable` nhãn
    trước (nhãn trong danh sách tắt → bootstrap lỗi 5 / 119 'Service is disabled'). Hook tự động KHÔNG bật lại thứ người
    dùng đã tắt — báo rõ lịch bị TẮT + lệnh --apply."""
    if enable:
        run_launchctl(["enable", f"{gui_domain()}/{label}"], runner=runner)
    rc, out = run_launchctl(["bootstrap", gui_domain(), str(plist)], runner=runner)
    if rc == 0:
        return True, ""
    if not enable and not _legacy(out) and (_disabled_out(rc, out) or label in disabled_labels(runner=runner)):
        return False, (f"launchctl bootstrap {gui_domain()} mã {rc}: lịch {label} đang bị TẮT trong macOS — bật lại ở "
                       "System Settings › General › Login Items › Allow in the Background (mục Python / python3), rồi "
                       f"chạy `{py_cmd('darwin')} scripts/autopilot_core/autoupdate.py --apply` (lệnh này bật lại nhãn)")
    if _legacy(out):
        rc, out = run_launchctl(["load", "-w", str(plist)], runner=runner)
        return rc == 0, ("" if rc == 0 else f"launchctl load mã {rc}: {out[-200:]}")
    if rc in (5, 17, 37) or "already" in out.lower():
        # vừa bootout xong launchd chưa gỡ hẳn / đã nạp sẵn → gỡ lại, chờ chút, nạp lại MỘT lần
        run_launchctl(["bootout", f"{gui_domain()}/{label}"], runner=runner)
        SLEEP(0.5)
        rc, out = run_launchctl(["bootstrap", gui_domain(), str(plist)], runner=runner)
        if rc == 0:
            return True, ""
    return False, f"launchctl bootstrap {gui_domain()} mã {rc}: {out[-200:]}" + _ssh_hint()


def _load_pending(root: Path) -> dict[str, dict]:
    try:
        raw = json.loads(Path(root).joinpath(*PENDING_REL).read_text(encoding="utf-8"))
        lab = raw.get("labels") if isinstance(raw, dict) else None
        return {str(k): dict(v) for k, v in lab.items() if isinstance(v, dict)} if isinstance(lab, dict) else {}
    except Exception:  # noqa: BLE001
        return {}


def _save_pending(root: Path, labels: dict[str, dict]) -> None:
    p = Path(root).joinpath(*PENDING_REL)
    if not labels:
        with contextlib.suppress(OSError):
            p.unlink()
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=p.name + ".", suffix=".tmp", dir=str(p.parent))
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"schema": 1, "labels": labels}, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    os.replace(tmp, p)


def pending_reloads(root: Path) -> dict[str, dict]:
    """{nhãn: {since, plist}} — LaunchAgent đã ghi plist mới nhưng CHƯA nạp lại vì job đang chạy (H5)."""
    return _load_pending(root)


def _mark_pending(root: Path, label: str, plist: Path) -> None:
    cur = _load_pending(root)
    cur.setdefault(label, {"since": _now_iso()})["plist"] = str(plist)
    _save_pending(root, cur)


def _clear_pending(root: Path, labels: Iterable[str]) -> None:
    cur = _load_pending(root)
    drop = [x for x in labels if x in cur]
    if drop:
        for x in drop:
            cur.pop(x, None)
        _save_pending(root, cur)


def _temp_root_guard(root: Path, runner: Optional[Runner]) -> str:
    """Chốt chặn selftest (M-g): launchctl THẬT (runner mặc định) + gốc repo trong thư mục tạm → từ chối (plist rác sẽ
    được launchd tự nạp ở lần đăng nhập sau)."""
    if runner is not None:
        return ""
    tmpd = Path(tempfile.gettempdir())
    bases = [tmpd]
    with contextlib.suppress(OSError):
        bases.append(tmpd.resolve())
    cands = [Path(root)]
    with contextlib.suppress(OSError):
        cands.append(Path(root).resolve())
    if any(_under(c, b) for c in cands for b in bases):
        return (f"chốt chặn: gốc repo {root} nằm trong thư mục tạm mà runner là launchctl THẬT — không đăng ký "
                "LaunchAgent (selftest phải tiêm runner giả)")
    return ""


def _launchd_register(specs: list[TaskSpec], *, runner: Optional[Runner], env: Optional[dict],
                      root: Optional[Path], enable: bool = False) -> RegResult:
    if not specs:
        return RegResult(True)
    rt = Path(root) if root is not None else Path(specs[0].workdir)
    why = _temp_root_guard(rt, runner)
    if why:
        return RegResult(False, errors=[why])
    env = dict(env) if env else launchd_env(specs[0].execute)
    try:
        launch_agents_dir().mkdir(parents=True, exist_ok=True)
        rt.joinpath(*LOGS_REL).mkdir(parents=True, exist_ok=True)     # launchd KHÔNG tự tạo thư mục log
    except OSError as e:
        return RegResult(False, errors=[f"không tạo được thư mục LaunchAgents / log: {e}"])
    done, deferred, errors, out = [], [], [], []
    for s in specs:
        try:
            label = spec_label(s)
            data = plistlib.dumps(plist_for(s, env=env, root=rt), fmt=plistlib.FMT_XML)
        except ValueError as e:
            errors.append(f"{s.name}: {e}")
            continue
        path = plist_path(label)
        with _job_lock(rt, label) as idle:
            try:
                old = path.read_bytes() if path.exists() else None
                _write_plist(path, data)
            except OSError as e:
                errors.append(f"{s.name}: không ghi được {path} ({e})")
                continue
            if not idle:                     # H5: bootout giết lượt đang chạy → hoãn, launch.py nạp lại khi xong
                _mark_pending(rt, label, path)
                deferred.append(s.name)
                out.append(f"DEFERRED {label}")
                continue
            st, txt = _bootout(label, path, runner)
            if st == "error":
                errors.append(f"{s.name}: {txt}")
                continue
            ok, err = _bootstrap(label, path, runner, enable=enable)
            if ok:
                done.append(s.name)
                _clear_pending(rt, [label])
                out.append(f"OK {label}")
                continue
            errors.append(f"{s.name}: {err}")
            with contextlib.suppress(OSError):           # khôi phục plist cũ (nếu có) — không để plist hỏng trên đĩa
                if old is None:
                    path.unlink()
                else:
                    _write_plist(path, old)
                    _bootstrap(label, path, runner)
    return RegResult(not errors, done=done, errors=errors, output="\n".join(out)[-2000:], deferred=deferred)


def _launchd_unregister(names: list[str], *, runner: Optional[Runner], root: Optional[Path],
                        wait_running: float = 0.0) -> RegResult:
    if not names:
        return RegResult(True)
    rt = Path(root) if root is not None else REPO
    why = _temp_root_guard(rt, runner)
    if why:
        return RegResult(False, errors=[why])
    removed, absent, errors = [], [], []
    pairs = []
    for n in names:
        try:
            pairs.append((n, spec_label(n)))
        except ValueError as e:
            errors.append(str(e))
    # lượt đang chạy → chờ (tối đa wait_running) rồi mới gỡ; vẫn chạy → KHÔNG gỡ nhãn nào (không gỡ dở một nửa lịch)
    deadline = time.monotonic() + max(0.0, float(wait_running))
    busy = [(n, x) for n, x in pairs if job_running(rt, x)]
    while busy and time.monotonic() < deadline:
        time.sleep(min(2.0, max(0.05, deadline - time.monotonic())))
        busy = [(n, x) for n, x in busy if job_running(rt, x)]
    if busy:
        return RegResult(False, errors=[f"{n}: lượt {x} ĐANG CHẠY — chưa gỡ lịch nào (bootout sẽ cắt ngang lượt); chạy "
                                        f"lại sau khi lượt xong (log: {RUNTIME_DIR}/logs/{x}.log)" for n, x in busy])
    for n, label in pairs:
        path = plist_path(label)
        with _job_lock(rt, label) as idle:
            if not idle:
                errors.append(f"{n}: lượt {label} ĐANG CHẠY — chưa gỡ (bootout sẽ cắt ngang lượt); chạy lại sau khi lượt "
                              f"xong (log: {RUNTIME_DIR}/logs/{label}.log)")
                continue
            st, txt = _bootout(label, path, runner)
            if st == "error":
                errors.append(f"{n}: {txt}")
                continue
            existed = path.exists()
            if existed:
                try:
                    path.unlink()                # CHỈ plist của nhãn đã ghi — không đụng LaunchAgent khác
                except OSError as e:
                    errors.append(f"{n}: không xoá được {path} ({e})")
                    continue
            _clear_pending(rt, [label])
            (removed if (st == "removed" or existed) else absent).append(n)
    return RegResult(not errors, done=removed, absent=absent, errors=errors)


def launchd_status(label: str, *, runner: Optional[Runner] = None) -> dict[str, Any]:
    """`launchctl print gui/<uid>/<nhãn>` → {loaded, running, pid}. Chỉ ĐỌC."""
    rc, out = run_launchctl(["print", f"{gui_domain()}/{label}"], runner=runner)
    if rc != 0:
        return {"loaded": False, "running": False, "pid": None}
    m = re.search(r"^\s*pid\s*=\s*(\d+)", out, re.M)
    running = bool(m) or bool(re.search(r"^\s*state\s*=\s*running", out, re.M))
    return {"loaded": True, "running": running, "pid": int(m.group(1)) if m else None}


def disabled_labels(*, runner: Optional[Runner] = None) -> set[str]:
    """Nhãn bị TẮT trong domain gui/<uid> (`launchctl print-disabled`). Chỉ ĐỌC; lỗi → rỗng."""
    rc, out = run_launchctl(["print-disabled", gui_domain()], runner=runner)
    if rc != 0:
        return set()
    return {m.group(1) for m in re.finditer(r'"([^"]+)"\s*=>\s*(?:disabled|true)\b', out)}


def reload_pending(root: Path, *, runner: Optional[Runner] = None, labels: Optional[Iterable[str]] = None) -> RegResult:
    """Nạp lại (bootout + bootstrap plist trên đĩa) các nhãn chờ (H5) mà job KHÔNG còn chạy. Job còn chạy → giữ chờ.
    launch.py gọi khi lượt xong; autoupdate --apply / hook cũng gọi."""
    rt = Path(root)
    pend = _load_pending(rt)
    want = set(labels) if labels is not None else set(pend)
    done, errors = [], []
    for label in sorted(want & set(pend)):
        path = Path(pend[label].get("plist") or plist_path(label))
        with _job_lock(rt, label) as idle:
            if not idle:
                continue
            if not path.exists():
                _clear_pending(rt, [label])
                continue
            st, txt = _bootout(label, path, runner)
            if st == "error":
                errors.append(f"{label}: {txt}")
                continue
            ok, err = _bootstrap(label, path, runner)
            if ok:
                _clear_pending(rt, [label])
                done.append(label)
            else:
                errors.append(f"{label}: {err}")
    return RegResult(not errors, done=done, errors=errors)


def launchd_problems(root: Path, entry: dict, *, runner: Optional[Runner] = None,
                     now: Optional[datetime] = None) -> list[dict[str, str]]:
    """Sức khoẻ LaunchAgent của một mục installed.json (macOS — chỉ ĐỌC, không mạng): plist còn trên đĩa, đã nạp vào
    launchd, không bị TẮT (System Settings › General › Login Items › Allow in the Background), không kẹt chờ nạp lại."""
    labels = [str(x) for x in (entry.get("labels") or [])]
    if not labels:
        return []
    key = f"{entry.get('network')}:{entry.get('product')}"
    probs: list[dict[str, str]] = []
    gone = [x for x in labels if not plist_path(x).exists()]
    if gone:
        probs.append({"severity": "P1", "text": (f"{key}: file lịch launchd MẤT ({', '.join(gone[:4])}"
                                                 f"{'…' if len(gone) > 4 else ''}) — lịch đó không chạy; cài lại "
                                                 f"`{py_cmd('darwin', root=root)} scripts/<engine>/run.py --product "
                                                 f"{entry.get('product')} install --yes`")})
    off = sorted(set(labels) & disabled_labels(runner=runner))
    if off:
        probs.append({"severity": "P1", "text": (f"{key}: lịch bị TẮT trong macOS ({', '.join(off[:4])}) — bật lại ở "
                                                 "System Settings › General › Login Items › Allow in the Background "
                                                 "(mục Python / python3), rồi chạy "
                                                 f"`{py_cmd('darwin', root=root)} scripts/autopilot_core/autoupdate.py "
                                                 "--apply` (lệnh này bật lại nhãn trong launchd)")})
    unloaded = [x for x in labels if x not in gone and x not in off
                and not launchd_status(x, runner=runner)["loaded"]]
    if unloaded:
        probs.append({"severity": "P1", "text": (f"{key}: lịch chưa nạp vào launchd ({', '.join(unloaded[:4])}"
                                                 f"{'…' if len(unloaded) > 4 else ''}) — chạy trong Terminal: "
                                                 f"`{py_cmd('darwin', root=root)} scripts/autopilot_core/autoupdate.py "
                                                 "--apply`")})
    n = now or datetime.now(timezone.utc)
    stuck = []
    for label, info in _load_pending(Path(root)).items():
        if label not in labels:
            continue
        try:
            since = datetime.strptime(str(info.get("since")), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        except ValueError:
            since = n - timedelta(hours=PENDING_STALE_H + 1)
        if (n - since).total_seconds() > PENDING_STALE_H * 3600 and not job_running(Path(root), label):
            stuck.append(label)
    if stuck:
        probs.append({"severity": "P2", "text": (f"{key}: lịch mới chờ nạp lại quá {PENDING_STALE_H:g} giờ "
                                                 f"({', '.join(stuck[:4])}) — chạy `{py_cmd('darwin', root=root)} "
                                                 "scripts/autopilot_core/autoupdate.py --apply`")})
    return probs


def darwin_entry_extra(specs: Iterable[TaskSpec], env: dict[str, str]) -> dict[str, Any]:
    labels = [spec_label(s) for s in specs]
    return {"env": dict(env), "labels": labels, "plists": [str(plist_path(x)) for x in labels]}


def register(specs: list[TaskSpec], *, runner: Optional[Runner] = None, platform: Optional[str] = None,
             timeout: float = PS_TIMEOUT, env: Optional[dict] = None, root: Optional[Path] = None,
             enable: bool = False) -> RegResult:
    """Đăng ký (thay nếu đã có) mọi task. Windows: Task Scheduler (-Force), ok chỉ khi MỌI task báo OK. macOS: LaunchAgent
    (env = môi trường chốt lúc cài; nhãn đang chạy → deferred, vẫn ok; `enable` — người dùng chủ động install / --apply:
    `launchctl enable` nhãn trước bootstrap — MAC-REAL-6). Nền khác → skipped."""
    if (platform or sys.platform) == "darwin":
        return _launchd_register(specs, runner=runner, env=env, root=root, enable=enable)
    if (platform or sys.platform) != "win32":
        return RegResult(False, skipped=True, errors=[platform_supported(platform)[1]])
    if not specs:
        return RegResult(True)
    rc, out = run_powershell(register_script(specs), runner=runner, timeout=timeout)
    ok, _, _, err = _parse(out)
    want = [s.name for s in specs]
    missing = [n for n in want if n not in ok]
    errs = err + ([f"không có xác nhận cho: {', '.join(missing)}"] if missing and not err else [])
    if rc != 0 and not errs:
        errs = [f"PowerShell mã {rc}: {out[-300:]}"]
    return RegResult(rc == 0 and not missing and not err, done=ok, errors=errs, output=out[-2000:])


def unregister(names: list[str], *, runner: Optional[Runner] = None, platform: Optional[str] = None,
               timeout: float = PS_TIMEOUT, root: Optional[Path] = None, wait_running: float = 0.0) -> RegResult:
    """Gỡ đúng các task có tên này (không có sẵn = ABSENT, vẫn ok). Gỡ LỊCH trên máy — không đụng quảng cáo. macOS:
    bootout + xoá đúng plist của nhãn đó; job đang chạy (chờ tối đa `wait_running` giây) → lỗi, chưa gỡ."""
    if (platform or sys.platform) == "darwin":
        return _launchd_unregister(names, runner=runner, root=root, wait_running=wait_running)
    if (platform or sys.platform) != "win32":
        return RegResult(False, skipped=True, errors=["máy này không có lịch tự động (chỉ Windows / macOS) — gỡ dòng "
                                                      "crontab bằng tay nếu đã tự thêm"])
    if not names:
        return RegResult(True)
    rc, out = run_powershell(unregister_script(names), runner=runner, timeout=timeout)
    _, removed, absent, err = _parse(out)
    missing = [n for n in names if n not in removed and n not in absent]
    if rc != 0 and not err:
        err = [f"PowerShell mã {rc}: {out[-300:]}"]
    return RegResult(rc == 0 and not err and not missing, done=removed, absent=absent, errors=err, output=out[-2000:])


# ============================================================================================ installed.json
def installed_path(root: Path) -> Path:
    return Path(root).joinpath(*INSTALLED_REL)


def _key(network: str, code: str) -> str:
    return f"{check_network(network)}:{str(code).strip().upper()}"


def load_installed(root: Path) -> dict[str, Any]:
    """{"schema":1, "entries":{…}}; không có file → entries rỗng; hỏng → entries rỗng + "_error"."""
    p = installed_path(root)
    if not p.exists():
        return {"schema": 1, "entries": {}}
    try:
        raw = json.loads(p.read_text(encoding="utf-8-sig"))
        if not isinstance(raw, dict) or not isinstance(raw.get("entries"), dict):
            raise ValueError("thiếu entries")
        return raw
    except Exception as e:  # noqa: BLE001
        return {"schema": 1, "entries": {}, "_error": f"{type(e).__name__}: {e}"}


def _save_installed(root: Path, data: dict) -> None:
    p = installed_path(root)
    p.parent.mkdir(parents=True, exist_ok=True)
    data = {k: v for k, v in data.items() if not k.startswith("_")}
    fd, tmp = tempfile.mkstemp(prefix="installed.", suffix=".tmp", dir=str(p.parent))
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    os.replace(tmp, p)


def current_branch(root: Path) -> str:
    try:
        cp = subprocess.run(["git", "-C", str(root), "symbolic-ref", "--short", "-q", "HEAD"], capture_output=True,
                            text=True, encoding="utf-8", errors="replace", timeout=20, env=_env())
        return cp.stdout.strip() if cp.returncode == 0 else ""
    except Exception:  # noqa: BLE001
        return ""


def record_install(root: Path, network: str, code: str, specs: list[TaskSpec], *, python: str,
                   workdir: Optional[Path] = None, branch: Optional[str] = None,
                   extra: Optional[dict] = None, platform: Optional[str] = None) -> dict[str, Any]:
    """Ghi mục (network, sản phẩm) vào installed.json. Dấu vân tay theo `platform` (mặc định nền đang chạy) + env chốt
    lúc cài (macOS: extra["env"])."""
    data = load_installed(root)
    key = _key(network, code)
    old = data["entries"].get(key) or {}
    plat = platform or sys.platform
    env = (extra or {}).get("env") if plat == "darwin" else None
    entry = {"network": check_network(network), "product": str(code).strip().upper(),
             "tasks": [s.name for s in specs], "specs": [s.to_dict() for s in specs],
             "fingerprint": fingerprint(specs, platform=plat, env=env), "python": str(python), "root": str(Path(root)),
             "workdir": str(workdir or root), "branch": branch if branch is not None else current_branch(root),
             "platform": plat, "taskreg_version": taskreg_version(plat),
             "installed_at": old.get("installed_at") or _now_iso(), "updated_at": _now_iso(), **(extra or {})}
    data["entries"][key] = entry
    data["schema"] = 1
    _save_installed(root, data)
    return entry


def forget_install(root: Path, network: str, code: str) -> bool:
    data = load_installed(root)
    if data["entries"].pop(_key(network, code), None) is None:
        return False
    if data["entries"]:
        _save_installed(root, data)
    else:
        try:
            installed_path(root).unlink()       # không còn gì cài → hook sau pull thoát ngay
        except OSError:
            pass
    return True


def chmod_hooks(root: Path) -> list[str]:
    """POSIX: thêm bit chạy cho mọi hook có shebang trong .githooks/ (repo chép qua zip / exFAT mất bit x → git BỎ QUA
    hook im lặng → lịch không tự cập nhật sau pull). Windows: không làm gì. → tên hook vừa sửa quyền."""
    if os.name != "posix":
        return []
    fixed = []
    d = Path(root) / ".githooks"
    if not d.is_dir():
        return []
    for hook in sorted(d.iterdir()):
        try:
            if not hook.is_file() or hook.name.startswith("."):
                continue
            with open(hook, "rb") as fh:
                if fh.read(2) != b"#!":
                    continue
            mode = hook.stat().st_mode
            if (mode & 0o111) != 0o111:
                hook.chmod(mode | 0o111)
                fixed.append(hook.name)
        except OSError:
            continue
    return fixed


def write_runtime_python(root: Path, python: str) -> Optional[Path]:
    """POSIX: ghi .autopilot-runtime/python = python đã cài — hook git dùng trước python3 trên PATH (pull bằng app GUI
    trên Mac: python3 là shim của Command Line Tools → bật hộp thoại cài CLT / Python 3.9)."""
    if "/" not in str(python) or "\\" in str(python):
        return None
    p = Path(root).joinpath(*PYTHON_REL)
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(str(python) + "\n", encoding="utf-8", newline="\n")
        return p
    except OSError:
        return None


def ensure_hooks_path(root: Path) -> str:
    """core.hooksPath=.githooks (--local) để hook sau pull (autoupdate) chạy cả trên máy không mở Claude; POSIX: kèm
    bit chạy cho hook (chmod_hooks). → "ok" (đã trỏ) | "set" (vừa trỏ) | "error: …"."""
    chmod_hooks(root)
    try:
        cur = subprocess.run(["git", "-C", str(root), "config", "--local", "--get", "core.hooksPath"],
                             capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=20, env=_env())
        if cur.stdout.strip().replace("\\", "/").rstrip("/") in (".githooks", "./.githooks"):
            return "ok"
        cp = subprocess.run(["git", "-C", str(root), "config", "--local", "core.hooksPath", ".githooks"],
                            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=20, env=_env())
        return "set" if cp.returncode == 0 else f"error: {cp.stderr.strip()[:200]}"
    except Exception as e:  # noqa: BLE001
        return f"error: {type(e).__name__}: {e}"


def install(root: Path, network: str, code: str, *, python: Optional[str] = None, workdir: Optional[Path] = None,
            specs: Optional[list[TaskSpec]] = None, runner: Optional[Runner] = None, platform: Optional[str] = None,
            git_hooks: bool = True) -> dict[str, Any]:
    """Bước (5)–(7) của `install --yes` (D8): đăng ký task cho người dùng hiện tại → ghi installed.json → trỏ
    core.hooksPath. Task đã ghi lần trước mà không còn trong lịch mới → gỡ. Engine làm (1)–(4) trước (machine.json,
    khoá HMAC, claims.claim, nhập mirror)."""
    root = Path(root)
    plat = platform or sys.platform
    orig_py = str(python or sys.executable or "python")
    py = stable_python(orig_py, platform=plat)
    sup, why_unsup = platform_supported(platform, root=root, probe=False)   # phép thử máy thật: engine đã chạy trước khoá
    if not sup:
        sp = specs if specs is not None else plan(root, network, code, python=py, workdir=workdir, tz_delta=0)
        # E2E-REAL-6: KHÔNG ghi installed.json / hooksPath cho lịch không tồn tại; engine phải kiểm platform_supported()
        # TRƯỚC khi xin khoá (máy không chạy được lịch thì không giữ khoá).
        return {"ok": False, "tasks": [s.name for s in sp], "fingerprint": fingerprint(sp, platform=plat),
                "registered": [], "removed_stale": [], "errors": [why_unsup], "hooks_path": "", "skipped": True,
                "unsupported": True, "crontab": crontab_lines(sp), "platform": plat}
    if specs is not None and py != orig_py:            # macOS: python Cellar → đường dẫn opt ổn định
        specs = [replace(s, execute=py) if s.execute == orig_py else s for s in specs]
    specs = specs if specs is not None else plan(root, network, code, python=py, workdir=workdir)
    env = launchd_env(py) if plat == "darwin" else None
    tzs = tz_status(root)
    res: dict[str, Any] = {"ok": False, "tasks": [s.name for s in specs],
                           "fingerprint": fingerprint(specs, platform=plat, env=env), "registered": [],
                           "removed_stale": [], "errors": [], "hooks_path": "", "skipped": False,
                           "tz_note": tzs.get("note") or "", "platform": plat, "scheduler": scheduler_name(plat),
                           "deferred": [], "notes": []}
    clash = collisions(root, network, code)
    if clash:
        res["errors"] = ["lịch trùng phút với engine khác (scripts/autopilot_core/schedule.py): " + "; ".join(clash[:6])]
        return res
    reg = register(specs, runner=runner, platform=plat, env=env, root=root, enable=True)   # install = người dùng chủ động
    res["registered"] = reg.done
    res["deferred"] = reg.deferred
    if reg.skipped:
        res.update(skipped=True, crontab=crontab_lines(specs), errors=reg.errors)
        return res
    if not reg.ok:
        res["errors"] = reg.errors
        return res
    old = (load_installed(root)["entries"].get(_key(network, code)) or {}).get("tasks") or []
    stale = sorted(set(old) - {s.name for s in specs})
    if stale:
        un = unregister(stale, runner=runner, platform=plat, root=root)
        res["removed_stale"] = un.done + un.absent
        res["errors"] += un.errors
    extra = darwin_entry_extra(specs, env or {}) if plat == "darwin" else None
    res["entry"] = record_install(root, network, code, specs, python=py, workdir=workdir or root, extra=extra,
                                  platform=plat)
    if plat == "darwin":
        res["plists"] = list((extra or {}).get("plists") or [])
        write_runtime_python(root, py)
        if reg.deferred:
            res["notes"].append(f"{len(reg.deferred)} lịch đang chạy dở — plist mới đã ghi, tự nạp lại khi lượt đó xong")
        if not any(os.path.exists(os.path.join(d, "claude")) for d in str((env or {}).get("PATH", "")).split(":") if d):
            res["notes"].append("không thấy lệnh `claude` lúc cài — lịch chạy được nhưng phần hiểu câu trả lời tự nhiên "
                                "bằng AI + đoạn tóm tắt trong thư sẽ tắt; cài Claude Code rồi chạy lại `install --yes`")
    if git_hooks:
        res["hooks_path"] = ensure_hooks_path(root)
    res["ok"] = True
    return res


UNINSTALL_WAIT_S = 120.0     # macOS: gỡ chờ lượt đang chạy xong tối đa chừng này (bootout giết lượt đang chạy — H5)


def uninstall(root: Path, network: str, code: str, *, runner: Optional[Runner] = None,
              platform: Optional[str] = None, wait_running: Optional[float] = None) -> dict[str, Any]:
    """Gỡ đúng các task đã ghi trong installed.json (chưa ghi → tên theo lịch hiện tại), xoá mục khỏi installed.json khi
    gỡ xong. Engine làm tiếp: đẩy mirror cuối + claims.release (D8). macOS: bootout + xoá ĐÚNG plist của các nhãn đó;
    lượt đang chạy → chờ tối đa `wait_running` (mặc định UNINSTALL_WAIT_S; runner giả → 0) rồi báo lỗi, chưa gỡ."""
    root = Path(root)
    entry = load_installed(root)["entries"].get(_key(network, code))
    names = list((entry or {}).get("tasks") or [s.name for s in plan(root, network, code)])
    wait = float(wait_running if wait_running is not None else (0.0 if runner is not None else UNINSTALL_WAIT_S))
    un = unregister(names, runner=runner, platform=platform, root=root, wait_running=wait)
    res = {"ok": un.ok, "tasks": names, "removed": un.done, "absent": un.absent, "errors": un.errors,
           "skipped": un.skipped, "forgot": False, "platform": platform or sys.platform}
    if un.skipped:
        res["note"] = ("máy này không có lịch tự động (chỉ Windows / macOS): nếu đã tự thêm dòng crontab của sản phẩm "
                       "này thì gỡ bằng tay (`crontab -e`, các dòng chứa `--product " + str(code).strip().upper() + "`)")
    if un.ok:
        res["forgot"] = forget_install(root, network, code)
        if (platform or sys.platform) == "darwin" and not load_installed(root)["entries"]:
            with contextlib.suppress(OSError):
                Path(root).joinpath(*PYTHON_REL).unlink()
    return res


# ============================================================================================ selftest
class FakeRunner:
    """Runner giả: ghi lại argv + nội dung script .ps1, trả lời như PowerShell thật (OK/REMOVED/ABSENT)."""

    def __init__(self, fail: bool = False, existing: Iterable[str] = ()) -> None:
        self.calls: list[dict] = []
        self.fail = fail
        self.existing = set(existing)

    def __call__(self, argv: list[str], timeout: float) -> Any:
        script = Path(argv[argv.index("-File") + 1]).read_text(encoding="utf-8-sig")
        self.calls.append({"argv": list(argv), "script": script, "timeout": timeout})
        import re
        out = []
        if "Register-ScheduledTask" in script:
            names = re.findall(r"Register-ScheduledTask -TaskName '((?:[^']|'')*)'", script)
            for n in names:
                n = n.replace("''", "'")
                out.append(("ERR " + n + " :: giả lập lỗi") if self.fail else ("OK " + n))
                if not self.fail:
                    self.existing.add(n)
        elif "Unregister-ScheduledTask" in script:
            arr = re.search(r"foreach \(\$n in @\((.*)\)\)", script).group(1)
            for n in re.findall(r"'((?:[^']|'')*)'", arr):
                n = n.replace("''", "'")
                if self.fail:
                    out.append("ERR " + n + " :: giả lập lỗi")
                elif n in self.existing:
                    self.existing.discard(n)
                    out.append("REMOVED " + n)
                else:
                    out.append("ABSENT " + n)
        return subprocess.CompletedProcess(argv, 1 if self.fail else 0, "\n".join(out).encode(), b"")


class FakeLaunchctl:
    """launchctl GIẢ (macOS, M-g): ghi argv; bootstrap đọc plist bằng plistlib (plist hỏng → lỗi như launchd), giữ tập
    nhãn đã nạp; bootout nhãn vắng → mã 3 "No such process"; bootstrap nhãn đã nạp → mã 5; print → đã nạp / đang chạy
    (pid); print-disabled → nhãn bị tắt. `sticky`: lần bootout ĐẦU của nhãn trả 0 nhưng chưa gỡ (launchd chưa gỡ hẳn).
    `legacy`: macOS cũ — không có bootstrap/bootout (load/unload)."""

    def __init__(self, *, fail_bootstrap: Iterable[str] = (), disabled: Iterable[str] = (), running: Iterable[str] = (),
                 sticky: Iterable[str] = (), legacy: bool = False, loaded: Optional[dict] = None,
                 no_gui: bool = False) -> None:
        self.calls: list[list[str]] = []
        self.no_gui = no_gui
        self.loaded: dict[str, dict] = dict(loaded or {})
        self.fail_bootstrap = set(fail_bootstrap)
        self.disabled = set(disabled)
        self.running = set(running)
        self.sticky = set(sticky)
        self.legacy = legacy

    def ops(self, cmd: str) -> list[list[str]]:
        return [c for c in self.calls if len(c) > 1 and c[1] == cmd]

    def __call__(self, argv: list[str], timeout: float) -> Any:
        self.calls.append(list(argv))
        cmd = argv[1] if len(argv) > 1 else ""
        rc, out = 0, ""
        if self.legacy and cmd in ("bootstrap", "bootout", "print", "print-disabled"):
            rc, out = 64, f"Unrecognized subcommand: {cmd}"
        elif cmd in ("bootstrap", "load"):
            path = argv[-1]
            try:
                data = plistlib.loads(Path(path).read_bytes())
                label = str(data["Label"])
            except Exception as e:  # noqa: BLE001
                return subprocess.CompletedProcess(argv, 5, b"", f"Bootstrap failed: 5: {e}".encode())
            if label in self.fail_bootstrap:
                rc, out = 5, "Bootstrap failed: 5: Input/output error"
            elif label in self.disabled:
                rc, out = 5, "Bootstrap failed: 5: Input/output error"     # macOS thật: nhãn trong danh sách tắt
            elif label in self.loaded:
                rc, out = 5, "Bootstrap failed: 5: Input/output error (service already loaded)"
            else:
                self.loaded[label] = data
        elif cmd == "bootout":
            label = argv[2].split("/", 2)[-1]
            if label in self.sticky:
                self.sticky.discard(label)
            elif label in self.loaded:
                self.loaded.pop(label)
            else:
                rc, out = 3, "Boot-out failed: 3: No such process"
        elif cmd == "unload":
            data = plistlib.loads(Path(argv[-1]).read_bytes()) if Path(argv[-1]).exists() else {}
            if self.loaded.pop(str(data.get("Label")), None) is None:
                rc, out = 1, "Could not find specified service"
        elif cmd == "print" and argv[2].count("/") == 1 and argv[2].startswith("gui/"):
            if self.no_gui:                     # qua SSH: không có phiên gui/<uid>
                rc, out = 125, f"Bad request.\nCould not find domain for port identifier: {argv[2]}"
            else:
                out = f"{argv[2]} = {{\n\ttype = login\n}}"
        elif cmd == "print":
            label = argv[2].split("/", 2)[-1]
            if label in self.loaded:
                out = (f"{argv[2]} = {{\n\tstate = " + ("running\n\tpid = 4242\n" if label in self.running
                                                        else "not running\n") + "}")
            else:
                rc, out = 113, f"Could not find service \"{label}\" in domain for port"
        elif cmd == "print-disabled":
            out = "disabled services = {\n" + "".join(f'\t"{x}" => disabled\n' for x in sorted(self.disabled)) + "}"
        elif cmd in ("enable", "disable"):
            label = argv[2].split("/", 2)[-1]
            (self.disabled.discard if cmd == "enable" else self.disabled.add)(label)
        else:
            rc, out = 64, f"Unrecognized subcommand: {cmd}"
        return subprocess.CompletedProcess(argv, rc, out.encode("utf-8"), b"")


def selftest() -> int:
    ok, bad = 0, []

    def check(label: str, cond: Any, detail: str = "") -> None:
        nonlocal ok
        if cond:
            ok += 1
        else:
            bad.append(label)
            print(f"  FAIL {label}" + (f" — {detail}" if detail else ""))

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "repo d'Luong"          # dấu cách + nháy đơn trong đường dẫn
        root.mkdir()
        py = str(Path(tmp) / "Python 3" / "python.exe")
        # ---- E2E-REAL-4: giờ lịch (schedule_tz) → giờ máy
        g0 = plan(root, "GG", "zz", python=py, tz_delta=0)
        gu = plan(root, "GG", "zz", python=py, tz_delta=-420)          # máy để UTC, lịch Asia/Ho_Chi_Minh (+7)
        mu = next(x for x in gu if x.job == "MAIN")
        au = next(x for x in gu if x.job == "ASSETS")
        check("E2E-REAL-4: máy UTC → MAIN 10:00 ICT đăng ký 03:00 giờ máy; ASSETS T2 09:00 ICT = T2 02:00 UTC",
              mu.times[0] == "03:00" and au.weekday == "Monday" and au.times[0] == "02:00"
              and fingerprint(gu) != fingerprint(g0), f"{mu.times} {au.weekday} {au.times}")
        gp = plan(root, "GG", "zz", python=py, tz_delta=-830)      # mốc tuần vắt qua nửa đêm (13:45 → 23:55 hôm trước)
        lp = next(x for x in gp if x.job == "QUALITY")
        check("E2E-REAL-4: mốc của một job tuần rơi vào hai thứ khác nhau → thứ theo từng mốc (days)",
              lp.days and len(set(lp.days)) == 2 and "-DaysOfWeek Wednesday" in register_script([lp])
              and "-DaysOfWeek Thursday" in register_script([lp]), f"{lp.times} {lp.days}")
        (root / "config").mkdir()
        (root / "config" / "autopilot_core.json").write_text(json.dumps(
            {"runner": {"schedule_tz": "Asia/Ho_Chi_Minh"}}), encoding="utf-8")
        tzs = tz_status(root, now=datetime(2026, 11, 15, 3, 0, tzinfo=timezone.utc))
        check("E2E-REAL-4: tz_status đọc schedule_tz, độ lệch = giờ máy − giờ lịch",
              tzs["schedule_offset_min"] == 420 and tzs["delta_min"] == tzs["local_offset_min"] - 420
              and (bool(tzs["note"]) == (tzs["delta_min"] != 0)), str(tzs))
        (root / "config" / "autopilot_core.json").unlink()
        (root / "config").rmdir()
        # ---- E2E-REAL-2: console ẩn
        scr0 = register_script(g0[:1])
        check("E2E-REAL-2: task chạy qua conhost.exe --headless \"<python>\" … (không cửa sổ), python + đối số nguyên",
              "conhost.exe" in scr0 and "--headless" in scr0 and py.replace("'", "''") in scr0
              and "--product ZZ execute --slot MAIN" in scr0, scr0[-400:])
        check("E2E-REAL-2: TASKREG_VERSION tăng (máy đã cài tự đăng ký lại sau pull)", TASKREG_VERSION >= 2)
        # ---- E2E-REAL-6 (16/11/2026: + macOS): Windows + macOS được hỗ trợ; Linux → unsupported
        sup_w, _ = platform_supported("win32")
        sup_d, _ = platform_supported("darwin")
        sup_l, why_l = platform_supported("linux")
        rlin = install(root, "GG", "ZZ", python=py, runner=FakeRunner(), platform="linux")
        check("E2E-REAL-6: Linux → unsupported, KHÔNG installed.json, không hooksPath, nêu lý do (Windows + macOS)",
              sup_w and sup_d and not sup_l and "Windows" in why_l and "macOS" in why_l and not rlin["ok"]
              and rlin.get("unsupported") and not installed_path(root).exists()
              and "Windows" in " ".join(rlin["errors"]), str(rlin)[:300])
        gg = plan(root, "GG", "zz", python=py, tz_delta=0)
        names = [s.name for s in gg]
        check("plan GG: tên task giữ như cũ, đủ job của sổ lịch",
              names == [_SCH.task_name("GG", "ZZ", j["name"]) for j in _SCH.jobs("GG")] and "UAC Autopilot ZZ MAIN"
              in names, str(names))
        main = next(s for s in gg if s.job == "MAIN")
        check("plan: lệnh = python + run.py --product ZZ <args>, thư mục chạy = gốc",
              main.execute == py and main.arguments[0].endswith(str(Path("scripts/uac_autopilot/run.py")))
              and main.arguments[1:4] == ("--product", "ZZ", "execute") and main.workdir == str(root)
              and main.times == ("10:00", "10:20", "11:00") and main.weekday is None, str(main))
        loop = next(s for s in gg if s.job == "LOOP")
        check("plan: LOOP chạy loop_job.py --network GG thứ Hai",
              loop.arguments[0].endswith("loop_job.py") and loop.arguments[-2:] == ("--network", "GG")
              and loop.weekday == "Monday")
        asa = plan(root, "ASA", "ZZ", python=py)
        check("plan ASA: tên ASA-Autopilot-ZZ-*, script asa_autopilot/run.py",
              all(s.name.startswith("ASA-Autopilot-ZZ-") for s in asa)
              and next(s for s in asa if s.job == "MAIN").arguments[0].endswith("run.py")
              and "asa_autopilot" in next(s for s in asa if s.job == "MAIN").arguments[0])
        poll = next(s for s in gg if s.job == "POLL")
        check("plan: POLL nở ra mọi mốc 30 phút", poll.times[0] == "10:30" and poll.times[-1] == "18:00"
              and len(poll.times) == 16, str(poll.times))
        scr = register_script(gg)
        check("script: Interactive cho người dùng hiện tại, Limited, không mật khẩu",
              "-LogonType Interactive" in scr and "-RunLevel Limited" in scr and "WindowsIdentity]::GetCurrent()" in scr
              and "-Password" not in scr and "-User " not in scr and "RUNNER_PASSWORD" not in scr)
        check("script: settings chạy bù + không chồng + 2h + chạy khi dùng pin",
              all(x in scr for x in ("-StartWhenAvailable", "-MultipleInstances IgnoreNew",
                                      "-ExecutionTimeLimit (New-TimeSpan -Hours 2)", "-AllowStartIfOnBatteries",
                                      "-DontStopIfGoingOnBatteries")))
        check("script: đường dẫn có nháy đơn được nhân đôi (không vỡ chuỗi PowerShell)", "repo d''Luong" in scr
              and "-Principal $p -Force" in scr)
        check("script: lịch tuần dùng -Weekly -DaysOfWeek", "-Weekly -DaysOfWeek Monday" in scr
              and "-Weekly -DaysOfWeek Thursday" in scr)
        un = unregister_script(["UAC Autopilot ZZ MAIN", "x'y"])
        check("script gỡ: Unregister-ScheduledTask -Confirm:$false, chỉ các tên đã cho",
              "Unregister-ScheduledTask -TaskName $n -Confirm:$false" in un and "'x''y'" in un
              and "Remove-" not in un)
        fp1 = fingerprint(gg)
        check("dấu vân tay ổn định (cùng lịch → cùng mã)", fp1 == fingerprint(plan(root, "GG", "ZZ", python=py)))
        check("dấu vân tay đổi khi python đổi", fp1 != fingerprint(plan(root, "GG", "ZZ", python=py + "x")))
        (root / "config").mkdir()
        (root / "config" / "uac_autopilot.json").write_text(json.dumps(
            {"global": {"quality": {"weekly_run": {"dow": "FRI", "time": "14:05"}}}}), encoding="utf-8")
        gq = plan(root, "GG", "ZZ", python=py)
        q = next(s for s in gq if s.job == "QUALITY")
        check("giờ QUALITY theo policy trên đĩa → dấu vân tay đổi", q.weekday == "Friday" and q.times[0] == "14:05"
              and fingerprint(gq) != fp1, str(q))
        (root / "config" / "asa_autopilot.json").write_text(json.dumps(
            {"_default": {"quality": {"schedule": {"weekday": 3, "time_local": "13:35"}}},
             "ZZ": {"quality": {"schedule": {"time_local": "15:05"}}}}), encoding="utf-8")
        aq = next(s for s in plan(root, "ASA", "ZZ") if s.job == "QUALITY_WEEKLY")
        aq2 = next(s for s in plan(root, "ASA", "YY") if s.job == "QUALITY_WEEKLY")
        check("ASA: khối policy của sản phẩm đổi giờ QUALITY của riêng sản phẩm đó",
              aq.times[0] == "15:05" and aq.weekday == "Thursday" and aq2.times[0] == "13:35", f"{aq} {aq2}")

        fr = FakeRunner()
        r = register(gg, runner=fr, platform="win32")
        check("register (runner giả): mọi task OK, gọi powershell -File .ps1",
              r.ok and r.done == names and fr.calls and fr.calls[0]["argv"][0] == "powershell"
              and "-File" in fr.calls[0]["argv"] and "-NonInteractive" in fr.calls[0]["argv"], str(r))
        check("file .ps1 tạm đã xoá sau khi chạy", not Path(fr.calls[0]["argv"][-1]).exists())
        r2 = register(gg, runner=FakeRunner(fail=True), platform="win32")
        check("register lỗi → ok=False, có lý do", not r2.ok and r2.errors)
        fr3 = FakeRunner()
        r3 = register(gg, runner=fr3, platform="linux")
        check("Linux → skipped, không gọi runner", r3.skipped and not r3.ok and not fr3.calls)

        subprocess.run(["git", "init", "-q", str(root)], capture_output=True, env=_env())
        fr = FakeRunner()
        res = install(root, "GG", "ZZ", python=py, runner=fr, platform="win32")
        inst = load_installed(root)
        e = inst["entries"].get("GG:ZZ") or {}
        check("install: đăng ký + ghi installed.json (tasks, fingerprint, python, root, branch)",
              res["ok"] and e.get("tasks") == [s.name for s in gq] and e.get("fingerprint") == fingerprint(gq)
              and e.get("python") == py and e.get("root") == str(root) and "branch" in e, str(res)[:300])
        check("install: trỏ core.hooksPath=.githooks", res["hooks_path"] in ("set", "ok") and subprocess.run(
            ["git", "-C", str(root), "config", "--local", "--get", "core.hooksPath"], capture_output=True, text=True,
            env=_env()).stdout.strip() == ".githooks", res["hooks_path"])
        res_a = install(root, "ASA", "ZZ", python=py, runner=fr, platform="win32")
        check("install ASA cùng máy: hai mục trong installed.json", res_a["ok"]
              and set(load_installed(root)["entries"]) == {"GG:ZZ", "ASA:ZZ"})
        fewer = [s for s in gq if s.job != "DIGEST"]
        res2 = install(root, "GG", "ZZ", python=py, specs=fewer, runner=fr, platform="win32")
        check("cài lại với lịch bớt job → gỡ task cũ không còn", res2["ok"]
              and res2["removed_stale"] == ["UAC Autopilot ZZ DIGEST"], str(res2["removed_stale"]))
        rf = install(root, "GG", "ZZ", python=py, runner=FakeRunner(fail=True), platform="win32")
        check("đăng ký lỗi → installed.json giữ bản cũ", not rf["ok"]
              and load_installed(root)["entries"]["GG:ZZ"]["fingerprint"] == fingerprint(fewer))
        good_q = (root / "config" / "uac_autopilot.json").read_text(encoding="utf-8")
        (root / "config" / "uac_autopilot.json").write_text(json.dumps(
            {"global": {"quality": {"weekly_run": {"dow": "FRI", "time": "14:10"}}}}), encoding="utf-8")
        n_calls = len(fr.calls)
        rc_ = install(root, "GG", "ZZ", python=py, runner=fr, platform="win32")
        check("lịch trùng phút (QUALITY 14:30 trùng POLL) → KHÔNG đăng ký, nêu lý do", not rc_["ok"]
              and "trùng phút" in " ".join(rc_["errors"]) and len(fr.calls) == n_calls, str(rc_["errors"]))
        (root / "config" / "uac_autopilot.json").write_text(good_q, encoding="utf-8")
        u = uninstall(root, "GG", "ZZ", runner=fr, platform="win32")
        check("uninstall: gỡ đúng task đã ghi, xoá mục GG:ZZ, giữ ASA:ZZ",
              u["ok"] and sorted(u["removed"]) == sorted(s.name for s in fewer)
              and set(load_installed(root)["entries"]) == {"ASA:ZZ"}, str(u)[:300])
        uf = uninstall(root, "ASA", "ZZ", runner=FakeRunner(fail=True), platform="win32")
        check("uninstall lỗi → giữ mục để gỡ lại", not uf["ok"] and "ASA:ZZ" in load_installed(root)["entries"])
        u2 = uninstall(root, "ASA", "ZZ", runner=fr, platform="win32")
        check("gỡ mục cuối → xoá installed.json (hook sau pull thoát ngay)", u2["ok"]
              and not installed_path(root).exists())
        u3 = uninstall(root, "ASA", "ZZ", runner=FakeRunner(), platform="win32")
        check("gỡ khi task không còn → ABSENT, vẫn ok", u3["ok"] and u3["absent"] and not u3["removed"])
        installed_path(root).write_text("{hỏng", encoding="utf-8")
        check("installed.json hỏng → entries rỗng + _error", load_installed(root)["entries"] == {}
              and "_error" in load_installed(root))
        check("crontab_lines cho máy không phải Windows", crontab_lines(gg[:1])[0].startswith("0 10 * * * cd "))
    gi = (REPO / ".gitignore").read_text(encoding="utf-8")
    check(".autopilot-runtime/ (installed.json) nằm trong .gitignore", ".autopilot-runtime/" in gi)
    _selftest_darwin(check)
    total = ok + len(bad)
    print(f"[taskreg] selftest: {ok}/{total} " + ("ĐẠT" if not bad else "— ĐỎ"))
    return 0 if not bad else 1


@contextlib.contextmanager
def darwin_sandbox(agents_dir: Path, *, uid: int = 501) -> Iterator[Path]:
    """Selftest macOS (M-g): LaunchAgents TẠM + uid giả + không ngủ khi thử lại — khôi phục khi ra. Mọi lệnh launchctl
    vẫn phải qua runner GIẢ (FakeLaunchctl); runner mặc định + gốc tạm bị chốt chặn từ chối."""
    global LAUNCH_AGENTS_DIR_OVERRIDE, UID_OVERRIDE, SLEEP
    saved = (LAUNCH_AGENTS_DIR_OVERRIDE, UID_OVERRIDE, SLEEP)
    LAUNCH_AGENTS_DIR_OVERRIDE, UID_OVERRIDE, SLEEP = str(agents_dir), uid, (lambda _s: None)
    try:
        yield Path(agents_dir)
    finally:
        LAUNCH_AGENTS_DIR_OVERRIDE, UID_OVERRIDE, SLEEP = saved


def _selftest_darwin(check: Callable[..., None]) -> None:  # noqa: C901 — một kịch bản dài, đọc từ trên xuống
    """M-a / M-g: nền darwin GIẢ LẬP (chạy được trên Windows lẫn Mac) — LaunchAgents tạm, launchctl giả."""
    with tempfile.TemporaryDirectory() as tmp, darwin_sandbox(Path(tmp) / "LaunchAgents") as agents:
        root = Path(tmp) / "Repo X"
        root.mkdir()
        subprocess.run(["git", "init", "-q", str(root)], capture_output=True, env=_env())
        py = sys.executable                      # tồn tại thật (autoupdate kiểm python còn không)
        # ---- nền + Python + TCC
        home = Path(tmp) / "home"
        ok_old, why_old = platform_supported("darwin", version_info=(3, 9))
        ok_310, why_310 = platform_supported("win32", version_info=(3, 10))
        ok_311, _ = platform_supported("win32", version_info=(3, 11))
        check("MAC-REAL-3: Python 3.10 → từ chối (thiếu datetime.UTC / fromisoformat 'Z'), 3.11 → được",
              not ok_310 and "3.11" in why_310 and ok_311, why_310)
        ok_vol, why_vol = platform_supported("darwin", root=Path("/Volumes/SSD/Code/repo"), home=home,
                                             probe=False)
        check("MAC-REAL-8: repo trên /Volumes (ổ ngoài / ổ mạng) → từ chối kèm cách chuyển về ổ máy",
              not ok_vol and "ổ ngoài" in why_vol and "~/Code" in why_vol, why_vol)
        ok_tcc, why_tcc = platform_supported("darwin", root=home / "Documents" / "Code", home=home)
        ok_icl, _ = platform_supported("darwin", root=home / "Library" / "Mobile Documents" / "x" / "Code", home=home)
        ok_out, _ = platform_supported("darwin", root=home / "Code", home=home)
        check("H6: Python 3.9 (Command Line Tools) → từ chối, nêu ≥ 3.11 + cách cài", not ok_old and "3.11" in why_old
              and "Command Line Tools" in why_old, why_old)
        check("H3: repo trong ~/Documents / iCloud → từ chối (TCC) kèm cách chuyển; ~/Code → được",
              not ok_tcc and "TCC" in why_tcc and "~/Documents" in why_tcc and not ok_icl and ok_out, why_tcc)
        # ---- nhãn launchd ↔ tên task
        rt_ok = all(_SCH.parse_task_name(_SCH.task_name(net, "ZZ", j["name"])) == (net, "ZZ", j["name"])
                    for net in ("GG", "ASA") for j in _SCH.jobs(net))
        check("schedule.parse_task_name đảo đúng task_name (mọi job GG + ASA); tên lạ → None",
              rt_ok and _SCH.parse_task_name("Khac") is None and _SCH.parse_task_name("UAC Autopilot ") is None)
        check("nhãn launchd: <LAUNCHD_PREFIX>.<net>.<mã>.<job> chữ thường",
              spec_label("UAC Autopilot ZZ MAIN") == f"{LAUNCHD_PREFIX}.gg.zz.main"
              and spec_label("ASA-Autopilot-ZZ-QUALITY_WEEKLY") == f"{LAUNCHD_PREFIX}.asa.zz.quality_weekly")
        # ---- PATH của LaunchAgent (H4)
        cl = Path(tmp) / "npm" / "claude"
        cl.parent.mkdir()
        cl.write_text("#!/usr/bin/env node\nconsole.log(1)\n", encoding="utf-8")
        fake_which = {"git": "/opt/homebrew/bin/git", "claude": str(cl), "node": "/opt/node/bin/node"}.get
        env = launchd_env("/Users/u/Code/.venv/bin/python", which=fake_which)
        pth = env["PATH"].split(":")
        check("H4: PATH = thư mục python (giữ venv) + git + claude + node (claude là script npm) + Homebrew + hệ thống",
              env["PATH"].startswith("/Users/u/Code/.venv/bin:/opt/homebrew/bin:") and str(cl.parent) in env["PATH"]
              and "/opt/node/bin" in pth and env["PATH"].endswith("/usr/bin:/bin:/usr/sbin:/sbin")
              and env["LANG"] == "en_US.UTF-8" and env["PYTHONUTF8"] == "1", env["PATH"])
        hb = Path(tmp) / "hb"
        (hb / "opt" / "python@3.12" / "bin").mkdir(parents=True)
        (hb / "opt" / "python@3.12" / "bin" / "python3.12").write_text("", encoding="utf-8")
        cellar = f"{hb.as_posix()}/Cellar/python@3.12/3.12.7_1/Frameworks/Python.framework/Versions/3.12/bin/python3.12"
        check("H6: python dưới /Cellar/ (mất sau brew upgrade) → đường dẫn opt ổn định; venv giữ nguyên",
              stable_python(cellar, platform="darwin") == f"{hb.as_posix()}/opt/python@3.12/bin/python3.12"
              and stable_python("/u/.venv/bin/python", platform="darwin") == "/u/.venv/bin/python"
              and stable_python(cellar, platform="win32") == cellar)
        # ---- plist
        specs = plan(root, "GG", "ZZ", python=py, tz_delta=0)
        env0 = launchd_env(py, which=fake_which)
        main = next(s for s in specs if s.job == "MAIN")
        pm = plistlib.loads(plistlib.dumps(plist_for(main, env=env0, root=root)))
        sun = TaskSpec(name="ASA-Autopilot-ZZ-EXPORT", execute=py, arguments=("x.py",), workdir=str(root),
                       times=("09:15", "23:50"), weekday="Sunday", job="EXPORT", days=("Sunday", "Saturday"))
        ps = plist_for(sun, env=env0, root=root)
        lab = f"{LAUNCHD_PREFIX}.gg.zz.main"
        check("plist MAIN: Label, ProgramArguments = [python, launch.py, --label, …, --, python, run.py, --product ZZ…], "
              "WorkingDirectory = gốc, giờ máy 10:00/10:20/11:00 hằng ngày",
              pm["Label"] == lab and pm["ProgramArguments"][0] == py
              and pm["ProgramArguments"][1].endswith("launch.py") and pm["ProgramArguments"][2:4] == ["--label", lab]
              and pm["ProgramArguments"][pm["ProgramArguments"].index("--") + 1:][:4] == [py, main.arguments[0],
                                                                                         "--product", "ZZ"]
              and pm["WorkingDirectory"] == str(root)
              and pm["StartCalendarInterval"] == [{"Hour": 10, "Minute": 0}, {"Hour": 10, "Minute": 20},
                                                  {"Hour": 11, "Minute": 0}], json.dumps(pm, default=str)[:600])
        check("plist: Weekday theo launchd (CN=0, T7=6), thứ theo từng mốc khi lệch múi giờ",
              ps["StartCalendarInterval"] == [{"Hour": 9, "Minute": 15, "Weekday": 0},
                                              {"Hour": 23, "Minute": 50, "Weekday": 6}])
        check("plist: EnvironmentVariables (PATH chốt) + log trong .autopilot-runtime/logs + ProcessType + RunAtLoad "
              "(chạy bù lượt lỡ khi tắt máy — MAC-REAL-7) + --slots giờ máy cho launch.py, không KeepAlive + trần 2 giờ",
              pm["EnvironmentVariables"] == env0 and pm["StandardOutPath"] == str(root / ".autopilot-runtime" / "logs"
                                                                                   / f"{lab}.launchd.log")
              and pm["ProcessType"] == LAUNCHD_PROCESS_TYPE and pm["RunAtLoad"] is True and "KeepAlive" not in pm
              and "7200" in pm["ProgramArguments"] and pm["ExitTimeOut"] >= 30
              and pm["ProgramArguments"][pm["ProgramArguments"].index("--slots") + 1] == "10:00,10:20,11:00"
              and pm["ProgramArguments"].index("--slots") < pm["ProgramArguments"].index("--")
              and ps["ProgramArguments"][ps["ProgramArguments"].index("--slots") + 1] == "09:15/0,23:50/6",
              str(pm["ProgramArguments"]))
        # ---- fingerprint theo nền
        old_formula = hashlib.sha256(json.dumps({"v": TASKREG_VERSION, "tasks": sorted(
            (s.to_dict() for s in specs), key=lambda d: d["name"])}, sort_keys=True, ensure_ascii=False).encode(
            "utf-8")).hexdigest()
        env1 = {**env0, "PATH": env0["PATH"] + ":/khac"}
        check("dấu vân tay: Windows GIỮ công thức cũ (không đăng ký lại sau pull); macOS khác + đổi theo PATH chốt",
              fingerprint(specs, platform="win32") == old_formula
              and fingerprint(specs, platform="darwin", env=env0) != old_formula
              and fingerprint(specs, platform="darwin", env=env1) != fingerprint(specs, platform="darwin", env=env0)
              and taskreg_version("win32") == TASKREG_VERSION and taskreg_version("darwin") == 2)
        # ---- chốt chặn: launchctl THẬT + gốc tạm → từ chối, không ghi plist
        rg = register(specs[:1], platform="darwin", env=env0, root=root)
        check("M-g chốt chặn: runner mặc định (launchctl thật) + gốc repo trong thư mục tạm → từ chối, KHÔNG ghi plist",
              not rg.ok and "chốt chặn" in " ".join(rg.errors) and not list(agents.glob("*.plist")) if agents.exists()
              else not rg.ok, str(rg.errors))
        ru = unregister([specs[0].name], platform="darwin", root=root)
        check("M-g chốt chặn cả khi gỡ (runner mặc định + gốc tạm)", not ru.ok and "chốt chặn" in " ".join(ru.errors))
        # ---- install
        fl = FakeLaunchctl()
        res = install(root, "GG", "ZZ", python=py, runner=fl, platform="darwin")
        labels = [spec_label(s) for s in specs]
        files = sorted(x.name for x in agents.glob("*.plist"))
        check("install darwin: ok, mỗi task một plist <LAUNCHD_PREFIX>.gg.zz.<job>.plist trong LaunchAgents",
              res["ok"] and files == sorted(f"{x}.plist" for x in labels) and res["registered"] == [s.name for s in specs],
              json.dumps({k: v for k, v in res.items() if k != "entry"}, default=str)[:500])
        parsed_ok = all(plistlib.loads(plist_path(x).read_bytes())["Label"] == x for x in labels)
        perms = all((plist_path(x).stat().st_mode & 0o777) == 0o644 for x in labels) if os.name == "posix" else True
        check("plist đọc lại được bằng plistlib + quyền 0644 (POSIX)", parsed_ok and perms)
        seq = [(c[1], c[2]) for c in fl.calls]
        exp = []
        for x in labels:
            exp += [("bootout", f"gui/501/{x}"), ("enable", f"gui/501/{x}"), ("bootstrap", "gui/501")]
        check("launchctl: mỗi nhãn `bootout gui/<uid>/<nhãn>` (vắng = ABSENT), `enable` (install = người dùng chủ động "
              "— MAC-REAL-6) rồi `bootstrap gui/<uid> <plist>`, /bin/launchctl, KHÔNG sudo", seq == exp and all(c[0] == LAUNCHCTL for c in fl.calls)
              and all(c[-1] == str(plist_path(x)) for c, x in zip(fl.ops("bootstrap"), labels))
              and set(fl.loaded) == set(labels), str(seq[:6]))
        check("thư mục log được tạo TRƯỚC (launchd không tự tạo)", (root / ".autopilot-runtime" / "logs").is_dir())
        e = load_installed(root)["entries"].get("GG:ZZ") or {}
        check("installed.json (darwin): platform, env (PATH chốt), labels, plists, taskreg_version 2, dấu vân tay darwin",
              e.get("platform") == "darwin" and e.get("labels") == labels and e.get("env", {}).get("PATH")
              and e.get("taskreg_version") == 2
              and e.get("fingerprint") == fingerprint(specs, platform="darwin", env=e.get("env")), str(e)[:400])
        rp = root / ".autopilot-runtime" / "python"
        check("ghi .autopilot-runtime/python (hook git dùng trước python3 trên PATH) khi python là đường dẫn POSIX",
              (rp.exists() and rp.read_text(encoding="utf-8").strip() == py) if "/" in py and "\\" not in py
              else write_runtime_python(root, "/opt/x/bin/python3") is not None
              and rp.read_text(encoding="utf-8").strip() == "/opt/x/bin/python3")
        # ---- cài lại: launchd chưa gỡ hẳn (bootout trả 0 nhưng vẫn nạp) → bootstrap 5 → gỡ lại + nạp lại một lần
        fl.sticky = {labels[0]}
        n0 = len(fl.calls)
        res2 = install(root, "GG", "ZZ", python=py, runner=fl, platform="darwin")
        c0 = [(c[1]) for c in fl.calls[n0:] if c[-1].endswith(labels[0]) or c[-1] == str(plist_path(labels[0]))]
        check("cài lại: bootstrap lỗi 5 (đã nạp) → bootout lại + bootstrap lại MỘT lần → ok",
              res2["ok"] and c0 == ["bootout", "enable", "bootstrap", "bootout", "bootstrap"], str(c0))
        # ---- H5: job đang chạy → KHÔNG bootout, ghi plist mới, chờ nạp lại
        busy = labels[1]
        with _RN.exclusive_lock(job_lock_path(root, busy), timeout=1):
            n1 = len(fl.calls)
            rd = register(specs, runner=fl, platform="darwin", env=env1, root=root)
            touched = {c[-1].split("/")[-1].replace(".plist", "") for c in fl.calls[n1:]}
            on_disk = plistlib.loads(plist_path(busy).read_bytes())["EnvironmentVariables"]
            check("H5: nhãn đang chạy (khoá job của launch.py bận) → KHÔNG bootout (không cắt ngang lượt), plist mới đã "
                  "ghi, nhãn vào launchd_pending.json; nhãn khác nạp lại bình thường",
                  rd.ok and rd.deferred == [specs[1].name] and busy not in touched and labels[0] in touched
                  and on_disk == env1 and busy in pending_reloads(root), f"{rd} {touched}")
            r_busy = reload_pending(root, runner=fl)
            check("reload_pending khi job VẪN chạy → giữ chờ, không bootout", r_busy.ok and not r_busy.done
                  and busy in pending_reloads(root))
            hp = launchd_problems(root, {"network": "GG", "product": "ZZ", "labels": labels}, runner=fl,
                                  now=datetime.now(timezone.utc) + timedelta(hours=5))
            check("health: chờ nạp lại lâu nhưng job còn chạy → chưa báo kẹt", not any("chờ nạp lại" in p["text"]
                                                                                    for p in hp), str(hp))
        n2 = len(fl.calls)
        rr = reload_pending(root, runner=fl)
        check("job xong → reload_pending: bootout + bootstrap plist mới, xoá khỏi danh sách chờ",
              rr.ok and rr.done == [busy] and [c[1] for c in fl.calls[n2:]] == ["bootout", "bootstrap"]
              and not pending_reloads(root) and fl.loaded[busy]["EnvironmentVariables"] == env1)
        # ---- health launchd
        ent = load_installed(root)["entries"]["GG:ZZ"]
        check("health launchd: đủ plist, đã nạp, không tắt → sạch", launchd_problems(root, ent, runner=fl) == [])
        plist_path(labels[2]).unlink()
        fl.disabled = {labels[3]}
        fl.loaded.pop(labels[4], None)
        hp = launchd_problems(root, ent, runner=fl)
        txt = " | ".join(p["text"] for p in hp)
        check("health launchd: plist MẤT → P1; bị TẮT (Login Items › Allow in the Background) → P1; chưa nạp → P1 kèm "
              "lệnh python3 autoupdate --apply",
              [p["severity"] for p in hp] == ["P1", "P1", "P1"] and labels[2] in txt and "Allow in the Background" in txt
              and labels[4] in txt and f"{py_cmd('darwin', root=root)} scripts/autopilot_core/autoupdate.py --apply" in txt
              and py_cmd("darwin", root=root) == (rp.read_text(encoding="utf-8").strip() if rp.exists() else "python3"),
              txt)
        _mark_pending(root, labels[5], plist_path(labels[5]))
        stuck = launchd_problems(root, ent, runner=fl, now=datetime.now(timezone.utc) + timedelta(hours=4))
        check("health launchd: chờ nạp lại quá 3 giờ mà job không chạy → P2", any(p["severity"] == "P2" and labels[5]
                                                                                  in p["text"] for p in stuck))
        _clear_pending(root, [labels[5]])
        fl.disabled = set()
        install(root, "GG", "ZZ", python=py, runner=fl, platform="darwin")
        # ---- bootstrap lỗi lần đầu (nhãn mới) → không để plist rác, installed.json giữ bản cũ
        fp_before = load_installed(root)["entries"]["GG:ZZ"]["fingerprint"]
        root_b = Path(tmp) / "repo-b"
        root_b.mkdir()
        flb = FakeLaunchctl(fail_bootstrap={f"{LAUNCHD_PREFIX}.asa.zz.main"})
        rb = install(root_b, "ASA", "ZZ", python=py, runner=flb, platform="darwin", git_hooks=False)
        check("bootstrap lỗi → install không ok, nêu launchctl + hướng dẫn Terminal, KHÔNG để plist mới của nhãn lỗi, "
              "không ghi installed.json", not rb["ok"] and "bootstrap" in " ".join(rb["errors"])
              and "Terminal" in " ".join(rb["errors"]) and not plist_path(f"{LAUNCHD_PREFIX}.asa.zz.main").exists()
              and not installed_path(root_b).exists(), str(rb["errors"])[:300])
        for x in list(agents.glob(f"{LAUNCHD_PREFIX}.asa.*.plist")):
            x.unlink()
        check("bootstrap lỗi ở máy khác không đụng lịch đã cài của gốc này",
              load_installed(root)["entries"]["GG:ZZ"]["fingerprint"] == fp_before)
        # ---- macOS cũ (không có bootstrap/bootout) → load -w / unload
        fll = FakeLaunchctl(legacy=True)
        rl = register(specs[:1], runner=fll, platform="darwin", env=env0, root=root)
        check("macOS cũ: bootstrap/bootout không có → lùi `launchctl load -w` / `unload`",
              rl.ok and [c[1] for c in fll.calls] == ["bootout", "unload", "bootstrap", "load"], str(fll.calls))
        # ---- MAC-REAL-6: nhãn bị TẮT (launchctl disable / Login Items) — hook không bật lại, --apply / install bật lại
        fld = FakeLaunchctl(disabled={labels[0]})
        rh = register(specs[:1], runner=fld, platform="darwin", env=env0, root=root)
        check("MAC-REAL-6: hook (enable=False) + nhãn bị TẮT → lỗi nói rõ 'bị TẮT' + lệnh --apply, KHÔNG tự `enable`",
              not rh.ok and "bị TẮT" in " ".join(rh.errors) and "--apply" in " ".join(rh.errors)
              and not fld.ops("enable"), str(rh.errors))
        ra = register(specs[:1], runner=fld, platform="darwin", env=env0, root=root, enable=True)
        check("MAC-REAL-6: --apply / install (enable=True) → `launchctl enable gui/<uid>/<nhãn>` rồi bootstrap → ok",
              ra.ok and fld.ops("enable") and fld.ops("enable")[0][2] == f"gui/501/{labels[0]}" and labels[0] in fld.loaded,
              str(ra.errors))
        # ---- MAC-REAL-2 / MAC-REAL-5: phép thử máy thật TRƯỚC khi xin khoá (ép bật bằng probe=True, runner giả)
        global DEPS_FIND
        saved_deps = DEPS_FIND
        try:
            DEPS_FIND = (lambda m: m not in ("requests", "cryptography"))
            okd, whyd = platform_supported("darwin", root=root, probe=True, runner=FakeLaunchctl(), network="ASA")
            check("MAC-REAL-2: python thiếu thư viện của lượt → từ chối TRƯỚC khoá, nêu thư viện thiếu + lệnh setup / .venv",
                  not okd and "requests" in whyd and "cryptography" in whyd and ".venv/bin/python" in whyd, whyd)
            okg, whyg = platform_supported("darwin", root=root, probe=True, runner=FakeLaunchctl(), network="GG")
            check("MAC-REAL-2: cryptography chỉ bắt buộc cho ASA (GG thiếu requests vẫn từ chối, không nêu cryptography)",
                  not okg and "cryptography" not in whyg, whyg)
            DEPS_FIND = (lambda m: m != "scipy")
            oks, whys = platform_supported("darwin", root=root, probe=True, runner=FakeLaunchctl(), network="ASA")
            check("MAC-REAL-1: ASA KHÔNG đòi scipy (stats.py chỉ dùng thư viện chuẩn) — Mac cài theo requirements.txt được",
                  oks and "scipy" not in REQUIRED_MODULES + REQUIRED_MODULES_NET["ASA"], whys)
            DEPS_FIND = (lambda m: True)
            okn, whyn = platform_supported("darwin", root=root, probe=True, runner=FakeLaunchctl(no_gui=True))
            check("MAC-REAL-5: không có phiên launchd (SSH) → từ chối TRƯỚC khoá kèm hướng dẫn Terminal",
                  not okn and "Terminal" in whyn and "gui/501" in whyn, whyn)
            okp, whyp = platform_supported("darwin", root=root, probe=True, runner=FakeLaunchctl())
            check("phép thử đủ (thư viện, ghi LaunchAgents, phiên launchd) → được; không để file thử trong LaunchAgents",
                  okp and not list(agents.glob(PROBE_PREFIX + "*")), whyp)
            blocker = Path(tmp) / "la-file"
            blocker.write_text("x", encoding="utf-8")
            with darwin_sandbox(blocker / "LaunchAgents"):
                okw, whyw = platform_supported("darwin", root=root, probe=True, runner=FakeLaunchctl())
            check("MAC-REAL-5: không ghi được LaunchAgents (sandbox) → từ chối TRƯỚC khoá kèm 'ngoài sandbox'",
                  not okw and "sandbox" in whyw, whyw)
            check("phép thử máy thật KHÔNG chạy khi gốc repo là thư mục tạm (selftest) / nền khác",
                  not _probe_enabled("darwin", root, None) and not _probe_enabled("win32", Path("/Users/u/Code"), None))
        finally:
            DEPS_FIND = saved_deps
        # ---- MAC-REAL-2: lệnh in ra dùng đúng python đã cài
        rp2 = Path(tmp) / "pyroot"
        (rp2 / ".autopilot-runtime").mkdir(parents=True)
        check("py_cmd: Windows → python; chưa cài gì → python3", py_cmd("win32", root=rp2) == "python"
              and py_cmd("darwin", root=rp2) == "python3")
        (rp2 / ".venv" / "bin").mkdir(parents=True)
        (rp2 / ".venv" / "bin" / "python").write_text("", encoding="utf-8")
        check("py_cmd: repo có .venv → .venv/bin/python", py_cmd("darwin", root=rp2) == ".venv/bin/python")
        (rp2 / ".autopilot-runtime" / "python").write_text("/opt/homebrew/opt/python@3.12/bin/python3.12\n",
                                                            encoding="utf-8")
        check("py_cmd: python đã ghi lúc cài (ngoài repo) → in đúng đường dẫn đó",
              py_cmd("darwin", root=rp2) == "/opt/homebrew/opt/python@3.12/bin/python3.12")
        rpp = str(rp2).replace("\\", "/")
        (rp2 / ".autopilot-runtime" / "python").write_text(f"{rpp}/.venv/bin/python\n", encoding="utf-8")
        check("py_cmd: python đã ghi nằm trong repo → đường dẫn tương đối .venv/bin/python",
              py_cmd("darwin", root=rp2) == ".venv/bin/python", py_cmd("darwin", root=rp2))
        (rp2 / ".autopilot-runtime" / "python").write_text("/Users/mai anh/py/bin/python3\n", encoding="utf-8")
        check("py_cmd: đường dẫn có dấu cách → trong nháy đơn (gõ lại được)",
              py_cmd("darwin", root=rp2) == "'/Users/mai anh/py/bin/python3'", py_cmd("darwin", root=rp2))

        # ---- gỡ: chỉ plist CỦA MÌNH
        foreign = agents / "com.other.app.plist"
        foreign.write_bytes(plistlib.dumps({"Label": "com.other.app", "ProgramArguments": ["/bin/true"]}))
        sib = agents / f"{LAUNCHD_PREFIX}.asa.yy.main.plist"     # sản phẩm khác (ASA YY) cài từ máy này
        sib.write_bytes(plistlib.dumps({"Label": f"{LAUNCHD_PREFIX}.asa.yy.main", "ProgramArguments": ["/bin/true"]}))
        with _RN.exclusive_lock(job_lock_path(root, labels[0]), timeout=1):
            uf = uninstall(root, "GG", "ZZ", runner=fl, platform="darwin")
            check("gỡ khi lượt đang chạy → lỗi nêu ĐANG CHẠY, KHÔNG gỡ nhãn nào (không gỡ dở nửa lịch), giữ mục "
                  "installed.json (gỡ lại sau)",
                  not uf["ok"] and "ĐANG CHẠY" in " ".join(uf["errors"]) and all(plist_path(x).exists() for x in labels)
                  and "GG:ZZ" in load_installed(root)["entries"] and set(labels) <= set(fl.loaded),
                  str(uf["errors"])[:300])
        n3 = len(fl.calls)
        u = uninstall(root, "GG", "ZZ", runner=fl, platform="darwin")
        check("uninstall darwin: bootout từng nhãn + xoá ĐÚNG plist của mình; plist app khác + sản phẩm khác còn nguyên; "
              "xoá mục installed.json + .autopilot-runtime/python",
              u["ok"] and sorted(u["removed"]) == sorted(s.name for s in specs)
              and all(c[1] == "bootout" for c in fl.calls[n3:]) and not any(plist_path(x).exists() for x in labels)
              and foreign.exists() and sib.exists() and not installed_path(root).exists()
              and not (root / ".autopilot-runtime" / "python").exists() and not set(labels) & set(fl.loaded),
              str(u)[:400])
        u2 = uninstall(root, "GG", "ZZ", runner=FakeLaunchctl(), platform="darwin")
        check("gỡ lần hai: không còn gì → ABSENT, vẫn ok", u2["ok"] and u2["absent"] and not u2["removed"])
        if os.name == "posix":
            hk = root / ".githooks"
            hk.mkdir()
            (hk / "post-merge").write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
            (hk / "README").write_text("tài liệu\n", encoding="utf-8")
            os.chmod(hk / "post-merge", 0o644)
            fixed = chmod_hooks(root)
            check("POSIX: hook mất bit chạy (repo chép qua zip) → chmod +x (README giữ nguyên)",
                  fixed == ["post-merge"] and os.access(hk / "post-merge", os.X_OK)
                  and not os.access(hk / "README", os.X_OK))


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:  # noqa: BLE001
                pass
    if "--selftest" in sys.argv[1:]:
        sys.exit(selftest())
    print(__doc__)
    sys.exit(0)
