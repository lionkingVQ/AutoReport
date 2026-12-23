#!/usr/bin/env python3
"""
Mazii Strategy — Doctor / Bootstrap môi trường (chạy ĐẦU MỖI SESSION)

    python setup.py            # kiểm tra + tự cài những gì thiếu
    python setup.py --check    # CHỈ kiểm tra, KHÔNG cài (báo cáo trạng thái)
    python setup.py --selftest # kiểm offline phần chọn python / .venv / đọc requirements (không cài, không mạng)

Mac (Python Homebrew — PEP 668 chặn pip toàn hệ thống): `python3 setup.py` tự tạo REPO/.venv, cài nhóm thư viện tối thiểu
của Autopilot TRƯỚC (một gói khác không build được không làm mất requests / pandas / PyJWT…), rồi `-r requirements.txt`
(giữ chỉ định phiên bản), rồi TỰ chạy tiếp bằng python của .venv. Đã có .venv (macOS / Linux) → mọi lần chạy
`python3 setup.py [--check]` (kể cả hook SessionStart) tự chuyển sang python của .venv để kiểm đúng chỗ có thư viện.

Idempotent + nhanh: mọi thứ đã sẵn sàng → in "OK" rồi thoát ngay.
Tự xử lý (auto-install):
  • Python deps thiếu  → pip install (theo requirements.txt)
  • MCP bundle thiếu    → python build.py <tool> (cần Node.js)
                          (chỉ build khi THIẾU; bundle đã commit không bị ghi đè)
  • Node.js chưa cài    → best-effort qua package manager:
      Win: winget (fallback choco) | Mac: brew | Linux: apt
      (cài xong thường phải MỞ LẠI terminal/Claude để nhận PATH, rồi chạy lại)
KHÔNG tự xử lý được (chỉ báo, người dùng tự làm) — nhóm này làm ĐỎ cổng, exit 1:
  • Node.js + KHÔNG có package manager (vd Mac chưa có Homebrew) → cài thủ công
  • Credentials BẮT BUỘC thiếu (file repo CÓ ship qua git) → git checkout -- <path>
  • Python: phải có sẵn (setup.py chạy bằng Python — không tự cài được)
Chỉ NHẮC, KHÔNG làm đỏ cổng (exit vẫn 0):
  • Khoá RIÊNG TỪNG NGƯỜI (bị gitignore, vd token lịch cá nhân) → mỗi người tự chạy lệnh
    đăng nhập. Thiếu nó chỉ TẮT một năng lực phụ; `git pull` không bao giờ mang nó về được
    nên bắt nó làm điều kiện "pull về là chạy" là cổng không đời nào xanh trên clone sạch.

Phân biệt với build.py: build.py = rebuild bundle SAU khi sửa code MCP nguồn.
setup.py = đưa môi trường về trạng thái chạy được (deps + bundle + verify).
"""
from __future__ import annotations

import importlib.util
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO = Path(__file__).resolve().parent
TOOLS_BIN = REPO / "tools" / "bin"   # binary tools repo-local (gitignored)
CHECK_ONLY = "--check" in sys.argv[1:]

# Phiên bản pin để download reproducible
FFMPEG_VERSION = "8.1.1"
FFMPEG_WIN_URL = (
    f"https://github.com/GyanD/codexffmpeg/releases/download/{FFMPEG_VERSION}"
    f"/ffmpeg-{FFMPEG_VERSION}-essentials_build.zip"
)
YTDLP_WIN_URL = "https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp.exe"
YTDLP_LINUX_URL = "https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp"

# Whisper STT model — cache repo-local (KHÔNG để ở ~/.cache ngoài repo)
WHISPER_MODEL = "small"  # base=nhanh/nhẹ, small=cân bằng đa ngôn ngữ VN/JP/ZH, medium=chính xác hơn/chậm
WHISPER_DIR = REPO / "tools" / "whisper-models"

# Tesseract OCR lang packs — tải repo-local vì tools/tesseract-langs/ bị gitignore
TESSDATA_DIR = REPO / "tools" / "tesseract-langs" / "tessdata"
TESSDATA_REQUIRED = ("eng", "vie", "jpn", "chi_tra", "osd")
TESSDATA_MIN_BYTES = 100 * 1024
TESSDATA_BASE_URL = "https://raw.githubusercontent.com/tesseract-ocr/tessdata/main"

# pip-package-name → import-name (chỉ liệt kê lib có tên import khác tên pip).
# Danh sách deps lấy từ requirements.txt (single source of truth).
IMPORT_OVERRIDE = {
    "google-auth": "google.auth",
    "google-api-python-client": "googleapiclient",
    "python-docx": "docx",
    "faster-whisper": "faster_whisper",
    "Pillow": "PIL",
    "PyJWT": "jwt",
    "PyMySQL": "pymysql",
    "google-cloud-bigquery": "google.cloud.bigquery",
    "google-cloud-storage": "google.cloud.storage",
    "google-play-scraper": "google_play_scraper",
}


_REQ_NAME = re.compile(r"^\s*([A-Za-z0-9][A-Za-z0-9._-]*)")


def read_requirement_specs(text: str | None = None) -> dict[str, str]:
    """{tên gói: dòng chỉ định ĐẦY ĐỦ} — giữ phiên bản ("openai>=2.43.0,<3", "curl_cffi>=0.5.10,<0.13",
    "google-play-scraper==1.2.7"): cài lại phải đúng bản repo đã chủ ý ghim / tránh (MAC-REAL-9)."""
    if text is None:
        req = REPO / "requirements.txt"
        if not req.exists():
            return {}
        text = req.read_text(encoding="utf-8")
    out: dict[str, str] = {}
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip()
        m = _REQ_NAME.match(line) if line else None
        if m and m.group(1) not in out:
            out[m.group(1)] = line
    return out


def read_requirements() -> list[str]:
    # tên gói (bỏ extras / chỉ định phiên bản) — để kiểm find_spec; cài thì dùng read_requirement_specs
    return list(read_requirement_specs())

# tool MCP → bundle output (chỉ check TỒN TẠI, không check staleness:
# sau git pull mtime bị reset → check theo thời gian sẽ build lại nhầm).
# Rebuild khi sửa code nguồn là việc của dev, chạy build.py tay.
MCP_TOOLS = {
    "asc-mcp": "tools/asc-mcp/server.mjs",
    "play-mcp": "tools/play-mcp/server.mjs",
    "google-workspace-mcp": "tools/google-workspace-mcp/server.mjs",
    "gcal-personal-mcp": "tools/gcal-personal-mcp/server.mjs",
    "teams-mcp": "tools/teams-mcp/server.mjs",
    "tiktok-dm-mcp": "tools/tiktok-dm-mcp/server.mjs",
    "meta-ads-mcp": "tools/meta-ads-mcp/server.mjs",
    "tiktok-ads-mcp": "tools/tiktok-ads-mcp/server.mjs",
    "gpt-bridge": "tools/gpt-bridge/server.mjs",
    "codex-imagegen-mcp": "tools/codex-imagegen-mcp/server.mjs",
}

# Credentials bắt buộc — SUY TỪ `.mcp.json` (nguồn sự thật) + danh sách bổ sung cho
# những thứ script dùng mà MCP không khai. Trước đây danh sách này viết cứng và đã
# LỆCH thực tế: nó đòi key App Store Connect dự phòng trong khi key đang chạy là key
# khác — key đang chạy mất thì setup vẫn báo OK còn MCP iOS thì đã chết.
CREDS_EXTRA = [
    # Những credential script dùng trực tiếp mà MCP không khai trong .mcp.json
    "config/powerbi-credentials.json",
    "config/meta-credentials.json",
    "config/tiktok-credentials.json",
]


def _creds_from_mcp() -> list:
    """Đọc mọi đường dẫn credential khai trong .mcp.json (env của từng server)."""
    found = []
    mcp = REPO / ".mcp.json"
    if not mcp.exists():
        return found
    try:
        data = json.loads(mcp.read_text(encoding="utf-8-sig"))
    except Exception:
        return found
    for server in (data.get("mcpServers") or {}).values():
        for value in (server.get("env") or {}).values():
            if not isinstance(value, str):
                continue
            v = value.strip().replace("\\", "/")
            if v.startswith("config/") and "." in v.rsplit("/", 1)[-1]:
                found.append(v)
    return found


CREDS = sorted(set(_creds_from_mcp()) | set(CREDS_EXTRA))

# Khoá RIÊNG TỪNG NGƯỜI → LỆNH TỰ SINH ra nó: đường dẫn → (năng lực sẽ tắt, lệnh bật lại,
# tài liệu). Tuyệt đối không gợi ý "xin file từ owner": token ở đây gắn tài khoản cá nhân
# (config/credentials-registry.md, mục gcal-personal), chuyền tay nghĩa là đọc nhầm lịch của
# người khác — đúng thứ config/gcal-personal-setup-HANDOFF.md cấm. Bảng này CHỈ để nói câu
# hướng dẫn cho đúng; việc phân loại bắt-buộc/tuỳ-chọn do `_tracked_in_head()` quyết định,
# nên khoá cá nhân thêm về sau mà quên khai ở đây vẫn không làm đỏ cổng.
CREDS_SELF_SERVE = {
    "config/gcal-personal-credentials.json": (
        "lịch cá nhân (MCP gcal-personal)",
        "python scripts/gcal_oauth.py",
        "config/gcal-personal-setup-HANDOFF.md",
    ),
    "config/teams-personal-credentials.json": (
        "Microsoft Teams (MCP teams)",
        "python scripts/teams_oauth.py",
        "config/teams-personal-setup-HANDOFF.md",
    ),
    "config/tiktok-dm-personal-credentials.json": (
        "hộp thư TikTok (MCP tiktok-dm; chỉ bật được sau khi TikTok duyệt quyền Business Messaging cho app)",
        "python scripts/tiktok_dm_oauth.py",
        "config/tiktok-dm-setup-HANDOFF.md",
    ),
}

problems: list[str] = []

STATE_FILE_PATTERNS = (
    re.compile(r"(^|/)\.secrets/"),
    re.compile(r"(^|/)play_console_state\.json$", re.IGNORECASE),
    re.compile(r"(^|/).*session.*state.*\.json$", re.IGNORECASE),
)
SENSITIVE_COOKIE_KEYS = ("SAPISID", "HSID", "SID")


def run_git(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=REPO,
        text=True,
        encoding="utf-8",
        errors="replace",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def split_git_z(output: str) -> list[str]:
    return [item for item in output.split("\0") if item]


def is_state_file(path: str) -> bool:
    normalized = path.replace("\\", "/")
    return any(pattern.search(normalized) for pattern in STATE_FILE_PATTERNS)


def contains_sensitive_cookie_key(text: str) -> bool:
    for key in SENSITIVE_COOKIE_KEYS:
        if re.search(rf'"name"\s*:\s*"{re.escape(key)}"', text):
            return True
        if re.search(rf'"{re.escape(key)}"\s*:', text):
            return True
    return False


def check_play_console_secret_guard() -> None:
    """Fail if Play Console browser state appears in the Git index."""
    if shutil.which("git") is None:
        print("  Play Console session guard: KHÔNG KIỂM TRA (không có git)")
        problems.append("Không có git trên PATH -> không kiểm tra được session/cookie staged")
        return

    indexed = run_git(["ls-files", "-z"])
    if indexed.returncode != 0:
        print("  Play Console session guard: LỖI git ls-files")
        problems.append("Không đọc được Git index để kiểm tra session/cookie")
        return

    leaked_paths = sorted(path for path in split_git_z(indexed.stdout) if is_state_file(path))
    staged_cookie_json: list[str] = []

    staged = run_git(["diff", "--cached", "--name-only", "-z", "--", "*.json"])
    if staged.returncode == 0:
        for path in split_git_z(staged.stdout):
            blob = run_git(["show", f":{path}"])
            if blob.returncode != 0:
                continue
            if contains_sensitive_cookie_key(blob.stdout):
                staged_cookie_json.append(path)
    else:
        problems.append("Không đọc được danh sách JSON staged để kiểm tra cookie key")

    if leaked_paths or staged_cookie_json:
        print("  Play Console session guard: CHẶN")
        if leaked_paths:
            problems.append(
                "File session/state đang tracked hoặc staged: "
                + ", ".join(leaked_paths)
                + " -> bỏ khỏi Git index, không commit session"
            )
        if staged_cookie_json:
            problems.append(
                "JSON staged có cookie key nhạy cảm (SAPISID/HSID/SID): "
                + ", ".join(sorted(staged_cookie_json))
                + " -> bỏ khỏi Git index"
            )
        return

    print("  Play Console session guard: OK")


MIN_PYTHON = (3, 11)        # = scripts/autopilot_core/taskreg.MIN_PYTHON — 3.9 (Command Line Tools) hỏng cú pháp; 3.10 thiếu
#                             datetime.UTC / fromisoformat("…Z") mà engine + script kéo số dùng (MAC-REAL-3)
VENV_DIR = REPO / ".venv"    # gitignore — dùng khi Python hệ thống / Homebrew chặn pip (PEP 668)
# Nhóm thư viện TỐI THIỂU để lịch Autopilot chạy (kéo số / gửi thư / ghi / thống kê ASA) — cài TRƯỚC, riêng một lệnh pip:
# một gói khác trong requirements không build được cho Python mới của Homebrew thì Autopilot vẫn chạy (MAC-REAL-9).
# Phải phủ taskreg.REQUIRED_MODULES (+ ASA) — cổng `install` kiểm đúng các thư viện này.
AUTOPILOT_DEPS = ("requests", "PyJWT", "cryptography", "pandas", "numpy", "scipy", "certifi", "tzdata")
AUTOPILOT_IMPORT = {"PyJWT": "jwt"}
REEXEC_ENV = "EUP_SETUP_IN_VENV"     # đã chuyển sang python của .venv một lần — không chuyển lặp

def _venv_python() -> Path:
    return VENV_DIR / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")


def _externally_managed() -> bool:
    """Python do Homebrew / hệ điều hành quản lý (PEP 668: file EXTERNALLY-MANAGED) và KHÔNG ở trong venv → `pip
    install` toàn hệ thống bị chặn (Homebrew Python 3.12+ trên Mac)."""
    if sys.prefix != getattr(sys, "base_prefix", sys.prefix):
        return False
    try:
        import sysconfig
        return (Path(sysconfig.get_path("stdlib")) / "EXTERNALLY-MANAGED").exists()
    except Exception:  # noqa: BLE001
        return False


def _same_python(a: Path, b: Path) -> bool:
    try:
        return Path(a).resolve() == Path(b).resolve()
    except OSError:
        return False


def venv_reexec_argv(*, platform: str | None = None, venv_python: Path | None = None, current_prefix: str | None = None,
                     env: dict | None = None, argv: list[str] | None = None) -> list[str] | None:
    """argv để chạy LẠI setup.py bằng python của REPO/.venv, hoặc None (không cần / không được). macOS / Linux: .venv có
    python chạy được mà tiến trình này KHÔNG chạy trong .venv đó (python3 Homebrew của hook SessionStart) → chuyển, để
    `--check` kiểm đúng chỗ có thư viện (MAC-REAL-9b). Windows: không đụng (máy Windows cài thẳng vào python của máy)."""
    plat = platform or sys.platform
    vpy = venv_python or _venv_python()
    env = os.environ if env is None else env
    if plat == "win32" or env.get(REEXEC_ENV) == "1" or not Path(vpy).exists():
        return None
    prefix = Path(current_prefix if current_prefix is not None else sys.prefix)
    if _same_python(prefix, VENV_DIR if venv_python is None else Path(vpy).parent.parent):
        return None
    return [str(vpy), str(Path(__file__).resolve()), *(sys.argv[1:] if argv is None else argv)]


def _reexec_in_venv(why: str) -> None:
    """Chuyển hẳn tiến trình sang python của .venv (os.execv). Lỗi → ở lại python hiện tại (không chặn)."""
    av = venv_reexec_argv()
    if not av:
        return
    print(f"  Python: {why} → chạy tiếp bằng {Path(av[0]).relative_to(REPO).as_posix() if _under_repo(av[0]) else av[0]}",
          flush=True)
    os.environ[REEXEC_ENV] = "1"
    try:
        sys.stdout.flush()
        sys.stderr.flush()
        os.execv(av[0], av)
    except OSError as exc:
        print(f"  Python: không chuyển được sang .venv ({type(exc).__name__}: {exc}) — kiểm bằng python hiện tại")


def _under_repo(p: str) -> bool:
    try:
        Path(p).relative_to(REPO)
        return True
    except ValueError:
        return False


def check_python_version() -> None:
    """Cổng phiên bản Python (H6): < 3.10 → ĐỎ kèm cách cài (Mac: không dùng /usr/bin/python3 của Command Line Tools)."""
    vi = sys.version_info[:2]
    if vi >= MIN_PYTHON:
        return
    hint = (" — Mac: /usr/bin/python3 của Command Line Tools là 3.9; cài Python 3.12 từ python.org hoặc `brew install "
            "python@3.12`, rồi chạy lại bằng python3 đó" if sys.platform == "darwin" else "")
    print(f"  Python: {vi[0]}.{vi[1]} QUÁ CŨ (cần ≥ {MIN_PYTHON[0]}.{MIN_PYTHON[1]})")
    problems.append(f"Python {vi[0]}.{vi[1]} quá cũ — cần ≥ {MIN_PYTHON[0]}.{MIN_PYTHON[1]}{hint}")


def autopilot_specs(specs: dict[str, str] | None = None) -> list[str]:
    """Dòng pip của nhóm thư viện tối thiểu Autopilot — lấy chỉ định phiên bản trong requirements.txt nếu có."""
    specs = read_requirement_specs() if specs is None else specs
    low = {k.lower(): v for k, v in specs.items()}
    return [low.get(n.lower(), n) for n in AUTOPILOT_DEPS]


def _install_into_venv(deps: list[str]) -> None:
    """PEP 668 (Homebrew Python trên Mac): tạo REPO/.venv rồi cài thư viện VÀO ĐÓ (không phá Python của hệ thống), rồi
    TỰ chạy tiếp setup.py bằng python của .venv (MAC-REAL-9a — không bắt người dùng gõ lại). Cài hai bước: nhóm tối thiểu
    của Autopilot trước, rồi `-r requirements.txt` (giữ chỉ định phiên bản — MAC-REAL-9c); bước hai lỗi không làm mất
    bước một."""
    vpy = _venv_python()
    rel = vpy.relative_to(REPO).as_posix()
    if CHECK_ONLY:
        print(f"  Python deps: Python này chặn pip toàn hệ thống (PEP 668) — cần .venv ({rel})")
        problems.append(f"Python {sys.executable} chặn `pip install` (PEP 668) → chạy `python3 setup.py` (không "
                        f"--check) để tạo .venv (máy tự chuyển sang {rel})")
        return
    if not vpy.exists():
        print("  Python deps: Python này chặn pip toàn hệ thống (PEP 668) — tạo .venv ...")
        cmd = [sys.executable, "-m", "venv", *(["--clear"] if VENV_DIR.exists() else []), str(VENV_DIR)]
        if subprocess.run(cmd).returncode != 0 or not vpy.exists():
            problems.append(f"Không tạo được .venv ({sys.executable} -m venv .venv) — cài Python từ python.org (không "
                            "bị PEP 668 chặn) rồi chạy lại")
            return
    core = autopilot_specs()
    print(f"  Python deps: cài vào .venv — nhóm Autopilot: {', '.join(core)} ...")
    if subprocess.run([str(vpy), "-m", "pip", "install", *core]).returncode != 0:
        problems.append(f"pip install nhóm Autopilot vào .venv thất bại: {', '.join(core)}")
        return
    req = REPO / "requirements.txt"
    if req.exists():
        print("  Python deps: cài vào .venv — requirements.txt (giữ chỉ định phiên bản) ...")
        if subprocess.run([str(vpy), "-m", "pip", "install", "-r", str(req)]).returncode != 0:
            print("  Python deps: requirements.txt CHƯA cài đủ (có gói lỗi) — nhóm Autopilot đã có; phần thiếu báo ở "
                  "bước kiểm kế tiếp")
    _reexec_in_venv("đã cài thư viện vào .venv")
    problems.append(f"Thư viện đã cài vào .venv nhưng không tự chuyển được sang {rel} — chạy lại `{rel} setup.py`; cài "
                    f"Autopilot bằng `{rel} scripts/<engine>/run.py --product <MÃ> install --yes`")


def check_python_deps() -> None:
    deps = read_requirements()
    if not deps:
        print("  Python deps: (requirements.txt trống/không có — bỏ qua)")
        return
    def _missing(p: str) -> bool:
        try:
            return importlib.util.find_spec(IMPORT_OVERRIDE.get(p, p.replace("-", "_"))) is None
        except ModuleNotFoundError:
            return True  # gói cha (vd `google`) chưa cài → find_spec tên chấm ném lỗi

    deps = list(dict.fromkeys(deps + [d for d in AUTOPILOT_DEPS if d not in deps]))   # + nhóm tối thiểu Autopilot
    pkgs = sorted(p for p in deps if _missing(p))
    if not pkgs:
        print(f"  Python deps: OK ({len(deps)} packages)")
        return
    if sys.platform != "win32" and _externally_managed():
        _install_into_venv(deps)
        return
    if CHECK_ONLY:
        print(f"  Python deps: THIẾU {', '.join(pkgs)}")
        problems.append(f"Python deps thiếu: {', '.join(pkgs)} → python setup.py")
        return
    specs = read_requirement_specs()
    low = {k.lower(): v for k, v in specs.items()}
    want = [low.get(p.lower(), p) for p in pkgs]          # giữ chỉ định phiên bản của requirements.txt (MAC-REAL-9c)
    print(f"  Python deps: cài {', '.join(want)} ...")
    rc = subprocess.run(
        [sys.executable, "-m", "pip", "install", *want]
    ).returncode
    if rc != 0:
        problems.append(f"pip install thất bại: {', '.join(pkgs)}")
    else:
        print("  Python deps: đã cài xong")


def _device_frame_dirs() -> tuple[list[tuple[str, Path]], str]:
    """Các thư mục khung máy cần kiểm — đi qua bộ giải phạm vi sản phẩm.

    Trả `(danh sách (mã sản phẩm, thư mục), lý do bỏ qua)`; danh sách rỗng thì lý do khác "".

    Bản cũ bắt trần `except Exception` rồi lùi về `references/product-info/device-frames`.
    Nhưng khung máy đã dời sang `products/<MÃ>/product-info/device-frames`, và hook đầu phiên
    chạy KHÔNG kèm mã sản phẩm nên bộ giải ném `ProductAmbiguous` (12 sản phẩm đang hoạt động)
    → mỗi phiên in một báo động chỉ SAI ĐỊA CHỈ, còn `ensure_device_frames()` thì return sớm
    nên nhánh tự tải frame.png không bao giờ chạy được. Đo 26/08: MA khai 24 meta.json, có 0
    frame.png — thiếu hụt thật bị chính câu báo động giả che mất. Nay: chốt được sản phẩm thì
    kiểm sản phẩm đó, không chốt được thì kiểm lần lượt mọi sản phẩm đang hoạt động (không tự
    chọn một cái), hỏng bộ giải thì nói thẳng là bỏ qua vì lý do gì.
    """
    import sys as _sys

    _sys.path.insert(0, str(REPO / "scripts"))
    try:
        import product  # noqa: E402
    except Exception as exc:
        return [], f"không nạp được bộ giải phạm vi sản phẩm ({type(exc).__name__})"
    ambiguous = getattr(product, "ProductAmbiguous", None)
    try:
        return [(product.focus(), product.product_info_dir() / "device-frames")], ""
    except Exception as exc:
        # CHỈ "nhiều sản phẩm đang hoạt động, lệnh không nói rõ" mới đi tiếp xuống nhánh duyệt
        # lần lượt. Lỗi khác (registry hỏng) phải nói thẳng lý do — đừng lùi im lặng như bản cũ.
        if ambiguous is None or not isinstance(exc, ambiguous):
            return [], f"chưa chốt được sản phẩm ({type(exc).__name__})"
    try:
        return [(code, product.product_info_dir(code=code) / "device-frames")
                for code in product.codes("active")], ""
    except Exception as exc:
        return [], f"không liệt kê được sản phẩm đang hoạt động ({type(exc).__name__})"


def _frame_gap_note(code: str, missing: list[str]) -> str:
    head = ", ".join(missing[:3]) + (" …" if len(missing) > 3 else "")
    return f"  Device frames [{code}]: thiếu frame.png cho {len(missing)} máy ({head})"


def _device_frame_gaps(dirs: list[tuple[str, Path]]) -> tuple[int, list[tuple[str, list[str]]]]:
    """(số máy đã khai, [(mã sản phẩm, các máy thiếu frame.png)])."""
    declared = 0
    gaps: list[tuple[str, list[str]]] = []
    for code, root in dirs:
        metas = sorted(root.glob("*/meta.json"))
        declared += len(metas)
        missing = [m.parent.name for m in metas if not (m.parent / "frame.png").is_file()]
        if missing:
            gaps.append((code, missing))
    return declared, gaps


def ensure_device_frames() -> None:
    dirs, skip_reason = _device_frame_dirs()
    if skip_reason:
        print(f"  Device frames: bỏ qua — {skip_reason}")
        return
    declared, gaps = _device_frame_gaps(dirs)
    if not declared:
        return  # chưa sản phẩm nào khai khung máy → không có gì để kiểm
    if not gaps:
        print(f"  Device frames: OK ({declared} declared)")
        return
    if CHECK_ONLY:
        # Chỉ NHẮC, không nạp `problems`: thiếu ảnh khung chỉ làm creative rơi về khung CSS,
        # không cản việc nào — và `python setup.py` bản đầy đủ tự tải được.
        for code, missing in gaps:
            print(_frame_gap_note(code, missing)
                  + " — creative rơi về khung CSS; chạy `python setup.py` để tự tải")
        return

    fetcher = REPO / "scripts" / "aso-screenshot" / "fetch_device_frames.py"
    if not fetcher.is_file():
        print("  Device frames: bỏ qua — thiếu scripts/aso-screenshot/fetch_device_frames.py")
        return
    for code, _missing in gaps:
        subprocess.run(
            # KHÔNG truyền `--device`: cờ đó có `choices` khoá theo bảng nguồn của fetcher, mã
            # máy nào không nằm trong bảng thì argparse chết ngay (exit 2). Bỏ cờ đi thì fetcher
            # tự chạy đúng những máy nó tải được; máy còn lại vốn không có nguồn tải, có ép cũng
            # không ra. Truyền PROJECT_CODE vì fetcher cũng đi qua bộ giải phạm vi sản phẩm —
            # thiếu mã thì nó ném ProductAmbiguous y như ở đây.
            [sys.executable, str(fetcher)],
            cwd=REPO,
            env={**os.environ, "PROJECT_CODE": code},
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        # Khung khai theo công thức Apple chính thức (meta.json: extraction.method = apple_dmg_png):
        # tải lại ảnh còn thiếu từ developer.apple.com. Khung nguồn khác (Figma) không thuộc bước này.
        apple_fetcher = REPO / "scripts" / "aso-screenshot" / "fetch_apple_bezels.py"
        if apple_fetcher.is_file():
            subprocess.run(
                [sys.executable, str(apple_fetcher), "--product", code, "--restore"],
                cwd=REPO,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )

    declared, gaps = _device_frame_gaps(dirs)
    if gaps:
        for code, missing in gaps:
            print(_frame_gap_note(code, missing) + " — creative rơi về khung CSS")
    else:
        print(f"  Device frames: OK ({declared} declared)")


def playwright_chromium_ready() -> bool:
    """Kiểm tra browser binary mà package Playwright hiện tại mong đợi."""
    if importlib.util.find_spec("playwright") is None:
        return False
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright:
            return Path(playwright.chromium.executable_path).exists()
    except Exception:
        return False


def ensure_playwright_chromium() -> None:
    """Cài Chromium best-effort; TikTok requests path vẫn chạy nếu download lỗi."""
    if playwright_chromium_ready():
        print("  Playwright Chromium: OK")
        return
    if CHECK_ONLY:
        print("  Playwright Chromium: THIẾU")
        problems.append("Playwright Chromium thiếu → python setup.py")
        return
    if importlib.util.find_spec("playwright") is None:
        print("  Playwright Chromium: bỏ qua vì package playwright chưa cài được")
        return

    print("  Playwright Chromium: đang cài ...")
    # Cross-platform equivalent of: playwright install chromium
    try:
        rc = subprocess.run(
            [sys.executable, "-m", "playwright", "install", "chromium"]
        ).returncode
    except Exception as exc:
        rc = 1
        detail = f" ({type(exc).__name__}: {exc})"
    else:
        detail = ""
    if rc == 0 and playwright_chromium_ready():
        print("  Playwright Chromium: đã cài xong")
    else:
        print(
            "  Playwright Chromium: CẢNH BÁO — tải Chromium thất bại"
            f"{detail}; TikTok qua requests vẫn dùng được. Chạy lại `python setup.py` sau."
        )


def node_available() -> bool:
    return shutil.which("node") is not None


def node_install_cmds() -> list[list[str]]:
    """Lệnh cài Node.js theo HĐH — chỉ trả lệnh nếu package manager có sẵn."""
    system = platform.system()
    cmds: list[list[str]] = []
    if system == "Windows":
        if shutil.which("winget"):
            cmds.append([
                "winget", "install", "-e", "--id", "OpenJS.NodeJS.LTS",
                "--accept-source-agreements", "--accept-package-agreements",
            ])
        if shutil.which("choco"):
            cmds.append(["choco", "install", "-y", "nodejs-lts"])
    elif system == "Darwin":
        if shutil.which("brew"):
            cmds.append(["brew", "install", "node"])
    elif system == "Linux":
        if shutil.which("apt-get"):
            cmds.append(["sudo", "apt-get", "install", "-y", "nodejs", "npm"])
    return cmds


def ensure_node() -> str:
    """Trả 'ok' | 'restart' | 'fail'. Tự thử cài nếu thiếu (trừ chế độ --check)."""
    if node_available():
        return "ok"
    if CHECK_ONLY:
        return "fail"
    cmds = node_install_cmds()
    if not cmds:
        return "fail"  # không có package manager → caller báo hướng dẫn thủ công
    print("  Node.js: chưa có — thử tự cài ...")
    for cmd in cmds:
        try:
            rc = subprocess.run(cmd).returncode
        except Exception:
            rc = 1
        if rc == 0:
            return "ok" if node_available() else "restart"
    return "fail"


def check_mcp_bundles() -> None:
    node_state = ensure_node()
    if node_state == "ok":
        pass
    elif node_state == "restart":
        print("  Node.js: đã cài — cần MỞ LẠI terminal/Claude để nhận PATH")
        problems.append(
            "Node.js vừa cài xong → restart Claude Code rồi chạy lại "
            "`python setup.py` để build MCP bundle."
        )
    else:  # fail
        print("  Node.js: CHƯA CÀI (không tự cài được)")
        if platform.system() == "Darwin":
            hint = "Mac: cài Homebrew (brew.sh) rồi `brew install node` — hoặc tải nodejs.org (LTS)"
        else:
            hint = "Win: `winget install OpenJS.NodeJS.LTS` — hoặc tải nodejs.org (LTS)"
        problems.append(f"Node.js chưa cài → {hint}. MCP không chạy tới khi cài.")
    missing = [name for name, out_rel in MCP_TOOLS.items() if not (REPO / out_rel).exists()]
    if not missing:
        print(f"  MCP bundles: OK ({len(MCP_TOOLS)} tools)")
        return
    if CHECK_ONLY or not node_available():
        print(f"  MCP bundles: thiếu {', '.join(missing)}")
        problems.append(
            f"MCP bundle thiếu: {', '.join(missing)} → python build.py"
        )
        return
    print(f"  MCP bundles: build {', '.join(missing)} ...")
    rc = subprocess.run(
        [sys.executable, str(REPO / "build.py"), *missing]
    ).returncode
    if rc != 0:
        problems.append(f"build.py thất bại cho: {', '.join(missing)}")


def check_mcp_registration() -> None:
    """Cross-check: mỗi bundle ĐÃ BUILD phải được ĐĂNG KÝ trong .mcp.json.

    Khe đã để gpt-bridge lọt (23/06): bundle server.mjs tồn tại → check_mcp_bundles
    báo OK, nhưng .mcp.json KHÔNG có entry → Claude Code không nạp. "Built" ≠ "wired".
    """
    mcp_path = REPO / ".mcp.json"
    if not mcp_path.exists():
        print("  MCP đăng ký: KHÔNG có .mcp.json")
        problems.append(".mcp.json thiếu → MCP server không nạp được")
        return
    try:
        servers = json.loads(mcp_path.read_text(encoding="utf-8")).get("mcpServers", {})
    except Exception as exc:
        print("  MCP đăng ký: .mcp.json LỖI parse")
        problems.append(f".mcp.json không parse được: {exc}")
        return

    # Tập path server.mjs được tham chiếu trong .mcp.json (normalize / )
    referenced = {
        arg.replace("\\", "/")
        for cfg in servers.values()
        for arg in cfg.get("args", [])
        if isinstance(arg, str) and arg.replace("\\", "/").endswith("server.mjs")
    }
    # Bundle đã build nhưng CHƯA wire vào .mcp.json
    unwired = [
        name for name, out_rel in MCP_TOOLS.items()
        if (REPO / out_rel).exists() and out_rel.replace("\\", "/") not in referenced
    ]
    # Server wire trong .mcp.json nhưng bundle KHÔNG tồn tại trên đĩa
    dangling = sorted(p for p in referenced if not (REPO / p).exists())

    if not unwired and not dangling:
        print(f"  MCP đăng ký: OK ({len(referenced)} server wire trong .mcp.json)")
        return
    if unwired:
        print(f"  MCP đăng ký: {', '.join(unwired)} đã build nhưng CHƯA có trong .mcp.json")
        problems.append(
            f"MCP bundle chưa đăng ký .mcp.json: {', '.join(unwired)} "
            "→ thêm entry server + commit (Claude Code chỉ nạp server có trong .mcp.json; restart để approve)"
        )
    if dangling:
        print(f"  MCP đăng ký: .mcp.json trỏ tới bundle thiếu: {', '.join(dangling)}")
        problems.append(f"MCP server trong .mcp.json thiếu bundle: {', '.join(dangling)} → python build.py")


# ── Helpers cho binary tools ──────────────────────────────────────────────────

def _tools_bin() -> Path:
    TOOLS_BIN.mkdir(parents=True, exist_ok=True)
    return TOOLS_BIN


_dl_last_pct: list[int] = [-1]  # mutable để closure cập nhật được


def _dl_progress(count: int, block: int, total: int) -> None:
    if total > 0:
        pct = min(count * block * 100 // total, 100)
        milestone = (pct // 25) * 25
        if milestone > _dl_last_pct[0]:
            _dl_last_pct[0] = milestone
            print(f"    {milestone}%", end=" " if milestone < 100 else "\n", flush=True)


def _download(url: str, dest: Path) -> bool:
    import urllib.request
    _dl_last_pct[0] = -1  # reset trước mỗi lần tải
    try:
        urllib.request.urlretrieve(url, dest, _dl_progress)
        print()
        return True
    except Exception as exc:
        print(f"\n    lỗi: {exc}")
        dest.unlink(missing_ok=True)
        return False


# ── ffmpeg ────────────────────────────────────────────────────────────────────

def _find_ffmpeg() -> str | None:
    # 1. tools/bin/ — repo-local (ưu tiên)
    exe = "ffmpeg.exe" if sys.platform == "win32" else "ffmpeg"
    repo = TOOLS_BIN / exe
    if repo.exists():
        return str(repo)
    # 2. PATH fallback
    return shutil.which("ffmpeg")


def _install_ffmpeg() -> bool:
    import zipfile
    bin_dir = _tools_bin()
    if sys.platform == "win32":
        zpath = bin_dir / "_ffmpeg_dl.zip"
        print(f"  ffmpeg: tải essentials build {FFMPEG_VERSION} (~80 MB) vào tools/bin/ ...")
        if not _download(FFMPEG_WIN_URL, zpath):
            return False
        with zipfile.ZipFile(zpath) as zf:
            for member in zf.namelist():
                name = Path(member).name
                if name in ("ffmpeg.exe", "ffprobe.exe"):
                    (bin_dir / name).write_bytes(zf.read(member))
        zpath.unlink(missing_ok=True)
        return (bin_dir / "ffmpeg.exe").exists()
    elif sys.platform == "darwin":
        if shutil.which("brew") and subprocess.run(["brew", "install", "ffmpeg"]).returncode == 0:
            src = shutil.which("ffmpeg")
            if src:
                shutil.copy2(src, bin_dir / "ffmpeg")
                return True
    else:
        if shutil.which("apt-get") and subprocess.run(
            ["sudo", "apt-get", "install", "-y", "ffmpeg"]
        ).returncode == 0:
            src = shutil.which("ffmpeg")
            if src:
                shutil.copy2(src, bin_dir / "ffmpeg")
                return True
    return False


def check_ffmpeg() -> None:
    path = _find_ffmpeg()
    if path:
        in_repo = path.startswith(str(TOOLS_BIN))
        label = "(tools/bin/)" if in_repo else "(system PATH — cần kéo vào repo)"
        print(f"  ffmpeg: OK {label}")
        # Tự kéo vào tools/bin/ nếu chưa có ở đó
        if not in_repo and not CHECK_ONLY:
            exe = "ffmpeg.exe" if sys.platform == "win32" else "ffmpeg"
            # Không copy full build 217 MB; tải lại essentials nhỏ hơn
            if not (TOOLS_BIN / exe).exists():
                _install_ffmpeg()
        return
    if CHECK_ONLY:
        print("  ffmpeg: THIẾU (tools/bin/ và PATH)")
        problems.append("ffmpeg chưa có → python setup.py để tự tải vào tools/bin/")
        return
    if _install_ffmpeg():
        print("  ffmpeg: OK (tools/bin/)")
    else:
        problems.append(
            "ffmpeg: tải thất bại — thủ công: winget install Gyan.FFmpeg (Win) / brew install ffmpeg (Mac)"
        )


# ── yt-dlp ────────────────────────────────────────────────────────────────────

def _find_ytdlp() -> str | None:
    exe = "yt-dlp.exe" if sys.platform == "win32" else "yt-dlp"
    repo = TOOLS_BIN / exe
    if repo.exists():
        return str(repo)
    return shutil.which("yt-dlp")


def _install_ytdlp() -> bool:
    bin_dir = _tools_bin()
    if sys.platform == "win32":
        dest = bin_dir / "yt-dlp.exe"
        print("  yt-dlp: tải vào tools/bin/ ...")
        return _download(YTDLP_WIN_URL, dest)
    else:
        dest = bin_dir / "yt-dlp"
        print("  yt-dlp: tải vào tools/bin/ ...")
        if _download(YTDLP_LINUX_URL, dest):
            dest.chmod(0o755)
            return True
        return False


def check_ytdlp() -> None:
    path = _find_ytdlp()
    if path:
        in_repo = path.startswith(str(TOOLS_BIN))
        label = "(tools/bin/)" if in_repo else "(system PATH — cần kéo vào repo)"
        print(f"  yt-dlp: OK {label}")
        if not in_repo and not CHECK_ONLY:
            exe = "yt-dlp.exe" if sys.platform == "win32" else "yt-dlp"
            if not (TOOLS_BIN / exe).exists():
                try:
                    shutil.copy2(path, _tools_bin() / exe)
                    print("  yt-dlp: đã copy vào tools/bin/")
                except Exception:
                    pass
        return
    if CHECK_ONLY:
        print("  yt-dlp: THIẾU (tools/bin/ và PATH)")
        problems.append("yt-dlp chưa có → python setup.py để tự tải vào tools/bin/")
        return
    if _install_ytdlp():
        print("  yt-dlp: OK (tools/bin/)")
    else:
        problems.append("yt-dlp: tải thất bại — pip install yt-dlp")


# ── Tesseract ─────────────────────────────────────────────────────────────────
# Binary (tesseract.exe + DLLs) cài system-wide vì quá nhiều DLL phụ thuộc.

def ensure_tesseract_langs() -> None:
    def missing_langs() -> list[str]:
        return [
            lang for lang in TESSDATA_REQUIRED
            if not (TESSDATA_DIR / f"{lang}.traineddata").exists()
            or (TESSDATA_DIR / f"{lang}.traineddata").stat().st_size <= TESSDATA_MIN_BYTES
        ]

    missing = missing_langs()
    if not missing:
        print(f"  Tesseract langs: OK ({len(TESSDATA_REQUIRED)} langs)")
        return
    if CHECK_ONLY:
        print(f"  Tesseract langs: THIẾU {', '.join(missing)}")
        problems.append(
            f"Tesseract langs thiếu: {', '.join(missing)} → python setup.py để tự tải"
        )
        return

    TESSDATA_DIR.mkdir(parents=True, exist_ok=True)
    for lang in missing:
        dest = TESSDATA_DIR / f"{lang}.traineddata"
        tmp = dest.with_suffix(f"{dest.suffix}.tmp")
        tmp.unlink(missing_ok=True)
        print(f"  Tesseract lang ({lang}): tải vào tools/tesseract-langs/tessdata/ ...")
        if not _download(f"{TESSDATA_BASE_URL}/{lang}.traineddata", tmp):
            continue
        if tmp.stat().st_size <= TESSDATA_MIN_BYTES:
            print(f"    lỗi: file tải về quá nhỏ ({tmp.stat().st_size} bytes)")
            tmp.unlink(missing_ok=True)
            continue
        tmp.replace(dest)

    missing = missing_langs()
    if missing:
        print(f"  Tesseract langs: THIẾU {', '.join(missing)}")
        problems.append(f"Tải Tesseract langs thất bại: {', '.join(missing)}")
    else:
        print(f"  Tesseract langs: OK ({len(TESSDATA_REQUIRED)} langs)")

def _find_tesseract() -> str | None:
    # 1. repo-local portable (Windows) — ưu tiên, sống độc lập kể cả khi system install bị xoá
    repo_exe = TOOLS_BIN / "tesseract" / "tesseract.exe"
    if repo_exe.exists():
        return str(repo_exe)
    # 2. PATH
    found = shutil.which("tesseract")
    if found:
        return found
    # 3. system default (Windows)
    if sys.platform == "win32":
        default = Path("C:/Program Files/Tesseract-OCR/tesseract.exe")
        if default.exists():
            return str(default)
    return None


def _ensure_tesseract_repo_local_win() -> bool:
    """Windows: copy Tesseract đã cài (system) vào tools/bin/tesseract/ → portable repo-local.

    Tesseract chạy portable khi đủ exe + DLL + tessdata cùng folder. Cài system trước
    (winget, tự elevate) rồi copy nguyên folder vào repo. Bản repo là canonical → pipeline
    dùng nó kể cả khi ai đó xoá system install (đã xảy ra 23/06).
    """
    repo_dir = TOOLS_BIN / "tesseract"
    if (repo_dir / "tesseract.exe").exists():
        return True
    sys_exe = shutil.which("tesseract")
    default = Path("C:/Program Files/Tesseract-OCR/tesseract.exe")
    if not sys_exe and default.exists():
        sys_exe = str(default)
    if not sys_exe and shutil.which("winget"):
        print("  Tesseract OCR: cài system (winget) để copy vào repo ...")
        subprocess.run([
            "winget", "install", "-e", "--id", "UB-Mannheim.TesseractOCR",
            "--accept-source-agreements", "--accept-package-agreements",
        ])
        if default.exists():
            sys_exe = str(default)
    if not sys_exe:
        return False
    src_dir = Path(sys_exe).parent
    print(f"  Tesseract OCR: copy {src_dir} → tools/bin/tesseract/ ...")
    repo_dir.mkdir(parents=True, exist_ok=True)
    shutil.copytree(src_dir, repo_dir, dirs_exist_ok=True)
    return (repo_dir / "tesseract.exe").exists()


def check_tesseract() -> None:
    path = _find_tesseract()
    if path:
        in_repo = path.startswith(str(TOOLS_BIN))
        label = "(tools/bin/ portable)" if in_repo else "(system — sẽ copy vào repo lần chạy đầy đủ)"
        print(f"  Tesseract OCR: OK {label}")
        # System-only trên Windows → kéo vào repo cho portable + bền (không CHECK_ONLY)
        if not in_repo and sys.platform == "win32" and not CHECK_ONLY:
            _ensure_tesseract_repo_local_win()
        return
    if CHECK_ONLY:
        print("  Tesseract OCR: THIẾU (binary)")
        problems.append("Tesseract binary chưa có → python setup.py để tự cài + đưa vào repo")
        return
    if sys.platform == "win32":
        if _ensure_tesseract_repo_local_win():
            print("  Tesseract OCR: OK (tools/bin/ portable)")
        else:
            problems.append("Tesseract: cài/copy thất bại — thủ công: winget install UB-Mannheim.TesseractOCR")
        return
    # Mac/Linux: binary nhiều dylib → cài system (ngoại lệ rule 8); tessdata vẫn từ repo
    system = platform.system()
    cmd = None
    if system == "Darwin" and shutil.which("brew"):
        cmd = ["brew", "install", "tesseract"]
    elif system == "Linux" and shutil.which("apt-get"):
        cmd = ["sudo", "apt-get", "install", "-y", "tesseract-ocr"]
    if cmd and subprocess.run(cmd).returncode == 0:
        print("  Tesseract OCR: đã cài (system)")
    else:
        problems.append("Tesseract chưa cài → brew install tesseract (Mac) / apt-get install tesseract-ocr (Linux)")


def _whisper_model_present() -> bool:
    # faster-whisper lưu model dưới WHISPER_DIR/models--Systran--faster-whisper-<size>/
    if not WHISPER_DIR.exists():
        return False
    return any(WHISPER_DIR.glob(f"**/*faster-whisper-{WHISPER_MODEL}*/**/model.bin"))


def check_whisper_model() -> None:
    if _whisper_model_present():
        print(f"  Whisper model ({WHISPER_MODEL}): OK (tools/whisper-models/)")
        return
    if CHECK_ONLY:
        print(f"  Whisper model ({WHISPER_MODEL}): THIẾU")
        problems.append(f"Whisper model '{WHISPER_MODEL}' chưa tải → python setup.py để tự tải vào tools/whisper-models/")
        return
    if importlib.util.find_spec("faster_whisper") is None:
        print("  Whisper model: bỏ qua (faster-whisper chưa cài)")
        return
    print(f"  Whisper model ({WHISPER_MODEL}): tải vào tools/whisper-models/ ...")
    try:
        from faster_whisper import WhisperModel
        WhisperModel(WHISPER_MODEL, device="cpu", compute_type="int8", download_root=str(WHISPER_DIR))
        print(f"  Whisper model ({WHISPER_MODEL}): OK (tools/whisper-models/)")
    except Exception as exc:
        problems.append(f"Tải Whisper model thất bại: {exc}")


def check_codex_cli() -> None:
    """Codex CLI (handoff kỹ thuật + image gen) — verify binary RESOLVE được, không chỉ check bundle.

    Gốc lỗi 23/06: codex.exe bị dọn khỏi OpenAI/Codex/bin, .mcp.json trỏ path stale, và setup.py
    KHÔNG hề check codex binary (codex-imagegen còn chưa nằm trong MCP_TOOLS) → báo môi trường OK
    trong khi cả codex lẫn codex-imagegen đều hỏng. Giờ chạy launcher --which để resolve thật
    (PATH / installer / VS Code|Cursor extension), không suy đoán theo path tĩnh.
    """
    mcp_path = REPO / ".mcp.json"
    wired = False
    if mcp_path.exists():
        try:
            servers = json.loads(mcp_path.read_text(encoding="utf-8")).get("mcpServers", {})
            wired = "codex" in servers or "codex-imagegen" in servers
        except Exception:
            pass

    launcher = REPO / "tools" / "codex-mcp" / "launch.mjs"
    if not launcher.exists():
        print("  Codex CLI: launcher thiếu (tools/codex-mcp/launch.mjs)")
        if wired:
            problems.append("Codex launcher thiếu → kiểm tra tools/codex-mcp/launch.mjs")
        return
    if not node_available():
        print("  Codex CLI: chưa verify (Node.js chưa sẵn sàng)")
        return

    codex_path = ""
    try:
        res = subprocess.run(
            ["node", str(launcher), "--which"],
            cwd=REPO, capture_output=True, text=True, timeout=30,
        )
        codex_path = res.stdout.strip()
    except Exception:
        codex_path = ""

    if codex_path:
        auth = Path.home() / ".codex" / "auth.json"
        note = "" if auth.exists() else " — CHƯA login (`codex login` để dùng được)"
        print(f"  Codex CLI: OK ({Path(codex_path).name}){note}")
        return

    print("  Codex CLI: KHÔNG tìm thấy binary")
    if wired:
        problems.append(
            "Codex wired trong .mcp.json nhưng không resolve được codex binary → "
            "cài VS Code extension 'openai.chatgpt' (hoặc `npm i -g @openai/codex`) rồi `codex login`. "
            "Không dùng Codex → gỡ entry 'codex'/'codex-imagegen' khỏi .mcp.json (chế độ Chỉ Claude)."
        )


def _tracked_in_head(rel: str) -> bool | None:
    """Repo có SHIP file này qua git không? None = không kết luận được (thiếu git).

    Đây là tiêu chí phân loại BẮT BUỘC / TUỲ CHỌN, cố ý KHÔNG dùng danh sách tên viết cứng.
    Lý do ngay phía trên `CREDS_EXTRA`: danh sách viết cứng đã lệch thực tế một lần rồi (đòi
    key App Store Connect dự phòng trong khi key đang chạy là key khác). Hỏi git thì:
      • có trong HEAD → `git pull` PHẢI mang về; thiếu = clone/checkout hỏng → đỏ, exit 1;
      • bị gitignore  → `git pull` KHÔNG BAO GIỜ mang về được; bắt nó làm điều kiện
        "pull về là chạy" là dựng một cổng không đời nào xanh trên bản clone sạch → chỉ nhắc.
    Suy từ git nên khoá thêm về sau tự vào đúng nhóm, không ai phải bảo trì danh sách.
    """
    if shutil.which("git") is None:
        return None
    try:
        return subprocess.run(
            ["git", "cat-file", "-e", f"HEAD:{rel}"], cwd=str(REPO),
            capture_output=True, timeout=15,
        ).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return None


def check_secret_inventory() -> None:
    """Khoá nào đã commit vào repo thì phải có MỘT DÒNG KHAI trong `.gitignore`.

    Vì sao (audit 22/09/2026): repo cố ý commit credential để "pull về là chạy", và khối chú
    thích ở `.gitignore` là sổ đăng ký duy nhất nói khoá nào phục vụ gì. Nhưng không có gì
    buộc sổ đó theo kịp: đo được 9/21 khoá đã tracked mà chưa từng có dòng khai — trong đó có
    một khoá Apple nối thêm vào tháng 9, lọt vào repo không để lại dấu vết nào. Khoá không
    tên trong sổ là khoá không ai biết phải xoay khi có sự cố.

    Phép kiểm thuần đọc (git ls-files + so chuỗi), không gọi mạng, chạy dưới 50 ms.
    """
    import subprocess as _sp
    try:
        out = _sp.run(["git", "ls-files", "config/"], cwd=str(REPO), capture_output=True,
                      text=True, encoding="utf-8", errors="replace", timeout=20)
        if out.returncode != 0:
            return  # fail-open: không hỏi được git thì không kết luận
        tracked = [x for x in out.stdout.splitlines() if x.strip()]
    except Exception:
        return
    try:
        gitignore = (REPO / ".gitignore").read_text(encoding="utf-8", errors="replace")
    except Exception:
        return
    rx = re.compile(r"\.(p8|pem|key)$|credentials|^config/(sa|svc)-.*\.json$|AuthKey|ApiKey", re.I)
    undeclared = [t for t in tracked
                  if rx.search(t) and not t.endswith((".md", ".example"))
                  and t.rsplit("/", 1)[-1] not in gitignore]
    if undeclared:
        print(f"  Sổ khoá: {len(undeclared)} khoá đã commit nhưng CHƯA khai trong .gitignore")
        problems.append(
            "Khoá đã commit mà chưa có dòng khai trong .gitignore: "
            + ", ".join(undeclared)
            + " → thêm một dòng `# <đường dẫn> → <dùng cho việc gì>` vào khối chú thích "
              "credentials của .gitignore. Khoá không tên trong sổ là khoá không ai biết phải "
              "xoay khi có sự cố."
        )
    else:
        print("  Sổ khoá: OK (mọi khoá đã commit đều có dòng khai)")


def check_credentials() -> None:
    missing = [c for c in CREDS if not (REPO / c).exists()]
    blocking: list[str] = []
    personal: list[str] = []
    for rel in missing:
        # Không kết luận được (thiếu git) → xếp vào nhóm CHẶN cho an toàn: thà đỏ nhầm còn
        # hơn im lặng bỏ qua một khoá lõi. Thiếu git đã là một problem riêng ở
        # check_play_console_secret_guard nên không sinh thêm nhiễu.
        (personal if _tracked_in_head(rel) is False else blocking).append(rel)

    if blocking:
        print(f"  Credentials: THIẾU {', '.join(blocking)} (repo CÓ ship — clone/checkout hỏng)")
        problems.append(
            f"Credentials thiếu: {', '.join(blocking)} → khôi phục từ repo: "
            f"git checkout -- {' '.join(blocking)}"
        )
    else:
        print(f"  Credentials: OK ({len(CREDS) - len(personal)} file bắt buộc)")

    for rel in personal:
        # Hộp thư TikTok chỉ nhắc khi app đã có link cấp quyền: chưa có thì lệnh bật lại chắc chắn dừng (chờ TikTok duyệt
        # quyền Business Messaging), nhắc mỗi phiên chỉ thêm nhiễu.
        if rel == "config/tiktok-dm-personal-credentials.json":
            try:
                cfg = json.loads((REPO / "config" / "tiktok-dm-app.json").read_text(encoding="utf-8-sig"))
            except Exception:
                cfg = {}
            if not cfg.get("authorization_url"):
                continue
        feature, cmd, doc = CREDS_SELF_SERVE.get(
            rel,
            ("một năng lực phụ", "script đăng nhập tương ứng", "config/credentials-registry.md"),
        )
        print(f"  ↳ NHẮC: {feature} đang TẮT — thiếu {rel} (khoá riêng từng người, repo không ship)")
        print(f"          bật lại: {cmd}  ·  chi tiết: {doc}")


def _points_at_removed_githooks(value: str) -> bool:
    """`core.hooksPath` có đang trỏ vào `.githooks` đã bỏ không?

    Chấp nhận mọi biến thể team có thể đã đặt: `.githooks`, `.githooks/`,
    `./.githooks`, hoặc đường dẫn tuyệt đối tới đúng thư mục đó.
    """
    if not value:
        return False
    normalized = value.strip().replace("\\", "/").rstrip("/")
    if normalized in (".githooks", "./.githooks"):
        return True
    try:
        candidate = Path(value).expanduser()
        if not candidate.is_absolute():
            candidate = REPO / candidate
        return candidate.resolve(strict=False) == (REPO / ".githooks").resolve(strict=False)
    except (OSError, ValueError):
        return False


def ensure_git_hooks_path() -> None:
    """Trỏ `core.hooksPath` vào `.githooks/` để cổng message commit chạy cả khi commit gõ tay.

    Zero-setup: người pull repo về KHÔNG phải chạy lệnh git nào — hook đầu phiên tự trỏ.
    Chỉ 1 lệnh `git config --local`, không cài gì, không sửa file → chạy cả trong `--check`
    (giống clear_stale_git_hooks_path), nếu không thì cổng chỉ có hiệu lực trên máy đã chạy
    setup.py bản đầy đủ, tức là im lặng vô hiệu ở nơi cần nhất.
    """
    hooks_dir = REPO / ".githooks"
    if not hooks_dir.is_dir():
        return
    # Quyền chạy cho MỌI hook trong thư mục (Git Bash trên Windows bỏ qua bit x, macOS/Linux thì bỏ
    # qua hook không có bit x và im lặng — pre-commit từng không chạy trên máy Mac vì danh sách cũ
    # chỉ liệt kê hai tên). Làm TRƯỚC khi kiểm core.hooksPath để máy đã trỏ sẵn vẫn được sửa quyền.
    for hook in hooks_dir.iterdir():
        if hook.is_file() and not hook.name.startswith("."):
            try:
                with open(hook, "rb") as fh:
                    is_script = fh.read(2) == b"#!"     # chỉ file có shebang là hook; README/tài liệu giữ nguyên
                if is_script:
                    hook.chmod(hook.stat().st_mode | 0o111)
            except OSError:
                pass
    try:
        current = subprocess.run(
            ["git", "config", "--local", "--get", "core.hooksPath"], cwd=str(REPO),
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=15,
        )
    except (OSError, subprocess.SubprocessError):
        return
    value = current.stdout.strip() if current.returncode == 0 else ""
    if value.replace("\\", "/").rstrip("/") in (".githooks", "./.githooks"):
        print("  Git hooks: OK (.githooks)")
        return
    try:
        rc = subprocess.run(
            ["git", "config", "--local", "core.hooksPath", ".githooks"], cwd=str(REPO),
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=15,
        ).returncode
    except (OSError, subprocess.SubprocessError):
        rc = 1
    if rc == 0:
        print("  Git hooks: đã trỏ core.hooksPath -> .githooks (cổng message commit/push)")
    else:
        problems.append(
            "Không trỏ được core.hooksPath — chạy: git config --local core.hooksPath .githooks"
        )


def clear_stale_git_hooks_path() -> None:
    """Dọn `core.hooksPath` còn sót từ cổng workstream đã bỏ.

    Repo không còn `.githooks/`. Máy nào đã chạy setup.py bản cũ thì git config vẫn
    trỏ vào thư mục không còn tồn tại. Git KHÔNG in cảnh báo — nó bỏ qua hook im lặng,
    nên hậu quả là mọi git hook local thêm về sau đều vô hiệu mà không ai biết. Tự dọn.

    Dọn CẢ trong `--check` (khác các bước khác): đây là 1 lệnh git cục bộ, không cài gì,
    không sửa file — nếu chỉ cảnh báo thì hook đầu phiên sẽ nhắc mãi mà không ai sửa.
    """
    if (REPO / ".githooks").is_dir():
        return
    scopes = [("--local", ["git", "config", "--get", "core.hooksPath"]),
              ("--global", ["git", "config", "--global", "--get", "core.hooksPath"])]
    for label, probe in scopes:
        try:
            result = subprocess.run(
                probe, cwd=str(REPO), capture_output=True, text=True,
                encoding="utf-8", errors="replace", timeout=15,
            )
        except (OSError, subprocess.SubprocessError):
            continue
        current = result.stdout.strip() if result.returncode == 0 else ""
        if not _points_at_removed_githooks(current):
            continue
        unset = ["git", "config"] + (["--global"] if label == "--global" else []) + ["--unset-all", "core.hooksPath"]
        try:
            rc = subprocess.run(
                unset, cwd=str(REPO), capture_output=True, text=True,
                encoding="utf-8", errors="replace", timeout=15,
            ).returncode
        except (OSError, subprocess.SubprocessError):
            rc = 1
        if rc == 0:
            print(f"  Git hooks: đã dọn core.hooksPath cũ ({label})")
        else:
            problems.append(
                f"Không dọn được core.hooksPath {label} — chạy: git config {label} --unset-all core.hooksPath"
            )


def selftest() -> int:
    """Offline: chọn python (.venv), đọc requirements giữ phiên bản, nhóm Autopilot phủ cổng install (taskreg)."""
    import tempfile
    ok, bad = 0, []

    def chk(label: str, cond: object, detail: str = "") -> None:
        nonlocal ok
        if cond:
            ok += 1
        else:
            bad.append(label)
            print(f"  FAIL {label}" + (f" — {detail}" if detail else ""))
    sp = read_requirement_specs("pandas\nopenai>=2.43.0,<3  # x\ncurl_cffi>=0.5.10,<0.13\ngoogle-play-scraper==1.2.7\n"
                                "PyJWT\n# chỉ chú thích\nmarkdown>=3.5  # y\n")
    chk("MAC-REAL-9c: đọc requirements GIỮ chỉ định phiên bản (openai<3, curl_cffi<0.13, ==1.2.7)",
        sp.get("openai") == "openai>=2.43.0,<3" and sp.get("curl_cffi") == "curl_cffi>=0.5.10,<0.13"
        and sp.get("google-play-scraper") == "google-play-scraper==1.2.7" and sp.get("pandas") == "pandas"
        and "markdown" in sp, str(sp))
    chk("read_requirements vẫn trả TÊN gói (để find_spec)", "openai" in read_requirements()
        and all("<" not in x and "=" not in x for x in read_requirements()))
    chk("nhóm Autopilot dùng chỉ định phiên bản của requirements khi có",
        autopilot_specs({"pandas": "pandas>=2", "PyJWT": "PyJWT"})[:4] == ["requests", "PyJWT", "cryptography",
                                                                           "pandas>=2"])
    tr = (REPO / "scripts" / "autopilot_core" / "taskreg.py").read_text(encoding="utf-8")
    m = re.search(r"^MIN_PYTHON = \((\d+), (\d+)\)", tr, re.M)
    chk("MIN_PYTHON của setup.py = của taskreg (cổng install)", m and (int(m.group(1)), int(m.group(2))) == MIN_PYTHON,
        str(m.group(0) if m else None))
    req_mods = re.findall(r'"([a-z]+)"', (re.search(r"^REQUIRED_MODULES = \(([^)]*)\)", tr, re.M) or ["", ""])[1]
                          + (re.search(r"^REQUIRED_MODULES_NET = \{[^}]*\}", tr, re.M) or [""])[0])
    have = {AUTOPILOT_IMPORT.get(d, d).lower() for d in AUTOPILOT_DEPS}
    chk("nhóm Autopilot phủ mọi thư viện cổng install kiểm (taskreg.REQUIRED_MODULES + ASA)",
        req_mods and all(x in have for x in req_mods), f"{req_mods} vs {sorted(have)}")
    with tempfile.TemporaryDirectory() as tmp:
        vpy = Path(tmp) / ".venv" / "bin" / "python"
        vpy.parent.mkdir(parents=True)
        vpy.write_text("", encoding="utf-8")
        av = venv_reexec_argv(platform="darwin", venv_python=vpy, current_prefix="/opt/homebrew/opt/python@3.12",
                              env={}, argv=["--check"])
        chk("MAC-REAL-9b: Mac có .venv, đang chạy python3 Homebrew → chạy lại `--check` bằng python của .venv",
            av is not None and av[0] == str(vpy) and av[-1] == "--check" and av[1].endswith("setup.py"), str(av))
        chk("đang chạy TRONG .venv → không chuyển", venv_reexec_argv(platform="darwin", venv_python=vpy,
                                                                    current_prefix=str(vpy.parent.parent), env={},
                                                                    argv=[]) is None)
        chk("đã chuyển một lần (biến môi trường) → không chuyển lặp", venv_reexec_argv(
            platform="darwin", venv_python=vpy, current_prefix="/usr", env={REEXEC_ENV: "1"}, argv=[]) is None)
        chk("Windows → không chuyển", venv_reexec_argv(platform="win32", venv_python=vpy, current_prefix="/usr", env={},
                                                      argv=[]) is None)
        chk("chưa có .venv → không chuyển", venv_reexec_argv(platform="darwin", venv_python=Path(tmp) / "x" / "python",
                                                            current_prefix="/usr", env={}, argv=[]) is None)
    total = ok + len(bad)
    print(f"[setup] selftest: {ok}/{total} " + ("ĐẠT" if not bad else "— ĐỎ"))
    return 0 if not bad else 1


def main() -> None:
    if "--selftest" in sys.argv[1:]:
        sys.exit(selftest())
    # MAC-REAL-9b: macOS / Linux đã có .venv → kiểm / cài bằng python của .venv (hook SessionStart gọi python3 Homebrew)
    _reexec_in_venv("repo có .venv")
    mode = "kiểm tra (không cài)" if CHECK_ONLY else "kiểm tra + tự cài"
    print(f"\n=== Mazii Strategy — Doctor môi trường [{mode}] ===")
    check_play_console_secret_guard()
    check_python_version()
    check_python_deps()
    ensure_device_frames()
    ensure_playwright_chromium()
    check_mcp_bundles()
    check_mcp_registration()
    check_codex_cli()
    check_ffmpeg()
    check_ytdlp()
    ensure_tesseract_langs()
    check_tesseract()
    check_whisper_model()
    clear_stale_git_hooks_path()
    ensure_git_hooks_path()
    check_credentials()
    check_secret_inventory()
    if not problems:
        print("\n✅ Môi trường sẵn sàng — pull về là chạy.\n")
        sys.exit(0)
    print("\n⚠️  Cần xử lý thủ công:")
    for p in problems:
        print(f"  • {p}")
    print()
    sys.exit(1)


if __name__ == "__main__":
    main()
