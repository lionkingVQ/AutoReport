"""settings — cấu hình DÙNG CHUNG của mọi engine Autopilot: `config/autopilot_core.json` (network-agnostic).

Một nguồn sự thật cho:
- `runner` {secrets_root, schedule_tz}: chỗ đặt khoá HMAC của máy (<secrets_root>/<engine>/, gitignore) + múi giờ lịch.
  KHÔNG còn danh tính máy (host/user/worktree bỏ 14/11/2026): MỌI máy chạy được hệ thống; quyền chạy một (network,
  sản phẩm) = máy đang GIỮ KHOÁ trong sổ khoá chung (claims.py). Thư mục task chạy là cấu hình RIÊNG của máy
  (.autopilot-runtime/machine.json → worktree, machine.py). File cũ còn host/user/worktree → bỏ qua + nhắc (warnings).
- `claims` {remote, branch, lease_hours, heartbeat_hours, retries}: sổ khoá (network, sản phẩm) trên nhánh dùng chung
  (claims.py). Thiếu khối → mặc định CLAIMS_DEFAULTS; khối sai → file hỏng (fail-closed: không máy nào nhận/giữ khoá).
- `kill_switch` (dừng MỌI network, mọi sản phẩm) + `kill_networks` (["GG"] / ["ASA"]: dừng một network).
  Đây là công tắc dừng KHẨN: đọc mỗi lượt, KHÔNG vào mã băm kích hoạt (bật rồi tắt không bắt KICHHOAT lại).
- `watchdog` (giờ hạn của máy canh trên máy dev).
- `approval_people` {super_approvers, always_cc} (people.py): người duyệt MỌI sản phẩm × engine × bậc + người luôn
  được Cc mọi thư autopilot. KHÁC công tắc dừng: khối này PHẢI vào mã băm policy của cả hai engine (approval_people()).

Danh tính máy KHÔNG đi vào bất kỳ mã băm nào: runner_identity() chỉ còn secrets_root (giống nhau trên mọi máy) —
đổi máy giữ khoá không đổi mã băm, không rơi về SHADOW.

Fail-closed: file có mà hỏng / sai kiểu (kể cả khối approval_people / claims sai) → coi như đang DỪNG mọi network và
không máy nào nhận/giữ khoá. File không có (gốc giả của selftest engine) → `load()` trả None, engine giữ khai báo riêng.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

from . import people as _PEOPLE
from .networks import NETWORKS, normalize_network

CORE_CONFIG_REL = ("config", "autopilot_core.json")
_HHMM = __import__("re").compile(r"^([01]\d|2[0-3]):[0-5]\d$")
_REMOTE_RE = __import__("re").compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
_BRANCH_RE = __import__("re").compile(r"^[A-Za-z0-9][A-Za-z0-9._/-]{0,99}$")
RUNNER_KEYS = ("secrets_root", "schedule_tz")
OBSOLETE_RUNNER_KEYS = ("host", "user", "worktree")      # bỏ 14/11/2026 — có trong file cũ thì bỏ qua + nhắc
CLAIMS_DEFAULTS: dict[str, Any] = {"remote": "origin", "branch": "autopilot-claims", "lease_hours": 48.0,
                                   "heartbeat_hours": 6.0, "retries": 5}


@dataclass
class CoreSettings:
    ok: bool                                  # False = file hỏng → mọi network coi như dừng, không máy nào giữ khoá
    errors: list[str] = field(default_factory=list)
    kill_switch: bool = False
    kill_networks: list[str] = field(default_factory=list)
    runner: dict[str, str] = field(default_factory=dict)       # {secrets_root, schedule_tz}
    claims: dict[str, Any] = field(default_factory=lambda: dict(CLAIMS_DEFAULTS))
    watchdog: dict[str, Any] = field(default_factory=dict)
    approval_people: dict[str, list[str]] = field(default_factory=_PEOPLE.empty)   # dạng chuẩn people.normalized
    path: Optional[Path] = None
    warnings: list[str] = field(default_factory=list)          # không chặn (vd khoá runner cũ còn sót)

    def killed(self, network: str) -> tuple[bool, str]:
        """(đang dừng?, lý do) cho một network."""
        if not self.ok:
            return True, "config/autopilot_core.json hỏng (đọc lỗi = dừng): " + "; ".join(self.errors)[:300]
        if self.kill_switch:
            return True, "config/autopilot_core.json: kill_switch đang bật (dừng mọi network)"
        net = normalize_network(network)
        if net in self.kill_networks:
            return True, f"config/autopilot_core.json: kill_networks có {net}"
        return False, ""

    # Bỏ 14/11/2026 (không còn runner cố định): luôn "" — giữ thuộc tính để mã cũ chưa chuyển sang claims không vỡ
    # import; "" nghĩa là không máy nào khớp theo host/user (đường cũ is_runner → False, fail-closed).
    @property
    def runner_host(self) -> str:
        return ""

    @property
    def runner_user(self) -> str:
        return ""


def config_path(root: Path) -> Path:
    return Path(root).joinpath(*CORE_CONFIG_REL)


def validate(raw: Any) -> list[str]:
    errs: list[str] = []
    if not isinstance(raw, dict):
        return ["phải là object JSON"]
    if not isinstance(raw.get("kill_switch"), bool):
        errs.append("kill_switch phải là true/false")
    kn = raw.get("kill_networks", [])
    if not isinstance(kn, list) or any(normalize_network(x) not in NETWORKS for x in kn):
        errs.append(f"kill_networks phải là danh sách con của {sorted(NETWORKS)}")
    r = raw.get("runner")
    if not isinstance(r, dict):
        errs.append("runner phải là object {secrets_root, schedule_tz}")
    else:
        for k in RUNNER_KEYS:
            if not isinstance(r.get(k, ""), str):
                errs.append(f"runner.{k} phải là chuỗi")
        sr = str(r.get("secrets_root") or "")
        if sr and (Path(sr).is_absolute() or ".." in Path(sr).parts):
            errs.append("runner.secrets_root phải là đường dẫn tương đối trong repo (vd .secrets)")
    errs.extend(_validate_claims(raw.get("claims")))
    w = raw.get("watchdog", {})
    if not isinstance(w, dict):
        errs.append("watchdog phải là object")
    else:
        for k in ("daily_deadline", "quality_deadline"):
            v = w.get(k)
            if v is None:
                continue
            t = v.get("time") if isinstance(v, dict) else v
            if not isinstance(t, str) or not _HHMM.match(t):
                errs.append(f"watchdog.{k} phải là giờ HH:MM")
    errs.extend(_PEOPLE.validate(raw.get("approval_people")))
    return errs


def _num(v: Any) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _validate_claims(c: Any) -> list[str]:
    """Khối claims (thiếu = mặc định). Sai kiểu → lỗi (file hỏng → không máy nào nhận/giữ khoá)."""
    if c is None:
        return []
    if not isinstance(c, dict):
        return ["claims phải là object {remote, branch, lease_hours, heartbeat_hours, retries}"]
    errs: list[str] = []
    rm = c.get("remote", CLAIMS_DEFAULTS["remote"])
    if not isinstance(rm, str) or not _REMOTE_RE.match(rm):
        errs.append("claims.remote phải là tên remote git (vd origin)")
    br = c.get("branch", CLAIMS_DEFAULTS["branch"])
    if (not isinstance(br, str) or not _BRANCH_RE.match(br) or ".." in br or br.endswith((".lock", "/", "."))
            or br.lower() in ("main", "master", "head")):
        errs.append("claims.branch phải là tên nhánh riêng hợp lệ (không phải main/master)")
    lease = c.get("lease_hours", CLAIMS_DEFAULTS["lease_hours"])
    hb = c.get("heartbeat_hours", CLAIMS_DEFAULTS["heartbeat_hours"])
    if not _num(lease) or not 1 <= float(lease) <= 24 * 30:
        errs.append("claims.lease_hours phải là số giờ trong [1, 720]")
    if not _num(hb) or float(hb) <= 0 or (_num(lease) and float(hb) >= float(lease)):
        errs.append("claims.heartbeat_hours phải > 0 và < lease_hours")
    rt = c.get("retries", CLAIMS_DEFAULTS["retries"])
    if not isinstance(rt, int) or isinstance(rt, bool) or not 1 <= rt <= 20:
        errs.append("claims.retries phải là số nguyên trong [1, 20]")
    return errs


def _claims_of(c: Any) -> dict[str, Any]:
    c = c if isinstance(c, dict) else {}
    out = dict(CLAIMS_DEFAULTS)
    out.update({k: c[k] for k in CLAIMS_DEFAULTS if k in c})
    out["lease_hours"] = float(out["lease_hours"])
    out["heartbeat_hours"] = float(out["heartbeat_hours"])
    out["retries"] = int(out["retries"])
    return out


def load(root: Path) -> Optional[CoreSettings]:
    """None = không có file (engine giữ khai báo riêng). Có file → CoreSettings (ok=False nếu hỏng)."""
    p = config_path(root)
    if not p.exists():
        return None
    try:
        raw = json.loads(p.read_text(encoding="utf-8-sig"))
    except Exception as e:  # noqa: BLE001 — đọc lỗi = dừng
        return CoreSettings(ok=False, errors=[f"không đọc được: {type(e).__name__}: {e}"], path=p)
    errs = validate(raw)
    if errs:
        return CoreSettings(ok=False, errors=errs, path=p)
    r = raw.get("runner") or {}
    stale = [k for k in OBSOLETE_RUNNER_KEYS if k in r]
    warns = ([f"runner.{'/'.join(stale)} đã bỏ (14/11/2026) — bỏ qua: mọi máy chạy được, quyền chạy = khoá sản phẩm "
              "(scripts/autopilot_core/claims.py); thư mục chạy khai ở .autopilot-runtime/machine.json"]
             if stale else [])
    return CoreSettings(ok=True, kill_switch=bool(raw["kill_switch"]),
                        kill_networks=[normalize_network(x) for x in raw.get("kill_networks", [])],
                        runner={k: str(r.get(k) or "") for k in RUNNER_KEYS},
                        claims=_claims_of(raw.get("claims")),
                        watchdog=dict(raw.get("watchdog") or {}),
                        approval_people=_PEOPLE.normalized(raw.get("approval_people")), path=p, warnings=warns)


def runner_block(root: Path) -> Optional[dict[str, str]]:
    """{secrets_root, schedule_tz, host: "", user: ""}; None = chưa có file chung (gốc giả). host/user luôn rỗng (đã bỏ —
    giữ khoá cho mã cũ: so theo host/user không còn máy nào khớp). Quyền chạy: claims.holds()."""
    s = load(root)
    if s is None:
        return None
    return {**s.runner, "host": "", "user": ""}


RUNNER_IDENTITY_KEYS = ("secrets_root",)


def runner_identity(root: Path) -> Optional[dict[str, str]]:
    """Phần cấu hình runner đi vào mã băm policy: CHỈ secrets_root (giống nhau trên mọi máy). KHÔNG còn host/user/worktree
    — danh tính máy không vào mã băm nào (đổi máy giữ khoá không về SHADOW). None = chưa có file chung (gốc giả).
    File hỏng → chuỗi rỗng (mọi network đã dừng vì file hỏng)."""
    s = load(root)
    if s is None:
        return None
    if not s.ok:
        return {k: "" for k in RUNNER_IDENTITY_KEYS}
    return {k: str(s.runner.get(k) or "") for k in RUNNER_IDENTITY_KEYS}


def claims_config(root: Path) -> dict[str, Any]:
    """Cấu hình sổ khoá: {remote, branch, lease_hours, heartbeat_hours, retries, error}. error khác rỗng = file chung
    hỏng → bên gọi KHÔNG nhận/giữ khoá (fail-closed). Không có file / không khai khối → CLAIMS_DEFAULTS."""
    s = load(root)
    if s is None:
        return {**CLAIMS_DEFAULTS, "error": ""}
    if not s.ok:
        return {**CLAIMS_DEFAULTS, "error": "config/autopilot_core.json hỏng: " + "; ".join(s.errors)[:300]}
    return {**s.claims, "error": ""}


def approval_people(root: Path) -> Optional[dict[str, list[str]]]:
    """Khối approval_people dạng chuẩn (people.normalized) — đi vào mã băm policy của CẢ HAI engine và được engine gộp
    vào người duyệt / Cc. None = chưa có file chung (gốc giả: mã băm như cũ). File hỏng → khối rỗng (không ai được
    duyệt toàn cục; mọi network đã dừng vì file hỏng). File có mà không khai khối → khối rỗng."""
    s = load(root)
    if s is None:
        return None
    if not s.ok:
        return _PEOPLE.empty()
    return {k: list(v) for k, v in s.approval_people.items()}


def network_killed(root: Path, network: str) -> tuple[bool, str]:
    """Công tắc dừng chung cho một network; không có file → (False, '')."""
    s = load(root)
    if s is None:
        return False, ""
    return s.killed(network)


def install_root(root: Path) -> Path:
    """Thư mục làm việc của task trên MÁY NÀY: .autopilot-runtime/machine.json → worktree (nếu khai và tồn tại) — không
    thì chính gốc repo `root` (machine.effective_worktree)."""
    from . import machine as _MACHINE
    return _MACHINE.effective_worktree(Path(root))
