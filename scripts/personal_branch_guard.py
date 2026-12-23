#!/usr/bin/env python3
"""Cổng NHÁNH CÁ NHÂN — commit và push của mỗi người luôn đi về nhánh mang tên người đó.

Nhánh cá nhân suy từ SESSION IDENTITY (hỏi đầu phiên, `scripts/session_identity.py` ghi lại):
`LuongTD` → `luongtd`. Luật + ngoại lệ ở `config/branch_policy.json`.

BA LỚP, CÙNG MỘT LUẬT
1. Hook Claude Code (PreToolUse · Bash|PowerShell, chạy trong chuỗi `hook_dispatch.py bash`). Lệnh được tách
   bằng `git_command_parse.py` nên thấy cả `git -C <dir>`, `a;git push`, `env X=1 git push`, `bash -c '…'`:
   · `git commit` / `git push` mà phiên CHƯA khai identity → CHẶN, kèm cách khai.
   · `git commit --no-verify` / `-n` / `-c core.hooksPath=…` / `git config core.hooksPath <khác>` → CHẶN: tắt hook
     git là tắt luôn các cổng ở tầng git (nhánh, memory, dấu hook, quét bí mật, nhất quán).
   · `git commit` khi đang đứng nhánh khác (vd `main`) → TỰ chuyển sang nhánh cá nhân (tạo mới từ HEAD nếu chưa
     có; không động tới nhánh cũ) rồi cho commit đi tiếp. Thay đổi đang dở đi theo. Nhánh cá nhân đã có mà LỆCH
     với HEAD thì CHẶN (chuyển sẽ lặng lẽ lùi cây làm việc về nội dung cũ) — kèm cách gộp.
   · `git push` có đích là nhánh được bảo vệ (`main`) → CHẶN, TRỪ người duy trì (`protected_branch_maintainers` trong
     `config/branch_policy.json`); đích là nhánh cá nhân CỦA NGƯỜI KHÁC → CHẶN với mọi người. `HEAD` được hiểu là
     nhánh SAU khi tự chuyển (`git commit … && git push origin HEAD` đúng nghĩa).
   · `git merge <nhánh khác>` khi đang đứng trên nhánh được bảo vệ → CHẶN, trừ người duy trì (cập nhật từ chính
     `origin/main` thì ai cũng được). Commit vẫn luôn về nhánh cá nhân — người duy trì cũng chỉ GỘP vào `main`.
   · `git push` mà nhánh cá nhân trên remote đã lệch → tự nhập remote vào nếu không xung đột; xung đột thì
     CHẶN kèm danh sách file, KHÔNG tự chọn bên thắng. Push ép (`-f`, `+refspec`) thì không nhập.
2. `.githooks/pre-commit` (`--git-pre-commit`): commit gõ tay ngoài Claude mà đang đứng nhánh khác nhánh cá nhân
   → từ chối, nói rõ lệnh chuyển nhánh. Chưa biết identity thì chỉ nhắc (không chặn).
3. `.githooks/pre-push` (`--git-pre-push`): từ chối mọi ref đích là nhánh được bảo vệ (trừ người duy trì) / nhánh
   người khác; `.githooks/pre-merge-commit` (`--git-pre-merge-commit`): từ chối merge vào nhánh được bảo vệ của
   người không phải người duy trì.

NHÁNH TRẠNG THÁI MÁY (`machine_state_branches`, mặc định `autopilot-claims` — sổ khoá Autopilot nhiều máy, chỉ
`scripts/autopilot_core/claims.py` ghi bằng plumbing): pre-push CHỈ cho push tiến thẳng, KHÔNG xoá nhánh, không commit
gộp, và mọi file đổi nằm trong `claims/**`, `mirror/**` hoặc `stops/**` (README.md ở gốc nhánh: chỉ khi tạo nhánh), với
TÊN AN TOÀN (không dấu gạch ngược, .., :, ký tự điều khiển, tên thiết bị Windows, .git — cùng luật claims.safe_rel; GIT-CLAIMS-3:
máy nhận bản sao không bị ghi ra ngoài thư mục đích). Không đòi
identity (máy chạy lịch có thể chưa khai). Hook Claude Code KHÔNG tự chuyển nhánh làm việc / tự nhập remote khi lệnh
push chỉ nhắm nhánh này (chỉ nhắc dùng claims.py). Message commit vẫn qua lint ở pre-push.

MÃ THOÁT của chế độ git: 0 = qua · 3 = CHẶN (hook git chỉ tôn trọng mã này) · mã khác = cổng hỏng → hook git bỏ
qua cổng, KHÔNG khoá commit/push của cả repo vì một lỗi hạ tầng.

QUYỀN VÀO `main`: chỉ người trong `protected_branch_maintainers` (handle trong config/team-roster.md). Không có biến môi
trường hay cờ lách — người khác đưa việc vào `main` bằng pull request từ nhánh cá nhân rồi nhờ người duy trì gộp.
Đây là cổng phía MÁY (hook không ép được người cố tình tắt hook ngoài Claude): ép thật sự ở GitHub cần luật bảo
vệ nhánh `main` (chỉ cho người duy trì đẩy).

FAIL-OPEN: không phải repo của dự án (không có `config/team-roster.md`) / lỗi hạ tầng / không tách được lệnh
→ cho qua (git hook vẫn canh). Chỉ các trường hợp chủ đích mới chặn: chưa khai identity, tắt hook git, đích push sai.

Dùng:
    python scripts/personal_branch_guard.py --selftest
    python scripts/personal_branch_guard.py --ensure              # chuyển về nhánh cá nhân bằng tay
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

BLOCK = 3  # mã thoát "CHẶN" của chế độ git

try:  # cổng hỏng (thiếu/sai file phụ) không được khoá cả repo
    import git_command_parse as gcp
    import session_identity as sid
    from hook_gate import deny_payload
    _IMPORT_ERROR: Exception | None = None
except Exception as _exc:  # pragma: no cover
    gcp = sid = deny_payload = None  # type: ignore
    _IMPORT_ERROR = _exc

if sys.platform == "win32":
    for _s in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

PUSH_OPTS_WITH_VALUE = {"-o", "--push-option", "--receive-pack", "--exec", "--repo"}
DEFAULT_POLICY = {
    "remote": "origin",
    "protected_branches": ["main", "master"],
    "protected_branch_maintainers": [],
    "free_branches": [],
    "block_foreign_personal_branches": True,
    "machine_state_branches": ["autopilot-claims"],
}
ZERO_SHA = "0" * 40
MACHINE_STATE_PREFIXES = ("claims/", "mirror/", "stops/")   # = autopilot_core/claims.py ALLOWED_PREFIXES
MACHINE_STATE_ROOT_FILES = ("README.md",)          # chỉ lúc TẠO nhánh (commit gốc của claims.py)
NO_BYPASS_MSG = (
    "⛔ Không tắt hook git (`--no-verify`, `-n`, `-c core.hooksPath=…`, `git config core.hooksPath <khác>`): "
    "các cổng nhánh cá nhân, memory, quét bí mật và kiểm nhất quán chạy ở đó. Bị cổng chặn thì sửa nguyên nhân, không vòng qua.")


# ── git ─────────────────────────────────────────────────────────────────────────────────────

def git(root: Path, *args: str, timeout: int = 15, err: bool = False) -> tuple[int, str]:
    return sid._git(root, *args, timeout=timeout, err=err)


_TOP_CACHE: dict[str, Path | None] = {}


def toplevel(path: Path | None) -> Path | None:
    if path is None:
        return None
    key = str(path)
    if key not in _TOP_CACHE:
        probe = path
        while not probe.exists() and probe != probe.parent:
            probe = probe.parent
        rc, out = sid._git(probe, "rev-parse", "--show-toplevel")
        _TOP_CACHE[key] = Path(out).resolve() if rc == 0 and out else None
    return _TOP_CACHE[key]


def policy_of(root: Path) -> dict:
    pol = dict(DEFAULT_POLICY)
    pol.update(sid.load_policy(root))
    return pol


def current_branch(root: Path) -> str | None:
    rc, out = git(root, "symbolic-ref", "--short", "-q", "HEAD")
    return out if rc == 0 and out else None


def git_dir(root: Path) -> Path:
    rc, out = git(root, "rev-parse", "--git-dir")
    d = Path(out) if rc == 0 and out else Path(".git")
    return d if d.is_absolute() else root / d


def op_in_progress(root: Path) -> bool:
    d = git_dir(root)
    return any((d / n).exists() for n in
               ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge", "rebase-apply", "BISECT_LOG"))


def ref_exists(root: Path, ref: str) -> bool:
    return git(root, "show-ref", "--verify", "--quiet", ref)[0] == 0


def is_ancestor(root: Path, a: str, b: str) -> bool:
    return git(root, "merge-base", "--is-ancestor", a, b)[0] == 0


def has_staged_changes(root: Path) -> bool:
    return git(root, "diff", "--cached", "--quiet")[0] == 1


def ensure_upstream_cfg(root: Path, branch: str, remote: str) -> None:
    """Để `git push` trần đi đúng nhánh cá nhân.

    · Remote ĐÃ có nhánh cùng tên → upstream = `<remote>/<cùng tên>` (sửa luôn upstream sai, vd trỏ vào main).
    · Remote CHƯA có → không đặt upstream giả (sẽ làm `git pull` báo lỗi); bật `push.autoSetupRemote` để lần push
      đầu tự tạo nhánh + đặt upstream (git ≥ 2.37; bản cũ hơn sẽ in đúng lệnh `git push -u` cần dùng).
    """
    want = f"refs/heads/{branch}"
    have_remote = git(root, "config", "--get", f"branch.{branch}.remote")[1]
    have_merge = git(root, "config", "--get", f"branch.{branch}.merge")[1]
    if have_merge:
        return                       # người dùng/git đã đặt upstream — KHÔNG đè (lệch thì chỉ nhắc, xem upstream_hint)
    if ref_exists(root, f"refs/remotes/{remote}/{branch}"):
        git(root, "config", f"branch.{branch}.remote", remote)
        git(root, "config", f"branch.{branch}.merge", want)
    elif not git(root, "config", "--get", "push.autoSetupRemote")[1]:
        git(root, "config", "push.autoSetupRemote", "true")        # chỉ khi CHƯA đặt ở tầng nào; không đè `false`


def upstream_hint(root: Path, branch: str) -> str:
    """Upstream của nhánh cá nhân trỏ sang nhánh khác → `git push` trần sẽ báo lỗi."""
    have = git(root, "config", "--get", f"branch.{branch}.merge")[1]
    if have and have != f"refs/heads/{branch}":
        return (f"Upstream của `{branch}` đang là `{have.replace('refs/heads/', '')}` (do bạn/git đặt) nên `git push` trần "
                f"sẽ báo lỗi — dùng `git push origin HEAD`.")
    return ""


def _retry_on_lock(fn):
    """Chạy `fn() -> (rc, out)`; nếu git báo khoá (nhiều tiến trình cùng thao tác) thì thử lại vài lần."""
    for attempt in range(4):
        rc, out = fn()
        if rc == 0 or not re.search(r"unable to create|\.lock|file exists", out, re.IGNORECASE) or attempt == 3:
            return rc, out
        time.sleep(0.15 * (attempt + 1))
    return rc, out


# ── chuyển về nhánh cá nhân ─────────────────────────────────────────────────────────────────

def ensure_on_personal(root: Path, branch: str, pol: dict) -> tuple[str, str]:
    """→ (status, message). status: ok | switched | skip | deny."""
    remote = pol["remote"]
    if op_in_progress(root):
        return "skip", ""
    cur = current_branch(root)
    if cur is None:
        return "skip", ""
    if cur == branch:
        ensure_upstream_cfg(root, branch, remote)
        return "ok", ""
    if cur in (pol.get("free_branches") or []):
        return "skip", ""

    def _switch(create: bool) -> tuple[int, str]:
        def run() -> tuple[int, str]:
            rc, out = git(root, "switch", *(["-c"] if create else []), branch, err=True)
            if rc != 0 and "not a git command" in out.lower():   # git < 2.23
                rc, out = git(root, "checkout", *(["-b"] if create else []), branch, err=True)
            return rc, out
        return _retry_on_lock(run)

    def _already_there() -> bool:   # hai phiên cùng chuyển một lúc: bên kia đã làm xong
        return current_branch(root) == branch

    exists = ref_exists(root, f"refs/heads/{branch}")
    if not exists:
        rc, out = _switch(True)
        if rc != 0 and not _already_there():
            return "deny", f"⛔ Không tạo được nhánh cá nhân `{branch}`:\n{out[:600]}"
        ensure_upstream_cfg(root, branch, remote)
        return "switched", (f"Đang ở `{cur}` → đã chuyển sang nhánh cá nhân `{branch}` "
                            f"(tạo mới từ vị trí hiện tại; `{cur}` giữ nguyên). Thay đổi đang dở đi theo.")

    if is_ancestor(root, branch, "HEAD"):
        # nhánh cá nhân đứng sau/bằng HEAD → kéo nó lên HEAD (tiến thẳng, không mất gì) rồi chuyển
        rc, out = _retry_on_lock(lambda: git(root, "branch", "-f", branch, "HEAD", err=True))
        if rc != 0 and not _already_there():
            hint = (f"\nNhánh `{branch}` đang được mở ở một thư mục làm việc khác (worktree): dùng thư mục đó, "
                    f"hoặc `git worktree remove <thư-mục>` rồi chạy lại.") if "worktree" in out.lower() else ""
            return "deny", f"⛔ Không đưa nhánh `{branch}` lên vị trí hiện tại:\n{out[:600]}{hint}"
    elif not is_ancestor(root, "HEAD", branch):
        return "deny", (
            f"⛔ Nhánh cá nhân `{branch}` và `{cur}` đã LỆCH nhau (mỗi bên có commit bên kia chưa có). Chuyển thẳng sẽ "
            f"lặng lẽ đưa cây làm việc về nội dung cũ của `{branch}`.\n"
            f"Gộp một lần rồi chạy lại lệnh vừa bị chặn: commit hoặc `git stash` phần đang dở → "
            f"`git switch {branch}` → `git merge {cur}` (giải xung đột nếu có) → `git stash pop` nếu đã stash.")
    rc, out = _switch(False)
    if rc != 0 and not _already_there():
        hint = (f"\nNhánh `{branch}` đang được mở ở một thư mục làm việc khác (worktree): dùng thư mục đó, "
                f"hoặc `git worktree remove <thư-mục>` rồi chạy lại.") if "worktree" in out.lower() else \
               f"\nThường do thay đổi đang dở chạm file khác nhau giữa `{cur}` và `{branch}`: commit hoặc `git stash` rồi chạy lại."
        return "deny", f"⛔ Không chuyển được sang nhánh cá nhân `{branch}`:\n{out[:600]}{hint}"
    ensure_upstream_cfg(root, branch, remote)
    return "switched", f"Đang ở `{cur}` → đã chuyển sang nhánh cá nhân `{branch}`."


def reconcile_remote(root: Path, branch: str, pol: dict) -> tuple[str, str]:
    """Trước khi push: nếu nhánh cá nhân trên remote đã lệch với local thì nhập vào (nếu sạch)."""
    remote = pol["remote"]
    rc, _ = git(root, "fetch", remote, branch, timeout=25)
    ref = f"refs/remotes/{remote}/{branch}"
    if rc != 0 or not ref_exists(root, ref):
        return "ok", ""      # không với được remote / nhánh chưa có trên remote → push tạo mới
    if is_ancestor(root, ref, "HEAD") or is_ancestor(root, "HEAD", ref):
        return "ok", ""      # tiến thẳng, hoặc đang đứng sau (cổng pull-trước-push lo)
    if has_staged_changes(root):
        return "ok", ""      # đang có thay đổi đã stage → không merge được; để git push báo non-fast-forward
    rc, out = git(root, "merge-tree", "--write-tree", "--name-only", "HEAD", ref)
    if rc == 1:
        files = []
        for ln in out.splitlines()[1:]:
            if not ln.strip():
                break
            files.append(ln.strip())
        _, only_remote = git(root, "rev-list", "--count", ref, "--not", "HEAD")
        return "deny", (
            f"⛔ Nhánh cá nhân `{remote}/{branch}` đã lệch với local ({only_remote or '?'} commit chỉ có trên remote) "
            f"và nhập vào sẽ XUNG ĐỘT ở: {', '.join(files[:8]) or '(không đọc được danh sách)'}.\n"
            f"Không tự chọn bên thắng. Xem `git log HEAD..{remote}/{branch}`: nếu các commit đó đã lỗi thời/đã "
            f"nằm trong main dưới dạng khác thì ghi nhận bằng `git merge -s ours --no-edit {remote}/{branch}` "
            f"(giữ nguyên nội dung hiện tại, lịch sử cũ vẫn truy được); nếu còn cần thì `git merge "
            f"{remote}/{branch}` rồi giải xung đột. Sau đó push lại.")
    rc, out = git(root, "merge", "--no-edit", ref, timeout=60, err=True)
    if rc != 0:
        if (git_dir(root) / "MERGE_HEAD").exists():
            git(root, "merge", "--abort")
        return "deny", (f"⛔ Nhập `{remote}/{branch}` vào `{branch}` thất bại:\n{out[:600]}\n"
                        f"Đã huỷ merge, repo về trạng thái trước đó. Commit/stash phần đang dở rồi push lại.")
    return "merged", f"Nhánh `{remote}/{branch}` đã lệch → đã nhập vào `{branch}` (không xung đột) trước khi push."


# ── phân tích lệnh ──────────────────────────────────────────────────────────────────────────

def _long_flag(name: str, full: str, min_len: int) -> bool:
    """`--forc` là viết tắt hợp lệ của `--force` (git nhận tiền tố không mơ hồ)."""
    return len(name) >= min_len and full.startswith(name)


def push_info(args: list[str], current: str | None) -> dict:
    """Tham số của `git push` → đích, cờ. Đích `HEAD` = `current` (nhánh sau khi cổng tự chuyển)."""
    flags: set[str] = set()
    positional: list[str] = []
    force = dry = delete_flag = all_flag = False
    i = 0
    while i < len(args):
        a = args[i]
        if a.startswith("--") and a != "--":
            name = a.split("=", 1)[0]
            flags.add(name)
            if name.startswith("--force-with-lease") or _long_flag(name, "--force", 6):
                force = True
            if _long_flag(name, "--dry-run", 4):
                dry = True
            if _long_flag(name, "--delete", 4):
                delete_flag = True
            if _long_flag(name, "--all", 4) or _long_flag(name, "--mirror", 5):
                all_flag = True
            if name in PUSH_OPTS_WITH_VALUE and "=" not in a:
                i += 1
        elif a.startswith("-") and a != "-":
            for ch in a[1:]:                    # cờ ngắn gộp: -fu, -nu, -fo x
                if ch == "o":
                    i += 1 if len(a) == a.index("o") + 1 else 0
                    break
                if ch == "f":
                    force = True
                elif ch == "n":
                    dry = True
                elif ch == "d":
                    delete_flag = True
            flags.add(a)
        else:
            positional.append(a)
        i += 1
    refspecs = positional if "--repo" in flags else positional[1:]   # --repo đã là remote → mọi positional là refspec
    tag_form = bool(refspecs) and refspecs[0] == "tag"               # `git push origin tag v1`
    if tag_form:
        refspecs = []
    dsts: list[str] = []
    deletes: set[str] = set()
    other_refs = False
    for spec in refspecs:
        if spec.startswith("+"):
            force = True
            spec = spec[1:]
        src, colon, dst = spec.partition(":")
        if not colon:
            dst = src
        is_delete = delete_flag or (bool(colon) and not src)
        dst = re.sub(r"^refs/heads/", "", dst)
        if dst.startswith("refs/"):
            other_refs = True            # tag / ref khác — không phải nhánh
            continue
        if dst in ("HEAD", "@"):
            dst = current or dst
        if dst:
            dsts.append(dst)
            if is_delete:
                deletes.add(dst)
    branch_dsts = [d for d in dsts if d not in deletes]
    bare = not refspecs and not tag_form and "--tags" not in flags
    return {
        "dsts": dsts, "all": all_flag, "dry": dry, "force": force, "deletes": deletes,
        "touches_branch": bare or bool(branch_dsts),
        "tags_only": tag_form or (not bare and not dsts),
        "other_refs": other_refs, "bare": bare,
    }


def drop_tag_names(root: Path, info: dict, remote: str) -> None:
    """`git push origin v1.0` — tên trần là TAG (có refs/tags/v1.0 mà không có nhánh cùng tên) → không phải đích nhánh."""
    keep = []
    for d in info["dsts"]:
        if (ref_exists(root, f"refs/tags/{d}") and not ref_exists(root, f"refs/heads/{d}")
                and not ref_exists(root, f"refs/remotes/{remote}/{d}")):
            continue
        keep.append(d)
    if len(keep) != len(info["dsts"]):
        info["dsts"] = keep
        info["touches_branch"] = info["bare"] or bool([d for d in keep if d not in info["deletes"]])
        info["tags_only"] = not info["bare"] and not keep


def violation(dst: str, mine: str | None, pol: dict, foreign: set[str]) -> str | None:
    d = dst.lower()
    if "*" in d:
        return "protected"                 # refspec đại diện có thể phủ cả main
    if mine and d == mine.lower():
        return None
    if d in {b.lower() for b in pol.get("protected_branches") or []}:
        return "protected"
    if pol.get("block_foreign_personal_branches", True) and d in foreign:
        return "foreign"
    return None


def machine_state_set(pol: dict) -> set[str]:
    return {str(b).lower() for b in (pol.get("machine_state_branches") or []) if str(b).strip()}


def is_machine_state(dst: str, pol: dict) -> bool:
    return dst.lower() in machine_state_set(pol)


_MS_BAD_CHARS = re.compile(r'[\x00-\x1f\x7f\\:*?"<>|]')
_MS_WIN_DEVICE = re.compile(r"^(con|prn|aux|nul|com[0-9]|lpt[0-9])(\..*)?$", re.I)


def machine_state_path_problem(path: str) -> str | None:
    """None = tên file an toàn trên nhánh trạng thái máy; ngược lại lý do. CÙNG luật với
    autopilot_core/claims.safe_rel (selftest của claims soát lệch). Tên git in trong nháy kép = có ký tự đặc biệt."""
    if not isinstance(path, str) or not path:
        return "tên rỗng"
    if path.startswith('"'):
        return "tên có ký tự đặc biệt (git in trong nháy kép)"
    if len(path) > 400:
        return "tên quá dài"
    if path.startswith("/"):
        return "đường dẫn tuyệt đối"
    for c in path.split("/"):
        if c in ("", ".", ".."):
            return "có thành phần rỗng / . / .."
        if _MS_BAD_CHARS.search(c):
            return "có ký tự cấm (\\ : * ? \" < > | hoặc ký tự điều khiển)"
        if c != c.rstrip(" ."):
            return "thành phần kết thúc bằng dấu chấm / khoảng trắng"
        if _MS_WIN_DEVICE.match(c):
            return "tên thiết bị Windows"
        if c.lower() == ".git":
            return "thư mục .git"
    return None


def _ms_allowed(path: str, creating: bool) -> bool:
    if machine_state_path_problem(path):
        return False
    return path.startswith(MACHINE_STATE_PREFIXES) or (creating and path in MACHINE_STATE_ROOT_FILES)


def _ms_changes(out: str) -> list[tuple[str, str]]:
    """(trạng thái A/M/D/T…, đường dẫn THÔ) từ `--name-status -z` (không nháy kép, không thoát ký tự)."""
    toks = out.split(chr(0))
    res: list[tuple[str, str]] = []
    i = 0
    while i < len(toks):
        t = toks[i].strip()
        if t and re.fullmatch(r"[AMDTCRUXB][0-9]*", t) and i + 1 < len(toks):
            res.append((t[0], toks[i + 1]))
            i += 2
        else:
            i += 1
    return res


def _ms_change_ok(status: str, path: str, creating: bool) -> bool:
    """Xoá một tên KHÔNG an toàn (rác do ai đó đẩy vòng qua hook) luôn được — claims.py tự dọn ở lần ghi kế; xoá file
    trong claims/** mirror/** stops/** được (thay bản sao); thêm / sửa phải đúng chỗ + tên an toàn."""
    if status == "D":
        return bool(machine_state_path_problem(path)) or path.startswith(MACHINE_STATE_PREFIXES)
    return _ms_allowed(path, creating)


def machine_state_push_problem(root: Path, dst: str, local_sha: str, remote_sha: str) -> str | None:
    """Push lên nhánh trạng thái máy (sổ khoá Autopilot): None = hợp lệ; ngược lại lý do chặn (tiếng Việt).
    Chặn: xoá nhánh · không tiến thẳng (push ép / remote_sha lạ) · commit gộp · đổi file ngoài claims/** + mirror/**."""
    head = f"⛔ [pre-push] Nhánh khoá `{dst}` (sổ khoá Autopilot, config/branch_policy.json → machine_state_branches): "
    tail = " Chỉ `python scripts/autopilot_core/claims.py …` (hoặc lệnh install/uninstall của engine) ghi nhánh này."
    if not local_sha or set(local_sha) == {"0"}:
        return head + "KHÔNG được xoá nhánh này — xoá là mất sổ khoá của mọi máy." + tail
    creating = not remote_sha or set(remote_sha) == {"0"}
    if not creating:
        if git(root, "cat-file", "-e", f"{remote_sha}^{{commit}}")[0] != 0 or not is_ancestor(root, remote_sha, local_sha):
            return (head + "chỉ cho push TIẾN THẲNG (không ép, không viết lại lịch sử) — đỉnh remote "
                    f"{remote_sha[:10]} không nằm trong lịch sử của {local_sha[:10]}." + tail)
        rng = [f"{remote_sha}..{local_sha}"]
    else:
        rng = [local_sha]
        rc, tip_files = git(root, "ls-tree", "-r", "-z", "--name-only", local_sha, timeout=60)
        bad = ([repr(f)[1:-1] for f in tip_files.split(chr(0)) if f and not _ms_allowed(f, True)] if rc == 0
               else ["(không đọc được cây)"])
        if bad:
            return (head + f"tạo nhánh với file ngoài claims/** và mirror/**: {', '.join(bad[:5])}"
                    + (f" (+{len(bad) - 5})" if len(bad) > 5 else "") + "." + tail)
    rc, merges = git(root, "rev-list", "--min-parents=2", "--count", *rng, timeout=60)
    if rc != 0 or merges.strip() not in ("", "0"):
        return head + "không nhận commit gộp (merge) — sổ khoá là chuỗi commit thẳng." + tail
    if not creating:
        rc, diff = git(root, "diff-tree", "-r", "-z", "--no-renames", "--name-status", remote_sha, local_sha,
                       timeout=60)
        bad = ([repr(f)[1:-1] for st_, f in _ms_changes(diff) if not _ms_change_ok(st_, f, False)] if rc == 0
               else ["(không đọc được diff)"])
        if bad:
            return (head + f"chỉ được đổi file trong claims/** mirror/** stops/** với tên an toàn — push này đổi: {', '.join(bad[:5])}"
                    + (f" (+{len(bad) - 5})" if len(bad) > 5 else "") + "." + tail)
    rc, names = git(root, "log", "--no-renames", "--name-status", "-z", "--format=", *rng, timeout=60)
    if rc != 0:
        bad = ["(không đọc được lịch sử)"]
    else:
        bad = sorted({repr(f)[1:-1] for st_, f in _ms_changes(names) if not _ms_change_ok(st_, f, creating)})
    if bad:
        return head + f"có commit đổi file ngoài claims/** mirror/** stops/** hoặc tên không an toàn: {', '.join(bad[:5])}." + tail
    return None


def is_maintainer(handle: str | None, pol: dict) -> bool:
    return bool(handle) and handle.lower() in {m.lower() for m in pol.get("protected_branch_maintainers") or []}


def _maintainers_text(pol: dict) -> str:
    return ", ".join(pol.get("protected_branch_maintainers") or []) or "(chưa khai ai trong protected_branch_maintainers)"


def violation_message(dst: str, kind: str, mine: str | None, pol: dict) -> str:
    target = f"nhánh cá nhân `{mine}`" if mine else "nhánh cá nhân của bạn"
    if kind == "protected":
        return (f"⛔ Không đẩy lên `{dst}`: `{dst}` là nhánh được bảo vệ — chỉ {_maintainers_text(pol)} được đẩy/gộp vào "
                f"(config/branch_policy.json). Phiên này đẩy về {target}: `git push` "
                f"(hoặc `git push origin HEAD:{mine or '<nhánh-cá-nhân>'}`).\n"
                f"Đưa việc vào `{dst}`: nhờ {_maintainers_text(pol)} gộp từ `{mine or 'nhánh cá nhân'}` "
                f"(pull request hoặc gộp trực tiếp).")
    return (f"⛔ Không đẩy lên `{dst}`: `{dst}` là nhánh cá nhân của người khác. Mọi push của phiên này đi về {target} "
            f"(config/branch_policy.json): `git push` (hoặc `git push origin HEAD:{mine or '<nhánh-cá-nhân>'}`).")


def merge_message(on_branch: str, pol: dict) -> str:
    return (f"⛔ Không gộp vào `{on_branch}`: `{on_branch}` là nhánh được bảo vệ — chỉ {_maintainers_text(pol)} được gộp vào "
            f"(config/branch_policy.json). Cập nhật `{on_branch}` từ remote (`git pull --ff-only`) thì được. "
            f"Việc của bạn đi bằng nhánh cá nhân + pull request.")


def merge_is_remote_update(call: dict, on_branch: str, pol: dict) -> bool:
    """`git merge origin/main` khi đang ở main = cập nhật từ remote, không phải đưa việc mới vào."""
    refs = [a for a in call["args"] if not a.startswith("-")]
    return bool(refs) and all(r in (f"{pol['remote']}/{on_branch}", "FETCH_HEAD") for r in refs)


def bypass_reason(call: dict) -> str | None:
    sub, args = call["sub"], call["args"]
    if any(kv.lower().startswith("core.hookspath") for kv in call["config"]):
        return NO_BYPASS_MSG
    env = call.get("env") or {}
    if "core.hookspath" in env.get("GIT_CONFIG_PARAMETERS", "").lower() or any(
            re.fullmatch(r"GIT_CONFIG_KEY_\d+", k) and v.lower() == "core.hookspath" for k, v in env.items()):
        return NO_BYPASS_MSG
    if sub in ("commit", "push", "merge", "am", "rebase", "cherry-pick", "revert"):
        for a in args:
            if a == "--no-verify" or re.fullmatch(r"--no-v[a-z-]*", a):
                return NO_BYPASS_MSG
        if sub == "commit":
            for a in args:
                if a.startswith("-") and not a.startswith("--") and len(a) > 1:
                    for ch in a[1:]:
                        if ch in "mFCct":     # cờ nhận giá trị: phần sau là giá trị, không phải cờ
                            break
                        if ch == "n":
                            return NO_BYPASS_MSG
    if sub == "config" and any(a.lower().startswith("core.hookspath") for a in args):
        vals = [a.split("=", 1)[1] if "=" in a else a for a in args
                if not a.startswith("-") and a.lower() != "core.hookspath"]
        if any(a in ("--unset", "--unset-all") for a in args):
            return NO_BYPASS_MSG
        if vals and vals[-1].replace("\\", "/").rstrip("/") not in (".githooks", "./.githooks"):
            return NO_BYPASS_MSG
    return None


def _branch_arg(root: Path, sub: str, args: list[str]) -> str | None:
    """Tên nhánh mà `git switch|checkout …` đưa HEAD tới (None nếu không phải đổi nhánh)."""
    i = 0
    while i < len(args):
        a = args[i]
        if a in ("-c", "-C", "-b", "-B") and i + 1 < len(args):
            return args[i + 1]
        if a == "--":
            return None
        if not a.startswith("-"):
            if sub == "switch" or ref_exists(root, f"refs/heads/{a}"):
                return a
            return None
        i += 1
    return None


def no_identity_message(ident: dict) -> str:
    stale = (f" (identity gần nhất trên máy là {ident['handle']} nhưng khai ở phiên khác)"
             if ident.get("state") == "stale" else "")
    return (
        "⛔ Phiên này chưa khai session identity" + stale + " nên chưa commit/push được — nhánh cá nhân "
        "được suy từ identity.\n"
        "Làm ngay (không cần hỏi lại nếu user đã nói rõ họ là ai): hỏi bằng AskUserQuestion header `Identity` "
        "(options lấy từ config/team-roster.md, định dạng `[Vị trí] - [Handle]`) — hook tự ghi câu trả lời; "
        "hoặc chạy `python scripts/session_identity.py set <Handle>`.\n"
        "Rồi chạy lại đúng lệnh vừa bị chặn.")


# ── hook Claude Code ────────────────────────────────────────────────────────────────────────

def _emit(payload: dict) -> int:
    print(json.dumps(payload, ensure_ascii=False))
    return 0


def _note(msg: str) -> int:
    return _emit({"suppressOutput": True, "hookSpecificOutput": {"hookEventName": "PreToolUse",
                                                                  "additionalContext": msg}})


def process_group(root: Path, calls: list[dict], session: str) -> tuple[str | None, list[str]]:
    """→ (lý do chặn | None, các ghi chú). Một nhóm = các lời gọi git trúng CÙNG một repo của dự án."""
    notes: list[str] = []
    pol = policy_of(root)
    for c in calls:
        why = bypass_reason(c)
        if why:
            return why, notes
    commits = [c for c in calls if c["sub"] == "commit"]
    pushes = [c for c in calls if c["sub"] == "push"]
    # `git merge …` đứng trên nhánh được bảo vệ (theo dõi cả `git switch main && git merge …` trong cùng lệnh)
    protected_l = {b.lower() for b in pol.get("protected_branches") or []}
    at, merges_on_protected = current_branch(root), []
    for c in calls:
        if c["sub"] in ("switch", "checkout"):
            name = _branch_arg(root, c["sub"], c["args"])
            if name:
                at = name
        elif c["sub"] == "merge" and at and at.lower() in protected_l and not merge_is_remote_update(c, at, pol):
            merges_on_protected.append(at)
    if not commits and not pushes and not merges_on_protected:
        return None, notes
    if not sid.load_roster(root):
        return None, notes           # roster rỗng/hỏng → không suy được nhánh: không gác (không chặn bằng lời nhắc không làm theo được)

    ident = sid.current_identity(session or "_", root)
    if ident["state"] not in ("env", "session"):
        return no_identity_message(ident), notes
    handle = ident["handle"]
    maintainer = is_maintainer(handle, pol)
    if merges_on_protected and not maintainer:
        return merge_message(merges_on_protected[0], pol), notes
    branch = sid.personal_branch(handle, root, policy=pol)

    cur = current_branch(root)
    will_switch = (cur is not None and cur != branch and cur not in (pol.get("free_branches") or [])
                   and not op_in_progress(root))
    foreign = (sid.foreign_personal_branches(branch, root, pol)
               if pol.get("block_foreign_personal_branches", True) else set())

    # nhánh đang đứng tại thời điểm từng lệnh push chạy: `git switch main && git push origin HEAD` thì HEAD là main
    assumed, explicit_switch = (branch if will_switch else cur), False
    state: dict[int, str | None] = {}
    for c in calls:
        if c["sub"] in ("switch", "checkout"):
            name = _branch_arg(root, c["sub"], c["args"])
            if name:
                assumed, explicit_switch = name, True
        elif c["sub"] == "push":
            state[id(c)] = assumed

    infos = []
    for c in pushes:
        info = push_info(c["args"], state.get(id(c), cur))
        drop_tag_names(root, info, pol["remote"])
        if info["dry"]:
            continue
        # push chỉ nhắm nhánh trạng thái máy (sổ khoá): không tự chuyển nhánh làm việc, không nhập remote; pre-push canh
        if info["dsts"] and all(is_machine_state(d, pol) for d in info["dsts"]):
            notes.append("Push lên nhánh khoá Autopilot: hook pre-push chỉ cho tiến thẳng + file trong claims/** "
                         "mirror/** — dùng `python scripts/autopilot_core/claims.py` thay vì git push tay.")
            infos.append({**info, "override": True})
            continue
        if info["all"]:
            return (f"⛔ `git push --all/--mirror` đẩy cả `main` lẫn nhánh người khác. Push của phiên này chỉ đi về "
                    f"`{branch}`: `git push origin HEAD:{branch}`."), notes
        for dst in info["dsts"]:
            kind = violation(dst, branch, pol, foreign)
            if kind == "foreign" or (kind == "protected" and not maintainer):
                return violation_message(dst, kind, branch, pol), notes
        # người duy trì đẩy thẳng nhánh được bảo vệ: không tự chuyển nhánh làm việc, không nhập remote vào nhánh cá nhân
        info["override"] = maintainer and any(violation(d, branch, pol, foreign) == "protected" for d in info["dsts"])
        infos.append(info)

    need_branch = bool(commits) or any(i["touches_branch"] and not i["tags_only"] and not i["override"] for i in infos)
    if need_branch:
        if not ref_exists(root, f"refs/heads/{branch}") and will_switch:
            branch = sid.personal_branch(handle, root, policy=pol, network=True)   # nhánh có thể đã có với kiểu hoa/thường khác
        status, msg = ensure_on_personal(root, branch, pol)
        if status == "deny":
            return msg, notes
        if msg:
            notes.append(msg)
    for i in infos:
        if i["bare"] and not i["tags_only"]:
            hint = upstream_hint(root, branch)
            if hint:
                notes.append(hint)
                break
    pushing_branch = any(i["touches_branch"] and not i["tags_only"] and not i["force"] and not i["override"] for i in infos)
    if pushing_branch and not commits and current_branch(root) == branch:
        status, msg = reconcile_remote(root, branch, pol)
        if status == "deny":
            return msg, notes
        if msg:
            notes.append(msg)
    return None, notes


def main() -> int:
    if _IMPORT_ERROR is not None:
        return 0
    try:
        event = json.loads(sys.stdin.read())
        if not isinstance(event, dict) or event.get("tool_name") not in {"Bash", "PowerShell"}:
            return 0
        command = (event.get("tool_input") or {}).get("command", "")
        if not isinstance(command, str) or "git" not in command.lower():
            return 0
        cwd = event.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or str(HERE.parent)
        stmts = gcp.parse(command, cwd)
        if stmts is None:
            return 0
        groups: dict[Path, list[dict]] = {}
        for c in gcp.git_calls(stmts):
            top = toplevel(c["dir"] or Path(cwd))                       # không rõ thư mục → coi như cwd của phiên
            if top is not None and (top / sid.ROSTER_REL).is_file():   # chỉ repo của dự án (có roster)
                groups.setdefault(top, []).append(c)
        session = event.get("session_id") or (sid.own_session_ids() or [""])[0]
        notes: list[str] = []
        for root, calls in groups.items():
            why, n = process_group(root, calls, session)
            if why:
                return _emit(deny_payload(why))
            notes.extend(n)
        if notes:
            return _note(" ".join(notes))
        return 0
    except Exception:
        return 0  # fail-open


# ── hook git ────────────────────────────────────────────────────────────────────────────────

def _git_root() -> Path | None:
    return toplevel(Path(os.getcwd()))


def git_pre_commit() -> int:
    root = _git_root()
    if root is None or not (root / sid.ROSTER_REL).is_file():
        return 0
    ident = sid.current_identity(None, root)
    if not ident["handle"]:
        print("[nhánh] NHẮC: chưa biết identity trên clone này nên chưa kiểm nhánh cá nhân — "
              "`python scripts/session_identity.py set <Handle>`.", file=sys.stderr)
        return 0
    pol = policy_of(root)
    if (git_dir(root) / "MERGE_HEAD").exists():
        if _merge_blocked(root, pol, ident):          # kết thúc merge dở (xung đột) vào main bởi người không duy trì
            print(merge_message(current_branch(root) or "main", pol), file=sys.stderr)
            return BLOCK
        return 0
    if op_in_progress(root):
        return 0
    cur = current_branch(root)
    if cur is None or cur in (pol.get("free_branches") or []):
        return 0
    branch = sid.personal_branch(ident["handle"], root, policy=pol)
    if cur == branch:
        return 0
    print(f"⛔ [nhánh] Đang ở `{cur}`, nhưng commit của {ident['handle']} phải nằm trên nhánh cá nhân `{branch}`.\n"
          f"   Chuyển nhánh (thay đổi đang dở đi theo): `python scripts/personal_branch_guard.py --ensure` "
          f"hoặc `git switch -c {branch}`, rồi commit lại.", file=sys.stderr)
    return BLOCK


def git_pre_push(stdin_text: str | None = None, root: Path | None = None) -> int:
    root = root or _git_root()
    if root is None or not (root / sid.ROSTER_REL).is_file():
        return 0
    pol = policy_of(root)
    ident = sid.current_identity(None, root)
    mine = sid.personal_branch(ident["handle"], root, policy=pol) if ident["handle"] else None
    foreign = (sid.foreign_personal_branches(mine, root, pol)
               if mine and pol.get("block_foreign_personal_branches", True) else set())
    maintainer = is_maintainer(ident["handle"], pol)
    status = 0
    for line in (stdin_text if stdin_text is not None else sys.stdin.read()).splitlines():
        parts = line.split()
        if len(parts) < 4 or not parts[2].startswith("refs/heads/"):
            continue
        dst = parts[2][len("refs/heads/"):]
        if is_machine_state(dst, pol):
            why = machine_state_push_problem(root, dst, parts[1], parts[3])
            if why:
                print(why, file=sys.stderr)
                status = BLOCK
            continue
        kind = violation(dst, mine, pol, foreign)
        if kind == "foreign" or (kind == "protected" and not maintainer):
            print(violation_message(dst, kind, mine, pol), file=sys.stderr)
            status = BLOCK
    return status


def _merge_blocked(root: Path, pol: dict, ident: dict) -> bool:
    """Merge vào nhánh được bảo vệ bởi người KHÔNG phải người duy trì (trừ cập nhật từ chính remote của nhánh đó).

    `pre-merge-commit` chạy KHI CHƯA có MERGE_HEAD/MERGE_MSG — chỉ có `GIT_REFLOG_ACTION` (`merge <đối số>` hoặc
    `pull …`); còn `git commit` kết thúc một merge dở (xung đột) thì có MERGE_HEAD.
    """
    cur = current_branch(root)
    if cur is None or cur.lower() not in {b.lower() for b in pol.get("protected_branches") or []}:
        return False
    if is_maintainer(ident["handle"], pol):
        return False
    action = os.environ.get("GIT_REFLOG_ACTION", "")
    if action.startswith("pull"):
        return False                                   # `git pull` luôn gộp từ remote
    remote_ref = f"{pol['remote']}/{cur}"
    if action.startswith("merge "):
        refs = [t for t in action.split()[1:] if not t.startswith("-")]
        if refs and all(r in (remote_ref, "FETCH_HEAD") for r in refs):
            return False
    rc, merge_head = git(root, "rev-parse", "-q", "--verify", "MERGE_HEAD")
    rc2, remote_tip = git(root, "rev-parse", "-q", "--verify", f"refs/remotes/{remote_ref}")
    if rc == 0 and rc2 == 0 and merge_head == remote_tip:
        return False
    return True


def git_pre_merge_commit() -> int:
    """Merge tự động vào nhánh được bảo vệ: chỉ người duy trì (hoặc cập nhật từ chính remote của nhánh đó)."""
    root = _git_root()
    if root is None or not (root / sid.ROSTER_REL).is_file():
        return 0
    pol = policy_of(root)
    ident = sid.current_identity(None, root)
    if _merge_blocked(root, pol, ident):
        print(merge_message(current_branch(root) or "main", pol), file=sys.stderr)
        return BLOCK
    return 0


def cmd_ensure() -> int:
    root = _git_root()
    if root is None:
        print("Không phải repo git.", file=sys.stderr)
        return 1
    ident = sid.current_identity(None, root)
    if not ident["handle"]:
        print("Chưa có identity — chạy: python scripts/session_identity.py set <Handle>", file=sys.stderr)
        return 1
    pol = policy_of(root)
    branch = sid.personal_branch(ident["handle"], root, policy=pol, network=True)
    status, msg = ensure_on_personal(root, branch, pol)
    if status == "deny":
        print(msg, file=sys.stderr)
        return 1
    if status == "skip":
        print("Bỏ qua: đang giữa merge/rebase, HEAD tách rời, hoặc nhánh hiện tại nằm trong free_branches.")
        return 0
    print(msg or f"Đang ở nhánh cá nhân `{branch}`.")
    return 0


# ── selftest ────────────────────────────────────────────────────────────────────────────────

def _run(cwd: Path, *args: str) -> tuple[int, str]:
    p = subprocess.run(args, cwd=str(cwd), capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode, (p.stdout + p.stderr).strip()


def selftest() -> int:
    bad = 0

    def check(name: str, cond: bool, extra: str = "") -> None:
        nonlocal bad
        if cond:
            print(f"  ok    {name}")
        else:
            bad += 1
            print(f"  FAIL  {name} {extra}")

    pol = dict(DEFAULT_POLICY)
    foreign = {"tamvtm"}
    cases = [
        ("git push", "luongtd", None),
        ("git push -u origin luongtd", "luongtd", None),
        ("git push origin HEAD", "luongtd", None),
        ("git push origin HEAD:luongtd", "luongtd", None),
        ("git push origin main", "luongtd", "protected"),
        ("git push origin HEAD:main", "luongtd", "protected"),
        ("git push origin HEAD:refs/heads/main", "luongtd", "protected"),
        ("git push origin +main", "luongtd", "protected"),
        ("git push origin :main", "luongtd", "protected"),
        ("git push --delete origin main", "luongtd", "protected"),
        ("git push origin tamvtm", "luongtd", "foreign"),
        ("git push origin HEAD", "main", "protected"),
        ("git push origin v1.2 --tags", "luongtd", None),
        ("git push origin tag v1.2", "luongtd", None),
        ("git push origin refs/tags/v1.2", "luongtd", None),
        ("git push origin refs/heads/*:refs/heads/*", "luongtd", "protected"),
        ("git push --repo=origin main", "luongtd", "protected"),
        ("git push --repo origin main", "luongtd", "protected"),
        ("git push origin luongtd main", "luongtd", "protected"),
    ]
    for cmd, cur, expect in cases:
        call = gcp.git_calls(gcp.parse(cmd, Path("/tmp")))[0]
        info = push_info(call["args"], cur)
        got = None
        for d in info["dsts"]:
            got = violation(d, "luongtd", pol, foreign) or got
        check(f"push `{cmd}` (đang ở {cur}) → {expect or 'cho qua'}", got == expect, f"(được {got})")
    info = push_info(["--all", "origin"], "luongtd")
    check("`--all` nhận diện", info["all"])
    check("`--dry-run`/`-n` nhận diện", push_info(["-n", "origin", "main"], "x")["dry"] and push_info(["--dry-run"], "x")["dry"])
    check("force qua cờ và qua '+'", push_info(["-f", "origin"], "x")["force"] and push_info(["origin", "+x"], "x")["force"]
          and push_info(["--force-with-lease=x:abc", "origin"], "x")["force"])
    check("push tag không đụng nhánh", not push_info(["origin", "refs/tags/v1"], "x")["touches_branch"])
    check("`tag <tên>` không đụng nhánh", not push_info(["origin", "tag", "v1"], "x")["touches_branch"])
    check("cờ gộp -fu / -uf là force", push_info(["-fu", "origin", "x"], "x")["force"] and push_info(["-uf", "origin"], "x")["force"])
    check("viết tắt --forc là force, --dry là dry-run", push_info(["--forc", "origin"], "x")["force"] and push_info(["--dry", "origin"], "x")["dry"])
    check("-u thường không phải force", not push_info(["-u", "origin", "x"], "x")["force"])
    check("xoá nhánh không đụng nhánh làm việc", not push_info(["origin", ":feature"], "x")["touches_branch"])
    check("push trần đụng nhánh", push_info([], "x")["touches_branch"])

    for cmd, want in [
        ("git commit --no-verify -m x", True), ("git commit -n -m x", True), ("git commit -nm x", True),
        ("git commit -am x", False), ("git commit -mnote", False), ("git commit --no-verif -m x", True),
        ("git -c core.hooksPath=/dev/null commit -m x", True), ("git config core.hooksPath /dev/null", True),
        ("git config core.hooksPath .githooks", False), ("git config core.hooksPath", False),
        ("git config --unset core.hooksPath", True), ("git push --no-verify", True), ("git push -n", False),
        ("git commit --no-edit --amend", False),
        ("GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null git commit -m x", True),
        ("GIT_CONFIG_PARAMETERS=\"'core.hooksPath=/dev/null'\" git commit -m x", True),
        ("git commit -m done --no-verify", True),
    ]:
        calls = gcp.git_calls(gcp.parse(cmd, Path("/tmp")))
        got = any(bypass_reason(c) for c in calls)
        check(f"tắt hook git: `{cmd}` → {'chặn' if want else 'cho qua'}", got is want)

    tmp = Path(tempfile.mkdtemp(prefix="pbg_selftest_"))
    try:
        origin = tmp / "origin.git"
        work = tmp / "work"
        _run(tmp, "git", "init", "-q", "--bare", "-b", "main", str(origin))
        _run(tmp, "git", "clone", "-q", str(origin), str(work))
        for k, v in (("user.name", "t"), ("user.email", "t@t"), ("commit.gpgsign", "false"), ("core.hooksPath", "/dev/null")):
            _run(work, "git", "config", k, v)
        (work / "config").mkdir()
        (work / "config" / "team-roster.md").write_text(
            "| Handle | Tên | Vị trí | Xưng hô | Project |\n|---|---|---|---|---|\n"
            "| AlphaDQ | x | Leader | x | P1 |\n| BetaTK | x | SMM | x | P1 |\n", encoding="utf-8")
        (work / "a.txt").write_text("1\n", encoding="utf-8")
        _run(work, "git", "add", "-A")
        _run(work, "git", "commit", "-q", "-m", "init")
        _run(work, "git", "branch", "-M", "main")
        _run(work, "git", "push", "-q", "-u", "origin", "main")

        p = dict(DEFAULT_POLICY)
        (work / "a.txt").write_text("2\n", encoding="utf-8")        # thay đổi đang dở
        st, msg = ensure_on_personal(work, "alphadq", p)
        check("đứng main → tạo + chuyển sang nhánh cá nhân", st == "switched" and current_branch(work) == "alphadq", msg)
        check("thay đổi đang dở đi theo sang nhánh mới", (work / "a.txt").read_text(encoding="utf-8") == "2\n")
        check("nhánh main giữ nguyên vị trí", git(work, "rev-parse", "main")[1] == git(work, "rev-parse", "origin/main")[1])
        check("nhánh mới chưa có trên remote → KHÔNG đặt upstream giả, bật autoSetupRemote",
              git(work, "config", "--get", "branch.alphadq.merge")[1] == ""
              and git(work, "config", "--get", "push.autoSetupRemote")[1] == "true")
        st, _ = ensure_on_personal(work, "alphadq", p)
        check("đã ở nhánh cá nhân → không làm gì", st == "ok")

        _run(work, "git", "add", "-A")
        _run(work, "git", "commit", "-q", "-m", "local change")
        check("push trần lần đầu tự tạo nhánh + đặt upstream", _run(work, "git", "push", "-q")[0] == 0
              and git(work, "config", "--get", "branch.alphadq.merge")[1] == "refs/heads/alphadq")
        other = tmp / "other"
        _run(tmp, "git", "clone", "-q", "-b", "alphadq", str(origin), str(other))
        for k, v in (("user.name", "o"), ("user.email", "o@o"), ("commit.gpgsign", "false"), ("core.hooksPath", "/dev/null")):
            _run(other, "git", "config", k, v)
        (other / "b.txt").write_text("b\n", encoding="utf-8")
        _run(other, "git", "add", "-A")
        _run(other, "git", "commit", "-q", "-m", "remote only")
        _run(other, "git", "push", "-q", "origin", "alphadq")
        (work / "c.txt").write_text("c\n", encoding="utf-8")
        _run(work, "git", "add", "-A")
        _run(work, "git", "commit", "-q", "-m", "local only")
        st, msg = reconcile_remote(work, "alphadq", p)
        check("remote lệch, không xung đột → tự nhập", st == "merged", f"{st} {msg}")
        check("sau khi nhập push được tiến thẳng", _run(work, "git", "push", "origin", "alphadq")[0] == 0)

        (other / "a.txt").write_text("other\n", encoding="utf-8")
        _run(other, "git", "pull", "-q", "--no-rebase", "origin", "alphadq")
        _run(other, "git", "add", "-A")
        _run(other, "git", "commit", "-q", "-m", "other edit a")
        _run(other, "git", "push", "-q", "origin", "alphadq")
        (work / "a.txt").write_text("mine\n", encoding="utf-8")
        _run(work, "git", "add", "-A")
        _run(work, "git", "commit", "-q", "-m", "mine edit a")
        before = git(work, "rev-parse", "HEAD")[1]
        st, msg = reconcile_remote(work, "alphadq", p)
        check("lệch + xung đột → CHẶN, nêu file", st == "deny" and "a.txt" in msg, f"{st} {msg}")
        check("chặn xong repo không kẹt giữa merge", before == git(work, "rev-parse", "HEAD")[1]
              and not (git_dir(work) / "MERGE_HEAD").exists())

        # ── nhánh trạng thái máy (sổ khoá Autopilot): pre-push chỉ tiến thẳng + claims/** mirror/** ──
        def plumb(parent: str | None, files: dict[str, str], msg: str = "ops(claims): x") -> str:
            idx = tmp / "ms.idx"
            env = {**os.environ, "GIT_INDEX_FILE": str(idx)}
            if idx.exists():
                idx.unlink()
            subprocess.run(["git", "-C", str(work), "read-tree", *([parent] if parent else ["--empty"])], env=env,
                           capture_output=True)
            for path, text in files.items():
                h = subprocess.run(["git", "-C", str(work), "hash-object", "-w", "--stdin"], input=text,
                                   capture_output=True, text=True, encoding="utf-8", env=env).stdout.strip()
                subprocess.run(["git", "-C", str(work), "update-index", "--add", "--cacheinfo", f"100644,{h},{path}"],
                               env=env, capture_output=True)
            tree = subprocess.run(["git", "-C", str(work), "write-tree"], env=env, capture_output=True,
                                  text=True).stdout.strip()
            return subprocess.run(["git", "-C", str(work), "commit-tree", tree, *(["-p", parent] if parent else []),
                                   "-m", msg], env=env, capture_output=True, text=True).stdout.strip()

        Z = ZERO_SHA
        c0 = plumb(None, {"README.md": "x", "claims/GG/ZZ.json": "{}"})
        c1 = plumb(c0, {"claims/GG/ZZ.json": '{"a":1}', "mirror/GG/ZZ/l.jsonl": "1"})
        c_bad = plumb(c1, {"app.txt": "hack"})
        c_readme = plumb(c1, {"README.md": "y"})
        c_fork = plumb(c0, {"claims/GG/YY.json": "{}"})
        head_main = git(work, "rev-parse", "HEAD")[1]
        P = machine_state_push_problem
        check("nhánh khoá: tạo mới (README + claims/**) → qua", P(work, "autopilot-claims", c0, Z) is None,
              str(P(work, "autopilot-claims", c0, Z)))
        check("nhánh khoá: tiến thẳng, chỉ claims/** mirror/** → qua", P(work, "autopilot-claims", c1, c0) is None,
              str(P(work, "autopilot-claims", c1, c0)))
        check("nhánh khoá: xoá nhánh → chặn", "xoá" in (P(work, "autopilot-claims", Z, c1) or ""))
        check("nhánh khoá: push ép (không tiến thẳng) → chặn",
              "TIẾN THẲNG" in (P(work, "autopilot-claims", c_fork, c1) or ""))
        check("nhánh khoá: remote_sha lạ (chưa có ở máy) → chặn", P(work, "autopilot-claims", c1, "ab" * 20) is not None)
        check("nhánh khoá: đổi file ngoài claims/** → chặn, nêu file",
              "app.txt" in (P(work, "autopilot-claims", c_bad, c1) or ""))
        check("nhánh khoá: sửa README sau khi tạo → chặn", P(work, "autopilot-claims", c_readme, c1) is not None)
        c_stop = plumb(c1, {"stops/GG/ZZ.json": '{"requests":[]}'})
        check("nhánh khoá: yêu cầu dừng stops/** (MAIL-ACTIVATION-2) → qua", P(work, "autopilot-claims", c_stop, c1) is None,
              str(P(work, "autopilot-claims", c_stop, c1)))
        def raw_tree_add(parent: str, top: str, name: str, text: str) -> str:
            """Thêm file tên `name` thẳng dưới thư mục gốc `top` bằng mktree (vòng qua kiểm tên của index — như kẻ xấu)."""
            def ls(t: str) -> list[str]:
                out_ = subprocess.run(["git", "-C", str(work), "ls-tree", "-z", t], capture_output=True).stdout
                return [x for x in out_.decode("utf-8").split(NUL) if x]

            def mk(lines: list[str]) -> str:
                return subprocess.run(["git", "-C", str(work), "mktree", "-z"], input=(NUL.join(lines) + NUL)
                                      .encode("utf-8"), capture_output=True).stdout.decode().strip()
            blob = subprocess.run(["git", "-C", str(work), "hash-object", "-w", "--stdin"], input=text.encode(),
                                  capture_output=True).stdout.decode().strip()
            root_l = ls(parent + "^{tree}")
            sub = [ln for ln in root_l if ln.split(TAB, 1)[1] == top]
            sub_l = ls(sub[0].split(TAB)[0].split()[2]) if sub else []
            new_sub = mk(sub_l + [f"100644 blob {blob}{TAB}{name}"])
            new_root = mk([ln for ln in root_l if ln.split(TAB, 1)[1] != top] + [f"040000 tree {new_sub}{TAB}{top}"])
            return subprocess.run(["git", "-C", str(work), "commit-tree", new_root, "-p", parent, "-m", "ops(claims): x"],
                                  capture_output=True, text=True).stdout.strip()
        NUL, TAB, BS = chr(0), chr(9), chr(92)
        c_ctl = raw_tree_add(c1, "mirror", "a:b.jsonl", "1")
        c_bs = raw_tree_add(c1, "mirror", f"x{BS}..{BS}..{BS}F.txt", "1")
        check("nhánh khoá: tên có ':' / dấu gạch ngược + '..' dưới mirror/** (dựng bằng mktree) → chặn (GIT-CLAIMS-3)",
              bool(c_ctl) and bool(c_bs) and P(work, "autopilot-claims", c_ctl, c1) is not None
              and P(work, "autopilot-claims", c_bs, c1) is not None, f"{c_ctl} {c_bs}")
        c_clean = subprocess.run(["git", "-C", str(work), "commit-tree", c1 + "^{tree}", "-p", c_bs, "-m",
                                  "ops(claims): x"], capture_output=True, text=True).stdout.strip()
        check("nhánh khoá: commit XOÁ tên rác (claims.py tự dọn) → qua", bool(c_clean)
              and P(work, "autopilot-claims", c_clean, c_bs) is None, str(P(work, "autopilot-claims", c_clean, c_bs)))
        MSP = machine_state_path_problem
        check("machine_state_path_problem: chặn \\ / .. / : / thiết bị / .git / nháy kép; nhận tên sổ thật",
              all(MSP(x) for x in ("mirror/GG/ZZ/x\\..\\F", "mirror/../x", "mirror/a:b", "mirror/CON", "mirror/.git/x",
                                    '"mirror/GG/x\\\\y"', "mirror/a./b"))
              and MSP("mirror/GG/ZZ/products/ZZ/Audited/uac-autopilot/ledger/2026-11.jsonl") is None
              and MSP("stops/GG/ZZ.json") is None)
        check("nhánh khoá: đẩy cả nhánh làm việc lên (tạo mới) → chặn",
              "a.txt" in (P(work, "autopilot-claims", head_main, Z) or ""))
        old_err = sys.stderr
        try:
            import io
            sys.stderr = io.StringIO()
            rc_ok = git_pre_push(f"refs/heads/x {c1} refs/heads/autopilot-claims {c0}\n", root=work)
            rc_del = git_pre_push(f"(delete) {Z} refs/heads/autopilot-claims {c1}\n", root=work)
            rc_force = git_pre_push(f"refs/heads/x {c_fork} refs/heads/autopilot-claims {c1}\n", root=work)
        finally:
            sys.stderr = old_err
        check("git_pre_push: tiến thẳng hợp lệ → 0; xoá / ép → BLOCK",
              rc_ok == 0 and rc_del == BLOCK and rc_force == BLOCK, f"{rc_ok} {rc_del} {rc_force}")
        check("nhánh khoá có trong DEFAULT_POLICY (thiếu khai vẫn được canh)",
              "autopilot-claims" in DEFAULT_POLICY["machine_state_branches"])
        real_pol = json.loads((HERE.parent / "config" / "branch_policy.json").read_text(encoding="utf-8"))
        check("config/branch_policy.json thật khai machine_state_branches = [autopilot-claims]",
              real_pol.get("machine_state_branches") == ["autopilot-claims"] and bool(real_pol.get("_machine_state")))

        # ── luồng qua hook Claude (process_group) ──
        (work / "config" / "branch_policy.json").write_text(json.dumps({"protected_branch_maintainers": ["AlphaDQ"]}), encoding="utf-8")
        _run(work, "git", "switch", "-q", "main")
        _run(work, "git", "reset", "-q", "--hard", "origin/main")
        os.environ.pop("MKT_IDENTITY", None)
        calls = gcp.git_calls(gcp.parse("git commit -m x", work))
        why, _ = process_group(work, calls, "s1")
        check("chưa khai identity → chặn", why is not None and "identity" in why)
        sid.write_store("AlphaDQ", ["s1"], "selftest", work)
        sid.write_store("BetaTK", ["s2"], "selftest", work)
        (work / "n.txt").write_text("again\n", encoding="utf-8")
        why, notes = process_group(work, gcp.git_calls(gcp.parse("git commit -m x && git push origin HEAD", work)), "s1")
        check("`commit && push origin HEAD` từ main: HEAD hiểu là nhánh cá nhân, không chặn", why is None and current_branch(work) == "alphadq",
              f"{why} cur={current_branch(work)}")
        _run(work, "git", "switch", "-q", "main")
        why, _ = process_group(work, gcp.git_calls(gcp.parse("git push origin main", work)), "s2")
        check("người KHÔNG phải duy trì đẩy main → chặn, nêu danh sách người duy trì", why is not None and "bảo vệ" in why and "AlphaDQ" in why)
        why, _ = process_group(work, gcp.git_calls(gcp.parse("MKT_ALLOW_PROTECTED_PUSH=1 git push origin main", work)), "s2")
        check("không còn biến môi trường lách quyền", why is not None)
        why, _ = process_group(work, gcp.git_calls(gcp.parse("git push origin main", work)), "s1")
        check("người duy trì (AlphaDQ) đẩy main tường minh → qua", why is None, str(why))
        check("người duy trì đẩy main không bị tự chuyển nhánh làm việc", current_branch(work) == "main")
        why, _ = process_group(work, gcp.git_calls(gcp.parse("git push --force origin main", work)), "s2")
        check("force push main bởi người không duy trì → chặn", why is not None)
        why, _ = process_group(work, gcp.git_calls(gcp.parse("git merge alphadq", work)), "s2")
        check("người không duy trì gộp vào main → chặn", why is not None and "gộp vào" in why)
        why, _ = process_group(work, gcp.git_calls(gcp.parse("git merge --no-ff alphadq", work)), "s1")
        check("người duy trì gộp vào main → qua", why is None, str(why))
        why, _ = process_group(work, gcp.git_calls(gcp.parse("git merge origin/main", work)), "s2")
        check("cập nhật main từ origin/main (ai cũng được) → qua", why is None, str(why))
        why, _ = process_group(work, gcp.git_calls(gcp.parse("git switch alphadq && git merge main", work)), "s2")
        check("gộp main vào NHÁNH CÁ NHÂN (đang ở nhánh khác main) → qua", why is None, str(why))
        why, _ = process_group(work, gcp.git_calls(gcp.parse("git switch main && git merge alphadq", work)), "s2")
        check("`switch main && merge` bởi người không duy trì → chặn", why is not None)
        why, _ = process_group(work, gcp.git_calls(gcp.parse("git commit --no-verify -m x", work)), "s1")
        check("--no-verify → chặn", why is not None and "hook git" in why)
        why, _ = process_group(work, gcp.git_calls(gcp.parse("git push origin betatk", work)), "s1")
        check("đẩy vào nhánh cá nhân người khác → chặn", why is not None and "người khác" in why)
        _run(work, "git", "switch", "-q", "main")
        why, notes = process_group(work, gcp.git_calls(gcp.parse("git push origin abc:autopilot-claims", work)), "s1")
        check("hook Claude: push lên nhánh khoá → KHÔNG tự chuyển nhánh làm việc / nhập remote, chỉ nhắc claims.py",
              why is None and current_branch(work) == "main" and any("claims.py" in n for n in notes), f"{why} {notes}")

        # nhánh cá nhân local đã có và LỆCH với main → chặn, không lùi cây làm việc
        _run(work, "git", "switch", "-q", "main")
        (work / "m.txt").write_text("m\n", encoding="utf-8")
        _run(work, "git", "add", "-A")
        _run(work, "git", "commit", "-q", "-m", "main moves")
        _run(work, "git", "push", "-q", "origin", "main")
        before = git(work, "rev-parse", "HEAD")[1]
        st, msg = ensure_on_personal(work, "alphadq", p)
        check("nhánh cá nhân lệch với main → chặn, không đổi nhánh", st == "deny" and current_branch(work) == "main"
              and git(work, "rev-parse", "HEAD")[1] == before, msg)

        # remote có nhánh khác hoa/thường mà remote-tracking cục bộ chưa thấy
        _run(other, "git", "switch", "-q", "-c", "Gammanv")
        (other / "g.txt").write_text("g\n", encoding="utf-8")
        _run(other, "git", "add", "-A")
        _run(other, "git", "commit", "-q", "-m", "g")
        _run(other, "git", "push", "-q", "origin", "Gammanv")
        check("không thấy khi chưa fetch → tên viết thường",
              sid.personal_branch("GammaNV", work, policy={}, remotes=sid.remote_branches(work)) == "gammanv")
        check("hỏi remote thật → dùng đúng tên 'Gammanv'",
              sid.personal_branch("GammaNV", work, policy={}, remotes=sid.remote_branches(work), network=True) == "Gammanv")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print(f"[personal-branch-guard] selftest: {'PASS' if not bad else str(bad) + ' FAIL'}")
    return 1 if bad else 0


def _entry() -> int:
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--selftest":
        return selftest()
    if _IMPORT_ERROR is not None:
        print(f"[nhánh] cổng lỗi hạ tầng ({_IMPORT_ERROR}) — bỏ qua.", file=sys.stderr)
        return 0
    if arg == "--git-pre-commit":
        return git_pre_commit()
    if arg == "--git-pre-push":
        return git_pre_push()
    if arg == "--git-pre-merge-commit":
        return git_pre_merge_commit()
    if arg == "--ensure":
        return cmd_ensure()
    return main()


if __name__ == "__main__":
    raise SystemExit(_entry())
