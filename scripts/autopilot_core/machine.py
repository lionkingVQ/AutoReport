#!/usr/bin/env python3
"""machine — cấu hình RIÊNG của một máy (một bản clone) chạy Autopilot: `.autopilot-runtime/machine.json` (gitignore).

Mọi máy đều chạy được hệ thống (không còn một runner cố định). Quyền chạy một (network, sản phẩm) = máy đang GIỮ KHOÁ
trong sổ khoá chung (claims.py); file này chỉ cho biết "máy này là ai":

    {"schema": 1,
     "machine_id": "<UUID>",          sinh MỘT lần ở lần cài đầu, không bao giờ đổi (khoá trong sổ gắn với id này)
     "handle": "<Handle>",            người vận hành máy (config/team-roster.md) — hiện trong sổ khoá + thư từ chối
     "mailbox": "<nhãn>",             hộp thư GỬI + ĐỌC lệnh của máy: token config/gmail-<nhãn>-credentials.json
                                      (tạo bằng `python scripts/gmail_oauth.py --account <nhãn>`); rỗng = lùi về
                                      projects.json (uac_autopilot_mailbox / asa_autopilot_mailbox). "personal" bị cấm.
     "mailbox_address": "<địa chỉ>",  địa chỉ của hộp đó nếu bên cài đã đọc được (không đọc token ở đây)
     "worktree": "",                  luôn rỗng — chế độ chạy ở thư mục khác đã BỎ (15/11/2026, GIT-CLAIMS-5): task chạy
                                      đúng thư mục repo nơi chạy `install --yes` (pull ở đó = tự cập nhật lịch)
     "bind": {"host", "user", "root", "guid"},   DẤU MÁY lúc tạo (SAFETY-3): tên máy, tài khoản máy, thư mục repo,
                                      mã máy của hệ điều hành (băm). Khác hiện tại → file bị CHÉP từ máy/tài khoản/thư mục
                                      khác → coi như CHƯA cài (không giữ khoá nào); `install --yes` sinh machine_id MỚI.
                                      macOS: tên máy = LocalHostName ổn định (runner.host_name — H1), mã máy =
                                      IOPlatformUUID; mã máy hai bên CÓ và KHỚP → bỏ qua lệch tên máy (đổi tên trong
                                      Sharing / Bonjour thêm "-2" không làm mất khoá).
     "created_at", "updated_at"}

Không chứa bí mật (không khoá, không token) — chỉ định danh. File hỏng / machine_id sai dạng / thiếu hoặc lệch dấu máy →
coi như CHƯA cài (machine_config() trả None, machine_problem() nêu lý do): máy không giữ được khoá nào (fail-closed),
`install --yes` tạo lại (mã máy mới). Chép nguyên thư mục repo sang máy khác (laptop mới, VM, OneDrive…) vì vậy KHÔNG
mang theo quyền chạy của máy cũ: khoá trên nhánh claims vẫn ghi máy cũ → máy mới bị từ chối tới khi máy cũ gỡ hoặc
khoá quá hạn (takeover có lý do).

API: machine_config(root) · machine_problem(root) · binding(root) · ensure_machine_config(handle, mailbox, *,
     mailbox_address, root) · machine_id(root) · holder(root) · mailbox_label(root) · mailbox_address(root)
     · effective_worktree(root) (= gốc repo)
Hộp thư HIỆU LỰC của (sản phẩm, network) — nhãn máy, lùi về projects.json — là networks.effective_mailbox (một chỗ).

CLI:
    python scripts/autopilot_core/machine.py show
    python scripts/autopilot_core/machine.py set [--handle H] [--mailbox NHÃN] [--mailbox-address ĐỊA_CHỈ]
    python scripts/autopilot_core/machine.py --selftest
"""
from __future__ import annotations

import getpass
import hashlib
import json
import os
import re
import sys
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from autopilot_core import people as _PEOPLE  # noqa: E402
    from autopilot_core import runner as _RN  # noqa: E402
else:
    from . import people as _PEOPLE
    from . import runner as _RN

REPO = Path(__file__).resolve().parents[2]
RUNTIME_DIR = ".autopilot-runtime"
MACHINE_REL = (RUNTIME_DIR, "machine.json")
SCHEMA = 1
MAILBOX_RE = re.compile(r"^[a-z0-9_-]{1,40}\Z")           # cùng dạng nhãn của scripts/gmail_oauth.py --account
RESERVED_MAILBOX_LABELS = frozenset({"personal"})          # trùng send_email.RESERVED_MAILBOX_LABELS
_UUID_RE = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\Z")
_EMAIL_RE = re.compile(r"^[^@\s<>]+@[^@\s<>]+\.[^@\s<>]+\Z")


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _root(root: Optional[Path]) -> Path:
    return Path(root) if root is not None else REPO


def machine_path(root: Optional[Path] = None) -> Path:
    return _root(root).joinpath(*MACHINE_REL)


def _valid(raw: Any) -> list[str]:
    errs: list[str] = []
    if not isinstance(raw, dict):
        return ["phải là object JSON"]
    if not isinstance(raw.get("machine_id"), str) or not _UUID_RE.match(raw["machine_id"]):
        errs.append("machine_id phải là UUID")
    h = raw.get("handle", "")
    if not isinstance(h, str) or (h and not _PEOPLE.HANDLE_RE.match(h)):
        errs.append("handle sai dạng")
    mb = raw.get("mailbox", "")
    if not isinstance(mb, str) or (mb and (not MAILBOX_RE.match(mb) or mb in RESERVED_MAILBOX_LABELS)):
        errs.append("mailbox sai dạng hoặc là nhãn cấm (personal)")
    for k in ("mailbox_address", "worktree"):
        if not isinstance(raw.get(k, ""), str):
            errs.append(f"{k} phải là chuỗi")
    return errs


WORKTREE_GONE = ("chế độ chạy ở thư mục khác (worktree) đã bỏ — task chạy đúng thư mục repo nơi chạy `install --yes`; "
                 "muốn chạy ở thư mục khác thì chạy `install --yes` TỪ thư mục đó (mã máy riêng)")
_GUID_CACHE: list[str] = []


def _norm_root(root: Optional[Path], platform: Optional[str] = None) -> str:
    """Thư mục repo chuẩn hoá để so dấu máy. Windows: normcase. macOS: APFS mặc định không phân biệt hoa/thường và
    tên có dấu có thể ở dạng NFD → casefold + NFC (resolve() đã gỡ symlink /var → /private/var)."""
    try:
        r = str(Path(_root(root)).resolve())
    except OSError:
        r = str(_root(root))
    if (platform or sys.platform) == "darwin":
        import unicodedata  # noqa: WPS433
        return unicodedata.normalize("NFC", r).casefold()
    return os.path.normcase(r)


_IOREG = "/usr/sbin/ioreg"
_IOREG_UUID = re.compile(r'"IOPlatformUUID"\s*=\s*"([0-9A-Fa-f-]{36})"')


def _read_os_guid(platform: Optional[str] = None, *, runner: Any = None) -> str:
    """Mã máy THÔ do hệ điều hành cấp: Windows MachineGuid (registry), macOS IOPlatformUUID (`ioreg -rd1 -c
    IOPlatformExpertDevice`, trần 10 giây), Linux /etc/machine-id. Chỉ ĐỌC; lỗi → ""."""
    plat = platform or sys.platform
    raw = ""
    try:
        if plat == "win32":
            import winreg  # noqa: WPS433
            flags = winreg.KEY_READ | getattr(winreg, "KEY_WOW64_64KEY", 0)
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Cryptography", 0, flags) as k:
                raw = str(winreg.QueryValueEx(k, "MachineGuid")[0] or "")
        elif plat == "darwin":
            if runner is None:
                import subprocess  # noqa: WPS433

                def runner(argv: list, timeout: float) -> Any:  # noqa: E306
                    return subprocess.run(argv, capture_output=True, timeout=timeout)
            cp = runner([_IOREG, "-rd1", "-c", "IOPlatformExpertDevice"], 10)
            out = getattr(cp, "stdout", b"")
            out = out.decode("utf-8", "replace") if isinstance(out, bytes) else str(out or "")
            m = _IOREG_UUID.search(out) if int(getattr(cp, "returncode", 1)) == 0 else None
            raw = m.group(1) if m else ""
        else:
            for cand in ("/etc/machine-id", "/var/lib/dbus/machine-id"):
                try:
                    raw = Path(cand).read_text(encoding="ascii", errors="ignore").strip()
                except OSError:
                    continue
                if raw:
                    break
    except Exception:  # noqa: BLE001
        raw = ""
    return raw.strip()


def _os_machine_guid() -> str:
    """sha256[:16] của mã máy do hệ điều hành cấp (_read_os_guid) — không đọc được → "" (không so trường này, như
    Windows: tên máy / tài khoản / thư mục repo vẫn so)."""
    if _GUID_CACHE:
        return _GUID_CACHE[0]
    raw = _read_os_guid()
    val = hashlib.sha256(raw.lower().encode("utf-8")).hexdigest()[:16] if raw else ""
    _GUID_CACHE.append(val)
    return val


def binding(root: Optional[Path] = None) -> dict[str, str]:
    """Dấu máy HIỆN TẠI cho thư mục repo `root`: {host, user, root (đường dẫn chuẩn hoá), guid (băm mã máy của hệ điều
    hành, có thể rỗng)}. Ghi vào machine.json lúc tạo; mỗi lần đọc so lại (SAFETY-3)."""
    me = identity()
    return {"host": me["host"], "user": me["user"], "root": _norm_root(root), "guid": _os_machine_guid()}


def _bind_mismatch(stored: Any, root: Optional[Path], *, platform: Optional[str] = None,
                   cur: Optional[dict] = None) -> list[str]:
    """[] = dấu máy khớp; ngược lại danh sách trường lệch (host/user/root/guid) — 'thiếu' khi file không có dấu.
    macOS (H1): mã máy hai bên CÓ và KHỚP → bỏ qua lệch tên máy (đổi tên trong Sharing, Bonjour thêm "-2"); đọc mã máy
    lỗi → vẫn so tên máy như cũ (chiều chặt)."""
    if not isinstance(stored, dict):
        return ["thiếu dấu máy"]
    cur = cur if cur is not None else binding(root)
    sg, cg = str(stored.get("guid") or ""), str(cur.get("guid") or "")
    same_guid = bool(sg) and sg == cg
    bad = []
    for k in ("host", "user"):
        if k == "host" and same_guid and (platform or sys.platform) == "darwin":
            continue
        if str(stored.get(k) or "").casefold() != str(cur[k] or "").casefold():
            bad.append(k)
    if os.path.normcase(str(stored.get("root") or "")) != cur["root"]:
        bad.append("root")
    if sg and cg and sg != cg:
        bad.append("guid")
    return bad


_BIND_TEXT = {"host": "tên máy", "user": "tài khoản máy", "root": "thư mục repo", "guid": "mã máy của hệ điều hành",
              "thiếu dấu máy": "file không có dấu máy (tạo bởi bản cũ)"}


def _read_raw(root: Optional[Path]) -> tuple[Optional[dict], str]:
    p = machine_path(root)
    if not p.exists():
        return None, "missing"
    try:
        raw = json.loads(p.read_text(encoding="utf-8-sig"))
    except Exception:  # noqa: BLE001
        return None, "corrupt"
    if _valid(raw):
        return None, "corrupt"
    return raw, ""


def machine_problem(root: Optional[Path] = None) -> Optional[str]:
    """None = machine.json hợp lệ cho máy + tài khoản + thư mục này; ngược lại lý do (tiếng Việt) máy KHÔNG giữ được
    khoá nào — để engine / preflight in ra."""
    raw, why = _read_raw(root)
    if why == "missing":
        return f"máy chưa cài (chưa có {RUNTIME_DIR}/machine.json) — chạy `run.py --product <MÃ> install --yes`"
    if why == "corrupt":
        return f"{RUNTIME_DIR}/machine.json hỏng — chạy `install --yes` để tạo lại"
    bad = _bind_mismatch((raw or {}).get("bind"), root)
    if bad:
        return ("P1: .autopilot-runtime/machine.json bị CHÉP từ nơi khác (lệch " + ", ".join(_BIND_TEXT.get(b, b)
                for b in bad) + ") — máy này KHÔNG dùng mã máy của nơi kia (không giữ khoá, không ghi). Cài cho máy "
                "này: `run.py --product <MÃ> install --yes` (sinh mã máy mới; khoá của máy cũ phải được gỡ ở máy cũ "
                "hoặc chờ quá hạn rồi --takeover --reason)")
    return None


def machine_config(root: Optional[Path] = None) -> Optional[dict[str, Any]]:
    """machine.json đã kiểm dạng + KHỚP dấu máy (bản sao) — None = chưa cài, file hỏng, hoặc file bị chép từ máy /
    tài khoản / thư mục khác (machine_problem nêu lý do): máy không giữ được khoá nào."""
    raw, why = _read_raw(root)
    if raw is None or why:
        return None
    if _bind_mismatch(raw.get("bind"), root):
        return None
    out = {"schema": SCHEMA, "machine_id": raw["machine_id"], "handle": str(raw.get("handle") or ""),
           "mailbox": str(raw.get("mailbox") or ""), "mailbox_address": str(raw.get("mailbox_address") or ""),
           "worktree": "", "created_at": str(raw.get("created_at") or ""),
           "updated_at": str(raw.get("updated_at") or ""), "bind": dict(raw.get("bind") or {})}
    return out


def _write_atomic(p: Path, data: dict) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=p.name + ".", suffix=".tmp", dir=str(p.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        os.replace(tmp, p)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def ensure_machine_config(handle: Optional[str] = None, mailbox: Optional[str] = None, *,
                          mailbox_address: Optional[str] = None, worktree: Optional[str] = None,
                          root: Optional[Path] = None) -> dict[str, Any]:
    """Tạo machine.json nếu chưa có (machine_id UUID mới) và cập nhật các trường được truyền (None = giữ nguyên;
    chuỗi rỗng = xoá trường). Sai dạng → ValueError (không ghi gì). Trả bản đã ghi.

    Đổi nhãn hộp thư mà không truyền địa chỉ → xoá địa chỉ cũ (địa chỉ cũ thuộc hộp khác).
    File bị CHÉP từ máy / tài khoản / thư mục khác (lệch dấu máy) → sinh machine_id MỚI + dấu máy hiện tại (giữ handle /
    hộp thư như sở thích của người dùng, KHÔNG giữ danh tính). `worktree` khác rỗng → ValueError (đã bỏ, GIT-CLAIMS-5)."""
    if worktree is not None and str(worktree).strip():
        raise ValueError(WORKTREE_GONE)
    cur = machine_config(root)
    if cur:
        data: dict[str, Any] = dict(cur)
    else:
        data = {"schema": SCHEMA, "machine_id": str(uuid.uuid4()), "handle": "", "mailbox": "", "mailbox_address": "",
                "worktree": "", "created_at": _now_iso(), "updated_at": ""}
        old, why = _read_raw(root)
        if old is not None and not why:          # file chép từ nơi khác: giữ sở thích, KHÔNG giữ mã máy
            data.update({"handle": str(old.get("handle") or ""), "mailbox": str(old.get("mailbox") or ""),
                         "mailbox_address": str(old.get("mailbox_address") or ""),
                         "copied_from": str(old.get("machine_id") or "")})
    data["bind"] = binding(root)
    if handle is not None:
        h = str(handle).strip()
        if h and not _PEOPLE.HANDLE_RE.match(h):
            raise ValueError(f"handle `{h}` sai dạng (vd LuongTD — đúng như config/team-roster.md)")
        data["handle"] = h
    if mailbox is not None:
        mb = str(mailbox).strip().lower()
        if mb in RESERVED_MAILBOX_LABELS:
            raise ValueError(f"nhãn `{mb}` là token CÁ NHÂN — không dùng làm hộp thư của máy chạy Autopilot")
        if mb and not MAILBOX_RE.match(mb):
            raise ValueError(f"nhãn hộp thư `{mb}` sai dạng (chỉ a-z, 0-9, _ và -; tối đa 40 ký tự)")
        if mb != data.get("mailbox") and mailbox_address is None:
            data["mailbox_address"] = ""
        data["mailbox"] = mb
    if mailbox_address is not None:
        addr = str(mailbox_address).strip().lower()
        if addr and not _EMAIL_RE.match(addr):
            raise ValueError(f"địa chỉ hộp thư `{addr}` sai dạng")
        data["mailbox_address"] = addr
    data["worktree"] = ""
    data["schema"] = SCHEMA
    data["updated_at"] = _now_iso()
    _write_atomic(machine_path(root), data)
    return dict(data)


def machine_id(root: Optional[Path] = None) -> str:
    cfg = machine_config(root)
    return cfg["machine_id"] if cfg else ""


def identity() -> dict[str, str]:
    """{"host", "user"} của tiến trình hiện tại (HIỂN THỊ + dấu máy + so khoá bị chép — claims._identity_clash). host =
    runner.host_name(): tên ỔN ĐỊNH (macOS: LocalHostName, không đổi theo DHCP/VPN/Bonjour — H1)."""
    try:
        host = _RN.host_name() or ""
    except Exception:  # noqa: BLE001
        host = ""
    try:
        user = getpass.getuser() or ""
    except Exception:  # noqa: BLE001
        user = ""
    return {"host": host, "user": user}


def holder(root: Optional[Path] = None) -> dict[str, str]:
    """Danh tính ghi vào file khoá: {host, user, machine_id, handle}. machine_id rỗng = máy chưa cài."""
    cfg = machine_config(root) or {}
    me = identity()
    return {"host": me["host"], "user": me["user"], "machine_id": str(cfg.get("machine_id") or ""),
            "handle": str(cfg.get("handle") or "")}


def mailbox_label(root: Optional[Path] = None) -> str:
    cfg = machine_config(root) or {}
    return str(cfg.get("mailbox") or "")


def mailbox_address(root: Optional[Path] = None) -> str:
    """Địa chỉ hộp thư của máy nếu đã ghi (chỉ đúng khi nhãn hiệu lực là nhãn của máy)."""
    cfg = machine_config(root) or {}
    return str(cfg.get("mailbox_address") or "")


def effective_worktree(root: Optional[Path] = None) -> Path:
    """Thư mục task Task Scheduler chạy = CHÍNH gốc repo nơi chạy install (GIT-CLAIMS-5: bỏ chế độ worktree khác gốc —
    installed.json, hook tự cập nhật sau pull, sổ máy, bản nhập bàn giao đều ở một chỗ). Trường `worktree` cũ trong
    machine.json bị bỏ qua."""
    return _root(root)


# ----------------------------------------------------------------------------------------------- CLI
def _print_cfg(cfg: Optional[dict], root: Path) -> None:
    if not cfg:
        prob = machine_problem(root)
        if prob and "CHÉP" in prob:
            print(prob)
            return
        print(f"Máy này CHƯA cài Autopilot (chưa có {machine_path(root)}).")
        print(f"Cài: {_RN.py_cmd()} scripts/<uac_autopilot|asa_autopilot>/run.py --product <MÃ> install --yes "
              "--handle <Handle> --mailbox <nhãn>")
        return
    me = identity()
    print(f"Máy: {me['host']} · tài khoản máy: {me['user']}")
    print(f"  machine_id : {cfg['machine_id']}")
    print(f"  người chạy : {cfg['handle'] or '(chưa khai — thêm --handle)'}")
    print(f"  hộp thư    : {cfg['mailbox'] or '(chưa chọn — dùng hộp khai ở config/projects.json)'}"
          + (f" <{cfg['mailbox_address']}>" if cfg.get("mailbox_address") else ""))
    print(f"  thư mục chạy: {root}")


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
        root = Path(tmp) / "repo"
        root.mkdir()
        check("chưa có machine.json → None, machine_id rỗng", machine_config(root) is None and machine_id(root) == "")
        a = ensure_machine_config("ZzAlpha", "zz-bot", root=root)
        check("tạo lần đầu: UUID + handle + mailbox", _UUID_RE.match(a["machine_id"]) and a["handle"] == "ZzAlpha"
              and a["mailbox"] == "zz-bot", str(a))
        b = ensure_machine_config(root=root)
        check("gọi lại không đổi machine_id", b["machine_id"] == a["machine_id"] and b["handle"] == "ZzAlpha")
        c = ensure_machine_config(mailbox="ZZ-Other", mailbox_address="Bot@Example.test", root=root)
        check("đổi hộp thư (chuẩn hoá chữ thường) + địa chỉ", c["mailbox"] == "zz-other"
              and c["mailbox_address"] == "bot@example.test" and c["machine_id"] == a["machine_id"])
        d = ensure_machine_config(mailbox="zz-third", root=root)
        check("đổi nhãn mà không truyền địa chỉ → xoá địa chỉ cũ", d["mailbox_address"] == "")
        for kw, why in (({"mailbox": "personal"}, "nhãn personal"), ({"mailbox": "a b"}, "nhãn sai dạng"),
                        ({"handle": "1bad"}, "handle sai"), ({"worktree": "rel/path"}, "worktree tương đối"),
                        ({"mailbox_address": "x"}, "địa chỉ sai")):
            try:
                ensure_machine_config(root=root, **kw)
                check(f"từ chối {why}", False)
            except ValueError:
                check(f"từ chối {why}", machine_config(root)["mailbox"] == "zz-third")
        h = holder(root)
        check("holder: host/user/machine_id/handle", set(h) == {"host", "user", "machine_id", "handle"}
              and h["machine_id"] == a["machine_id"] and h["handle"] == "ZzAlpha")
        check("mailbox_label / mailbox_address", mailbox_label(root) == "zz-third" and mailbox_address(root) == "")
        ensure_machine_config(mailbox="", root=root)
        check("xoá nhãn hộp thư (chuỗi rỗng) → máy lùi về projects.json (networks.effective_mailbox)",
              mailbox_label(root) == "")
        check("effective_worktree: luôn là gốc repo", effective_worktree(root) == root)
        wt = Path(tmp) / "wt"
        (wt / ".git").mkdir(parents=True)
        try:
            ensure_machine_config(worktree=str(wt), root=root)
            check("GIT-CLAIMS-5: --worktree khác rỗng → từ chối (đã bỏ)", False)
        except ValueError as e:
            check("GIT-CLAIMS-5: --worktree khác rỗng → từ chối (đã bỏ)", "worktree" in str(e)
                  and not machine_path(wt).exists() and effective_worktree(root) == root)
        raw_wt = json.loads(machine_path(root).read_text(encoding="utf-8"))
        raw_wt["worktree"] = str(wt)
        machine_path(root).write_text(json.dumps(raw_wt), encoding="utf-8")
        check("GIT-CLAIMS-5: trường worktree cũ trong file bị bỏ qua (task chạy ở gốc repo)",
              effective_worktree(root) == root and machine_id(root) == a["machine_id"])
        # ---- SAFETY-3: dấu máy — file bị CHÉP sang thư mục / máy / tài khoản khác không mang mã máy theo
        cfg_a = machine_config(root) or {}
        b_ = binding(root)
        check("SAFETY-3: machine.json ghi dấu máy (host, user, thư mục repo)", cfg_a.get("bind", {}).get("root")
              == b_["root"] and cfg_a["bind"].get("host") == b_["host"] and cfg_a["bind"].get("user") == b_["user"])
        other = Path(tmp) / "repo-chep"
        other.mkdir()
        machine_path(other).parent.mkdir(parents=True)
        machine_path(other).write_bytes(machine_path(root).read_bytes())
        check("SAFETY-3: chép machine.json sang thư mục khác → coi như CHƯA cài (None, machine_id rỗng)",
              machine_config(other) is None and machine_id(other) == "")
        prob = machine_problem(other) or ""
        check("SAFETY-3: machine_problem nêu P1 'bị CHÉP' + lệch thư mục repo + lệnh install",
              "CHÉP" in prob and "thư mục repo" in prob and "install --yes" in prob, prob)
        n_ = ensure_machine_config(root=other)
        check("SAFETY-3: install ở nơi bị chép → mã máy MỚI (giữ handle/hộp thư), dấu máy của nơi mới",
              n_["machine_id"] != a["machine_id"] and n_["handle"] == "ZzAlpha"
              and n_.get("copied_from") == a["machine_id"] and machine_id(other) == n_["machine_id"]
              and machine_id(root) == a["machine_id"])
        for fld, val in (("host", "MAY-KHAC-ZZ"), ("user", "nguoi-khac-zz")):
            raw_t = json.loads(machine_path(root).read_text(encoding="utf-8"))
            raw_t["bind"][fld] = val
            machine_path(other).write_text(json.dumps({**raw_t, "bind": {**raw_t["bind"],
                                                                         "root": binding(other)["root"]}}),
                                           encoding="utf-8")
            check(f"SAFETY-3: lệch {fld} (chép sang máy / tài khoản khác) → None",
                  machine_config(other) is None and "CHÉP" in (machine_problem(other) or ""))
        raw_l = json.loads(machine_path(root).read_text(encoding="utf-8"))
        raw_l.pop("bind", None)
        machine_path(other).write_text(json.dumps(raw_l), encoding="utf-8")
        check("SAFETY-3: file không có dấu máy → None (fail-closed)", machine_config(other) is None)
        check("SAFETY-3: thư mục chưa cài → machine_problem 'chưa cài'",
              "chưa cài" in (machine_problem(Path(tmp) / "khong-co-repo") or ""))
        machine_path(root).write_text("{hỏng", encoding="utf-8")
        check("file hỏng → coi như chưa cài (fail-closed)", machine_config(root) is None and machine_id(root) == "")
        e = ensure_machine_config("ZzBeta", root=root)
        check("file hỏng → cài lại tạo id mới", e["machine_id"] != a["machine_id"] and e["handle"] == "ZzBeta")
        raw = json.loads(machine_path(root).read_text(encoding="utf-8"))
        check("machine.json không chứa bí mật (chỉ các trường định danh + dấu máy)",
              set(raw) <= {"schema", "machine_id", "handle", "mailbox", "mailbox_address", "worktree", "created_at",
                           "updated_at", "bind", "copied_from"}
              and set(raw.get("bind") or {}) <= {"host", "user", "root", "guid"}, str(sorted(raw)))
        # ---- macOS (M-d · H1): mã máy IOPlatformUUID, tên máy ổn định, lệch tên máy khi mã máy khớp
        import subprocess as _sp

        def fake(rc: int, out: str, calls: Optional[list] = None) -> Any:
            def run(argv: list, timeout: float) -> Any:
                if calls is not None:
                    calls.append(list(argv))
                return _sp.CompletedProcess(argv, rc, out.encode("utf-8"), b"")
            return run
        io_calls: list = []
        uid = "4C4C4544-0042-3510-8051-B7C04F4A4E32"
        ioreg = ('+-o J314sAP  <class IOPlatformExpertDevice, id 0x100000214, registered>\n    {\n'
                 f'      "IOPlatformSerialNumber" = "XXXX"\n      "IOPlatformUUID" = "{uid}"\n    }}\n')
        check("macOS: mã máy = IOPlatformUUID đọc bằng /usr/sbin/ioreg -rd1 -c IOPlatformExpertDevice",
              _read_os_guid("darwin", runner=fake(0, ioreg, io_calls)) == uid
              and io_calls == [["/usr/sbin/ioreg", "-rd1", "-c", "IOPlatformExpertDevice"]], str(io_calls))
        check("macOS: ioreg lỗi / không có UUID → \"\" (không so mã máy — như Windows đọc lỗi)",
              _read_os_guid("darwin", runner=fake(1, "")) == "" and _read_os_guid("darwin", runner=fake(0, "{}")) == "")

        def boom(argv: list, timeout: float) -> Any:
            raise FileNotFoundError(argv[0])
        check("macOS: không có ioreg (máy khác) → \"\" (không ném)", _read_os_guid("darwin", runner=boom) == "")
        check("H1 macOS: tên máy = scutil LocalHostName, bỏ đuôi Bonjour -<số>",
              _RN.host_name("darwin", runner=fake(0, "Luongs-MacBook-Pro-2\n")) == "Luongs-MacBook-Pro"
              and _RN.host_name("darwin", runner=fake(0, "may-mac\n")) == "may-mac")
        check("H1 macOS: scutil lỗi → gethostname bỏ miền (.local / miền DHCP) + đuôi -<số>",
              _RN._mac_short("Luongs-MacBook-Pro-3.local") == "Luongs-MacBook-Pro"
              and _RN._mac_short("dhcp-10-1-2-3.corp.example") == "dhcp-10-1-2"
              and bool(_RN.host_name("darwin", runner=fake(1, ""))) == bool(_RN._mac_short(__import__("socket")
                                                                                          .gethostname())))
        st = {"host": "Mac-Cu", "user": "u", "root": "r", "guid": "g1"}
        cu = {"host": "Mac-Moi", "user": "u", "root": "r", "guid": "g1"}
        check("H1 macOS: mã máy hai bên CÓ và KHỚP → lệch tên máy KHÔNG coi là chép (đổi tên / Bonjour)",
              _bind_mismatch(st, None, platform="darwin", cur=cu) == [])
        check("H1 Windows giữ nguyên: lệch tên máy → chép (dù mã máy khớp)",
              _bind_mismatch(st, None, platform="win32", cur=cu) == ["host"])
        check("H1 macOS: mã máy KHÁC → vẫn là chép (host + guid)",
              _bind_mismatch(st, None, platform="darwin", cur={**cu, "guid": "g2"}) == ["host", "guid"])
        check("H1 macOS: đọc mã máy lỗi (rỗng) → so tên máy như cũ (chiều chặt)",
              _bind_mismatch(st, None, platform="darwin", cur={**cu, "guid": ""}) == ["host"])
        check("H1 macOS: lệch tài khoản vẫn là chép dù mã máy khớp",
              _bind_mismatch(st, None, platform="darwin", cur={**cu, "host": "Mac-Cu", "user": "khac"}) == ["user"])
        import unicodedata as _ud
        nfd = Path(tmp) / _ud.normalize("NFD", "Repo Đường")
        nfc = Path(tmp) / _ud.normalize("NFC", "repo đường")
        check("macOS: thư mục repo so không phân biệt hoa/thường + NFC/NFD (APFS)",
              _norm_root(nfd, "darwin") == _norm_root(nfc, "darwin"))
    gi = (REPO / ".gitignore").read_text(encoding="utf-8")
    check(".autopilot-runtime/ nằm trong .gitignore (machine.json không vào git)", ".autopilot-runtime/" in gi)
    total = ok + len(bad)
    print(f"[machine] selftest: {ok}/{total} " + ("ĐẠT" if not bad else "— ĐỎ"))
    return 0 if not bad else 1


def main(argv: Optional[list[str]] = None) -> int:
    import argparse
    if sys.platform == "win32":
        for s in (sys.stdout, sys.stderr):
            try:
                s.reconfigure(encoding="utf-8")
            except Exception:  # noqa: BLE001
                pass
    ap = argparse.ArgumentParser(description="Cấu hình riêng của máy chạy Autopilot (.autopilot-runtime/machine.json)")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("cmd", nargs="?", choices=("show", "set"), default="show")
    ap.add_argument("--handle")
    ap.add_argument("--mailbox")
    ap.add_argument("--mailbox-address")
    ap.add_argument("--worktree", help=argparse.SUPPRESS)
    ap.add_argument("--root", help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    root = Path(a.root) if a.root else REPO
    if a.cmd == "set":
        try:
            cfg = ensure_machine_config(a.handle, a.mailbox, mailbox_address=a.mailbox_address, worktree=a.worktree,
                                        root=root)
        except ValueError as e:
            print(f"Không ghi được: {e}", file=sys.stderr)
            return 2
        print("Đã ghi cấu hình máy.")
        _print_cfg(cfg, root)
        return 0
    _print_cfg(machine_config(root), root)
    return 0


if __name__ == "__main__":
    sys.exit(main())
