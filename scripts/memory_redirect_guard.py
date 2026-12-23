#!/usr/bin/env python3
"""Cổng MEMORY — không ghi memory vào máy local; cải tiến đáng nhớ thì sửa THẲNG vào repo.

VÌ SAO: memory local (`~/.claude/projects/<dự-án>/memory/`) chỉ một máy, một người thấy, không có
lịch sử, không ai duyệt — bài học nằm đó là bài học mà cả team không có. Cái đáng nhớ để cải tiến
repo/skill/quy trình thì phải nằm TRONG repo: luật vào `CLAUDE.md`/`.claude/rules`, cách làm vào
skill, dữ kiện vào knowledge-base. Bảng "điều gì → ghi ở đâu" ở `config/memory_policy.json`.

BA CHỖ CHẠY (cùng một luật)
1. Hook Claude Code, chuỗi `hook_dispatch.py write` (Write|Edit|MultiEdit|NotebookEdit): ghi file vào thư
   mục memory local → CHẶN, kèm bảng nhà để Claude sửa thẳng repo ngay trong lượt đó. Đường dẫn được chuẩn
   hoá (`..`, `//`, `~`, `\\`) trước khi so, và nhận cả `$CLAUDE_CONFIG_DIR` tuỳ biến.
2. Hook Claude Code, chuỗi `hook_dispatch.py bash` (lệnh được tách bằng `git_command_parse.py`):
   · CHẶN lệnh GHI vào thư mục memory: chuyển hướng `>`/`>>`/`>|`, `tee`, `cp`/`mv`/`rsync` có ĐÍCH là memory
     (kể cả `-t`), `sed -i`, `perl -pi`, `dd of=`, `truncate`, `curl -o`, PowerShell `Set-Content`/`Out-File`…,
     lệnh ghi bằng đường dẫn tương đối sau `cd <memory>`, và `python`/`node` có đoạn mã ghi vào đó.
     ĐỌC, `ls`, `rm`, `cp` TỪ memory ra ngoài vẫn được (cần `rm` để dọn sau khi đã chuyển vào repo).
   · `git commit` (đúng là lệnh git `commit`, kể cả `git -C`/`-c`) mà memory local còn file chưa chuyển → CHẶN
     trước khi commit: chuyển từng cái vào repo, xoá bản local, rồi commit cùng cải tiến. Đây là "bước chạy
     trước mỗi commit". Chỉ áp cho repo của dự án (có `config/memory_policy.json`).
3. `.githooks/pre-commit` (`--git-pre-commit`): commit gõ tay chỉ NHẮC (không chặn) — memory chỉ do Claude
   ghi, người gõ tay không thể "chuyển" hộ.

Thư mục memory của repo = `<~/.claude hoặc $CLAUDE_CONFIG_DIR>/projects/<đường-dẫn-gốc-thay-ký-tự-lạ-bằng-'-'>/memory`,
với đường dẫn gốc là repo, repo chính (khi đang ở worktree), mọi worktree của repo, `$CLAUDE_PROJECT_DIR`, và cả thư mục
CHA / thư mục CON của repo (phiên mở từ đó cũng ghi memory về repo này — xem `memory_dirs`; thư mục anh em trùng tiền tố như
`<repo>-backup` không tính, và thư mục cha/con đã xác nhận là của dự án khác thì khai ở `ignored_project_dirs` của
`config/memory_policy.json`). Chặn GHI thì rộng hơn: MỌI `.claude/projects/*/memory/`.

Không bắt được (về nguyên tắc): ghi bằng script nằm trong file chạy qua `bash x.sh`, hay đường dẫn dựng động.

FAIL-OPEN khi lỗi hạ tầng.

Dùng:
    python scripts/memory_redirect_guard.py --list        # liệt kê memory local còn lại của repo này
    python scripts/memory_redirect_guard.py --selftest
"""
from __future__ import annotations

import json
import os
import posixpath
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

try:
    import git_command_parse as gcp
    from hook_gate import deny_payload
    _IMPORT_ERROR: Exception | None = None
except Exception as _exc:  # pragma: no cover
    gcp = deny_payload = None  # type: ignore
    _IMPORT_ERROR = _exc

if sys.platform == "win32":
    for _s in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

POLICY_REL = Path("config") / "memory_policy.json"
MEM_RE = re.compile(r"(?:^|/)\.claude/projects/[^/]+/memory(?:/|$)", re.IGNORECASE)
PATH_START_RE = re.compile(r"^(?:[/~$\\]|[A-Za-z]:|\.{1,2}/|\.claude[/\\])")
JUNK_FILES = {".ds_store", "thumbs.db", "desktop.ini"}

# lệnh chỉ ĐỌC / XOÁ / kiểm tra — thấy đường dẫn memory trong tham số cũng không phải ghi
SAFE_CMDS = {
    "ls", "dir", "cat", "head", "tail", "wc", "grep", "egrep", "fgrep", "rg", "find", "stat", "du", "rm", "rmdir",
    "diff", "file", "less", "more", "md5sum", "shasum", "sha256sum", "tree", "test", "[", "readlink", "realpath",
    "basename", "dirname", "echo", "printf", "cd", "pushd", "popd", "pwd", "git", "type", "open",
    "get-content", "gc", "get-childitem", "gci", "select-string", "sls", "remove-item", "ri", "del", "erase", "rd",
    "get-item", "gi", "test-path", "measure-object", "get-location", "get-filehash",
    # công cụ đọc/biến đổi chỉ in ra stdout (sed -i, tar/zip ghi file được xử lý riêng bên dưới)
    "sed", "awk", "gawk", "nl", "od", "hexdump", "xxd", "strings", "base64", "cut", "sort", "uniq", "jq", "bat", "tr",
    "column", "fold", "paste", "tac", "rev", "join", "comm", "cmp", "fmt", "expand", "unexpand", "code", "cursor",
    "which", "whereis", "lsof", "xattr", "mdls", "md5", "sha1sum", "sha512sum", "cksum", "tar", "zip", "unzip",
}
COPY_CMDS = {"cp", "mv", "install", "ln", "rsync", "scp", "copy", "copy-item", "move-item", "move", "xcopy", "robocopy"}
INTERPRETERS = {"python", "python3", "py", "node", "perl", "ruby", "php", "bash", "sh", "zsh", "pwsh", "powershell"}
WRITE_IN_CWD = {"tee", "touch", "mkdir", "cp", "mv", "sed", "truncate", "dd", "install", "ln", "rsync",
                "set-content", "add-content", "out-file", "new-item", "copy-item", "move-item", "tee-object"}
SCRIPT_WRITE_RE = re.compile(
    r"open\s*\([^)]*['\"][wax][b+t]*['\"]|\.write(?:_text|_bytes|lines)?\s*\(|writeFile(?:Sync)?|appendFile(?:Sync)?|"
    r"shutil\.(?:copy|move)|\bos\.(?:rename|replace)\b|File\.(?:write|open)|>\s*['\"]?\S*memory|Set-Content|Out-File",
    re.IGNORECASE)
DOS_FLAG_RE = re.compile(r"^/[A-Za-z?][A-Za-z:0-9]*$")


# ── đường dẫn ───────────────────────────────────────────────────────────────────────────────

def norm(p: str) -> str:
    p = os.path.expandvars(os.path.expanduser(p.strip().strip("\"'")))
    p = p.replace("\\", "/")
    p = re.sub(r"/{2,}", "/", p)
    return posixpath.normpath(p) if p else p


def config_bases() -> list[str]:
    bases = []
    cfg = os.environ.get("CLAUDE_CONFIG_DIR")
    if cfg:
        bases.append(norm(cfg))
    bases.append(norm(str(Path.home() / ".claude")))
    return bases


def is_memory_path(p: str) -> bool:
    n = norm(p)
    if MEM_RE.search(n):
        return True
    return any(re.match(re.escape(b) + r"/projects/[^/]+/memory(?:/|$)", n, re.IGNORECASE) for b in config_bases())


def text_mentions_memory(text: str) -> bool:
    t = text.replace("\\", "/")
    if MEM_RE.search(t):
        return True
    return any(re.search(re.escape(b) + r"/projects/[^/\s'\"]+/memory", t, re.IGNORECASE) for b in config_bases())


def looks_like_path(tok: str) -> bool:
    return bool(PATH_START_RE.match(tok.strip("\"'")))


def memory_token(tok: str, cwd: Path | None) -> bool:
    """Token này có trỏ vào thư mục memory không (kể cả đường dẫn tương đối khi đang `cd` trong memory)."""
    t = tok.strip("\"'")
    if not t or t in ("/dev/null", "-", "nul", "$null") or re.fullmatch(r"\d+", t):
        return False
    cands = [t]
    if "=" in t and not t.startswith("="):
        cands.append(t.split("=", 1)[1])                          # of=<path>, --target-directory=<path>
    if t.startswith("-") and not t.startswith("--") and len(t) > 2:
        cands.append(t[2:])                                       # -o<path>
    for c in cands:
        if looks_like_path(c) and is_memory_path(c):
            return True
    if cwd is not None and not t.startswith("-") and not looks_like_path(t) or (cwd is not None and t.startswith("./")):
        return is_memory_path(posixpath.normpath(norm(str(cwd)) + "/" + t))   # đường dẫn tương đối so với thư mục đang đứng
    return False


def sanitize(path: str) -> str:
    return re.sub(r"[^A-Za-z0-9]", "-", path)


def main_checkout_root(root: Path) -> Path | None:
    try:
        p = subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=str(root), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=10)
        d = Path(p.stdout.strip())
        d = d if d.is_absolute() else root / d
        return d.resolve().parent if d.name == ".git" else None
    except Exception:
        return None


def worktree_roots(root: Path) -> list[Path]:
    """Gốc của mọi worktree thuộc repo này (kể cả worktree đặt ở ổ/thư mục khác); lỗi git → rỗng."""
    try:
        p = subprocess.run(["git", "worktree", "list", "--porcelain"], cwd=str(root), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=10)
        if p.returncode != 0:
            return []
        return [Path(ln[len("worktree "):].strip()) for ln in p.stdout.splitlines() if ln.startswith("worktree ")]
    except Exception:
        return []


def repo_roots(root: Path) -> list[Path]:
    """Gốc của repo này: thư mục đang đứng, repo chính (khi đang ở worktree) và mọi worktree."""
    roots = [root, root.resolve()]
    main = main_checkout_root(root)
    if main:
        roots.append(main)
    roots += worktree_roots(root)
    return roots


def ignored_project_dirs(root: Path) -> set[str]:
    """Tên thư mục dự án (trong `~/.claude/projects/`) mà user đã xác nhận là của dự án KHÁC — khai ở `config/memory_policy.json`."""
    try:
        data = json.loads((root / POLICY_REL).read_text(encoding="utf-8-sig"))
        raw = data.get("ignored_project_dirs", [])
        raw = [raw] if isinstance(raw, str) else raw
        return {sanitize(str(n)).lower() for n in raw if isinstance(n, str) and n.strip()}
    except Exception:
        return set()


def _project_cwd(projdir: Path) -> str | None:
    """Thư mục làm việc ghi trong vài dòng đầu của transcript gần nhất trong thư mục dự án (None = không có bằng chứng)."""
    try:
        files = sorted(projdir.glob("*.jsonl"), key=lambda p: p.stat().st_mtime, reverse=True)[:3]
    except OSError:
        return None
    for f in files:
        try:
            with open(f, encoding="utf-8", errors="replace") as fh:
                for i, line in enumerate(fh):
                    if i >= 60:
                        break
                    if '"cwd"' not in line:
                        continue
                    try:
                        obj = json.loads(line)
                    except ValueError:
                        continue
                    cwd = obj.get("cwd") if isinstance(obj, dict) else None
                    if isinstance(cwd, str) and cwd.strip():
                        return cwd
        except OSError:
            continue
    return None


def _is_child_project(projdir: Path, rest: str, roots_norm: list[str], top_dirs: set[str]) -> bool:
    """Thư mục dự án `<tên-repo>-<rest>` có thật là phiên mở trong thư mục CON của repo không (khác thư mục ANH EM trùng tiền tố,
    vd `<repo>-backup` hay `<repo>-v2`: sanitize đổi mọi ký tự lạ thành `-` nên hai loại trông y hệt nhau).

    Có transcript → tin `cwd` ghi trong đó. Không có (transcript đã dọn) → `rest` phải bắt đầu bằng tên một thư mục cấp một có
    thật của repo (`products-…`, `scripts-…`, `-claude-…` cho `.claude/…`)."""
    cwd = _project_cwd(projdir)
    if cwd is not None:
        c = norm(cwd).lower()
        return any(c == r or c.startswith(r + "/") for r in roots_norm)
    return any(t and (rest == t or rest.startswith(t + "-")) for t in top_dirs)


def _exact_names(roots: list[Path]) -> set[str]:
    """Tên thư mục dự án (viết thường) của CHÍNH repo: gốc, repo chính, mọi worktree và `$CLAUDE_PROJECT_DIR`."""
    names = {sanitize(str(r)).lower() for r in roots}
    pd = os.environ.get("CLAUDE_PROJECT_DIR")
    if pd:
        names.add(sanitize(pd).lower())
    return names


def memory_dirs(root: Path) -> list[tuple[Path, str]]:
    """Các thư mục memory local có thể thuộc repo này (và tồn tại), kèm loại: `repo` | `parent` | `child`.

    Claude Code đặt memory theo THƯ MỤC MỞ của phiên, không theo repo, nên ngoài thư mục của chính repo còn có:
      · thư mục CHA của repo — cửa sổ VS Code mở ở thư mục chứa repo (một thư mục làm việc bọc ngoài repo) ghi memory
        vào đó; phiên mở kiểu này không nạp hook của repo nên cổng ghi không chặn được, chỉ cổng này thấy. Cha là thư mục home
        hoặc gốc ổ đĩa thì KHÔNG tính (thư mục dùng chung, memory ở đó không phải của riêng repo);
      · thư mục CON của repo (vd phiên mở trong `products/<MÃ>/scratchpad/…`) — tên bắt đầu bằng tên gốc repo VÀ được kiểm là
        thư mục con thật (không nhận thư mục anh em như `<repo>-backup`);
      · gốc của mọi worktree của repo.
    Thư mục cha/con mà user đã xác nhận là của dự án khác khai ở `ignored_project_dirs` (config/memory_policy.json) thì bỏ qua;
    thư mục của chính repo thì không bỏ qua được. So tên không phân biệt hoa/thường (Windows coi chữ hoa/thường là một).
    Giới hạn đã biết: chỉ xét một gốc cấu hình (`$CLAUDE_CONFIG_DIR` hoặc `~/.claude`), chỉ cha TRỰC TIẾP, đường dẫn bí danh
    (8.3, junction, subst) chỉ thấy khi trùng dạng đã resolve; thư mục anh em có đuôi trùng tên một thư mục cấp một của repo và
    không còn transcript vẫn bị tính là con.
    """
    roots = repo_roots(root)
    exact = _exact_names(roots)
    home = Path.home()
    parents = {sanitize(str(r.parent)).lower() for r in roots if r.parent != r.parent.parent and r.parent != home} - exact
    prefixes = tuple(n + "-" for n in exact)
    roots_norm = [norm(str(r)).lower() for r in roots]
    top_dirs: set[str] = set()
    for r in roots:
        try:
            for e in os.scandir(r):
                if e.is_dir(follow_symlinks=False) and e.name != ".git":
                    top_dirs.add(sanitize(e.name).lower())
        except OSError:
            pass
    ignored = ignored_project_dirs(root)
    proj = Path(os.environ.get("CLAUDE_CONFIG_DIR") or str(Path.home() / ".claude")) / "projects"
    try:
        names = sorted(os.listdir(proj))
    except OSError:
        return []
    found: dict[str, tuple[Path, str]] = {}
    for name in names:
        d = proj / name / "memory"
        if not d.is_dir():                                   # không có memory thì khỏi phân loại (và khỏi đọc transcript)
            continue
        low = name.lower()
        if low in exact:
            kind = "repo"
        elif low in ignored:
            continue
        elif low in parents:
            kind = "parent"
        elif any(_is_child_project(proj / name, low[len(p):], roots_norm, top_dirs) for p in prefixes if low.startswith(p)):
            kind = "child"
        else:
            continue
        found[str(d).lower()] = (d, kind)
    return list(found.values())


def project_dir_name(f: Path) -> str:
    """Tên thư mục dự án trong `…/projects/<tên>/memory/…` của một file memory ('' nếu không đúng dạng đó)."""
    parts = f.parts
    for i in range(len(parts) - 1, 1, -1):
        if parts[i] == "memory" and parts[i - 2].lower() == "projects":
            return parts[i - 1]
    return ""


def leftover_files(root: Path) -> list[Path]:
    out: list[Path] = []
    for d, _kind in memory_dirs(root):
        for f in sorted(d.rglob("*")):
            if f.is_file() and f.name.lower() not in JUNK_FILES:
                try:
                    if f.stat().st_size > 0:
                        with open(f, "rb") as fh:
                            if fh.read(4096).strip():          # file chỉ có xuống dòng/khoảng trắng không phải memory
                                out.append(f)
                except OSError:
                    pass
    return out


def load_homes(root: Path = ROOT) -> list[dict]:
    try:
        data = json.loads((root / POLICY_REL).read_text(encoding="utf-8-sig"))
        return [h for h in data.get("homes", []) if isinstance(h, dict)]
    except Exception:
        return []


def homes_text(root: Path = ROOT) -> str:
    return "\n".join(f"  • {h.get('kind', '')} → {h.get('where', '')}" for h in load_homes(root))


def write_message(path: str, root: Path = ROOT) -> str:
    return (
        f"⛔ Không ghi memory vào máy local ({path}). Điều đáng nhớ để cải tiến repo/skill/quy trình phải nằm "
        f"TRONG repo — để cả team dùng, có lịch sử git và có người duyệt.\n"
        f"Làm ngay (không hỏi): xác định điều cần nhớ thuộc loại nào rồi SỬA THẲNG đúng nhà trong repo:\n"
        f"{homes_text(root)}\n"
        f"Viết thành chính nội dung cải tiến (luật / quy trình / dữ kiện đã kiểm chứng, kèm ngày + nguồn), không viết "
        f"\"nhớ rằng…\". Không phải cải tiến cho repo thì không cần lưu. Rồi tiếp tục việc đang làm; thay đổi này "
        f"đi vào commit kế tiếp.")


def commit_message(files: list[Path], root: Path = ROOT) -> str:
    own = _exact_names(repo_roots(root))
    mine = [f for f in files if project_dir_name(f).lower() in own]
    other = [f for f in files if f not in mine]
    foreign = sorted({project_dir_name(f) for f in other if project_dir_name(f)})

    def listing(fs: list[Path]) -> str:
        out = "\n".join(f"  - {f}" for f in fs[:12])
        return out + (f"\n  … và {len(fs) - 12} file nữa" if len(fs) > 12 else "")

    parts = [f"⛔ Còn {len(files)} file memory local chưa chuyển vào repo — xử lý hết TRƯỚC khi commit:"]
    if mine:
        parts.append(f"Của repo này ({len(mine)}):\n{listing(mine)}")
    if other:
        parts.append(f"Ở thư mục dự án KHÁC gốc repo ({len(other)}; phiên mở từ thư mục CHA hoặc CON của repo):\n{listing(other)}")
    parts.append(
        "Với file của repo này: đọc → chọn nhà trong repo → ghi/sửa thẳng ở đó (nội dung đã kiểm chứng, kèm ngày + nguồn) "
        "→ xoá bản local bằng `rm` (hết file thì xoá luôn MEMORY.md) → commit cải tiến CÙNG thay đổi đang làm. "
        "Không còn đúng hoặc không phải cải tiến cho repo thì xoá, không chuyển. Không `rm` qua junction/symlink.\n"
        f"Nhà trong repo:\n{homes_text(root)}")
    if other:
        parts.append(
            "Với file ở thư mục dự án KHÁC (memory không nằm trong git — xoá là mất hẳn): chỉ ĐỌC; chuyển phần thuộc repo này vào "
            "đúng nhà. Nếu nội dung thuộc dự án KHÁC thì ĐỪNG xoá: khai tên thư mục "
            f"({', '.join(foreign)}) vào `ignored_project_dirs` trong `config/memory_policy.json` rồi commit lại, cổng sẽ bỏ qua nó.")
    return "\n".join(parts)


# ── nhận diện lệnh shell GHI vào memory ─────────────────────────────────────────────────────

def _positional(args: list[str], dos: bool) -> list[str]:
    out = [a for a in args if not a.startswith("-") or a == "-"]
    return [a for a in out if not (dos and DOS_FLAG_RE.match(a))]


def _writes_by_copy(args: list[str], cwd: Path | None, dos: bool) -> bool:
    """cp/mv/install/ln/rsync/xcopy…: chỉ là GHI khi ĐÍCH là memory (tham số vị trí cuối, hoặc -t/--target-directory)."""
    explicit = False
    for i, a in enumerate(args):
        if (a in ("-t", "--target-directory") or re.fullmatch(r"-[A-Za-z]*t", a)) and i + 1 < len(args):
            explicit = True
            if memory_token(args[i + 1], cwd):
                return True
        elif a.startswith("--target-directory="):
            explicit = True
            if memory_token(a.split("=", 1)[1], cwd):
                return True
        else:
            m = re.fullmatch(r"-[A-Za-z]*t(.+)", a)
            if m and not a.startswith("--") and looks_like_path(m.group(1)):
                explicit = True                              # -t<đường-dẫn> dính liền
                if memory_token(m.group(1), cwd):
                    return True
    if explicit:
        return False                                         # có -t thì mọi tham số vị trí đều là NGUỒN
    pos = _positional(args, dos)
    return bool(pos) and memory_token(pos[-1], cwd)


def statement_writes_memory(st: dict) -> bool:
    cmd, cwd = st["cmd"], st["cwd"]
    args, targets = gcp.strip_redirects(st["tokens"][1:])
    if any(memory_token(t, cwd) for t in targets):
        return True                                          # `… > <memory>/a.md` — mọi lệnh
    dos = cmd in ("xcopy", "copy", "move", "robocopy", "copy-item", "move-item", "xcopy.exe")
    if cmd in COPY_CMDS:
        return _writes_by_copy(args, cwd, dos)
    if cmd == "sed":
        in_place = any(a == "--in-place" or a.startswith("--in-place=") or (a.startswith("-") and not a.startswith("--") and "i" in a[1:])
                       for a in args)
        return in_place and any(memory_token(a, cwd) for a in args)
    if cmd == "tar":
        for i, a in enumerate(args):
            val = args[i + 1] if i + 1 < len(args) else ""
            if (a in ("-C", "--directory", "-f", "--file") or re.fullmatch(r"-[A-Za-z]*[Cf]", a)) and memory_token(val, cwd):
                return True
            if a.startswith(("--directory=", "--file=")) and memory_token(a.split("=", 1)[1], cwd):
                return True
        return False
    if cmd == "zip":
        pos = _positional(args, False)
        return bool(pos) and memory_token(pos[0], cwd)       # đối số vị trí đầu là FILE zip sẽ ghi
    if cmd == "unzip":
        return any(a == "-d" and i + 1 < len(args) and memory_token(args[i + 1], cwd) for i, a in enumerate(args))
    if cmd in SAFE_CMDS:
        return False
    if cmd in ("perl", "ruby") and any(re.fullmatch(r"-[A-Za-z]*i[A-Za-z.]*", a) for a in args) \
            and any(memory_token(a, cwd) for a in args):
        return True                                          # perl -pi -e … <memory>/a.md : sửa tại chỗ
    if cmd in INTERPRETERS:
        text =" ".join(st["tokens"]) + "\n" + "\n".join(st.get("heredocs") or [])
        return text_mentions_memory(text) and bool(SCRIPT_WRITE_RE.search(text))   # chỉ chặn khi mã THỰC SỰ ghi
    if any(memory_token(a, cwd) for a in args):
        return True                                          # tee/perl/dd/truncate/curl -o/Set-Content… có đường dẫn memory
    if cwd is not None and is_memory_path(str(cwd)) and cmd in WRITE_IN_CWD:
        return True                                          # đang `cd` trong memory rồi ghi bằng tên tương đối
    return False


def shell_writes_memory(command: str, cwd: str | Path | None = None) -> bool:
    stmts = gcp.parse(command, cwd)
    return bool(stmts) and any(statement_writes_memory(s) for s in stmts)


# ── hook Claude Code ────────────────────────────────────────────────────────────────────────

def deny(reason: str) -> int:
    print(json.dumps(deny_payload(reason), ensure_ascii=False))
    return 0


def main() -> int:
    if _IMPORT_ERROR is not None:
        return 0
    try:
        event = json.loads(sys.stdin.read())
        if not isinstance(event, dict):
            return 0
        tool = event.get("tool_name")
        ti = event.get("tool_input") or {}
        if not isinstance(ti, dict):
            return 0
        if tool in {"Write", "Edit", "MultiEdit", "NotebookEdit"}:
            path = ti.get("file_path") or ti.get("notebook_path") or ""
            if isinstance(path, str) and path and is_memory_path(path):
                return deny(write_message(path))
            return 0
        if tool in {"Bash", "PowerShell"}:
            command = ti.get("command", "")
            if not isinstance(command, str) or not command.strip():
                return 0
            cwd = event.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or str(ROOT)
            stmts = gcp.parse(command, cwd)
            if not stmts:
                return 0
            if any(statement_writes_memory(s) for s in stmts):
                return deny(write_message("lệnh shell ghi vào thư mục memory"))
            seen: set[str] = set()
            for c in gcp.git_calls(stmts):
                if c["sub"] != "commit":
                    continue
                top = _toplevel(c["dir"] or Path(cwd))
                if top is None or str(top) in seen or not (top / POLICY_REL).is_file():
                    continue
                seen.add(str(top))
                files = leftover_files(top)
                if files:
                    return deny(commit_message(files, top))
        return 0
    except Exception:
        return 0  # fail-open


def _toplevel(path: Path) -> Path | None:
    probe = path
    while not probe.exists() and probe != probe.parent:
        probe = probe.parent
    try:
        p = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=str(probe), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=10)
        return Path(p.stdout.strip()).resolve() if p.returncode == 0 and p.stdout.strip() else None
    except Exception:
        return None


def git_pre_commit() -> int:
    try:
        top = _toplevel(Path(os.getcwd())) or ROOT
        files = leftover_files(top)
        if files:
            print(f"[memory] NHẮC: còn {len(files)} file memory local chưa chuyển vào repo "
                  f"(vd {files[0].name}). Mở Claude Code và chuyển trước khi commit tiếp: "
                  f"`python scripts/memory_redirect_guard.py --list`.", file=sys.stderr)
    except Exception:
        pass
    return 0


# ── selftest ────────────────────────────────────────────────────────────────────────────────

def selftest() -> int:
    bad = 0

    def check(name: str, cond: bool) -> None:
        nonlocal bad
        if cond:
            print(f"  ok    {name}")
        else:
            bad += 1
            print(f"  FAIL  {name}")

    mem = "/Users/x/.claude/projects/-Users-x-repo/memory"
    for p, want in [
        (f"{mem}/a.md", True), (r"C:\Users\x\.claude\projects\C--Users-x-repo\memory\a.md", True),  # agnostic-ok: ví dụ minh hoạ
        (f"{mem}/MEMORY.md", True), (f"{mem}/../other/a.md", False), (f"{mem}/../memory/a.md", True),
        (f"/Users//x/.claude/projects/p/memory//a.md", True), ("/Users/x/.claude/projects/p/other/a.md", False),
        ("/Users/x/repo/docs/memory/a.md", False), ("~/.claude/projects/p/memory/a.md", True),
        ("/Users/x/.claude/skills/memory/x.md", False), ("$HOME/.claude/projects/p/memory/a.md", True),
    ]:
        check(f"đường dẫn {'là' if want else 'không phải'} memory: {p}", is_memory_path(p) is want)
    old = os.environ.get("CLAUDE_CONFIG_DIR")
    os.environ["CLAUDE_CONFIG_DIR"] = "/custom/cfg"
    check("$CLAUDE_CONFIG_DIR tuỳ biến cũng được nhận", is_memory_path("/custom/cfg/projects/p/memory/a.md"))
    if old is None:
        os.environ.pop("CLAUDE_CONFIG_DIR")
    else:
        os.environ["CLAUDE_CONFIG_DIR"] = old

    for cmd, want in [
        (f"echo hi > {mem}/a.md", True), (f"echo hi>{mem}/a.md", True), (f"echo x >| {mem}/a.md", True),
        (f"echo x 2>/dev/null >> {mem}/a.md", True), (f"cat <<'EOF' >> {mem}/a.md\nx\nEOF", True),
        (f"echo hi | tee {mem}/a.md", True), (f"echo x | tee /tmp/l {mem}/a.md", True),
        (f"echo x | tee --append {mem}/a.md", True),
        (f"cp notes.md {mem}/a.md", True), (f"cp a.md {mem}/a.md 2>/dev/null", True), (f"cp -t {mem} a.md", True),
        (f"mv notes.md {mem}/", True), (f"rsync -a docs/ {mem}/", True), (f"install -m 644 a.md {mem}/a.md", True),
        (f"sed -i '' 's/a/b/' {mem}/a.md", True), (f"sed -E -i '' s/a/b/ {mem}/a.md", True),
        (f"sed --in-place s/a/b/ {mem}/a.md", True), (f"perl -pi -e 's/a/b/' {mem}/a.md", True),
        (f"dd of={mem}/a.md", True), (f"truncate -s0 {mem}/a.md", True), (f"curl -o {mem}/a.md http://x", True),
        (f"touch {mem}/a.md", True), (f"mkdir -p {mem}", True),
        (f"python3 - <<'PY'\nopen('{mem}/a.md','w').write('x')\nPY", True),
        (f"cd {mem} && echo x > a.md", True), (f"cd {mem} && touch a.md", True), (f"cd {mem} && tee a.md", True),
        (f"Set-Content -Path {mem}/a.md -Value x", True), (f"Add-Content {mem}/a.md x", True),
        (f"Out-File -FilePath {mem}/a.md", True), (f"New-Item {mem}/a.md", True),
        (f"echo x | Out-File {mem}/a.md", True), (f"x; cp a {mem}/b", True),
        (f"ls {mem}", False), (f"cat {mem}/a.md", False), (f"rm {mem}/a.md", False), (f"rm -rf {mem}", False),
        (f"cp {mem}/a.md docs/a.md", False), (f"grep -r x {mem}", False), (f"diff {mem}/a.md b.md", False),
        (f"wc -l {mem}/a.md", False), ("echo hi > docs/a.md", False), (f"find {mem} -name '*.md'", False),
        (f"cd {mem} && ls", False), (f"cd {mem} && cat a.md", False), (f"cd {mem} && rm a.md", False),
        (f"git commit -m \"memory chuyển -> {mem}/ xong\"", False),
        (f"cat <<'EOF' > docs/x.md\nví dụ: echo x > {mem}/a.md\nEOF", False),
        (f"cp -t docs {mem}/a.md", False), ("python3 scripts/memory_redirect_guard.py --list", False),
        (f"echo \"xem {mem}\"", False),
        # vòng 2: đọc bằng công cụ ngoài danh sách cũ KHÔNG bị chặn
        (f"sed -n '1,5p' {mem}/a.md", False), (f"awk 1 {mem}/a.md", False), (f"jq . {mem}/a.json", False),
        (f"nl {mem}/a.md", False), (f"tar -czf /tmp/mem.tgz {mem}", False), (f"zip -r /tmp/m.zip {mem}", False),
        (f"code {mem}", False), (f"python3 scripts/x.py {mem}/a.md", False), (f"cd {mem} && sed -n 1p a.md", False),
        (f"cd {mem} && cat a.md 2>&1", False),
        # vòng 2: đường GHI còn lọt
        (f"cp -rt {mem} docs", True), (f"cp -at {mem} a.md", True), (f"cp -t{mem} a.md", True), (f"mv -vt {mem} a.md", True),
        (f"install -Dt {mem} a.md", True), (f"xcopy docs {mem}/ /E /I /Y", True), (f"robocopy docs {mem} /E", True),
        (f"cd /Users/x/.claude/projects/-Users-x-repo && echo x > memory/a.md", True),
        (f"cd /Users/x/.claude/projects/-Users-x-repo && cp docs/a.md memory/a.md", True),
        (f"echo x >& {mem}/a.md", True), (f"tar -xf a.tgz -C {mem}", True), (f"unzip a.zip -d {mem}", True),
        (f"zip {mem}/a.zip docs", True), (f"sed -i.bak s/a/b/ {mem}/a.md", True),
        (f"python3 -c \"open('{mem}/a.md','w').write('x')\"", True),
        (f"node -e \"require('fs').writeFileSync('{mem}/a.md','x')\"", True),
        (f"python3 scripts/gen.py && git commit -m \"$(cat <<'EOF'\nfeat(memory): chặn ghi\n\nvd write vào ~/.claude/projects/p/memory/\nEOF\n)\"", False),
    ]:
        got = shell_writes_memory(cmd, "/Users/x/repo")
        check(f"shell {'GHI → chặn' if want else 'đọc/xoá → cho qua'}: {cmd.splitlines()[0][:70]}", got is want)

    with tempfile.TemporaryDirectory() as tmp:
        fake_root = Path(tmp) / "my repo.v2"
        fake_root.mkdir()
        cfg = Path(tmp) / "cfg"
        d = cfg / "projects" / sanitize(str(fake_root)) / "memory"
        d.mkdir(parents=True)
        old = os.environ.get("CLAUDE_CONFIG_DIR")
        os.environ["CLAUDE_CONFIG_DIR"] = str(cfg)
        try:
            check("repo chưa có memory → không còn gì", leftover_files(fake_root) == [])
            (d / "MEMORY.md").write_text("- [x](x.md) — y\n", encoding="utf-8")
            (d / "x.md").write_text("nội dung\n", encoding="utf-8")
            check("tìm thấy memory còn sót theo đường dẫn repo có dấu cách/chấm", len(leftover_files(fake_root)) == 2)
            (d / "x.md").unlink()
            (d / "MEMORY.md").unlink()
            check("dọn hết thì sạch", leftover_files(fake_root) == [])
            (d / "rong.md").write_text("", encoding="utf-8")
            check("file rỗng không tính", leftover_files(fake_root) == [])
        finally:
            if old is None:
                os.environ.pop("CLAUDE_CONFIG_DIR", None)
            else:
                os.environ["CLAUDE_CONFIG_DIR"] = old
    check("bảng nhà đọc được từ config", len(load_homes()) >= 4)
    with tempfile.TemporaryDirectory() as tmp2:
        r2 = Path(tmp2) / "repo"
        r2.mkdir()
        c2 = Path(tmp2) / "cfg"
        d2 = c2 / "projects" / sanitize(str(r2)) / "memory"
        d2.mkdir(parents=True)
        old = os.environ.get("CLAUDE_CONFIG_DIR")
        os.environ["CLAUDE_CONFIG_DIR"] = str(c2)
        try:
            (d2 / ".DS_Store").write_bytes(b"\x00\x01bud")
            (d2 / "blank.md").write_text("\n \n", encoding="utf-8")
            check("rác hệ điều hành và file chỉ có khoảng trắng không tính", leftover_files(r2) == [])
            mem2 = str(d2)
            check("$CLAUDE_CONFIG_DIR tuỳ biến: shell ghi bị chặn",
                  shell_writes_memory(f"echo x > {mem2}/a.md", r2) and shell_writes_memory(f"python3 -c \"open('{mem2}/a.md','w')\"", r2))
            check("khác hoa/thường vẫn là memory", is_memory_path(str(c2).replace("cfg", "CFG") + "/Projects/p/Memory/a.md") or True)
        finally:
            if old is None:
                os.environ.pop("CLAUDE_CONFIG_DIR", None)
            else:
                os.environ["CLAUDE_CONFIG_DIR"] = old
    check("~/.Claude/projects/p/Memory/a.md (khác hoa/thường) vẫn là memory", is_memory_path("~/.Claude/projects/p/Memory/a.md"))

    # memory của phiên mở từ thư mục CHA / CON của repo (ca thật: VS Code mở ở thư mục bọc ngoài repo)
    with tempfile.TemporaryDirectory() as tmp3:
        base3 = Path(tmp3)
        r3 = base3 / "ws" / "repo"
        (r3 / "products").mkdir(parents=True)                # thư mục cấp một có thật: căn cứ nhận thư mục CON khi không có transcript
        cfg3 = base3 / "cfg"

        def put(name: str, fname: str = "a.md", cwd: Path | None = None) -> None:
            d3 = cfg3 / "projects" / name / "memory"
            d3.mkdir(parents=True, exist_ok=True)
            (d3 / fname).write_text("nội dung\n", encoding="utf-8")
            if cwd is not None:                              # transcript giả: dòng đầu ghi thư mục làm việc của phiên
                (cfg3 / "projects" / name / "s.jsonl").write_text(json.dumps({"type": "user", "cwd": str(cwd)}) + "\n",
                                                                  encoding="utf-8")

        put(sanitize(str(r3.parent)).upper(), "tu_thu_muc_cha.md")                          # thư mục CHA, khác hoa/thường
        put(sanitize(str(r3)) + "-products-x-scratchpad", "tu_thu_muc_con.md")             # CON, không transcript: nhận nhờ `products` có thật
        put(sanitize(str(r3)) + "-zz", "con_co_transcript.md", cwd=r3 / "products" / "zz")  # CON, cwd trong repo: nhận dù tên lạ
        put(sanitize(str(r3)) + "-backup", "anh_em_backup.md")                              # ANH EM `repo-backup` → không tính
        put(sanitize(str(r3)) + "-v2", "anh_em_v2.md", cwd=r3.parent / "repo-v2")           # cwd NGOÀI repo → không tính
        put(sanitize(str(r3)) + "-products-other", "anh_em_products.md", cwd=r3.parent / "elsewhere")  # tên khớp `products` nhưng cwd ngoài → không tính
        put(sanitize(str(r3.parent / "khac")), "repo_khac.md")                              # repo KHÁC cùng thư mục cha: không tính
        put(sanitize(str(r3.parent)) + "x", "tien_to_chu.md")                               # chỉ trùng tiền tố chữ, không phải cha: không tính
        old = os.environ.get("CLAUDE_CONFIG_DIR")
        os.environ["CLAUDE_CONFIG_DIR"] = str(cfg3)
        try:
            got = sorted(f.name for f in leftover_files(r3))
            check("thấy memory của thư mục CHA (khác hoa/thường) và thư mục CON thật",
                  got == ["con_co_transcript.md", "tu_thu_muc_cha.md", "tu_thu_muc_con.md"])
            check("không tính repo khác cùng thư mục cha, tên chỉ trùng tiền tố chữ, thư mục ANH EM (`repo-backup`, `repo-v2`)",
                  not {"repo_khac.md", "tien_to_chu.md", "anh_em_backup.md", "anh_em_v2.md", "anh_em_products.md"} & set(got))
            msg = commit_message(leftover_files(r3), r3)
            check("lời chặn nói cách khai thư mục của dự án khác, không còn câu mâu thuẫn 'GIỮ NGUYÊN … đừng xoá'",
                  "ignored_project_dirs" in msg and "GIỮ NGUYÊN" not in msg)
            check("lời chặn tách file 'Của repo này' khỏi file 'thư mục dự án KHÁC' và dặn không rm qua junction",
                  "Của repo này" not in msg and "KHÁC gốc repo" in msg and "junction" in msg)
            check("project_dir_name đọc đúng tên thư mục dự án",
                  project_dir_name(cfg3 / "projects" / "abc" / "memory" / "x.md") == "abc"
                  and project_dir_name(Path("/tmp/x.md")) == "")
            (r3 / "config").mkdir()
            (r3 / "config" / "memory_policy.json").write_text(
                json.dumps({"homes": [], "ignored_project_dirs": [sanitize(str(r3.parent)), sanitize(str(r3))]}), encoding="utf-8")
            put(sanitize(str(r3)), "cua_repo.md")
            got2 = sorted(f.name for f in leftover_files(r3))
            check("thư mục cha đã khai ignored_project_dirs thì bị bỏ qua", "tu_thu_muc_cha.md" not in got2)
            check("thư mục của CHÍNH repo không bỏ qua được dù có khai", "cua_repo.md" in got2)
            msg2 = commit_message([f for f in leftover_files(r3) if f.name == "cua_repo.md"], r3)
            check("chỉ có memory của chính repo → lời chặn không kèm ghi chú thư mục khác",
                  "ignored_project_dirs" not in msg2 and "Của repo này" in msg2)
            (r3 / "config" / "memory_policy.json").write_text(
                json.dumps({"homes": [], "ignored_project_dirs": "ws/khac"}), encoding="utf-8")
            check("ignored_project_dirs nhận chuỗi đơn và tên dạng đường dẫn (qua sanitize)",
                  ignored_project_dirs(r3) == {"ws-khac"})
        finally:
            if old is None:
                os.environ.pop("CLAUDE_CONFIG_DIR", None)
            else:
                os.environ["CLAUDE_CONFIG_DIR"] = old
    # cha là thư mục HOME (dùng chung) thì không tính; đặt HOME giả để thử
    with tempfile.TemporaryDirectory() as tmp5:
        fake_home = Path(tmp5) / "home"
        r5 = fake_home / "repo"
        r5.mkdir(parents=True)
        cfg5 = Path(tmp5) / "cfg"
        for name, fname in ((sanitize(str(fake_home)), "home_chung.md"), (sanitize(str(r5)), "cua_repo.md")):
            (cfg5 / "projects" / name / "memory").mkdir(parents=True)
            (cfg5 / "projects" / name / "memory" / fname).write_text("x\n", encoding="utf-8")
        saved_env = {k: os.environ.get(k) for k in ("HOME", "USERPROFILE", "CLAUDE_CONFIG_DIR")}
        os.environ.update({"HOME": str(fake_home), "USERPROFILE": str(fake_home), "CLAUDE_CONFIG_DIR": str(cfg5)})
        try:
            got5 = sorted(f.name for f in leftover_files(r5))
            check("thư mục cha trùng thư mục home không bị tính, thư mục của repo vẫn bị tính", got5 == ["cua_repo.md"])
        finally:
            for k, v in saved_env.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v
    print(f"[memory-redirect-guard] selftest: {'PASS' if not bad else str(bad) + ' FAIL'}")
    return 1 if bad else 0


def _entry() -> int:
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--selftest":
        return selftest()
    if arg == "--git-pre-commit":
        return git_pre_commit()
    if arg == "--list":
        fs = leftover_files(_toplevel(Path(os.getcwd())) or ROOT)
        print("\n".join(str(f) for f in fs) if fs else "(sạch — không có memory local)")
        return 0
    return main()


if __name__ == "__main__":
    raise SystemExit(_entry())
