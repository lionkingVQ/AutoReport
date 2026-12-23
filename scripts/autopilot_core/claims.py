#!/usr/bin/env python3
"""claims — sổ khoá CHỐNG CHẠY CHỒNG giữa các máy: mỗi (network, sản phẩm) chỉ MỘT máy được chạy Autopilot.

Sổ = nhánh dùng chung `autopilot-claims` trên remote `origin` (config/autopilot_core.json → khối claims):
    README.md                                  giải thích (commit gốc của nhánh)
    claims/<NET>/<MÃ>.json                     file khoá — một file cho mỗi (network GG|ASA, sản phẩm)
    mirror/<NET>/<MÃ>/<đường dẫn tương đối>    bản sao sổ máy của máy giữ khoá (bàn giao khi đổi máy; engine chọn file,
                                               lõi chỉ vận chuyển — D4)

GHI bằng plumbing, KHÔNG đụng cây làm việc / index / HEAD của repo: fetch nhánh → đọc cây cha → dựng cây mới bằng
index TẠM (GIT_INDEX_FILE tạm: read-tree, hash-object -w, update-index, write-tree) → commit-tree -p <cha> → push
<sha>:refs/heads/<nhánh> KHÔNG ép. Push bị từ chối vì không tiến thẳng = máy khác vừa ghi trước (so-và-đặt thua) →
fetch lại, QUYẾT LẠI từ đầu (có thể thành từ chối), thử tối đa `retries` lần. Nhánh chưa có → commit gốc mồ côi.
Message `ops(claims): …` qua scripts/commit_message_lint.py TRƯỚC commit-tree (pre-push lint lại). Môi trường git con
được làm sạch (GIT_DIR, GIT_INDEX_FILE, GIT_WORK_TREE, GIT_CONFIG_PARAMETERS… có thể bị hook đặt sẵn). Ghi trong một
máy đi qua khoá file .autopilot-runtime/claims.lock (hai engine cùng máy không giẫm nhau).

LUẬT (claim): không có khoá / RELEASED → nhận. ACTIVE của chính máy → làm mới. ACTIVE của máy khác còn hạn → TỪ CHỐI
(nêu máy/người/hộp thư đang giữ). ACTIVE của máy khác HẾT hạn (lease_until ≤ bây giờ) → từ chối trừ khi
takeover=True + reason (ghi takeover_of). File khoá hỏng / không đọc được (vd bản code khác ghi trường lạ) → vẫn tôn
trọng hạn khoá: còn đọc được lease_until thì chỉ takeover khi đã quá hạn; không đọc được thì chờ trọn lease_hours tính
từ commit cuối chạm file khoá (SAFETY-4) — không bao giờ ghi đè ngay.
Máy = machine_id của .autopilot-runtime/machine.json (gắn dấu máy — machine.py) VÀ holder.host/user trong file khoá
khớp máy đang chạy; cùng machine_id mà khác máy/tài khoản → P1 "machine.json bị chép", không giữ, không gia hạn
(SAFETY-3).
Bản sao sổ (mirror) do máy KHÁC đẩy → heartbeat / release / claim KHÔNG ghi đè khi engine chưa khẳng định đã nhập
(`imported_from=<machine_id của máy đã đẩy>`): heartbeat/claim vẫn ghi khoá nhưng giữ bản sao cũ (mirror_refused);
release từ chối hẳn (không mất KILL/cooldown của bên nào) — MUST-2.
holds(): fetch được → đúng khi ACTIVE + machine_id của máy + còn hạn. Fetch lỗi (mất mạng) → dùng ref đã fetch lần
trước: chỉ đúng khi khoá đó của máy và còn hạn (offline=True). KHÔNG BAO GIỜ nhận khoá mới khi offline.
Fail-closed: config/autopilot_core.json hỏng / máy chưa có .autopilot-runtime/machine.json → không nhận, không giữ.

File khoá: {"schema":1, "network", "product", "status":"ACTIVE"|"RELEASED", "holder":{host,user,machine_id,handle},
"mailbox":{label,address}, "acquired_at", "heartbeat_at", "lease_until", "released_at", "released_reason",
"takeover_of":{…}|null, "previous":{…}|null, "mirror":{holder, at, commit, files:{đường dẫn:{sha256, lines, bytes}}}|null,
"commit": HEAD của repo lúc ghi} — giờ UTC ISO (…Z).

API (mọi hàm nhận thêm root=…, now=… để kiểm thử; mặc định = repo chứa file này, giờ hiện tại):
    status(network=None, product=None, fetch=True) -> StatusResult
    claim(network, product, *, takeover=False, reason=None, mirror_files=None) -> ClaimResult
    heartbeat(network, product, *, force=False, mirror_files=None, imported_from=None) -> ClaimResult   (chỉ ghi khi
                                                     nhịp tim cũ hơn heartbeat_hours, quá hạn, hoặc force)
    release(network, product, *, reason, mirror_files=None, imported_from=None) -> ClaimResult
    holds(network, product, *, fetch=True, max_age_s=None) -> HoldResult(ok, reason, claim, offline)
                                                     (max_age_s: fetch=False nhưng lần fetch cuối cũ hơn → fetch lại)
    download_mirror(network, product, dest_dir) -> MirrorResult   (đường dẫn lạ / thoát ra ngoài dest → bỏ, ok=False)
    active_holders(network, products) -> set[machine_id]   (khoá ACTIVE còn hạn — chia trần cấp tài khoản/org, D7;
                                                     khoá hỏng/không đọc được tính là MỘT máy không rõ "?<NET>/<MÃ>")
    request_stop(network, product, *, by, reason) / stop_requests(network, product, since=None)
                                                     (yêu cầu DỪNG chuyển qua sổ khoá tới máy đang giữ — stops/)
`mirror_files`: danh sách đường dẫn (tuyệt đối dưới gốc repo hoặc tương đối gốc repo) — thay TRỌN bản sao
mirror/<NET>/<MÃ>/ bằng đúng các file này; None/rỗng = giữ bản sao cũ. Đường dẫn bí mật (.secrets/, *.key, *credential*,
*token*) luôn bị từ chối.

CLI (in tiếng Việt; không --yes = chỉ in việc SẼ làm):
    python scripts/autopilot_core/claims.py status [--network GG|ASA] [--product MÃ]
    python scripts/autopilot_core/claims.py claim|release|takeover|heartbeat --network GG|ASA --product MÃ
                                           [--reason "…"] [--handle H] [--mailbox NHÃN] [--yes]
    python scripts/autopilot_core/claims.py stop --network GG|ASA --product MÃ --reason "…" [--by H] [--yes]
  claim / takeover / release cho sản phẩm THẬT bị từ chối — dùng lệnh của engine (có nhập / đẩy sổ):
    python scripts/<uac_autopilot|asa_autopilot>/run.py --product MÃ install --yes [--takeover --reason "…"]
    python scripts/<uac_autopilot|asa_autopilot>/run.py --product MÃ uninstall --yes --reason "…"
  Khoá LOOP (learning loop cấp network) vẫn dùng claim/release của CLI này.
    python scripts/autopilot_core/claims.py --selftest      (remote bare TẠM — không bao giờ chạm origin thật)
"""
from __future__ import annotations

import contextlib
import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable, Iterator, Mapping, Optional, Union

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from autopilot_core import machine as _M  # noqa: E402
    from autopilot_core import networks as _NET  # noqa: E402
    from autopilot_core import runner as _RN  # noqa: E402
    from autopilot_core import settings as _CS  # noqa: E402
    from autopilot_core.networks import check_network  # noqa: E402
else:
    from . import machine as _M
    from . import networks as _NET
    from . import runner as _RN
    from . import settings as _CS
    from .networks import check_network

REPO = Path(__file__).resolve().parents[2]
SCRIPTS = REPO / "scripts"
SCHEMA = 1
ZERO = "0" * 40
PRODUCT_RE = re.compile(r"^[A-Z0-9]{1,16}\Z")
CLAIMS_DIR = "claims"
MIRROR_DIR = "mirror"
STOPS_DIR = "stops"
README_PATH = "README.md"
ALLOWED_PREFIXES = (CLAIMS_DIR + "/", MIRROR_DIR + "/", STOPS_DIR + "/")   # = personal_branch_guard (pre-push)
LOOP_PRODUCT = "LOOP"                                     # = loop_job.LOOP_PRODUCT (khoá cấp network, không có sổ)
ENGINE_RUN = {"GG": "scripts/uac_autopilot/run.py", "ASA": "scripts/asa_autopilot/run.py"}
STOP_KEEP = 20                                            # số yêu cầu dừng giữ trong mỗi stops/<NET>/<MÃ>.json
LAST_FETCH_REL = (".autopilot-runtime", "claims_last_fetch.json")
# Tên file AN TOÀN dưới mirror/ (GIT-CLAIMS-3): mỗi thành phần không rỗng, không . / .., không \ : * ? " < > | hay ký tự
# điều khiển, không kết thúc bằng dấu chấm / khoảng trắng, không phải tên thiết bị Windows, không phải .git.
_BAD_CHARS_RE = re.compile(r'[\x00-\x1f\x7f\\:*?"<>|]')
_WIN_DEVICE_RE = re.compile(r"^(con|prn|aux|nul|com[0-9]|lpt[0-9])(\..*)?$", re.I)
LOCK_REL = (".autopilot-runtime", "claims.lock")
NET_TIMEOUT = 120.0
LOCAL_TIMEOUT = 60.0
LOCK_TIMEOUT = 180.0
MIRROR_MAX_FILE = 50 * 1024 * 1024
MIRROR_MAX_TOTAL = 200 * 1024 * 1024
# Biến môi trường git có thể bị hook/tiến trình cha đặt sẵn → trỏ nhầm repo/index. Làm sạch trước mọi lệnh git con.
_GIT_ENV_DROP = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX", "GIT_OBJECT_DIRECTORY",
                 "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR", "GIT_NAMESPACE", "GIT_QUARANTINE_PATH",
                 "GIT_CONFIG_PARAMETERS", "GIT_CONFIG_COUNT", "GIT_REFLOG_ACTION", "GIT_EDITOR",
                 "GIT_INTERNAL_SUPER_PREFIX", "GIT_CEILING_DIRECTORIES", "GIT_DISCOVERY_ACROSS_FILESYSTEM")
_SECRET_PATH_RE = re.compile(r"(^|/)\.secrets(/|$)|(^|/)\.git(/|$)|credential|token|secret|\.key$|\.pem$|\.p8$", re.I)

def safe_rel(rel: Any) -> Optional[str]:
    """None = đường dẫn tương đối AN TOÀN để ghi dưới một thư mục; ngược lại lý do (GIT-CLAIMS-3: tên cây git có thể
    chứa \\ hay .. mà Windows hiểu là đi lên thư mục cha)."""
    if not isinstance(rel, str) or not rel:
        return "đường dẫn rỗng"
    if len(rel) > 400:
        return "đường dẫn quá dài"
    if rel.startswith("/"):
        return "đường dẫn tuyệt đối"
    for c in rel.split("/"):
        if c in ("", ".", ".."):
            return "có thành phần rỗng / . / .."
        if _BAD_CHARS_RE.search(c):
            return "có ký tự cấm (\\ : * ? \" < > | hoặc ký tự điều khiển)"
        if c != c.rstrip(" ."):
            return "thành phần kết thúc bằng dấu chấm / khoảng trắng"
        if _WIN_DEVICE_RE.match(c):
            return "tên thiết bị Windows"
        if c.lower() == ".git":
            return "thư mục .git"
    return None


README_TEXT = """# autopilot-claims — sổ khoá chạy Autopilot (KHÔNG sửa tay)

Nhánh này KHÔNG chung lịch sử với các nhánh làm việc và KHÔNG được gộp vào nhánh nào.
Chỉ `scripts/autopilot_core/claims.py` ghi vào đây (plumbing + push không ép); hook pre-push
(`scripts/personal_branch_guard.py`, `config/branch_policy.json` → `machine_state_branches`) chặn push ép,
xoá nhánh và mọi thay đổi ngoài `claims/**` và `mirror/**`.

- `claims/<NET>/<MÃ>.json` — máy nào đang chạy Autopilot của (network GG|ASA, sản phẩm): máy, người, hộp thư,
  lúc nhận, nhịp tim, hạn khoá. Máy khác xin cùng (network, sản phẩm) bị từ chối tới khi khoá được nhả
  (gỡ lịch: `run.py --product <MÃ> uninstall --yes`) hoặc quá hạn (chỉ nhận lại bằng `takeover --reason`).
- `mirror/<NET>/<MÃ>/` — bản sao sổ máy của máy giữ khoá, để máy nhận khoá sau nhập lại (giữ KILL, kích hoạt,
  cooldown, lịch sử thay đổi, test đang chạy…).
- `stops/<NET>/<MÃ>.json` — yêu cầu DỪNG do máy bất kỳ chuyển tiếp (vd thư DUNG gửi vào hộp thư cũ sau khi đổi máy);
  máy đang giữ khoá đọc ở đầu lượt.

Xem: `python scripts/autopilot_core/claims.py status`
"""


# ============================================================================================ kết quả
@dataclass
class HoldResult:
    ok: bool
    reason: str
    claim: Optional[dict] = None
    offline: bool = False

    def __bool__(self) -> bool:
        return bool(self.ok)


@dataclass
class ClaimResult:
    ok: bool
    action: str                 # acquired|renewed|takeover|heartbeat|released|noop|denied|lost|offline|error
    message: str
    claim: Optional[dict] = None    # file khoá sau khi ghi; khi từ chối = khoá đang chặn
    written: bool = False
    commit: str = ""                # commit trên nhánh khoá
    attempts: int = 0
    offline: bool = False
    mirror: list[str] = field(default_factory=list)          # file đang có trong mirror/<NET>/<MÃ>/ (sau thao tác)
    mirror_errors: list[str] = field(default_factory=list)
    retry_cmd: str = ""
    mirror_refused: str = ""        # bản sao của máy KHÁC chưa nhập → không ghi đè (MUST-2); rỗng = không từ chối

    def __bool__(self) -> bool:
        return bool(self.ok)

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class StatusResult:
    ok: bool                    # đọc được sổ (bản mới hoặc bản đã fetch)
    offline: bool
    branch_exists: bool
    tip: str
    claims: list[dict]          # mỗi file khoá + "_expired", "_mine", "_path"
    message: str = ""


@dataclass
class MirrorResult:
    ok: bool
    message: str
    files: list[str] = field(default_factory=list)
    sha256: dict[str, str] = field(default_factory=dict)
    lines: dict[str, int] = field(default_factory=dict)
    commit: str = ""            # tip nhánh khoá đã đọc
    source: Optional[dict] = None   # máy đã đẩy bản sao (holder trong manifest mirror)
    manifest: Optional[dict] = None
    claim: Optional[dict] = None
    offline: bool = False


# ============================================================================================ tiện ích
def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


def _iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _parse_ts(s: Any) -> Optional[datetime]:
    if not isinstance(s, str) or not s:
        return None
    try:
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def _now(now: Optional[datetime]) -> datetime:
    if now is None:
        return _utcnow()
    return now if now.tzinfo else now.replace(tzinfo=timezone.utc)


def _root(root: Optional[Path]) -> Path:
    return Path(root) if root is not None else REPO


def _norm(network: str, product: str) -> tuple[str, str]:
    net = check_network(network)
    code = str(product or "").strip().upper()
    if not PRODUCT_RE.match(code):
        raise ValueError(f"mã sản phẩm `{product}` sai dạng (chữ HOA/số, tối đa 16 ký tự)")
    return net, code


def claim_path(network: str, product: str) -> str:
    net, code = _norm(network, product)
    return f"{CLAIMS_DIR}/{net}/{code}.json"


def mirror_prefix(network: str, product: str) -> str:
    net, code = _norm(network, product)
    return f"{MIRROR_DIR}/{net}/{code}/"


def _one_line(s: Any, n: int = 160) -> str:
    return re.sub(r"\s+", " ", str(s or "")).strip()[:n]


def _safe_host(s: Any) -> str:
    h = re.sub(r"[^A-Za-z0-9._-]", "", str(s or ""))[:40]
    return h or "không-tên"


def git_env(extra: Optional[Mapping[str, str]] = None, *, lazy: bool = True) -> dict[str, str]:
    """Môi trường sạch cho git con: bỏ biến trỏ repo/index/cấu hình do hook đặt; không hỏi mật khẩu trên terminal;
    lazy=False → cấm tải lười object thiếu (clone partial) — đọc khi offline không treo chờ mạng."""
    env = {k: v for k, v in os.environ.items()
           if k not in _GIT_ENV_DROP and not re.match(r"GIT_CONFIG_(KEY|VALUE)_\d+$", k)}
    env["GIT_TERMINAL_PROMPT"] = "0"
    if not lazy:
        env["GIT_NO_LAZY_FETCH"] = "1"
    if extra:
        env.update(extra)
    return env


class _Git:
    def __init__(self, root: Path) -> None:
        self.root = Path(root)

    def run(self, *args: str, inp: Optional[bytes] = None, env: Optional[Mapping[str, str]] = None,
            timeout: float = LOCAL_TIMEOUT, lazy: bool = False) -> subprocess.CompletedProcess:
        try:
            return subprocess.run(["git", "-c", "core.quotepath=off", "-C", str(self.root), *args], input=inp,
                                  capture_output=True, env=git_env(env, lazy=lazy), timeout=timeout)
        except (OSError, subprocess.SubprocessError) as e:
            return subprocess.CompletedProcess(list(args), 255, b"", f"{type(e).__name__}: {e}".encode())

    def out(self, *args: str, **kw: Any) -> tuple[int, str]:
        cp = self.run(*args, **kw)
        return cp.returncode, (cp.stdout or b"").decode("utf-8", "replace").strip()

    @staticmethod
    def text(cp: subprocess.CompletedProcess) -> str:
        return ((cp.stdout or b"") + b"\n" + (cp.stderr or b"")).decode("utf-8", "replace").strip()


def _cfg(root: Path) -> dict[str, Any]:
    return _CS.claims_config(root)


def _tracking_ref(cfg: Mapping[str, Any]) -> str:
    return f"refs/remotes/{cfg['remote']}/{cfg['branch']}"


def _fetch(g: _Git, cfg: Mapping[str, Any]) -> tuple[str, str]:
    """→ ("ok" | "absent" | "offline", chi tiết). absent = remote tới được nhưng chưa có nhánh khoá."""
    ref = _tracking_ref(cfg)
    last = ""
    # --no-filter: clone partial (blob:none) vẫn tải blob của nhánh khoá → đọc được khi offline sau đó.
    # --no-write-fetch-head: không đè FETCH_HEAD của `git pull` người dùng đang chạy song song.
    opts = ["--quiet", "--no-tags", "--no-write-fetch-head", "--no-auto-gc", "--no-filter", "--no-recurse-submodules"]
    for attempt in range(3):
        cp = g.run("fetch", *opts, str(cfg["remote"]), f"+refs/heads/{cfg['branch']}:{ref}",
                   timeout=NET_TIMEOUT, lazy=True)
        txt = _Git.text(cp)
        if cp.returncode == 0:
            _prefetch_state_blobs(g, cfg)
            _mark_fetched(g.root)
            return "ok", ""
        low = txt.lower()
        if ("unknown option" in low or "usage: git fetch" in low) and len(opts) > 2:
            opts = ["--quiet", "--no-tags"]          # git cũ chưa có cờ mới → lệnh tối thiểu, thử lại
            continue
        if "couldn't find remote ref" in low or "could not find remote ref" in low:
            g.run("update-ref", "-d", ref)
            return "absent", ""
        last = txt
        if any(k in low for k in ("cannot lock ref", "unable to lock", "index.lock", "file exists")):
            time.sleep(0.2 * (attempt + 1))      # tiến trình khác cùng máy đang cập nhật ref → thử lại
            continue
        break
    return "offline", last[-400:]


def _prefetch_state_blobs(g: _Git, cfg: Mapping[str, Any]) -> None:
    """GIT-CLAIMS-2: clone partial (blob:none) — `git pull` / tự fetch của VS Code có thể đã kéo commit của nhánh khoá
    KHÔNG kèm blob, nên `fetch --no-filter` sau đó không có gì mới để tải. Ngay sau khi fetch được: đọc (tải lười) mọi
    blob claims/** + stops/** ở đỉnh — file JSON nhỏ — để lần đọc fetch=False / offline sau đó đủ dữ liệu."""
    tip = _tip(g, cfg)
    if not tip:
        return
    shas = [sh for sh, _p in _ls_tree(g, tip, CLAIMS_DIR) + _ls_tree(g, tip, STOPS_DIR)]
    if not shas:
        return
    cp = g.run("cat-file", "--batch-check", inp=("\n".join(shas) + "\n").encode(), lazy=False)
    missing = [ln.split()[0] for ln in (cp.stdout or b"").decode("utf-8", "replace").splitlines()
               if ln.endswith(" missing")]
    if missing:
        _read_blobs(g, missing, lazy=True)


def _mark_fetched(root: Path) -> None:
    try:
        p = Path(root).joinpath(*LAST_FETCH_REL)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"at": _iso(_utcnow())}) + "\n", encoding="utf-8")
    except OSError:
        pass


def _last_fetch_age_s(root: Path, now: datetime) -> Optional[float]:
    try:
        at = _parse_ts(json.loads(Path(root).joinpath(*LAST_FETCH_REL).read_text(encoding="utf-8")).get("at"))
    except Exception:  # noqa: BLE001
        return None
    return None if at is None else max(0.0, (now - at).total_seconds())


def _tip(g: _Git, cfg: Mapping[str, Any]) -> str:
    rc, out = g.out("rev-parse", "-q", "--verify", _tracking_ref(cfg) + "^{commit}")
    return out if rc == 0 and re.fullmatch(r"[0-9a-f]{40,64}", out or "") else ""


def _ls_tree(g: _Git, tip: str, prefix: str) -> list[tuple[str, str]]:
    """[(blob sha, đường dẫn)] dưới `prefix` tại commit `tip` (đọc cây — không cần blob)."""
    cp = g.run("ls-tree", "-r", "-z", tip, "--", prefix.rstrip("/") or ".")
    if cp.returncode != 0:
        return []
    out = []
    for rec in (cp.stdout or b"").split(b"\x00"):
        if not rec:
            continue
        meta, _, path = rec.partition(b"\t")
        parts = meta.split()
        if len(parts) == 3 and parts[1] == b"blob":
            out.append((parts[2].decode(), path.decode("utf-8", "replace")))
    return out


def _read_blobs(g: _Git, shas: list[str], *, lazy: bool) -> dict[str, Optional[bytes]]:
    """Đọc nhiều blob một lần (cat-file --batch). Thiếu (clone partial, offline) → None."""
    out: dict[str, Optional[bytes]] = {s: None for s in shas}
    if not shas:
        return out
    cp = g.run("cat-file", "--batch", inp=("\n".join(shas) + "\n").encode(), lazy=lazy, timeout=NET_TIMEOUT)
    data = cp.stdout or b""
    i = 0
    for want in shas:
        j = data.find(b"\n", i)
        if j < 0:
            break
        header = data[i:j].split()
        i = j + 1
        if len(header) == 3 and header[1] == b"blob":
            size = int(header[2])
            out[want] = data[i:i + size]
            i += size + 1
        # "<sha> missing" → giữ None
    return out


def _claim_at(g: _Git, tip: str, net: str, code: str, *, lazy: bool) -> tuple[Optional[dict], bool]:
    """(file khoá | None, đọc được?). Không có file → (None, True). Có mà không đọc được blob → (None, False).
    JSON hỏng → ({"status": "CORRUPT"}, True)."""
    if not tip:
        return None, True
    ents = _ls_tree(g, tip, f"{CLAIMS_DIR}/{net}/{code}.json")
    ents = [e for e in ents if e[1] == f"{CLAIMS_DIR}/{net}/{code}.json"]
    if not ents:
        return None, True
    raw = _read_blobs(g, [ents[0][0]], lazy=lazy)[ents[0][0]]
    if raw is None:
        return None, False
    return _parse_claim(raw, net, code), True


def _parse_claim(raw: bytes, net: str, code: str) -> dict:
    """File khoá đã kiểm. Sai dạng → {"status":"CORRUPT", …} GIỮ những trường còn đọc được (holder, lease_until,
    heartbeat_at, mirror, status gốc) — để vẫn tôn trọng hạn khoá (SAFETY-4: bản code mới hơn ghi trường/status lạ thì
    bản cũ không được coi là 'hỏng → ghi đè ngay') và giữ manifest bản sao (MUST-2)."""
    try:
        c = json.loads(raw.decode("utf-8"))
    except Exception:  # noqa: BLE001
        return {"status": "CORRUPT", "network": net, "product": code}
    if (not isinstance(c, dict) or c.get("status") not in ("ACTIVE", "RELEASED") or not isinstance(c.get("holder"), dict)
            or c.get("network") != net or c.get("product") != code):
        out: dict[str, Any] = {"status": "CORRUPT", "network": net, "product": code}
        if isinstance(c, dict):
            if isinstance(c.get("holder"), dict):
                out["holder"] = c["holder"]
            for k in ("lease_until", "heartbeat_at"):
                if isinstance(c.get(k), str) and _parse_ts(c.get(k)) is not None:
                    out[k] = c[k]
            if isinstance(c.get("mirror"), dict):
                out["mirror"] = c["mirror"]
            if isinstance(c.get("status"), str):
                out["raw_status"] = c["status"][:40]
        return out
    return c


def _all_claims(g: _Git, tip: str, *, lazy: bool) -> list[tuple[str, dict]]:
    ents = [(s, p) for s, p in _ls_tree(g, tip, CLAIMS_DIR) if re.fullmatch(r"claims/[A-Z]+/[A-Z0-9]+\.json", p)]
    blobs = _read_blobs(g, [s for s, _ in ents], lazy=lazy)
    out = []
    for s, p in ents:
        _, net, f = p.split("/")
        raw = blobs.get(s)
        out.append((p, _parse_claim(raw, net, f[:-5]) if raw is not None else
                    {"status": "UNREADABLE", "network": net, "product": f[:-5]}))
    return out


def _expired(claim: Optional[Mapping], now: datetime) -> bool:
    lu = _parse_ts((claim or {}).get("lease_until"))
    return lu is None or lu <= now


def _mine(claim: Optional[Mapping], mid: str) -> bool:
    return bool(mid) and isinstance(claim, Mapping) and str((claim.get("holder") or {}).get("machine_id") or "") == mid


def _identity_clash(claim: Optional[Mapping], mid: str, ident: Optional[Mapping[str, str]] = None, *,
                    platform: Optional[str] = None, guid: Optional[str] = None) -> bool:
    """SAFETY-3: khoá ghi CÙNG machine_id nhưng máy / tài khoản khác máy đang chạy → machine.json bị chép (hai máy cùng
    nhận là chủ khoá). Trường host/user rỗng trong khoá → không so (khoá cũ).
    macOS (H1, 16/11/2026): người dùng đổi tên máy (System Settings › Sharing) / Bonjour thêm "-2" → tên máy trong khoá
    lệch nhưng vẫn là CÙNG máy. Mã máy của hệ điều hành (IOPlatformUUID) đọc được → machine.json đã khớp dấu máy theo
    mã máy (machine._bind_mismatch) → KHÔNG so tên máy (tài khoản vẫn so). Đọc mã máy lỗi → so như cũ (chiều chặt).
    `platform` / `guid` tiêm được (selftest)."""
    if not _mine(claim, mid):
        return False
    h = (claim or {}).get("holder") or {}
    me = dict(ident) if ident is not None else _M.identity()
    skip_host = (platform or sys.platform) == "darwin" and bool(guid if guid is not None else _M._os_machine_guid())
    for k in ("host", "user"):
        if k == "host" and skip_host:
            continue
        want = str(h.get(k) or "").casefold()
        if want and want != str(me.get(k) or "").casefold():
            return True
    return False


def _clash_text(claim: Optional[Mapping]) -> str:
    return (f"P1: khoá ghi CÙNG mã máy nhưng ở {describe_holder(claim)} — machine.json bị CHÉP sang máy / tài khoản "
            "này? Máy này KHÔNG giữ khoá, không gia hạn, không ghi. Cài riêng cho máy này: `run.py --product <MÃ> "
            "install --yes` (mã máy mới)")


def _touched_at(g: _Git, tip: str, path: str) -> Optional[datetime]:
    """Thời điểm (commit time) của commit cuối chạm `path` trên nhánh khoá — không cần blob (clone partial vẫn đọc)."""
    if not tip:
        return None
    rc, out = g.out("log", "-1", "--format=%ct", tip, "--", path)
    try:
        return datetime.fromtimestamp(int(out.strip()), tz=timezone.utc) if rc == 0 and out.strip() else None
    except ValueError:
        return None


def describe_holder(claim: Optional[Mapping]) -> str:
    """'máy H / tài khoản U (người chạy X) · hộp thư L <địa chỉ>' — để báo người đọc ai đang giữ."""
    if not isinstance(claim, Mapping):
        return "(không rõ)"
    h = claim.get("holder") or {}
    mb = claim.get("mailbox") or {}
    who = f"máy {h.get('host') or '?'} / tài khoản {h.get('user') or '?'}"
    if h.get("handle"):
        who += f" (người chạy {h['handle']})"
    box = ""
    if isinstance(mb, Mapping) and (mb.get("label") or mb.get("address")):
        box = f" · hộp thư {mb.get('label') or '?'}" + (f" <{mb['address']}>" if mb.get("address") else "")
    return who + box


# ============================================================================================ quyết định (thuần)
def _decide(op: str, cur: Optional[dict], mid: str, now: datetime, cfg: Mapping[str, Any], *, takeover: bool = False,
            reason: Optional[str] = None, force: bool = False,
            ident: Optional[Mapping[str, str]] = None) -> tuple[str, str]:
    """→ (verdict, thông báo). verdict: acquire|renew|takeover|heartbeat|release|noop|deny|lost."""
    st = (cur or {}).get("status")
    if st == "ACTIVE" and _identity_clash(cur, mid, ident):
        return ("deny" if op == "claim" else "lost"), _clash_text(cur)
    if op == "claim":
        if cur is None or st == "RELEASED":
            return "acquire", "khoá đang trống — nhận khoá"
        if st in ("CORRUPT", "UNREADABLE"):
            lu = _parse_ts((cur or {}).get("lease_until"))
            touched = _parse_ts((cur or {}).get("_touched_at"))
            if lu is not None and lu > now:
                return "deny", (f"file khoá không đọc đủ (máy khác chạy bản code khác? sửa tay?) nhưng hạn khoá còn tới "
                                f"{(cur or {}).get('lease_until')} (UTC) — KHÔNG ghi đè; chờ quá hạn rồi "
                                "`install --yes --takeover --reason \"…\"`")
            if lu is None:
                free_at = touched + timedelta(hours=float(cfg["lease_hours"])) if touched else None
                if free_at is None or now < free_at:
                    return "deny", ("file khoá hỏng/không đọc được, không rõ hạn — chờ trọn " + str(cfg["lease_hours"])
                                    + " giờ kể từ lần ghi cuối"
                                    + (f" (tới {_iso(free_at)} UTC)" if free_at else "")
                                    + " rồi mới takeover được (không ghi đè ngay)")
            if takeover and _one_line(reason):
                return "takeover", "file khoá hỏng — đã quá hạn, ghi đè theo yêu cầu takeover"
            return "deny", "file khoá hỏng/không đọc được (đã quá hạn) — chỉ `takeover --reason \"…\"` mới ghi đè"
        if _mine(cur, mid):
            return "renew", "khoá đang là của máy này — làm mới hạn"
        lease = cur.get("lease_until") or "?"
        if not _expired(cur, now):
            return "deny", (f"đang chạy ở {describe_holder(cur)}; nhịp tim lúc {cur.get('heartbeat_at') or '?'}, "
                            f"hạn khoá tới {lease} (UTC). Nhờ máy đó gỡ lịch (`uninstall --yes`) để nhả khoá"
                            + (" — chưa hết hạn nên KHÔNG takeover được" if takeover else ""))
        if not takeover:
            return "deny", (f"khoá của {describe_holder(cur)} đã QUÁ HẠN từ {lease} (UTC) — muốn nhận lại thì chạy "
                            "takeover kèm --reason (ghi rõ đã liên hệ người giữ)")
        if not _one_line(reason):
            return "deny", "takeover phải kèm --reason (vì sao nhận lại khoá quá hạn)"
        return "takeover", f"khoá của {describe_holder(cur)} quá hạn từ {lease} — nhận lại (takeover)"
    if op == "heartbeat":
        if not _mine(cur, mid) or st != "ACTIVE":
            return "lost", ("máy này KHÔNG giữ khoá" + (f" (đang ở {describe_holder(cur)})" if st == "ACTIVE" else ""))
        hb = _parse_ts(cur.get("heartbeat_at"))
        due = hb is None or (now - hb) >= timedelta(hours=float(cfg["heartbeat_hours"])) or _expired(cur, now)
        if force or due:
            return "heartbeat", "gia hạn khoá"
        return "noop", f"nhịp tim còn mới (lúc {cur.get('heartbeat_at')}) — chưa cần gia hạn"
    if op == "release":
        if cur is None:
            return "noop", "chưa có khoá nào để nhả"
        if st == "RELEASED":
            return "noop", "khoá đã được nhả trước đó"
        if _mine(cur, mid):
            return "release", "nhả khoá"
        return "lost", f"khoá không phải của máy này (đang ở {describe_holder(cur)}) — không nhả hộ"
    raise ValueError(op)


def _mailbox_block(root: Path, net: str, code: str) -> dict[str, str]:
    try:
        label = _NET.effective_mailbox(code, net, root=root)
    except Exception:  # noqa: BLE001 — module hộp thư lỗi: dùng nhãn của máy (có thể rỗng)
        label = _M.mailbox_label(root)
    mlabel = _M.mailbox_label(root)
    addr = _M.mailbox_address(root) if label and label == mlabel else ""
    return {"label": str(label or ""), "address": str(addr or "")}


def _build(verdict: str, cur: Optional[dict], net: str, code: str, root: Path, now: datetime,
           cfg: Mapping[str, Any], *, reason: Optional[str], head: str) -> dict:
    me = _M.holder(root)
    lease = _iso(now + timedelta(hours=float(cfg["lease_hours"])))
    base = dict(cur) if (cur and cur.get("status") in ("ACTIVE", "RELEASED")) else {}
    carried = base.get("mirror") if base else ((cur or {}).get("mirror") if isinstance((cur or {}).get("mirror"), dict)
                                               else None)
    rec: dict[str, Any] = {
        "schema": SCHEMA, "network": net, "product": code, "status": "ACTIVE", "holder": me,
        "mailbox": _mailbox_block(root, net, code), "acquired_at": _iso(now), "heartbeat_at": _iso(now),
        "lease_until": lease, "released_at": None, "released_reason": None, "takeover_of": None,
        "previous": None, "mirror": carried, "commit": head}
    if verdict in ("renew", "heartbeat"):
        rec["acquired_at"] = base.get("acquired_at") or _iso(now)
        rec["takeover_of"] = base.get("takeover_of")
        rec["previous"] = base.get("previous")
    elif verdict == "acquire" and base:
        rec["previous"] = {"holder": base.get("holder"), "status": base.get("status"),
                           "released_at": base.get("released_at"), "released_reason": base.get("released_reason")}
    elif verdict == "takeover":
        rec["takeover_of"] = {"holder": (cur or {}).get("holder"), "mailbox": (cur or {}).get("mailbox"),
                              "status": (cur or {}).get("status"), "acquired_at": (cur or {}).get("acquired_at"),
                              "heartbeat_at": (cur or {}).get("heartbeat_at"),
                              "lease_until": (cur or {}).get("lease_until"), "reason": _one_line(reason, 300),
                              "at": _iso(now)}
    elif verdict == "release":
        rec.update({k: base.get(k) for k in ("holder", "mailbox", "acquired_at", "heartbeat_at", "takeover_of",
                                              "previous")})
        rec.update({"status": "RELEASED", "lease_until": _iso(now), "released_at": _iso(now),
                    "released_reason": _one_line(reason, 300) or "nhả khoá", "commit": head})
    return rec


_OP_TEXT = {
    "acquire": ("nhận khoá Autopilot {net} sản phẩm {code} cho máy {host}", "nhận"),
    "renew": ("làm mới khoá Autopilot {net} sản phẩm {code} của máy {host}", "làm mới"),
    "takeover": ("nhận lại khoá quá hạn Autopilot {net} sản phẩm {code} cho máy {host}", "nhận lại (takeover)"),
    "heartbeat": ("gia hạn khoá Autopilot {net} sản phẩm {code} của máy {host}", "gia hạn"),
    "release": ("nhả khoá Autopilot {net} sản phẩm {code} của máy {host}", "nhả"),
}


def build_message(verdict: str, rec: Mapping[str, Any], *, reason: Optional[str] = None, mirror_n: int = 0) -> str:
    """Message commit `ops(claims): …` đạt chuẩn scripts/commit_message_lint.py (dòng đầu 20–110 ký tự, thân ≥2 dòng
    ≥120 ký tự, có dấu tiếng Việt)."""
    net, code = rec["network"], rec["product"]
    h = rec.get("holder") or {}
    host = _safe_host(h.get("host"))
    subj_tpl, verb = _OP_TEXT[verdict]
    subject = "ops(claims): " + subj_tpl.format(net=net, code=code, host=host)
    who = f"Máy {host} (tài khoản {_one_line(h.get('user'), 40) or '?'}, người chạy {h.get('handle') or 'chưa khai'})"
    lines = [f"{who} {verb} khoá chạy Autopilot {net} của sản phẩm {code}.",
             f"Hạn khoá tới {rec.get('lease_until')} (UTC), nhịp tim lúc {rec.get('heartbeat_at')}."]
    if verdict == "acquire":
        lines.append("Máy khác xin cùng (network, sản phẩm) sẽ bị từ chối tới khi khoá được nhả hoặc quá hạn.")
    elif verdict == "takeover":
        old = (rec.get("takeover_of") or {}).get("holder") or {}
        lines.append(f"Khoá cũ của máy {_safe_host(old.get('host'))} ({old.get('handle') or '?'}) đã quá hạn từ "
                     f"{(rec.get('takeover_of') or {}).get('lease_until')}.")
        lines.append(f"Lý do nhận lại: {_one_line(reason, 140)}")
    elif verdict == "release":
        lines.append(f"Lý do nhả: {_one_line(reason, 140) or 'nhả khoá'}. Máy khác giờ có thể nhận sản phẩm này.")
    else:
        lines.append("Máy vẫn đang chạy sản phẩm này; khoá được gia hạn để máy khác không nhận nhầm.")
    if mirror_n:
        lines.append(f"Kèm bản sao sổ máy ({mirror_n} file) ở mirror/{net}/{code}/ để bàn giao khi đổi máy.")
    lines.append("Ghi tự động bởi scripts/autopilot_core/claims.py (plumbing, không đổi cây làm việc).")
    trailers = [f"Claim-Network: {net}", f"Claim-Product: {code}", f"Claim-Op: {verdict}",
                f"Claim-Machine: {h.get('machine_id') or '?'}"]
    return subject + "\n\n" + "\n".join(lines) + "\n\n" + "\n".join(trailers) + "\n"


def lint(message: str) -> list[str]:
    """Lỗi mức chặn của commit_message_lint (rỗng = đạt). Không nạp được bộ lint → [] (pre-push vẫn lint)."""
    try:
        if str(SCRIPTS) not in sys.path:
            sys.path.insert(0, str(SCRIPTS))
        import commit_message_lint as _CML   # noqa: WPS433
        errs, _warns = _CML.lint_message(message, _CML.load_policy(REPO))
        return list(errs)
    except Exception:  # noqa: BLE001
        return []


# ============================================================================================ ghi (plumbing)
def _identity_env(g: _Git, root: Path) -> dict[str, str]:
    env: dict[str, str] = {}
    _, name = g.out("config", "user.name")
    _, email = g.out("config", "user.email")
    if not name or not email:
        host = _safe_host(_M.identity().get("host"))
        env = {"GIT_AUTHOR_NAME": f"Autopilot claims ({host})", "GIT_AUTHOR_EMAIL": "autopilot-claims@localhost",
               "GIT_COMMITTER_NAME": f"Autopilot claims ({host})", "GIT_COMMITTER_EMAIL": "autopilot-claims@localhost"}
    return env


def _tree_entries(g: _Git, tree: str) -> Optional[dict[str, tuple[str, str, str]]]:
    """{tên: (mode, kiểu, sha)} của MỘT cây (không đệ quy). Tên giữ nguyên byte (surrogateescape). Lỗi → None."""
    cp = g.run("ls-tree", "-z", tree)
    if cp.returncode != 0:
        return None
    out: dict[str, tuple[str, str, str]] = {}
    for rec in (cp.stdout or b"").split(b"\x00"):
        if not rec:
            continue
        meta, _, name = rec.partition(b"\t")
        parts = meta.split()
        if len(parts) == 3:
            out[name.decode("utf-8", "surrogateescape")] = (parts[0].decode(), parts[1].decode(), parts[2].decode())
    return out


def _mktree(g: _Git, entries: Mapping[str, tuple[str, str, str]]) -> Optional[str]:
    inp = b"".join(f"{m} {t} {sh}\t".encode() + name.encode("utf-8", "surrogateescape") + b"\x00"
                   for name, (m, t, sh) in entries.items())
    # --missing: clone partial (blob:none) KHÔNG có blob của các file khác trên nhánh (README, bản sao sổ…) — chỉ dựng
    # cây từ sha, không cần nội dung (như write-tree --missing-ok của bản cũ).
    cp = g.run("mktree", "--missing", "-z", inp=inp)
    sha = (cp.stdout or b"").decode().strip()
    return sha if cp.returncode == 0 and re.fullmatch(r"[0-9a-f]{40,64}", sha) else None


class _TreeError(RuntimeError):
    pass


def _build_tree(g: _Git, base: Optional[str], changes: Mapping[str, Optional[str]], drops: Iterable[str]) -> Optional[str]:
    """Cây mới = `base` + đổi: `changes` {đường dẫn tương đối: sha blob | None = xoá}, `drops` = thư mục (tương đối) bỏ
    TRỌN trước khi thêm. Đệ quy bằng ls-tree/mktree — KHÔNG qua index (index của Git for Windows từ chối tên có dấu gạch
    ngược… nên một tên rác ai đó đẩy lên không được làm hỏng mọi lần ghi sau; GIT-CLAIMS-3). Cây rỗng → None."""
    entries: dict[str, tuple[str, str, str]] = {}
    if base:
        got = _tree_entries(g, base)
        if got is None:
            raise _TreeError(f"không đọc được cây {base[:10]}")
        entries = dict(got)
    sub_changes: dict[str, dict[str, Optional[str]]] = {}
    sub_drops: dict[str, list[str]] = {}
    for d in drops:
        head, _, rest = str(d).strip("/").partition("/")
        if not head:
            continue
        if rest:
            sub_drops.setdefault(head, []).append(rest)
        else:
            entries.pop(head, None)
    for path, blob in changes.items():
        head, _, rest = path.partition("/")
        if rest:
            sub_changes.setdefault(head, {})[rest] = blob
        elif blob is None:
            entries.pop(head, None)
        else:
            entries[head] = ("100644", "blob", blob)
    for head in sorted(set(sub_changes) | set(sub_drops)):
        cur = entries.get(head)
        base_sub = cur[2] if (cur and cur[1] == "tree") else None
        new_sub = _build_tree(g, base_sub, sub_changes.get(head, {}), sub_drops.get(head, []))
        if new_sub is None:
            entries.pop(head, None)
        else:
            entries[head] = ("040000", "tree", new_sub)
    if not entries:
        return None
    sha = _mktree(g, entries)
    if not sha:
        raise _TreeError("mktree lỗi")
    return sha


def _unsafe_paths(g: _Git, tip: str) -> list[str]:
    """Mọi đường dẫn KHÔNG an toàn (safe_rel) trong cây của `tip` — để tự dọn ở lần ghi kế."""
    cp = g.run("ls-tree", "-r", "-z", "--name-only", tip)
    if cp.returncode != 0:
        return []
    names = [x.decode("utf-8", "surrogateescape") for x in (cp.stdout or b"").split(b"\x00") if x]
    return [n for n in names if safe_rel(n)]


def _commit(g: _Git, root: Path, parent: str, changes: Mapping[str, Optional[bytes]], replace_prefix: Optional[str],
            message: str) -> tuple[str, str]:
    """Dựng commit mới trên `parent` (rỗng = commit gốc mồ côi) bằng hash-object + mktree (không index, không đụng cây
    làm việc). `replace_prefix` = thư mục thay TRỌN (bản sao sổ). Tên không an toàn có sẵn trong cây cha được dọn.
    → (sha, "") hoặc ("", lỗi)."""
    tmp = Path(tempfile.mkdtemp(prefix="claims-obj-"))
    try:
        blobs = [(p, data) for p, data in changes.items() if data is not None]
        blob_sha: dict[str, Optional[str]] = {p: None for p, data in changes.items() if data is None}
        if blobs:
            files = []
            for i, (_, data) in enumerate(blobs):
                f = tmp / f"b{i}"
                f.write_bytes(data)
                files.append(str(f))
            cp = g.run("hash-object", "-w", "--no-filters", "--stdin-paths", inp=("\n".join(files) + "\n").encode())
            shas = (cp.stdout or b"").decode().split()
            if cp.returncode != 0 or len(shas) != len(blobs):
                return "", "hash-object: " + _Git.text(cp)[-300:]
            blob_sha.update({p: sha for (p, _), sha in zip(blobs, shas)})
        base_tree = ""
        if parent:
            rc, base_tree = g.out("rev-parse", "--verify", parent + "^{tree}")
            if rc != 0 or not base_tree:
                return "", "không đọc được cây của commit cha"
            for bad_path in _unsafe_paths(g, parent):
                blob_sha.setdefault(bad_path, None)               # tự dọn tên không an toàn
        drops = [replace_prefix.rstrip("/")] if (replace_prefix and parent) else []
        try:
            tree = _build_tree(g, base_tree or None, blob_sha, drops)
        except _TreeError as e:
            return "", f"dựng cây lỗi: {e}"
        if tree is None:
            tree = _mktree(g, {}) or ""
        if not tree:
            return "", "mktree lỗi"
        errs = lint(message)
        if errs:
            return "", "message commit không đạt chuẩn: " + "; ".join(errs)
        cenv = _identity_env(g, root)
        cp = g.run("commit-tree", tree, *(["-p", parent] if parent else []), "-F", "-", inp=message.encode("utf-8"),
                   env=cenv)
        sha = (cp.stdout or b"").decode().strip()
        if cp.returncode != 0 or not re.fullmatch(r"[0-9a-f]{40,64}", sha):
            return "", "commit-tree: " + _Git.text(cp)[-300:]
        return sha, ""
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _push(g: _Git, cfg: Mapping[str, Any], sha: str) -> tuple[str, str]:
    """→ ("ok" | "cas" | "hook" | "auth" | "offline", chi tiết). cas = remote đã có commit mới hơn (thua so-và-đặt).
    sha rỗng / sai dạng → "hook" (KHÔNG BAO GIỜ push refspec rỗng — `:refs/heads/<nhánh>` là XOÁ nhánh)."""
    if not re.fullmatch(r"[0-9a-f]{40,64}", str(sha or "")):
        return "hook", f"commit sổ khoá không hợp lệ ({str(sha)[:20]!r}) — không push"
    cp = g.run("push", "--porcelain", "--no-recurse-submodules", str(cfg["remote"]),
               f"{sha}:refs/heads/{cfg['branch']}", timeout=NET_TIMEOUT, lazy=True)
    txt = _Git.text(cp)
    if cp.returncode == 0:
        g.run("update-ref", _tracking_ref(cfg), sha)
        return "ok", ""
    low = txt.lower()
    if any(k in low for k in ("[rejected]", "fetch first", "non-fast-forward", "stale info", "cannot lock ref",
                              "failed to update ref", "unable to lock", "incorrect old value")):
        return "cas", txt[-300:]
    if "declined" in low or "pre-push" in low or "hook" in low or "nhánh khoá" in low:
        return "hook", txt[-600:]
    if any(k in low for k in ("permission", "403", "authentication", "access denied", "not allowed")):
        return "auth", txt[-400:]
    return "offline", txt[-400:]


@contextlib.contextmanager
def _local_lock(root: Path) -> Iterator[None]:
    with _RN.exclusive_lock(root.joinpath(*LOCK_REL), timeout=LOCK_TIMEOUT):
        yield


# Móc kiểm thử: gọi ngay TRƯỚC mỗi lần push (selftest dùng để chen một commit của "máy khác" → so-và-đặt thua).
_TEST_BEFORE_PUSH: Optional[Any] = None


def _collect_mirror(root: Path, files: Union[None, Iterable[Any], Mapping[str, Any]], net: str,
                    code: str) -> tuple[dict[str, bytes], dict[str, dict], list[str]]:
    """→ ({đường dẫn trên nhánh: nội dung}, manifest files, lỗi). Không đọc/không nhận đường dẫn bí mật."""
    if not files:
        return {}, {}, []
    items: list[tuple[str, Path]] = []
    errs: list[str] = []
    rootr = root.resolve()
    pairs = list(files.items()) if isinstance(files, Mapping) else [(None, f) for f in files]
    for rel_hint, src in pairs:
        p = Path(src)
        p = p if p.is_absolute() else root / p
        try:
            rel = rel_hint or p.resolve().relative_to(rootr).as_posix()
        except ValueError:
            errs.append(f"{src}: nằm ngoài repo — bỏ")
            continue
        rel = str(rel).replace("\\", "/").lstrip("/")
        bad_rel = safe_rel(rel)
        if bad_rel or Path(rel).is_absolute():
            errs.append(f"{src}: đường dẫn không hợp lệ ({bad_rel or 'tuyệt đối'}) — bỏ")
            continue
        if _SECRET_PATH_RE.search(rel):
            errs.append(f"{rel}: đường dẫn bí mật/khoá — KHÔNG đẩy lên nhánh khoá")
            continue
        items.append((rel, p))
    out: dict[str, bytes] = {}
    man: dict[str, dict] = {}
    total = 0
    for rel, p in items:
        try:
            data = p.read_bytes()
        except OSError as e:
            errs.append(f"{rel}: không đọc được ({type(e).__name__}) — bỏ")
            continue
        if len(data) > MIRROR_MAX_FILE:
            errs.append(f"{rel}: {len(data)} byte vượt trần {MIRROR_MAX_FILE} — bỏ")
            continue
        total += len(data)
        if total > MIRROR_MAX_TOTAL:
            errs.append(f"{rel}: tổng bản sao vượt trần {MIRROR_MAX_TOTAL} byte — bỏ phần còn lại")
            break
        out[f"{MIRROR_DIR}/{net}/{code}/{rel}"] = data
        man[rel] = {"sha256": hashlib.sha256(data).hexdigest(), "lines": _count_lines(data), "bytes": len(data)}
    return out, man, errs


def _count_lines(data: bytes) -> int:
    if not data:
        return 0
    return data.count(b"\n") + (0 if data.endswith(b"\n") else 1)


def _q_reason(reason: Optional[str]) -> str:
    return _one_line(reason, 80).replace('"', "'")


def engine_command(op: str, network: str, product: str, reason: Optional[str] = None) -> str:
    """Lệnh của ENGINE cho sản phẩm thật (có nhập / đẩy bản sao sổ): install / takeover / uninstall."""
    net, code = _norm(network, product)
    run = ENGINE_RUN[net]
    r = f' --reason "{_q_reason(reason)}"' if _one_line(reason) else ' --reason "<lý do>"'
    py = _RN.py_cmd()
    if op == "release":
        return f"{py} {run} --product {code} uninstall --yes{r}"
    if op == "takeover":
        return f"{py} {run} --product {code} install --yes --takeover{r}"
    return f"{py} {run} --product {code} install --yes"


def retry_command(op: str, network: str, product: str, reason: Optional[str] = None) -> str:
    """Lệnh thử lại khi ghi sổ khoá lỗi. Sản phẩm THẬT: claim/takeover/release → lệnh của engine (install / uninstall —
    chạy lại an toàn: task đã gỡ = ABSENT vẫn ok, rồi ĐẨY bản sao sổ cuối + nhả; E2E-REAL-1). Khoá LOOP / heartbeat →
    claims.py (không có sổ để đẩy / giữ bản sao cũ)."""
    net, code = _norm(network, product)
    if code != LOOP_PRODUCT and op in ("claim", "takeover", "release"):
        return engine_command(op, net, code, reason)
    r = f' --reason "{_q_reason(reason)}"' if reason else (' --reason "<lý do>"' if op in ("release", "takeover")
                                                           else "")
    return f"{_RN.py_cmd()} scripts/autopilot_core/claims.py {op} --network {net} --product {code}{r} --yes"


def _imported_ok(imported_from: Any, man: Optional[Mapping[str, Any]]) -> bool:
    """Engine khẳng định đã NHẬP bản sao `man` (manifest mirror trong file khoá): imported_from = machine_id của máy đã
    đẩy, hoặc {"machine_id", "at"?, "commit"?} (khớp chặt thêm thời điểm / commit của bản sao)."""
    src = str(((man or {}).get("holder") or {}).get("machine_id") or "") if isinstance(man, Mapping) else ""
    if not src or imported_from is None:
        return False
    if isinstance(imported_from, str):
        return imported_from.strip() == src
    if isinstance(imported_from, Mapping):
        if str(imported_from.get("machine_id") or "") != src:
            return False
        for k in ("at", "commit"):
            if imported_from.get(k) and str(imported_from.get(k)) != str((man or {}).get(k) or ""):
                return False
        return True
    return False


def _foreign_mirror(cur: Optional[Mapping[str, Any]], mid: str) -> Optional[dict]:
    """Manifest bản sao trên nhánh do máy KHÁC đẩy (None = không có / của chính máy này)."""
    man = (cur or {}).get("mirror") if isinstance(cur, Mapping) else None
    if not isinstance(man, dict):
        return None
    src = str((man.get("holder") or {}).get("machine_id") or "") if isinstance(man.get("holder"), dict) else ""
    return man if (src and src != mid) else None


def _write_op(op: str, network: str, product: str, *, root: Optional[Path], now: Optional[datetime],
              takeover: bool = False, reason: Optional[str] = None, force: bool = False,
              mirror_files: Any = None, imported_from: Any = None) -> ClaimResult:
    net, code = _norm(network, product)
    root = _root(root)
    cli_op = "takeover" if (op == "claim" and takeover) else op
    retry = retry_command(cli_op, net, code, reason)
    cfg = _cfg(root)
    if cfg.get("error"):
        return ClaimResult(False, "error", f"{cfg['error']} — không ghi sổ khoá (fail-closed)", retry_cmd=retry)
    mid = _M.machine_id(root)
    if not mid:
        return ClaimResult(False, "error", "máy chưa có .autopilot-runtime/machine.json (chưa cài) — chạy "
                           "`install --yes` của engine (hoặc `machine.py set --handle …`) trước", retry_cmd=retry)
    if op == "release" and not _one_line(reason):
        return ClaimResult(False, "error", "nhả khoá phải kèm lý do (--reason)", retry_cmd=retry)
    g = _Git(root)
    mirror_blobs, mirror_man, mirror_errs = _collect_mirror(root, mirror_files, net, code)
    _, head = g.out("rev-parse", "-q", "--verify", "HEAD")
    attempts = 0
    last_err = ""
    with _local_lock(root):
        for attempts in range(1, int(cfg["retries"]) + 1):
            t_now = _now(now)
            state, detail = _fetch(g, cfg)
            if state == "offline":
                cur, _ = _claim_at(g, _tip(g, cfg), net, code, lazy=False)
                held = (_mine(cur, mid) and (cur or {}).get("status") == "ACTIVE" and not _expired(cur, t_now))
                msg = ("không tới được remote — KHÔNG ghi được sổ khoá" +
                       (" (khoá đã lưu của máy này còn hạn tới " + str(cur.get("lease_until")) + ")" if held else "")
                       + (" — không bao giờ nhận khoá mới khi offline" if op == "claim" else "")
                       + f". Thử lại khi có mạng: {retry}")
                return ClaimResult(False, "offline", msg, claim=cur, offline=True, attempts=attempts,
                                   mirror_errors=mirror_errs, retry_cmd=retry)
            parent = _tip(g, cfg) if state == "ok" else ""
            cur, readable = _claim_at(g, parent, net, code, lazy=True)
            if not readable:
                cur = {"status": "UNREADABLE", "network": net, "product": code}
            if cur is not None and cur.get("status") in ("CORRUPT", "UNREADABLE"):
                ta = _touched_at(g, parent, f"{CLAIMS_DIR}/{net}/{code}.json")
                if ta is not None:
                    cur = {**cur, "_touched_at": _iso(ta)}
            verdict, why = _decide(op, cur, mid, t_now, cfg, takeover=takeover, reason=reason, force=force)
            label = f"{net} {code}"
            if verdict == "deny":
                return ClaimResult(False, "denied", f"TỪ CHỐI nhận khoá {label}: {why}.", claim=cur,
                                   attempts=attempts, mirror_errors=mirror_errs, retry_cmd=retry,
                                   mirror=[p for _, p in _ls_tree(g, parent, f"{MIRROR_DIR}/{net}/{code}/")]
                                   if parent else [])
            if verdict == "lost":
                return ClaimResult(False, "lost", f"{label}: {why}.", claim=cur, attempts=attempts,
                                   mirror_errors=mirror_errs, retry_cmd=retry)
            if verdict == "noop":
                return ClaimResult(True, "noop", f"{label}: {why}.", claim=cur, commit=parent, attempts=attempts,
                                   mirror_errors=mirror_errs,
                                   mirror=[p for _, p in _ls_tree(g, parent, f"{MIRROR_DIR}/{net}/{code}/")]
                                   if parent else [])
            # MUST-2: bản sao trên nhánh do máy KHÁC đẩy mà engine chưa khẳng định đã nhập → không ghi đè
            use_blobs = mirror_blobs
            refused = ""
            fman = _foreign_mirror(cur, mid) if mirror_blobs else None
            if fman is not None and not _imported_ok(imported_from, fman):
                src_txt = describe_holder({"holder": fman.get("holder")})
                refused = (f"bản sao sổ trên nhánh do {src_txt} đẩy lúc {fman.get('at') or '?'} (UTC) — máy này CHƯA "
                           "nhập (thiếu imported_from) nên KHÔNG ghi đè (giữ KILL / cooldown / lịch sử của máy đó)")
                if op == "release":
                    return ClaimResult(False, "denied", f"{label}: CHƯA nhả — {refused}. Nhập sổ của máy trước rồi "
                                       f"chạy lại: {retry}.", claim=cur, attempts=attempts,
                                       mirror_errors=mirror_errs + [refused], retry_cmd=retry, mirror_refused=refused)
                use_blobs = {}
            rec = _build(verdict, cur, net, code, root, t_now, cfg, reason=reason, head=head)
            if use_blobs:
                rec["mirror"] = {"holder": _M.holder(root), "at": _iso(t_now), "commit": head, "files": mirror_man}
                if imported_from is not None and fman is not None:
                    rec["mirror"]["imported_from"] = str(((fman.get("holder") or {}).get("machine_id")) or "")
            changes: dict[str, Optional[bytes]] = {
                f"{CLAIMS_DIR}/{net}/{code}.json":
                    (json.dumps(rec, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")}
            changes.update(use_blobs)
            if not parent:
                changes[README_PATH] = README_TEXT.encode("utf-8")
            msg = build_message(verdict, rec, reason=reason, mirror_n=len(use_blobs))
            sha, err = _commit(g, root, parent, changes,
                               f"{MIRROR_DIR}/{net}/{code}/" if use_blobs else None, msg)
            if not sha:
                return ClaimResult(False, "error", f"{label}: không dựng được commit sổ khoá — {err}", claim=cur,
                                   attempts=attempts, mirror_errors=mirror_errs, retry_cmd=retry)
            if _TEST_BEFORE_PUSH is not None:
                _TEST_BEFORE_PUSH(op, net, code, attempts)
            pstate, pdetail = _push(g, cfg, sha)
            if pstate == "ok":
                action = {"acquire": "acquired", "renew": "renewed", "takeover": "takeover", "heartbeat": "heartbeat",
                          "release": "released"}[verdict]
                text = {"acquired": f"ĐÃ NHẬN khoá {label} — máy này chạy sản phẩm, máy khác xin sẽ bị từ chối",
                        "renewed": f"Đã làm mới khoá {label} (vẫn của máy này)",
                        "takeover": f"ĐÃ NHẬN LẠI khoá quá hạn {label} (takeover)",
                        "heartbeat": f"Đã gia hạn khoá {label} tới {rec['lease_until']} (UTC)",
                        "released": f"ĐÃ NHẢ khoá {label} — máy khác giờ nhận được"}[action]
                return ClaimResult(True, action, text + ".", claim=rec, written=True, commit=sha,
                                   attempts=attempts, mirror=[p for _, p in _ls_tree(
                                       g, sha, f"{MIRROR_DIR}/{net}/{code}/")],
                                   mirror_errors=mirror_errs + ([refused] if refused else []), retry_cmd=retry,
                                   mirror_refused=refused)
            if pstate not in ("cas", "auth"):
                # GIT-CLAIMS-1: máy khác vừa push → git đưa dòng "fetch first" vào hook pre-push THẬT, guard thấy đỉnh
                # remote lạ nên chặn (thông báo của hook, không phải "[rejected]"). Đọc lại: đỉnh đã đổi = thua CAS.
                st2, _ = _fetch(g, cfg)
                if st2 == "ok" and _tip(g, cfg) != (parent or ""):
                    pstate = "cas"
            if pstate == "cas":
                last_err = pdetail
                time.sleep(random.uniform(0.05, 0.25) * attempts)
                continue
            if pstate == "offline":
                return ClaimResult(False, "offline", f"{label}: push lỗi mạng — chưa ghi sổ khoá. Thử lại: {retry}",
                                   claim=cur, offline=True, attempts=attempts, mirror_errors=mirror_errs,
                                   retry_cmd=retry)
            why = {"hook": "hook pre-push / luật nhánh trên remote từ chối",
                   "auth": "máy này không có quyền push lên repo"}[pstate]
            return ClaimResult(False, "error", f"{label}: {why} — {pdetail[-300:]}", claim=cur, attempts=attempts,
                               mirror_errors=mirror_errs, retry_cmd=retry)
    return ClaimResult(False, "error", f"{net} {code}: thua so-và-đặt {attempts} lần liên tiếp (nhiều máy cùng ghi) — "
                       f"thử lại sau ít phút: {retry}. {last_err[-200:]}", attempts=attempts,
                       mirror_errors=mirror_errs, retry_cmd=retry)


# ============================================================================================ API
def claim(network: str, product: str, *, takeover: bool = False, reason: Optional[str] = None,
          mirror_files: Any = None, root: Optional[Path] = None, now: Optional[datetime] = None) -> ClaimResult:
    """Xin khoá (network, sản phẩm) cho máy này. ok=True khi máy giữ khoá sau lệnh (nhận mới / làm mới / takeover).
    Từ chối → ok=False, action='denied', message nêu máy/người/hộp thư đang giữ, claim = khoá đang chặn.
    ClaimResult.mirror = các file đang có ở mirror/<NET>/<MÃ>/ (engine nhập trước lượt đầu — download_mirror)."""
    return _write_op("claim", network, product, root=root, now=now, takeover=takeover, reason=reason,
                     mirror_files=mirror_files)


def heartbeat(network: str, product: str, *, force: bool = False, mirror_files: Any = None,
              imported_from: Any = None, root: Optional[Path] = None, now: Optional[datetime] = None) -> ClaimResult:
    """Gia hạn khoá của máy này (chỉ ghi khi nhịp tim cũ hơn heartbeat_hours, khoá đã quá hạn, hoặc force) + đẩy bản
    sao sổ khi ghi. Không còn giữ khoá → ok=False, action='lost' (engine chuyển chế độ báo cáo).
    MUST-2: bản sao hiện có trên nhánh do máy KHÁC đẩy → chỉ ghi đè khi `imported_from` = machine_id máy đó (engine đã
    nhập — dòng IMPORT); thiếu → vẫn gia hạn nhưng GIỮ bản sao cũ, ClaimResult.mirror_refused nêu lý do."""
    return _write_op("heartbeat", network, product, root=root, now=now, force=force, mirror_files=mirror_files,
                     imported_from=imported_from)


def release(network: str, product: str, *, reason: str, mirror_files: Any = None, imported_from: Any = None,
            root: Optional[Path] = None, now: Optional[datetime] = None) -> ClaimResult:
    """Nhả khoá của máy này (gỡ lịch). Đẩy bản sao sổ cuối nếu có. Lỗi mạng → ok=False, offline=True, retry_cmd = lệnh
    uninstall của engine (đẩy lại bản sao cuối — E2E-REAL-1). MUST-2: bản sao trên nhánh do máy KHÁC đẩy mà thiếu
    `imported_from` khớp → TỪ CHỐI nhả (action='denied', mirror_refused) — nhập trước rồi nhả."""
    return _write_op("release", network, product, root=root, now=now, reason=reason, mirror_files=mirror_files,
                     imported_from=imported_from)


def holds(network: str, product: str, *, fetch: bool = True, root: Optional[Path] = None,
          now: Optional[datetime] = None, max_age_s: Optional[float] = None) -> HoldResult:
    """Máy này có đang GIỮ khoá (network, sản phẩm) còn hạn không. fetch=False: đọc ref đã fetch (nhanh, không mạng —
    writer gọi trước mọi lệnh ghi). fetch lỗi → dùng ref đã fetch (offline=True), không bao giờ coi khoá người khác
    là của mình. `max_age_s` (SAFETY-4): fetch=False nhưng lần fetch được cuối cũ hơn ngần này giây (hoặc chưa rõ) →
    fetch lại một lần (lỗi mạng → bản đã lưu như trên) — writer / lượt đọc thư không tin ref cục bộ quá cũ."""
    try:
        net, code = _norm(network, product)
    except ValueError as e:
        return HoldResult(False, str(e))
    root = _root(root)
    t_now = _now(now)
    cfg = _cfg(root)
    if cfg.get("error"):
        return HoldResult(False, f"{cfg['error']} — không giữ khoá (fail-closed)")
    mid = _M.machine_id(root)
    if not mid:
        return HoldResult(False, "máy chưa cài (chưa có .autopilot-runtime/machine.json) — không giữ khoá nào")
    g = _Git(root)
    offline = False
    lazy = False
    if not fetch and max_age_s is not None:
        age = _last_fetch_age_s(root, _utcnow())
        fetch = age is None or age > float(max_age_s)
    if fetch:
        state, _ = _fetch(g, cfg)
        if state == "absent":
            return HoldResult(False, "chưa có sổ khoá trên remote (chưa máy nào nhận khoá)")
        offline = state == "offline"
        lazy = state == "ok"
    tip = _tip(g, cfg)
    if not tip:
        return HoldResult(False, "chưa có sổ khoá trên máy này (chưa fetch được nhánh khoá)", offline=offline)
    cur, readable = _claim_at(g, tip, net, code, lazy=lazy)
    if not readable:
        return HoldResult(False, "không đọc được file khoá (clone partial chưa tải, đang offline)", offline=offline)
    if cur is None:
        return HoldResult(False, f"chưa máy nào giữ khoá {net} {code}", offline=offline)
    if cur.get("status") != "ACTIVE":
        return HoldResult(False, f"khoá {net} {code} không ACTIVE ({cur.get('status')})", claim=cur, offline=offline)
    if not _mine(cur, mid):
        return HoldResult(False, f"khoá {net} {code} đang ở {describe_holder(cur)}", claim=cur, offline=offline)
    if _identity_clash(cur, mid):
        return HoldResult(False, f"khoá {net} {code}: " + _clash_text(cur), claim=cur, offline=offline)
    if _expired(cur, t_now):
        return HoldResult(False, f"khoá {net} {code} của máy này đã QUÁ HẠN từ {cur.get('lease_until')} (UTC) — "
                          "lượt MAIN gia hạn khi tới được remote", claim=cur, offline=offline)
    why = f"máy này giữ khoá {net} {code} tới {cur.get('lease_until')} (UTC)"
    if offline:
        why += " — đang offline, dùng bản khoá đã lưu (còn hạn)"
    return HoldResult(True, why, claim=cur, offline=offline)


def status(network: Optional[str] = None, product: Optional[str] = None, fetch: bool = True, *,
           root: Optional[Path] = None, now: Optional[datetime] = None) -> StatusResult:
    """Đọc sổ khoá (mọi khoá, hoặc lọc theo network / sản phẩm). Mỗi khoá kèm _expired, _mine, _path."""
    root = _root(root)
    t_now = _now(now)
    cfg = _cfg(root)
    if cfg.get("error"):
        return StatusResult(False, False, False, "", [], cfg["error"])
    g = _Git(root)
    offline, lazy = False, False
    if fetch:
        state, _ = _fetch(g, cfg)
        if state == "absent":
            return StatusResult(True, False, False, "", [], "chưa có nhánh khoá trên remote — chưa máy nào nhận khoá")
        offline, lazy = state == "offline", state == "ok"
    tip = _tip(g, cfg)
    if not tip:
        return StatusResult(not offline, offline, False, "", [],
                            "chưa có nhánh khoá trên máy này" + (" (offline)" if offline else ""))
    net_f = check_network(network) if network else None
    code_f = str(product).strip().upper() if product else None
    mid = _M.machine_id(root)
    out = []
    for p, c in _all_claims(g, tip, lazy=lazy):
        if net_f and c.get("network") != net_f or code_f and c.get("product") != code_f:
            continue
        c = dict(c)
        c["_path"] = p
        c["_mine"] = _mine(c, mid) and not _identity_clash(c, mid)
        c["_expired"] = c.get("status") == "ACTIVE" and _expired(c, t_now)
        out.append(c)
    return StatusResult(True, offline, True, tip, out, "offline — sổ đã fetch lần trước" if offline else "")


def active_holders(network: str, products: Iterable[str], *, fetch: bool = False, root: Optional[Path] = None,
                   now: Optional[datetime] = None) -> set[str]:
    """machine_id của các máy đang giữ khoá ACTIVE CÒN HẠN trên `products` của `network` (D7: chia trần cấp tài khoản/
    org cho số máy). Đọc ref đã fetch (fetch=False mặc định — engine đã fetch đầu lượt). Đọc lỗi → set()."""
    net = check_network(network)
    want = {str(p).strip().upper() for p in products if str(p).strip()}
    st = status(net, None, fetch=fetch, root=root, now=now)
    t_now = _now(now)
    out = {str((c.get("holder") or {}).get("machine_id") or "") for c in st.claims
           if c.get("product") in want and c.get("status") == "ACTIVE" and not c.get("_expired")
           and (c.get("holder") or {}).get("machine_id")}
    # GIT-CLAIMS-2: khoá không đọc được / hỏng mà không chắc đã quá hạn = MỘT máy không rõ (chiều an toàn: trần chia
    # nhỏ hơn), không bỏ qua.
    for c in st.claims:
        if c.get("product") in want and c.get("status") in ("CORRUPT", "UNREADABLE"):
            lu = _parse_ts(c.get("lease_until"))
            if lu is None or lu > t_now:
                mid_c = str((c.get("holder") or {}).get("machine_id") or "") if isinstance(c.get("holder"), dict) \
                    else ""
                out.add(mid_c or f"?{net}/{c.get('product')}")
    return out


def download_mirror(network: str, product: str, dest_dir: Union[str, Path], *, fetch: bool = True,
                    root: Optional[Path] = None) -> MirrorResult:
    """Chép mirror/<NET>/<MÃ>/ ở đỉnh nhánh khoá vào dest_dir (giữ đường dẫn tương đối). Kiểm sha256 theo manifest
    trong file khoá (lệch → ok=False). Không xoá file sẵn có trong dest_dir. Bản sao CHỈ ĐỌC cho bên nhập."""
    net, code = _norm(network, product)
    root = _root(root)
    cfg = _cfg(root)
    if cfg.get("error"):
        return MirrorResult(False, cfg["error"])
    g = _Git(root)
    offline, lazy = False, False
    if fetch:
        state, _ = _fetch(g, cfg)
        if state == "absent":
            return MirrorResult(True, "chưa có nhánh khoá — không có bản sao nào")
        offline, lazy = state == "offline", state == "ok"
    tip = _tip(g, cfg)
    if not tip:
        return MirrorResult(not offline, "chưa có nhánh khoá trên máy này", offline=offline)
    cur, _ = _claim_at(g, tip, net, code, lazy=lazy)
    man = (cur or {}).get("mirror") if isinstance(cur, dict) else None
    pre = f"{MIRROR_DIR}/{net}/{code}/"
    ents = [(s, p) for s, p in _ls_tree(g, tip, pre) if p.startswith(pre)]
    if not ents:
        return MirrorResult(True, f"không có bản sao sổ cho {net} {code}", commit=tip, claim=cur, offline=offline,
                            manifest=man, source=(man or {}).get("holder") if isinstance(man, dict) else None)
    dest = Path(dest_dir)
    res = MirrorResult(True, "", commit=tip, claim=cur, offline=offline, manifest=man,
                       source=(man or {}).get("holder") if isinstance(man, dict) else None)
    bad: list[str] = []
    want = ((man or {}).get("files") or {}) if isinstance(man, dict) else {}
    safe_ents = []
    for s, p in ents:
        rel = p[len(pre):]
        why = safe_rel(rel)
        if why:
            bad.append(f"{rel[:80]!r}: đường dẫn lạ ({why}) — bỏ")
            continue
        safe_ents.append((s, rel))
    blobs = _read_blobs(g, [s for s, _ in safe_ents], lazy=lazy)
    try:
        dest.mkdir(parents=True, exist_ok=True)
        dest_r = dest.resolve()
    except OSError as e:
        return MirrorResult(False, f"không tạo được thư mục đích {dest}: {type(e).__name__}", commit=tip, claim=cur,
                            offline=offline, manifest=man)
    for s, rel in safe_ents:
        data = blobs.get(s)
        if data is None:
            bad.append(f"{rel}: không đọc được blob (offline / clone partial)")
            continue
        digest = hashlib.sha256(data).hexdigest()
        if want and (want.get(rel) or {}).get("sha256") not in (None, digest):
            bad.append(f"{rel}: sha256 lệch manifest")
            continue
        out = dest.joinpath(*rel.split("/"))
        try:
            inside = os.path.commonpath([str(dest_r), str(out.resolve())]) == str(dest_r)
        except (OSError, ValueError):
            inside = False
        if not inside:
            bad.append(f"{rel[:80]!r}: thoát ra ngoài thư mục đích — bỏ")
            continue
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(data)
        res.files.append(rel)
        res.sha256[rel] = digest
        res.lines[rel] = _count_lines(data)
    if bad:
        res.ok = False
    res.message = (f"đã chép {len(res.files)} file bản sao sổ {net} {code} vào {dest}"
                   + (f"; lỗi: {'; '.join(bad[:5])}" if bad else ""))
    return res


# ============================================================================================ yêu cầu DỪNG (stops/)
def stop_path(network: str, product: str) -> str:
    net, code = _norm(network, product)
    return f"{STOPS_DIR}/{net}/{code}.json"


def _read_stops(g: _Git, tip: str, net: str, code: str, *, lazy: bool) -> tuple[list[dict], bool]:
    path = f"{STOPS_DIR}/{net}/{code}.json"
    if not tip:
        return [], True
    ents = [e for e in _ls_tree(g, tip, path) if e[1] == path]
    if not ents:
        return [], True
    raw = _read_blobs(g, [ents[0][0]], lazy=lazy)[ents[0][0]]
    if raw is None:
        return [], False
    try:
        doc = json.loads(raw.decode("utf-8"))
    except Exception:  # noqa: BLE001 — file hỏng: coi như rỗng (lần ghi sau viết lại)
        return [], True
    reqs = doc.get("requests") if isinstance(doc, dict) else None
    return [r for r in (reqs or []) if isinstance(r, dict)], True


def _stop_message(net: str, code: str, me: Mapping[str, Any], req: Mapping[str, Any]) -> str:
    host = _safe_host(me.get("host"))
    subject = f"ops(claims): yêu cầu dừng Autopilot {net} sản phẩm {code} từ máy {host}"
    lines = [f"Máy {host} (người chạy {me.get('handle') or 'chưa khai'}) chuyển tiếp yêu cầu DỪNG Autopilot {net} của "
             f"sản phẩm {code} tới máy đang giữ khoá.",
             f"Người yêu cầu: {_one_line(req.get('by'), 60) or 'không rõ'}; kênh: {_one_line(req.get('via'), 40)}; "
             f"lý do: {_one_line(req.get('reason'), 140)}.",
             "Máy đang giữ khoá đọc stops/ ở đầu lượt kế và dừng sản phẩm (KILL luôn thắng, không xoá gì).",
             "Ghi tự động bởi scripts/autopilot_core/claims.py (plumbing, không đổi cây làm việc)."]
    trailers = [f"Claim-Network: {net}", f"Claim-Product: {code}", "Claim-Op: stop",
                f"Claim-Machine: {me.get('machine_id') or '?'}"]
    return subject + "\n\n" + "\n".join(lines) + "\n\n" + "\n".join(trailers) + "\n"


def request_stop(network: str, product: str, *, reason: str, by: str = "", via: str = "cli",
                 root: Optional[Path] = None, now: Optional[datetime] = None) -> ClaimResult:
    """MAIL-ACTIVATION-2: ghi một yêu cầu DỪNG (network, sản phẩm) lên nhánh khoá (stops/<NET>/<MÃ>.json, giữ
    STOP_KEEP yêu cầu gần nhất) — để lệnh DUNG tới nhầm hộp thư (máy cũ sau bàn giao, máy không giữ khoá) vẫn tới
    máy ĐANG giữ khoá: máy đó đọc stop_requests() ở đầu lượt và dừng. Máy BẤT KỲ ghi được (kể cả chưa cài); chỉ là
    yêu cầu dừng (chiều an toàn), không nhả / giành khoá. ok=True khi đã ghi lên remote; offline → retry_cmd."""
    net, code = _norm(network, product)
    root = _root(root)
    why = _one_line(reason, 300)
    retry = (f'{_RN.py_cmd()} scripts/autopilot_core/claims.py stop --network {net} --product {code} --reason '
             f'"{_q_reason(reason) or "<lý do>"}"' + (f" --by {_one_line(by, 40)}" if _one_line(by) else "") + " --yes")
    cfg = _cfg(root)
    if cfg.get("error"):
        return ClaimResult(False, "error", f"{cfg['error']} — không ghi được yêu cầu dừng", retry_cmd=retry)
    if not why:
        return ClaimResult(False, "error", "yêu cầu dừng phải kèm lý do (--reason)", retry_cmd=retry)
    g = _Git(root)
    me = _M.holder(root)
    attempts = 0
    with _local_lock(root):
        for attempts in range(1, int(cfg["retries"]) + 1):
            t_now = _now(now)
            state, _ = _fetch(g, cfg)
            if state == "offline":
                return ClaimResult(False, "offline", f"không tới được remote — CHƯA ghi yêu cầu dừng {net} {code}. "
                                   f"Thử lại khi có mạng: {retry}", offline=True, attempts=attempts, retry_cmd=retry)
            parent = _tip(g, cfg) if state == "ok" else ""
            reqs, _ = _read_stops(g, parent, net, code, lazy=True)
            cur, _r = _claim_at(g, parent, net, code, lazy=True)
            req = {"id": uuid.uuid4().hex[:12], "at": _iso(t_now), "by": _one_line(by, 60), "via": _one_line(via, 40),
                   "reason": why, "source": me}
            doc = {"schema": SCHEMA, "network": net, "product": code, "requests": (reqs + [req])[-STOP_KEEP:]}
            changes: dict[str, Optional[bytes]] = {
                f"{STOPS_DIR}/{net}/{code}.json":
                    (json.dumps(doc, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")}
            if not parent:
                changes[README_PATH] = README_TEXT.encode("utf-8")
            sha, err = _commit(g, root, parent, changes, None, _stop_message(net, code, me, req))
            if not sha:
                return ClaimResult(False, "error", f"{net} {code}: không dựng được commit yêu cầu dừng — {err}",
                                   attempts=attempts, retry_cmd=retry)
            if _TEST_BEFORE_PUSH is not None:
                _TEST_BEFORE_PUSH("stop", net, code, attempts)
            pstate, pdetail = _push(g, cfg, sha)
            if pstate not in ("ok", "cas", "auth"):
                st2, _ = _fetch(g, cfg)
                if st2 == "ok" and _tip(g, cfg) != (parent or ""):
                    pstate = "cas"
            if pstate == "ok":
                who = (describe_holder(cur) if isinstance(cur, dict) and cur.get("status") == "ACTIVE"
                       else "(chưa máy nào giữ khoá)")
                return ClaimResult(True, "stop_requested", f"ĐÃ GHI yêu cầu DỪNG {net} {code} lên sổ khoá — máy đang "
                                   f"giữ: {who} dừng ở lượt kế.", claim=cur, written=True, commit=sha,
                                   attempts=attempts, retry_cmd=retry)
            if pstate == "cas":
                time.sleep(random.uniform(0.05, 0.25) * attempts)
                continue
            if pstate == "offline":
                return ClaimResult(False, "offline", f"{net} {code}: push lỗi mạng — CHƯA ghi yêu cầu dừng. Thử lại: "
                                   f"{retry}", offline=True, attempts=attempts, retry_cmd=retry)
            return ClaimResult(False, "error", f"{net} {code}: push yêu cầu dừng bị từ chối — {pdetail[-300:]}",
                               attempts=attempts, retry_cmd=retry)
    return ClaimResult(False, "error", f"{net} {code}: thua so-và-đặt {attempts} lần — thử lại: {retry}",
                       attempts=attempts, retry_cmd=retry)


def stop_requests(network: str, product: str, *, since: Optional[str] = None, fetch: bool = False,
                  root: Optional[Path] = None) -> list[dict]:
    """Các yêu cầu DỪNG của (network, sản phẩm) trên nhánh khoá (cũ → mới), lọc `at` > `since` (ISO UTC) nếu có.
    Engine của máy GIỮ khoá gọi ở đầu lượt (sau khi đã fetch) và ghi KILL cho yêu cầu mới (nhớ `id` đã áp trong sổ).
    Đọc lỗi → [] (không bao giờ ném)."""
    try:
        net, code = _norm(network, product)
        root = _root(root)
        cfg = _cfg(root)
        if cfg.get("error"):
            return []
        g = _Git(root)
        lazy = False
        if fetch:
            state, _ = _fetch(g, cfg)
            lazy = state == "ok"
        reqs, _ = _read_stops(g, _tip(g, cfg), net, code, lazy=lazy)
    except Exception:  # noqa: BLE001
        return []
    t0 = _parse_ts(since) if since else None
    return [r for r in reqs if t0 is None or ((_parse_ts(r.get("at")) or t0) > t0)]


# ============================================================================================ CLI
def _fmt_claim(c: Mapping[str, Any]) -> str:
    st = c.get("status")
    tag = {"ACTIVE": "ĐANG GIỮ", "RELEASED": "ĐÃ NHẢ", "CORRUPT": "HỎNG", "UNREADABLE": "KHÔNG ĐỌC ĐƯỢC"}.get(st, st)
    s = f"  {c.get('network', '?'):<3} {c.get('product', '?'):<6} {tag:<9} {describe_holder(c)}"
    if st == "ACTIVE":
        s += f" · nhịp tim {c.get('heartbeat_at')} · hạn {c.get('lease_until')}"
        if c.get("_expired"):
            s += " · QUÁ HẠN"
    elif st == "RELEASED":
        s += f" · nhả lúc {c.get('released_at')} ({c.get('released_reason') or ''})"
    if c.get("_mine"):
        s += " · [máy này]"
    return s


def _preview(op: str, net: str, code: str, root: Path, *, takeover: bool, reason: Optional[str]) -> int:
    cfg = _cfg(root)
    if cfg.get("error"):
        print(f"Không làm gì: {cfg['error']}")
        return 2
    mid = _M.machine_id(root) or "(máy chưa cài — sẽ tạo machine.json)"
    g = _Git(root)
    state, _ = _fetch(g, cfg)
    if state == "offline":
        print("Không tới được remote — lệnh này sẽ KHÔNG ghi được (offline). Thử lại khi có mạng.")
        return 1
    cur, _ = _claim_at(g, _tip(g, cfg) if state == "ok" else "", net, code, lazy=True)
    verdict, why = _decide("claim" if op == "takeover" else op, cur, _M.machine_id(root), _utcnow(), cfg,
                           takeover=(op == "takeover"), reason=reason, force=(op == "heartbeat"))  # CLI gia hạn = ép
    print(f"Máy này: {_M.identity()['host']} / {_M.identity()['user']} · machine_id {mid}")
    if cur:
        print("Khoá hiện tại:\n" + _fmt_claim({**cur, "_mine": _mine(cur, _M.machine_id(root)),
                                              "_expired": _expired(cur, _utcnow())}))
    else:
        print(f"Khoá hiện tại: chưa có khoá {net} {code}.")
    plan = {"acquire": "SẼ NHẬN khoá", "renew": "SẼ LÀM MỚI khoá", "takeover": "SẼ NHẬN LẠI khoá (takeover)",
            "heartbeat": "SẼ GIA HẠN khoá", "release": "SẼ NHẢ khoá", "noop": "Không cần làm gì",
            "deny": "SẼ BỊ TỪ CHỐI", "lost": "Không làm được"}[verdict]
    print(f"{plan} {net} {code}: {why}.")
    if verdict not in ("deny", "lost", "noop"):
        print(f"Chạy thật: {retry_command(op, net, code, reason)}")
    return 0


def main(argv: Optional[list[str]] = None) -> int:
    import argparse
    if sys.platform == "win32":
        for s in (sys.stdout, sys.stderr):
            try:
                s.reconfigure(encoding="utf-8")
            except Exception:  # noqa: BLE001
                pass
    ap = argparse.ArgumentParser(description="Sổ khoá Autopilot nhiều máy (nhánh autopilot-claims)")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("cmd", nargs="?", choices=("status", "claim", "release", "takeover", "heartbeat", "stop"),
                    default="status")
    ap.add_argument("--network", "-n")
    ap.add_argument("--product", "-P")
    ap.add_argument("--reason")
    ap.add_argument("--by", default="", help="stop: handle / địa chỉ người yêu cầu dừng")
    ap.add_argument("--handle")
    ap.add_argument("--mailbox")
    ap.add_argument("--yes", action="store_true", help="thực hiện thật (không có = chỉ in việc sẽ làm)")
    ap.add_argument("--json", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--root", help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    root = Path(a.root) if a.root else REPO
    if a.cmd == "status":
        st = status(a.network, a.product, fetch=True, root=root)
        if a.json:
            print(json.dumps(asdict(st), ensure_ascii=False))
            return 0 if st.ok else 1
        cfg = _cfg(root)
        print(f"Sổ khoá {cfg['branch']} trên {cfg['remote']}" + (f" — đỉnh {st.tip[:10]}" if st.tip else "")
              + (" — OFFLINE, đọc bản đã fetch lần trước" if st.offline else ""))
        if st.message:
            print("  " + st.message)
        for c in sorted(st.claims, key=lambda c: (c.get("network", ""), c.get("product", ""))):
            print(_fmt_claim(c))
        if st.ok and st.branch_exists and not st.claims:
            print("  (chưa có khoá nào khớp)")
        return 0 if st.ok else 1
    if not a.network or not a.product:
        ap.error("cần --network GG|ASA và --product MÃ")
    try:
        net, code = _norm(a.network, a.product)
    except ValueError as e:
        print(f"Lỗi: {e}", file=sys.stderr)
        return 2
    if a.cmd in ("claim", "takeover", "release") and code != LOOP_PRODUCT:
        # MUST-2 / E2E-REAL-1: nhận / nhả khoá sản phẩm THẬT phải đi qua engine — install nhập bản sao sổ của máy trước,
        # uninstall đẩy bản sao sổ cuối rồi mới nhả. CLI này không có danh sách sổ của engine nên KHÔNG làm thay.
        what = {"claim": "nhận khoá", "takeover": "nhận lại khoá quá hạn", "release": "nhả khoá"}[a.cmd]
        print(f"KHÔNG {what} {net} {code} bằng claims.py: sản phẩm thật phải dùng lệnh của engine "
              + ("(nhập sổ của máy trước trước khi chạy)" if a.cmd != "release" else
                 "(đẩy bản sao sổ cuối — KILL / cooldown / lịch sử — rồi mới nhả)") + ":", file=sys.stderr)
        print("  " + engine_command(a.cmd, net, code, a.reason), file=sys.stderr)
        print("(Khoá LOOP vẫn dùng claims.py claim / release; xem sổ: claims.py status.)", file=sys.stderr)
        return 2
    if a.cmd == "stop":
        if not _one_line(a.reason):
            print("stop phải kèm --reason \"vì sao dừng\".", file=sys.stderr)
            return 2
        if not a.yes:
            st = status(net, code, fetch=True, root=root)
            cur = next((c for c in st.claims if c.get("product") == code), None)
            print(f"SẼ GHI yêu cầu DỪNG {net} {code} lên sổ khoá — máy đang giữ: "
                  + (describe_holder(cur) if cur and cur.get("status") == "ACTIVE" else "(chưa máy nào giữ)")
                  + " sẽ dừng ở lượt kế.")
            print("(Chưa làm gì — thêm --yes để thực hiện.)")
            return 0
        r = request_stop(net, code, reason=a.reason, by=a.by, via="cli", root=root)
        print(json.dumps(r.to_dict(), ensure_ascii=False) if a.json else r.message)
        return 0 if r.ok else 1
    if a.cmd == "takeover" and not _one_line(a.reason):
        print("takeover phải kèm --reason \"vì sao nhận lại khoá quá hạn\".", file=sys.stderr)
        return 2
    if a.cmd == "release" and not _one_line(a.reason):
        print("release phải kèm --reason \"vì sao nhả khoá\".", file=sys.stderr)
        return 2
    if not a.yes:
        rc = _preview(a.cmd, net, code, root, takeover=a.cmd == "takeover", reason=a.reason)
        print("(Chưa làm gì — thêm --yes để thực hiện.)")
        return rc
    if a.cmd in ("claim", "takeover") or a.handle is not None or a.mailbox is not None:
        try:
            _M.ensure_machine_config(a.handle, a.mailbox, root=root)
        except ValueError as e:
            print(f"Lỗi cấu hình máy: {e}", file=sys.stderr)
            return 2
    if a.cmd in ("claim", "takeover"):
        r = claim(net, code, takeover=a.cmd == "takeover", reason=a.reason, root=root)
    elif a.cmd == "heartbeat":
        r = heartbeat(net, code, force=True, root=root)
    else:
        r = release(net, code, reason=a.reason or "", root=root)
    if a.json:
        print(json.dumps(r.to_dict(), ensure_ascii=False))
    else:
        print(r.message)
        if r.ok and r.claim:
            print(_fmt_claim({**r.claim, "_mine": True}))
        if r.mirror_errors:
            print("Bản sao sổ: " + "; ".join(r.mirror_errors[:5]))
    return 0 if r.ok else 1


# ============================================================================================ selftest
def _sh(cwd: Path, *args: str, check: bool = True, env: Optional[Mapping[str, str]] = None) -> str:
    cp = subprocess.run(list(args), cwd=str(cwd), capture_output=True, env=git_env(env), timeout=120)
    txt = ((cp.stdout or b"") + (cp.stderr or b"")).decode("utf-8", "replace")
    if check and cp.returncode != 0:
        raise RuntimeError(f"{' '.join(args)} → {cp.returncode}: {txt[-400:]}")
    return txt.strip()


_RACE_CODE = r"""
import json, sys, time
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from autopilot_core import claims as CL
go = Path(sys.argv[3])
t0 = time.time()
while not go.exists() and time.time() - t0 < 60:
    time.sleep(0.01)
r = CL.claim("GG", "RACE", root=Path(sys.argv[2]))
print(json.dumps({"ok": r.ok, "action": r.action, "attempts": r.attempts, "msg": r.message}))
"""


def selftest() -> int:  # noqa: C901 — một kịch bản dài, đọc từ trên xuống
    ok_n, bad = 0, []

    def check(label: str, cond: Any, detail: str = "") -> None:
        nonlocal ok_n
        if cond:
            ok_n += 1
        else:
            bad.append(label)
            print(f"  FAIL {label}" + (f" — {detail}" if detail else ""))

    tmp = Path(tempfile.mkdtemp(prefix="claims_selftest_"))
    t0 = datetime(2026, 11, 14, 3, 0, 0, tzinfo=timezone.utc)
    try:
        remote = tmp / "remote.git"
        seed = tmp / "seed"
        _sh(tmp, "git", "init", "-q", "--bare", "-b", "main", str(remote))
        _sh(tmp, "git", "init", "-q", "-b", "main", str(seed))
        for k, v in (("user.name", "seed"), ("user.email", "seed@example.test"), ("commit.gpgsign", "false")):
            _sh(seed, "git", "config", k, v)
        (seed / "config").mkdir()
        (seed / "config" / "autopilot_core.json").write_text(json.dumps({
            "kill_switch": False, "kill_networks": [], "runner": {"secrets_root": ".secrets", "schedule_tz": "UTC"},
            "claims": {"remote": "origin", "branch": "autopilot-claims", "lease_hours": 48, "heartbeat_hours": 6,
                       "retries": 5}}), encoding="utf-8")
        (seed / "config" / "team-roster.md").write_text(
            "| Handle | Tên | Vị trí | Xưng hô | Project |\n|---|---|---|---|---|\n"
            "| ZzAlpha | x | Leader | x | P1 |\n| ZzBeta | x | SMM | x | P1 |\n", encoding="utf-8")
        (seed / "config" / "branch_policy.json").write_text(json.dumps(
            {"machine_state_branches": ["autopilot-claims"]}), encoding="utf-8")
        (seed / ".gitignore").write_text(".autopilot-runtime/\n", encoding="utf-8")
        (seed / "app.txt").write_text("x\n", encoding="utf-8")
        _sh(seed, "git", "add", "-A")
        _sh(seed, "git", "commit", "-q", "-m", "seed")
        _sh(seed, "git", "remote", "add", "origin", str(remote))
        _sh(seed, "git", "push", "-q", "origin", "main")
        empty_hooks = tmp / "nohooks"
        empty_hooks.mkdir()

        def clone(name: str, handle: str, mailbox: str) -> Path:
            d = tmp / name
            _sh(tmp, "git", "clone", "-q", "-b", "main", str(remote), str(d))
            for k, v in (("user.name", name), ("user.email", f"{name}@example.test"), ("commit.gpgsign", "false"),
                         ("core.hooksPath", str(empty_hooks))):
                _sh(d, "git", "config", k, v)
            _M.ensure_machine_config(handle, mailbox, mailbox_address=f"{mailbox}@example.test", root=d)
            return d

        A = clone("A", "ZzAlpha", "zz-a")
        B = clone("B", "ZzBeta", "zz-b")
        idA, idB = _M.machine_id(A), _M.machine_id(B)
        check("hai máy giả có machine_id khác nhau", idA and idB and idA != idB)
        headA = _sh(A, "git", "rev-parse", "HEAD")

        # ---- nhận khoá lần đầu (nhánh chưa có → commit gốc mồ côi) -------------------------------------------------
        h0 = holds("GG", "ZZ", root=A, now=t0)
        check("chưa có nhánh khoá → không giữ", not h0.ok and "chưa có sổ khoá" in h0.reason, h0.reason)
        r = claim("GG", "ZZ", root=A, now=t0)
        check("A nhận khoá GG ZZ (nhánh mới)", r.ok and r.action == "acquired" and r.written, r.message)
        files = _sh(A, "git", "ls-tree", "-r", "--name-only", "origin/autopilot-claims").split()
        check("nhánh mới: README.md + claims/GG/ZZ.json", files == ["README.md", "claims/GG/ZZ.json"], str(files))
        parents = _sh(A, "git", "rev-list", "--parents", "-n", "1", "origin/autopilot-claims").split()
        check("commit gốc mồ côi (không chung lịch sử với main)", len(parents) == 1
              and _sh(A, "git", "merge-base", "origin/main", "origin/autopilot-claims", check=False) == "")
        rec = r.claim or {}
        check("file khoá đủ trường + giờ UTC + hạn = +48h",
              rec.get("status") == "ACTIVE" and rec["holder"]["machine_id"] == idA and rec["holder"]["handle"]
              == "ZzAlpha" and rec["mailbox"] == {"label": "zz-a", "address": "zz-a@example.test"}
              and rec["acquired_at"] == "2026-11-14T03:00:00Z" and rec["lease_until"] == "2026-11-16T03:00:00Z"
              and rec["commit"] == headA and rec["takeover_of"] is None, json.dumps(rec, ensure_ascii=False)[:300])
        check("plumbing không đụng HEAD / index / cây làm việc của A",
              _sh(A, "git", "rev-parse", "HEAD") == headA and _sh(A, "git", "status", "--porcelain") == ""
              and _sh(A, "git", "symbolic-ref", "--short", "HEAD") == "main")
        check("A giữ khoá (fetch)", holds("GG", "ZZ", root=A, now=t0).ok)
        check("ASA ZZ là khoá RIÊNG (A chưa giữ)", not holds("ASA", "ZZ", root=A, now=t0).ok)

        # ---- máy B bị từ chối, thông báo nêu máy/người/hộp thư -----------------------------------------------------
        rb = claim("GG", "ZZ", root=B, now=t0 + timedelta(hours=1))
        check("B xin cùng sản phẩm → TỪ CHỐI, nêu máy/người/hộp thư đang giữ",
              not rb.ok and rb.action == "denied" and "ZzAlpha" in rb.message and "zz-a" in rb.message, rb.message)
        hb_ = holds("GG", "ZZ", root=B, now=t0)
        check("B không giữ khoá (khoá ở máy A)", not hb_.ok and "ZzAlpha" in hb_.reason, hb_.reason)
        rt = claim("GG", "ZZ", takeover=True, reason="thử", root=B, now=t0 + timedelta(hours=1))
        check("B takeover khi khoá CHƯA hết hạn → từ chối", not rt.ok and rt.action == "denied", rt.message)

        # ---- so-và-đặt thua: máy khác ghi xen giữa fetch và push --------------------------------------------------
        calls: list[int] = []

        def interleave(op: str, net: str, code: str, attempt: int) -> None:
            if attempt == 1 and not calls:
                calls.append(1)
                globals()["_TEST_BEFORE_PUSH"] = None          # chỉ chen MỘT lần
                rr = claim("GG", "WIN", root=A, now=t0)
                calls.append(int(rr.ok))
        globals()["_TEST_BEFORE_PUSH"] = interleave
        r2 = claim("GG", "YY", root=B, now=t0)
        globals()["_TEST_BEFORE_PUSH"] = None
        check("CAS thua rồi THẮNG: push đầu bị từ chối (A vừa ghi WIN) → đọc lại → B nhận YY ở lần 2",
              r2.ok and r2.action == "acquired" and r2.attempts == 2 and calls == [1, 1], f"{r2} {calls}")
        st = status("GG", root=B, now=t0)
        got = {c["product"]: c["holder"]["machine_id"] for c in st.claims}
        check("sau CAS: sổ có cả ZZ(A), WIN(A), YY(B) — không mất ghi của ai",
              got == {"ZZ": idA, "WIN": idA, "YY": idB}, str(got))
        calls.clear()

        def interleave_same(op: str, net: str, code: str, attempt: int) -> None:
            if attempt == 1 and not calls:
                calls.append(1)
                globals()["_TEST_BEFORE_PUSH"] = None
                calls.append(int(claim("GG", "XX", root=A, now=t0).ok))
        globals()["_TEST_BEFORE_PUSH"] = interleave_same
        r3 = claim("GG", "XX", root=B, now=t0)
        globals()["_TEST_BEFORE_PUSH"] = None
        check("CAS thua cùng sản phẩm: A nhận XX xen giữa → B đọc lại → TỪ CHỐI (không ghi đè)",
              not r3.ok and r3.action == "denied" and r3.attempts == 2 and "ZzAlpha" in r3.message, r3.message)
        check("XX vẫn của A", holds("GG", "XX", root=A, now=t0).ok and not holds("GG", "XX", root=B, now=t0).ok)

        # ---- đua đồng thời: 2 tiến trình, 2 máy, cùng sản phẩm -----------------------------------------------------
        go = tmp / "go.flag"
        procs = [subprocess.Popen([sys.executable, "-c", _RACE_CODE, str(SCRIPTS), str(d), str(go)],
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=git_env())
                 for d in (A, B)]
        time.sleep(1.5)
        go.write_text("go", encoding="utf-8")
        outs = []
        for p in procs:
            o, e = p.communicate(timeout=180)
            try:
                outs.append(json.loads(o.decode("utf-8", "replace").strip().splitlines()[-1]))
            except Exception:  # noqa: BLE001
                outs.append({"ok": None, "err": (o + e).decode("utf-8", "replace")[-300:]})
        oks = [o.get("ok") for o in outs]
        check("đua đồng thời 2 tiến trình: đúng MỘT máy thắng, máy kia bị từ chối",
              sorted(map(bool, oks)) == [False, True] and any(o.get("action") == "denied" for o in outs), str(outs))
        winner = A if outs[0].get("ok") else B
        loser = B if winner is A else A
        check("người thắng giữ khoá RACE, người thua không",
              holds("GG", "RACE", root=winner).ok and not holds("GG", "RACE", root=loser).ok)

        # ---- nhịp tim giãn ------------------------------------------------------------------------------------------
        before = _sh(A, "git", "rev-parse", "origin/autopilot-claims")
        h1 = heartbeat("GG", "ZZ", root=A, now=t0 + timedelta(hours=2))
        check("nhịp tim mới (2h < 6h) → không ghi", h1.ok and h1.action == "noop" and not h1.written
              and _sh(A, "git", "rev-parse", "origin/autopilot-claims") == before, h1.message)
        h2 = heartbeat("GG", "ZZ", root=A, now=t0 + timedelta(hours=7))
        check("nhịp tim cũ hơn 6h → gia hạn tới +48h kể từ bây giờ, giữ acquired_at",
              h2.ok and h2.written and h2.claim["heartbeat_at"] == "2026-11-14T10:00:00Z"
              and h2.claim["lease_until"] == "2026-11-16T10:00:00Z"
              and h2.claim["acquired_at"] == "2026-11-14T03:00:00Z", h2.message)
        h3 = heartbeat("GG", "ZZ", force=True, root=A, now=t0 + timedelta(hours=8))
        check("force → ghi dù nhịp tim còn mới", h3.ok and h3.written)
        h4 = heartbeat("GG", "ZZ", root=B, now=t0 + timedelta(hours=8))
        check("B gia hạn khoá của A → 'lost', không ghi", not h4.ok and h4.action == "lost" and not h4.written)

        # ---- bản sao sổ lên/xuống -----------------------------------------------------------------------------------
        led = A / "products" / "ZZ" / "Audited" / "uac-autopilot" / "ledger"
        led.mkdir(parents=True)
        (led / "2026-11.jsonl").write_bytes(b'{"seq":1,"event":"ACTIVATE"}\n{"seq":2,"event":"KILL"}\n')
        (led / "writer_log.jsonl").write_bytes(b'{"x":1}\n')
        sec = A / ".secrets" / "uac-autopilot"
        sec.mkdir(parents=True)
        (sec / "ledger-hmac.key").write_text("00" * 32, encoding="utf-8")
        mf = [led / "2026-11.jsonl", "products/ZZ/Audited/uac-autopilot/ledger/writer_log.jsonl",
              sec / "ledger-hmac.key", A / "khong-co.jsonl"]
        h5 = heartbeat("GG", "ZZ", force=True, mirror_files=mf, root=A, now=t0 + timedelta(hours=9))
        pre = "mirror/GG/ZZ/products/ZZ/Audited/uac-autopilot/ledger/"
        check("mirror lên: đúng 2 file sổ, BỎ file khoá bí mật + file không có",
              h5.ok and sorted(h5.mirror) == [pre + "2026-11.jsonl", pre + "writer_log.jsonl"]
              and any("bí mật" in e for e in h5.mirror_errors) and any("khong-co" in e for e in h5.mirror_errors),
              f"{h5.mirror} {h5.mirror_errors}")
        tree_all = _sh(A, "git", "ls-tree", "-r", "--name-only", "origin/autopilot-claims")
        check("không file .secrets / .key nào trên nhánh khoá", ".secrets" not in tree_all and ".key" not in tree_all)
        man = (h5.claim or {}).get("mirror") or {}
        check("manifest mirror trong file khoá: holder A, sha256 + số dòng",
              (man.get("holder") or {}).get("machine_id") == idA
              and man["files"]["products/ZZ/Audited/uac-autopilot/ledger/2026-11.jsonl"]["lines"] == 2, str(man)[:200])
        dest = tmp / "dl"
        dm = download_mirror("GG", "ZZ", dest, root=B)
        check("mirror xuống (máy B): đúng nội dung, sha256, số dòng, nguồn = máy A",
              dm.ok and (dest / "products/ZZ/Audited/uac-autopilot/ledger/2026-11.jsonl").read_bytes()
              == (led / "2026-11.jsonl").read_bytes() and dm.lines.get(
                  "products/ZZ/Audited/uac-autopilot/ledger/2026-11.jsonl") == 2
              and (dm.source or {}).get("machine_id") == idA and dm.commit, dm.message)
        h6 = heartbeat("GG", "ZZ", force=True, mirror_files=[led / "2026-11.jsonl"], root=A,
                       now=t0 + timedelta(hours=10))
        check("mirror lên lần sau THAY TRỌN bản sao (file không còn trong danh sách bị gỡ)",
              h6.ok and h6.mirror == [pre + "2026-11.jsonl"], str(h6.mirror))
        h7 = heartbeat("GG", "ZZ", force=True, root=A, now=t0 + timedelta(hours=11))
        check("mirror_files=None → giữ bản sao cũ", h7.ok and h7.mirror == [pre + "2026-11.jsonl"]
              and (h7.claim.get("mirror") or {}).get("files"), str(h7.mirror))

        # ---- release → máy khác nhận được ---------------------------------------------------------------------------
        rr = release("GG", "ZZ", reason="gỡ lịch trên máy A", root=A, now=t0 + timedelta(hours=12))
        check("A nhả khoá (RELEASED + lý do)", rr.ok and rr.action == "released" and rr.claim["status"] == "RELEASED"
              and rr.claim["released_reason"] == "gỡ lịch trên máy A")
        check("sau khi nhả: A không còn giữ", not holds("GG", "ZZ", root=A, now=t0 + timedelta(hours=12)).ok)
        rb2 = claim("GG", "ZZ", root=B, now=t0 + timedelta(hours=13))
        check("B nhận khoá sau khi A nhả; ghi previous = A; mirror cũ còn để nhập",
              rb2.ok and rb2.action == "acquired" and (rb2.claim["previous"] or {}).get("holder", {}).get(
                  "machine_id") == idA and rb2.mirror == [pre + "2026-11.jsonl"], rb2.message)
        check("release khi không giữ → 'lost'", release("GG", "ZZ", reason="x", root=A).action == "lost")
        check("release không lý do → lỗi", not release("GG", "ZZ", reason=" ", root=B).ok)

        # ---- hết hạn + takeover ------------------------------------------------------------------------------------
        late = t0 + timedelta(hours=13 + 49)
        hx = holds("GG", "ZZ", root=B, now=late)
        check("khoá B quá hạn → holds False (dù vẫn là của B)", not hx.ok and "QUÁ HẠN" in hx.reason, hx.reason)
        ra = claim("GG", "ZZ", root=A, now=late)
        check("khoá máy khác quá hạn, không takeover → từ chối, hướng dẫn takeover",
              not ra.ok and "takeover" in ra.message, ra.message)
        ra2 = claim("GG", "ZZ", takeover=True, reason="", root=A, now=late)
        check("takeover không lý do → từ chối", not ra2.ok)
        ra3 = claim("GG", "ZZ", takeover=True, reason="máy B hỏng ổ, đã báo ZzBeta", root=A, now=late)
        check("takeover có lý do → A nhận lại, ghi takeover_of = B",
              ra3.ok and ra3.action == "takeover" and ra3.claim["takeover_of"]["holder"]["machine_id"] == idB
              and "hỏng ổ" in ra3.claim["takeover_of"]["reason"], ra3.message)
        check("B mất khoá sau takeover (heartbeat → lost)", heartbeat("GG", "ZZ", root=B, now=late).action == "lost")
        check("B tự gia hạn khoá quá hạn của mình khi chưa ai lấy (YY)",
              heartbeat("GG", "YY", root=B, now=late).action == "heartbeat")

        # ---- offline grace -----------------------------------------------------------------------------------------
        _sh(A, "git", "remote", "set-url", "origin", str(tmp / "khong-ton-tai.git"))
        try:
            ho = holds("GG", "ZZ", root=A, now=late + timedelta(hours=1))
            check("offline: khoá đã lưu của máy, còn hạn → giữ (offline=True)", ho.ok and ho.offline, ho.reason)
            ho2 = holds("GG", "ZZ", root=A, now=late + timedelta(hours=60))
            check("offline: bản lưu quá hạn → không giữ", not ho2.ok and ho2.offline, ho2.reason)
            ho3 = holds("GG", "YY", root=A, now=late)
            check("offline: khoá của máy khác trong bản lưu → không giữ", not ho3.ok)
            co = claim("GG", "NEW", root=A, now=late)
            check("offline: KHÔNG nhận khoá mới", not co.ok and co.offline and co.action == "offline", co.message)
            ro = release("GG", "ZZ", reason="gỡ", root=A, now=late)
            check("offline: release lỗi mạng → báo lệnh thử lại", not ro.ok and ro.offline and "--yes" in ro.retry_cmd)
            check("E2E-REAL-1: lệnh thử lại nhả khoá sản phẩm thật = uninstall của ENGINE (đẩy bản sao cuối), "
                  "không phải claims.py release",
                  ro.retry_cmd.startswith("python scripts/uac_autopilot/run.py --product ZZ uninstall --yes")
                  and "claims.py" not in ro.retry_cmd, ro.retry_cmd)
            check("offline: holds(fetch=False) đọc ref cục bộ", holds("GG", "ZZ", fetch=False, root=A,
                                                                         now=late + timedelta(hours=1)).ok)
        finally:
            _sh(A, "git", "remote", "set-url", "origin", str(remote))

        # ---- active_holders / status -------------------------------------------------------------------------------
        ah = active_holders("GG", ["ZZ", "YY", "WIN", "XX"], fetch=True, root=B, now=late)
        check("active_holders: máy giữ khoá ACTIVE còn hạn (bỏ khoá quá hạn)", ah == {idA, idB}, str(ah))
        ah2 = active_holders("GG", ["WIN", "XX"], root=B, now=late)
        check("active_holders: khoá quá hạn không tính", ah2 == set(), str(ah2))
        st2 = status(root=B, now=late)
        check("status: liệt kê mọi khoá, đánh dấu _mine/_expired",
              st2.ok and any(c["product"] == "YY" and c["_mine"] for c in st2.claims)
              and any(c["product"] == "WIN" and c["_expired"] for c in st2.claims))

        # ---- môi trường git bẩn (gọi từ hook) ---------------------------------------------------------------------
        saved = {k: os.environ.get(k) for k in ("GIT_DIR", "GIT_INDEX_FILE", "GIT_WORK_TREE")}
        os.environ.update({"GIT_DIR": str(tmp / "nope"), "GIT_INDEX_FILE": str(tmp / "nope.idx"),
                           "GIT_WORK_TREE": str(tmp)})
        try:
            renv = claim("ASA", "ZZ", root=A, now=late)
            check("GIT_DIR/GIT_INDEX_FILE/GIT_WORK_TREE bẩn → vẫn ghi đúng repo", renv.ok, renv.message)
        finally:
            for k, v in saved.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v
        check("index thật + HEAD của A không bị đụng (sau mọi lần ghi)",
              _sh(A, "git", "status", "--porcelain", "--untracked-files=no") == ""
              and _sh(A, "git", "rev-parse", "HEAD") == headA)

        # ---- message lint ------------------------------------------------------------------------------------------
        if str(SCRIPTS) not in sys.path:
            sys.path.insert(0, str(SCRIPTS))
        import commit_message_lint as CML
        log = _sh(A, "git", "log", "--format=%H", "origin/autopilot-claims").split()
        bad_msgs = []
        for sha in log:
            m = _sh(A, "git", "log", "-1", "--format=%B", sha)
            errs, _ = CML.lint_message(m, CML.load_policy(REPO))
            if errs:
                bad_msgs.append(f"{sha[:8]}: {errs}")
        check(f"mọi commit trên nhánh khoá ({len(log)}) đạt commit_message_lint", log and not bad_msgs,
              "; ".join(bad_msgs[:3]))
        check("message có dấu tiếng Việt + trailer Claim-*", "Claim-Op:" in _sh(A, "git", "log", "-1", "--format=%B",
                                                                             "origin/autopilot-claims"))

        # ---- hook pre-push thật (personal_branch_guard) trên máy C --------------------------------------------------
        C = clone("C", "ZzAlpha", "zz-c")
        hooks = tmp / "hooks_c"
        hooks.mkdir()
        guard = SCRIPTS / "personal_branch_guard.py"
        (hooks / "pre-push").write_text(
            "#!/bin/sh\n"
            f"PYTHONIOENCODING=utf-8 \"{Path(sys.executable).as_posix()}\" \"{guard.as_posix()}\" --git-pre-push \"$1\"\n",
            encoding="utf-8", newline="\n")
        os.chmod(hooks / "pre-push", 0o755)
        _sh(C, "git", "config", "core.hooksPath", str(hooks))
        rc_ = claim("GG", "GUARD", root=C, now=late)
        check("C: claim đi qua hook pre-push thật (tiến thẳng, chỉ claims/**) → qua", rc_.ok, rc_.message)
        tip_before = _sh(C, "git", "ls-remote", str(remote), "refs/heads/autopilot-claims").split()[0]
        cp = subprocess.run(["git", "-C", str(C), "push", "-f", "origin", "main:autopilot-claims"],
                            capture_output=True, env=git_env(), timeout=120)
        tip_after = _sh(C, "git", "ls-remote", str(remote), "refs/heads/autopilot-claims").split()[0]
        check("guard: push ÉP cây làm việc lên nhánh khoá → bị chặn, nhánh không đổi",
              cp.returncode != 0 and tip_after == tip_before, (cp.stdout + cp.stderr).decode("utf-8", "replace")[-300:])
        cp = subprocess.run(["git", "-C", str(C), "push", "origin", ":autopilot-claims"], capture_output=True,
                            env=git_env(), timeout=120)
        check("guard: XOÁ nhánh khoá → bị chặn", cp.returncode != 0 and _sh(
            C, "git", "ls-remote", str(remote), "refs/heads/autopilot-claims") != "")
        g = _Git(C)
        _fetch(g, _cfg(C))
        par = _tip(g, _cfg(C))
        sha_bad, err = _commit(g, C, par, {"app.txt": b"hack\n"}, None,
                               build_message("heartbeat", {**rc_.claim, "network": "GG", "product": "GUARD"}))
        cp = subprocess.run(["git", "-C", str(C), "push", "origin", f"{sha_bad}:refs/heads/autopilot-claims"],
                            capture_output=True, env=git_env(), timeout=120)
        check("guard: commit tiến thẳng nhưng đổi file NGOÀI claims/** mirror/** → bị chặn",
              sha_bad and cp.returncode != 0 and "app.txt" in (cp.stdout + cp.stderr).decode("utf-8", "replace"),
              err or (cp.stdout + cp.stderr).decode("utf-8", "replace")[-300:])
        sha_ok, err = _commit(g, C, par, {"mirror/GG/GUARD/x.jsonl": b"{}\n"}, None,
                              build_message("heartbeat", {**rc_.claim, "network": "GG", "product": "GUARD"}))
        cp = subprocess.run(["git", "-C", str(C), "push", "origin", f"{sha_ok}:refs/heads/autopilot-claims"],
                            capture_output=True, env=git_env(), timeout=120)
        check("guard: commit tiến thẳng chỉ trong mirror/** → qua", cp.returncode == 0,
              (cp.stdout + cp.stderr).decode("utf-8", "replace")[-300:])
        hk = claim("GG", "HOOKX", root=C, now=late)
        check("C: sau đó claim tiếp vẫn qua hook (CAS bình thường)", hk.ok, hk.message)
        # ---- GIT-CLAIMS-1: thua CAS khi hook pre-push THẬT đang bật → đọc lại, quyết lại (không thành lỗi 'hook')
        calls.clear()

        def inter_c(op: str, net: str, code: str, attempt: int) -> None:
            if attempt == 1 and not calls:
                calls.append(1)
                globals()["_TEST_BEFORE_PUSH"] = None
                calls.append(int(claim("GG", "CASA", root=A, now=late).ok))
        globals()["_TEST_BEFORE_PUSH"] = inter_c
        rcas = claim("GG", "CASC", root=C, now=late)
        globals()["_TEST_BEFORE_PUSH"] = None
        check("GIT-CLAIMS-1: hook pre-push thật + máy khác vừa push → thua lần 1, THẮNG lần 2 (không lỗi 'hook')",
              rcas.ok and rcas.action == "acquired" and rcas.attempts == 2 and calls == [1, 1],
              f"{rcas.action} {rcas.attempts} {calls} {rcas.message[:200]}")
        calls.clear()

        def inter_c2(op: str, net: str, code: str, attempt: int) -> None:
            if attempt == 1 and not calls:
                calls.append(1)
                globals()["_TEST_BEFORE_PUSH"] = None
                calls.append(int(claim("GG", "CASX", root=A, now=late).ok))
        globals()["_TEST_BEFORE_PUSH"] = inter_c2
        rcas2 = claim("GG", "CASX", root=C, now=late)
        globals()["_TEST_BEFORE_PUSH"] = None
        check("GIT-CLAIMS-1: cùng sản phẩm, hook thật → lần 2 đọc lại → TỪ CHỐI (không ghi đè, không lỗi 'hook')",
              not rcas2.ok and rcas2.action == "denied" and rcas2.attempts == 2, f"{rcas2.action} {rcas2.message[:200]}")
        # ---- MAIL-ACTIVATION-2: yêu cầu DỪNG chuyển qua sổ khoá (máy bất kỳ ghi; hook thật cho qua stops/**)
        rs = request_stop("GG", "HOOKX", reason="DUNG gửi vào hộp thư cũ", by="ZzBeta", via="mail-relay", root=B,
                          now=late)
        rs2 = request_stop("GG", "HOOKX", reason="lần hai", by="ZzAlpha", root=C, now=late + timedelta(minutes=5))
        reqs = stop_requests("GG", "HOOKX", fetch=True, root=C)
        check("MA2: request_stop (máy không giữ khoá + máy có hook thật) → máy giữ khoá đọc được đủ yêu cầu",
              rs.ok and rs2.ok and [r.get("by") for r in reqs] == ["ZzBeta", "ZzAlpha"]
              and reqs[0].get("reason") == "DUNG gửi vào hộp thư cũ" and reqs[0].get("via") == "mail-relay"
              and "ZzAlpha" in rs.message, f"{rs.message} {reqs}")
        check("MA2: stop_requests(since=) chỉ trả yêu cầu mới hơn; sản phẩm không có yêu cầu → []",
              [r.get("by") for r in stop_requests("GG", "HOOKX", since=_iso(late + timedelta(minutes=1)), root=C)]
              == ["ZzAlpha"] and stop_requests("GG", "KHONGCO", root=C) == [])
        check("MA2: yêu cầu dừng KHÔNG đổi khoá (HOOKX vẫn của C)", holds("GG", "HOOKX", root=C, now=late).ok)
        # ---- GIT-CLAIMS-3: tên cây có \ / .. không được ghi ra ngoài thư mục đích
        gA = _Git(A)
        _fetch(gA, _cfg(A))
        par_t = _tip(gA, _cfg(A))
        cpb = subprocess.run(["git", "-C", str(A), "hash-object", "-w", "--stdin"], input=b"escaped\n",
                             capture_output=True, env=git_env(), timeout=60)
        blob = cpb.stdout.decode().strip()

        def mktree(entries: list[tuple[str, str, str, str]]) -> str:
            inp = b"".join(f"{m} {t} {sh}\t".encode() + n.encode("utf-8") + b"\x00" for m, t, sh, n in entries)
            cpm = subprocess.run(["git", "-C", str(A), "mktree", "-z"], input=inp, capture_output=True, env=git_env(),
                                 timeout=60)
            return cpm.stdout.decode().strip()
        t_zz = mktree([("100644", "blob", blob, "x\\..\\..\\..\\ESCAPED.txt"), ("100644", "blob", blob, "ok.txt")])
        t_gg = mktree([("040000", "tree", t_zz, "TRV")])
        t_mirror = mktree([("040000", "tree", t_gg, "GG")])
        top = [ln.split("\t", 1) for ln in _sh(A, "git", "ls-tree", par_t).splitlines()]
        ents_top = [(meta.split()[0], meta.split()[1], meta.split()[2], name) for meta, name in top if name != "mirror"]
        mir_old = [(meta.split()[0], meta.split()[1], meta.split()[2], name) for meta, name in top if name == "mirror"]
        if mir_old:
            old_mir = [ln.split("\t", 1) for ln in _sh(A, "git", "ls-tree", mir_old[0][2]).splitlines()]
            gg_old = [mt.split()[2] for mt, nm in old_mir if nm == "GG"]
            gg_ents = ([ln.split("\t", 1) for ln in _sh(A, "git", "ls-tree", gg_old[0]).splitlines()]
                       if gg_old else [])
            t_gg = mktree([(mt.split()[0], mt.split()[1], mt.split()[2], nm) for mt, nm in gg_ents if nm != "TRV"]
                          + [("040000", "tree", t_zz, "TRV")])
            t_mirror = mktree([(mt.split()[0], mt.split()[1], mt.split()[2], nm) for mt, nm in old_mir if nm != "GG"]
                              + [("040000", "tree", t_gg, "GG")])
        t_root = mktree(ents_top + [("040000", "tree", t_mirror, "mirror")])
        msg_t = build_message("heartbeat", {**(rc_.claim or {}), "network": "GG", "product": "TRV"})
        cpc = subprocess.run(["git", "-C", str(A), "commit-tree", t_root, "-p", par_t, "-F", "-"],
                             input=msg_t.encode("utf-8"), capture_output=True, env=git_env(), timeout=60)
        sha_t = cpc.stdout.decode().strip()
        cpp = subprocess.run(["git", "-C", str(A), "push", "origin", f"{sha_t}:refs/heads/autopilot-claims"],
                             capture_output=True, env=git_env(), timeout=120)
        dest_t = tmp / "trv1" / "trv2" / "dest"
        dm_t = download_mirror("GG", "TRV", dest_t, root=B)
        check("GIT-CLAIMS-3: cây có `x\\..\\..\\..\\F` (đẩy vòng qua hook) → download_mirror BỎ, ok=False, KHÔNG có "
              "file nào ngoài thư mục đích; file hợp lệ vẫn chép",
              cpp.returncode == 0 and not dm_t.ok and "đường dẫn lạ" in dm_t.message
              and not (tmp / "trv1" / "ESCAPED.txt").exists() and not list(tmp.rglob("ESCAPED.txt"))
              and (dest_t / "ok.txt").read_bytes() == b"escaped\n", f"{cpp.returncode} {dm_t.message}")
        check("GIT-CLAIMS-3: safe_rel từ chối \\, .., :, tên thiết bị, .git, dấu chấm cuối; nhận đường dẫn sổ thật",
              all(safe_rel(x) for x in ("x\\..\\F", "a/../b", "C:/x", "a/CON", "a/nul.txt", ".git/hooks/x",
                                        "a./b", "a/b ", "", "/abs", "a//b", "a/\x01b"))
              and safe_rel("products/ZZ/Audited/uac-autopilot/ledger/2026-11.jsonl") is None
              and safe_rel(".autopilot-runtime/x.json") is None)
        try:
            import personal_branch_guard as _PBG          # noqa: WPS433
            agree = all(bool(_PBG.machine_state_path_problem(x)) == bool(safe_rel(x))
                        for x in ("x\\..\\F", "a/../b", "C:/x", "a/CON", ".git/x", "a./b",
                                  "products/ZZ/Audited/uac-autopilot/ledger/2026-11.jsonl"))
        except Exception as e:  # noqa: BLE001
            agree = False
            print(f"  (guard import: {e})")
        check("GIT-CLAIMS-3: guard pre-push dùng CÙNG luật tên an toàn với claims.safe_rel", agree)
        hb_bad = heartbeat("GG", "HOOKX", force=True, mirror_files={"x/../../evil.jsonl": led / "2026-11.jsonl"},
                           root=C, now=late)
        tree_after = _sh(C, "git", "ls-tree", "-r", "-z", "--name-only", "origin/autopilot-claims")
        check("GIT-CLAIMS-3: tên rác trên nhánh KHÔNG làm hỏng lần ghi sau (mktree, không index) và được TỰ DỌN; push không ép",
              hb_bad.ok and "ESCAPED" not in tree_after and "mirror/GG/TRV/ok.txt" in tree_after
              and _push(_Git(A), _cfg(A), "")[0] == "hook", hb_bad.message)
        check("GIT-CLAIMS-3: mirror lên với tên đích chứa .. → bỏ file, nêu lỗi", hb_bad.ok and any(
            "không hợp lệ" in e for e in hb_bad.mirror_errors) and not hb_bad.mirror, str(hb_bad.mirror_errors))

        # ---- MUST-2: bản sao của máy KHÁC chưa nhập → không ghi đè ---------------------------------------------------
        led_b = B / "products" / "MG" / "Audited" / "uac-autopilot" / "ledger"
        led_b.mkdir(parents=True)
        (led_b / "2026-11.jsonl").write_bytes(b'{"seq":1,"event":"B-ONLY"}\n')
        led_a = A / "products" / "MG" / "Audited" / "uac-autopilot" / "ledger"
        led_a.mkdir(parents=True)
        (led_a / "2026-11.jsonl").write_bytes(b'{"seq":1,"event":"EXECUTED"}\n{"seq":2,"event":"KILL"}\n')
        t_m = late + timedelta(hours=1)
        claim("GG", "MG", root=A, now=t_m)
        heartbeat("GG", "MG", force=True, mirror_files=[led_a / "2026-11.jsonl"], root=A, now=t_m)
        release("GG", "MG", reason="A gỡ", mirror_files=[led_a / "2026-11.jsonl"], root=A, now=t_m)
        claim("GG", "MG", root=B, now=t_m)
        pre_mg = "mirror/GG/MG/products/MG/Audited/uac-autopilot/ledger/2026-11.jsonl"
        def mg_blob() -> str:
            return _sh(B, "git", "show", f"origin/autopilot-claims:{pre_mg}")
        hm = heartbeat("GG", "MG", force=True, mirror_files=[led_b / "2026-11.jsonl"], root=B, now=t_m)
        check("MUST-2: heartbeat của B khi bản sao trên nhánh do A đẩy, B CHƯA nhập → vẫn gia hạn nhưng KHÔNG ghi đè "
              "(giữ dòng KILL của A), nêu mirror_refused",
              hm.ok and hm.written and hm.mirror_refused and "KILL" in mg_blob() and "B-ONLY" not in mg_blob()
              and ((hm.claim or {}).get("mirror") or {}).get("holder", {}).get("machine_id") == idA,
              f"{hm.message} | {hm.mirror_refused}")
        rm = release("GG", "MG", reason="B gỡ", mirror_files=[led_b / "2026-11.jsonl"], root=B, now=t_m)
        check("MUST-2: release của B khi chưa nhập bản sao của A → TỪ CHỐI nhả (khoá vẫn của B, bản sao giữ nguyên), "
              "lệnh thử lại = uninstall của engine",
              not rm.ok and rm.action == "denied" and rm.mirror_refused and holds("GG", "MG", root=B, now=t_m).ok
              and "KILL" in mg_blob() and "uninstall --yes" in rm.retry_cmd, rm.message)
        hm2 = heartbeat("GG", "MG", force=True, mirror_files=[led_b / "2026-11.jsonl"], imported_from="khac-may",
                        root=B, now=t_m)
        check("MUST-2: imported_from SAI máy → vẫn không ghi đè", hm2.ok and hm2.mirror_refused and "KILL" in mg_blob())
        (led_b / "2026-11.jsonl").write_bytes(b'{"seq":1,"event":"EXECUTED"}\n{"seq":2,"event":"KILL"}\n'
                                              b'{"seq":3,"event":"IMPORT"}\n')
        hm3 = heartbeat("GG", "MG", force=True, mirror_files=[led_b / "2026-11.jsonl"], imported_from=idA, root=B,
                        now=t_m)
        check("MUST-2: imported_from = máy A (engine đã nhập) → ghi bản sao của B, manifest holder = B",
              hm3.ok and not hm3.mirror_refused and "IMPORT" in mg_blob()
              and ((hm3.claim or {}).get("mirror") or {}).get("holder", {}).get("machine_id") == idB, hm3.message)
        rm2 = release("GG", "MG", reason="B gỡ", mirror_files=[led_b / "2026-11.jsonl"], root=B, now=t_m)
        check("MUST-2: bản sao của CHÍNH máy → release bình thường", rm2.ok and rm2.action == "released", rm2.message)
        check("MUST-2: imported_from dạng {machine_id, at} khớp chặt manifest",
              _imported_ok({"machine_id": "m1", "at": "T1"}, {"holder": {"machine_id": "m1"}, "at": "T1"})
              and not _imported_ok({"machine_id": "m1", "at": "T0"}, {"holder": {"machine_id": "m1"}, "at": "T1"})
              and not _imported_ok(None, {"holder": {"machine_id": "m1"}}))

        # ---- SAFETY-4: file khoá hỏng / do bản code khác ghi → vẫn tôn trọng hạn khoá ------------------------------
        gA = _Git(A)
        _fetch(gA, _cfg(A))
        lease_future = _iso(late + timedelta(hours=10))
        fut = json.dumps({"schema": 2, "status": "PAUSED_V2", "network": "GG", "product": "CORR",
                          "holder": {"machine_id": idA, "host": "x", "user": "y", "handle": "ZzAlpha"},
                          "lease_until": lease_future, "heartbeat_at": _iso(late)}).encode()
        sha_c, err_c = _commit(gA, A, _tip(gA, _cfg(A)), {"claims/GG/CORR.json": fut,
                                                          "claims/GG/CORR2.json": b"{ h\xe1\xbb\x8fng"}, None,
                               build_message("heartbeat", {**(rc_.claim or {}), "network": "GG", "product": "CORR"}))
        pc = _push(gA, _cfg(A), sha_c) if sha_c else ("error", err_c)
        st_c = status("GG", "CORR", root=B, now=late)
        check("SAFETY-4: tiền đề — đẩy được khoá dạng lạ (bản code khác) + file hỏng; status nêu CORRUPT + hạn đọc được",
              pc[0] == "ok" and st_c.claims and st_c.claims[0]["status"] == "CORRUPT"
              and st_c.claims[0].get("lease_until") == lease_future, f"{pc} {err_c} {st_c.claims}")
        tk1 = claim("GG", "CORR", takeover=True, reason="thử ghi đè khoá dạng lạ", root=B, now=late)
        check("SAFETY-4: khoá dạng lạ CÒN hạn → takeover có lý do vẫn bị TỪ CHỐI (không ghi đè ngay)",
              not tk1.ok and tk1.action == "denied" and "hạn khoá còn" in tk1.message, tk1.message)
        tk2 = claim("GG", "CORR", takeover=True, reason="quá hạn rồi", root=B, now=late + timedelta(hours=11))
        check("SAFETY-4: khoá dạng lạ đã quá hạn → takeover có lý do nhận được", tk2.ok and tk2.action == "takeover",
              tk2.message)
        ta = _touched_at(_Git(B), _tip(_Git(B), _cfg(B)), "claims/GG/CORR2.json")
        tk3 = claim("GG", "CORR2", takeover=True, reason="file hỏng", root=B,
                    now=(ta or late) + timedelta(hours=1))
        check("SAFETY-4: file khoá KHÔNG đọc được → chờ trọn lease_hours từ commit cuối chạm file (từ chối lúc +1h)",
              ta is not None and not tk3.ok and "chờ trọn" in tk3.message, tk3.message)
        tk4 = claim("GG", "CORR2", takeover=True, reason="file hỏng, đã báo", root=B,
                    now=(ta or late) + timedelta(hours=49))
        check("SAFETY-4: … sau lease_hours → takeover có lý do nhận được", tk4.ok and tk4.action == "takeover",
              tk4.message)
        lf = B.joinpath(*LAST_FETCH_REL)
        lf.write_text(json.dumps({"at": "2000-01-01T00:00:00Z"}), encoding="utf-8")
        holds("GG", "CORR", fetch=False, root=B, now=late + timedelta(hours=11))
        stale_kept = "2000-01-01" in lf.read_text(encoding="utf-8")
        holds("GG", "CORR", fetch=False, max_age_s=60, root=B, now=late + timedelta(hours=11))
        age = _last_fetch_age_s(B, _utcnow())
        check("SAFETY-4: holds(fetch=False, max_age_s=60) với lần fetch cuối quá cũ → fetch lại; không max_age → không",
              stale_kept and age is not None and age < 120, f"{stale_kept} {age}")

        # ---- SAFETY-3: machine.json bị chép sang bản clone khác → không giữ / không gia hạn khoá của máy kia --------
        D = tmp / "D"
        _sh(tmp, "git", "clone", "-q", "-b", "main", str(remote), str(D))
        for k_, v_ in (("user.name", "D"), ("user.email", "D@example.test"), ("core.hooksPath", str(empty_hooks))):
            _sh(D, "git", "config", k_, v_)
        _M.machine_path(D).parent.mkdir(parents=True, exist_ok=True)
        _M.machine_path(D).write_bytes(_M.machine_path(A).read_bytes())
        hd = holds("GG", "XX", root=D, now=t0)
        rd = claim("GG", "XX", root=D, now=t0)
        check("SAFETY-3: chép machine.json của A sang clone D → D KHÔNG giữ khoá của A, không 'renewed'",
              holds("GG", "XX", root=A, now=t0).ok and not hd.ok and not rd.ok and rd.action == "error",
              f"{hd.reason} | {rd.action} {rd.message}")
        cur_x = status("GG", "XX", root=A, now=t0).claims[0]
        v_, why_ = _decide("heartbeat", cur_x, idA, t0, _cfg(A), ident={"host": "MAY-KHAC", "user": "nguoi-khac"})
        v2_, _w2 = _decide("claim", cur_x, idA, t0, _cfg(A), ident={"host": "MAY-KHAC", "user": "nguoi-khac"})
        check("SAFETY-3: cùng machine_id nhưng khoá ghi máy/tài khoản khác → heartbeat 'lost', claim 'deny', nêu P1 CHÉP",
              v_ == "lost" and v2_ == "deny" and "CHÉP" in why_, why_)
        mac_c = {"status": "ACTIVE", "holder": {"machine_id": idA, "host": "Mac-Cu", "user": "u1"}}
        renamed = {"host": "Mac-Moi", "user": "u1"}
        check("H1 macOS: đổi tên máy (Sharing) mà mã máy hệ điều hành đọc được → KHÔNG coi là chép (giữ khoá); Windows / "
              "mã máy đọc lỗi / lệch tài khoản → vẫn là chép",
              not _identity_clash(mac_c, idA, renamed, platform="darwin", guid="g1")
              and _identity_clash(mac_c, idA, renamed, platform="win32", guid="g1")
              and _identity_clash(mac_c, idA, renamed, platform="darwin", guid="")
              and _identity_clash(mac_c, idA, {"host": "Mac-Cu", "user": "u2"}, platform="darwin", guid="g1"))

        # ---- GIT-CLAIMS-2: clone partial (blob:none) — đọc sổ sau fetch không thiếu khoá -------------------------------
        _sh(remote, "git", "config", "uploadpack.allowFilter", "true")
        _sh(remote, "git", "config", "uploadpack.allowAnySHA1InWant", "true")
        url = "file:///" + remote.as_posix().lstrip("/")
        P = tmp / "P"
        _sh(tmp, "git", "clone", "-q", "--filter=blob:none", "-b", "main", url, str(P))
        for k_, v_ in (("user.name", "P"), ("user.email", "P@example.test"), ("core.hooksPath", str(empty_hooks))):
            _sh(P, "git", "config", k_, v_)
        _M.ensure_machine_config("ZzBeta", "zz-p", root=P)
        st_p0 = status("GG", fetch=False, root=P, now=late)
        unread0 = [c["product"] for c in st_p0.claims if c["status"] == "UNREADABLE"]
        ah_p0 = active_holders("GG", [c["product"] for c in st_p0.claims], fetch=False, root=P, now=late)
        check("GIT-CLAIMS-2: clone partial chưa tải blob → khoá UNREADABLE được tính là máy không rõ (không bỏ qua)",
              unread0 and all(f"?GG/{c}" in ah_p0 for c in unread0), f"{unread0} {ah_p0}")
        holds("GG", "PQ", root=P, now=late)                 # đầu lượt engine: fetch=True
        rpq = claim("GG", "PQ", root=P, now=late)
        check("GIT-CLAIMS-2: clone partial GHI được sổ khoá (dựng cây không cần blob của file khác trên nhánh)",
              rpq.ok and rpq.action == "acquired", rpq.message)
        st_p1 = status("GG", fetch=False, root=P, now=late)
        check("GIT-CLAIMS-2: sau MỘT lần fetch của claims → status(fetch=False) đọc đủ mọi khoá (không UNREADABLE)",
              st_p1.claims and not [c for c in st_p1.claims if c["status"] == "UNREADABLE"]
              and {c["product"] for c in st_p1.claims} >= {"ZZ", "YY", "XX"},
              str([(c["product"], c["status"]) for c in st_p1.claims]))

        # ---- fail-closed --------------------------------------------------------------------------------------------
        (B / "config" / "autopilot_core.json").write_text("{hỏng", encoding="utf-8")
        try:
            check("config chung hỏng → holds False, claim từ chối (fail-closed)",
                  not holds("GG", "YY", root=B, now=late).ok and not claim("GG", "QQ", root=B, now=late).ok)
        finally:
            _sh(B, "git", "checkout", "-q", "--", "config/autopilot_core.json")
        (B / ".autopilot-runtime" / "machine.json").unlink()
        check("máy chưa có machine.json → không giữ, không nhận", not holds("GG", "YY", root=B, now=late).ok
              and claim("GG", "QQ", root=B, now=late).action == "error")
        check("mã sản phẩm sai dạng → ValueError/không giữ", not holds("GG", "z z", root=A).ok)
        try:
            claim("META", "ZZ", root=A)
            check("network lạ → ValueError", False)
        except ValueError:
            check("network lạ → ValueError", True)
        check("CLI không --yes chỉ in việc sẽ làm (không ghi) — khoá LOOP",
              _cli_dry(A, tmp) is True)
        before_cli = _sh(A, "git", "ls-remote", "origin", "refs/heads/autopilot-claims")
        outs_cli = []
        for args_, want in ((["claim", "--network", "GG", "--product", "ZZ", "--yes"], "install --yes"),
                            (["takeover", "--network", "ASA", "--product", "ZZ", "--reason", "x", "--yes"],
                             "asa_autopilot/run.py --product ZZ install --yes --takeover"),
                            (["release", "--network", "GG", "--product", "ZZ", "--reason", "gỡ", "--yes"],
                             "uac_autopilot/run.py --product ZZ uninstall --yes"),
                            (["claim", "--network", "GG", "--product", "ZZ"], "install --yes")):
            cpx = subprocess.run([sys.executable, str(Path(__file__).resolve()), *args_, "--root", str(A)],
                                 capture_output=True, env=git_env(), timeout=120)
            o_ = ((cpx.stdout or b"") + (cpx.stderr or b"")).decode("utf-8", "replace")
            outs_cli.append(cpx.returncode == 2 and want in o_ and "KHÔNG" in o_)
        check("MUST-2/E2E-REAL-1: CLI claim / takeover / release sản phẩm THẬT → từ chối (mã 2) + chỉ lệnh của engine, "
              "không ghi sổ", all(outs_cli) and _sh(A, "git", "ls-remote", "origin", "refs/heads/autopilot-claims")
              == before_cli, str(outs_cli))
        check("retry_command: LOOP / heartbeat vẫn claims.py; sản phẩm thật → engine",
              retry_command("release", "GG", "LOOP", "x").startswith("python scripts/autopilot_core/claims.py release")
              and retry_command("heartbeat", "ASA", "ZZ").startswith("python scripts/autopilot_core/claims.py heartbeat")
              and retry_command("claim", "ASA", "ZZ") == "python scripts/asa_autopilot/run.py --product ZZ install --yes")
    except Exception as e:  # noqa: BLE001
        import traceback
        check("selftest chạy hết", False, f"{type(e).__name__}: {e}\n{traceback.format_exc(limit=6)}")
    finally:
        globals()["_TEST_BEFORE_PUSH"] = None
        _rmtree(tmp)
    total = ok_n + len(bad)
    print(f"[claims] selftest: {ok_n}/{total} " + ("ĐẠT" if not bad else "— ĐỎ"))
    return 0 if not bad else 1


def _rmtree(path: Path) -> None:
    """Xoá thư mục tạm của selftest — Windows: object git chỉ-đọc → gỡ cờ rồi xoá lại."""
    import stat

    def _onerr(func: Any, p: str, _exc: Any) -> None:
        try:
            os.chmod(p, stat.S_IWRITE)
            func(p)
        except OSError:
            pass
    if sys.version_info >= (3, 12):
        shutil.rmtree(path, onexc=_onerr)
    else:
        shutil.rmtree(path, onerror=_onerr)


def _cli_dry(root: Path, tmp: Path) -> bool:
    before = _sh(root, "git", "ls-remote", "origin", "refs/heads/autopilot-claims")
    cp = subprocess.run([sys.executable, str(Path(__file__).resolve()), "claim", "--network", "ASA", "--product",
                         "LOOP", "--root", str(root)], capture_output=True, env=git_env(), timeout=120)
    out = (cp.stdout or b"").decode("utf-8", "replace")
    after = _sh(root, "git", "ls-remote", "origin", "refs/heads/autopilot-claims")
    return cp.returncode == 0 and "SẼ NHẬN" in out and "--yes" in out and before == after


if __name__ == "__main__":
    sys.exit(main())
