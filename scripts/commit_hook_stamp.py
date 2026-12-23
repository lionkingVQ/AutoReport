#!/usr/bin/env python3
"""Dấu "hook của Claude Code đã thấy lệnh commit này" — để tầng git biết phiên có hook hay không.

VÌ SAO (đo 28/10/2026 trên máy Leader MKT): khoảng 2/3 lệnh `git commit` chạy trong phiên Claude Code mở từ thư mục CHA
của repo (VS Code mở thư mục bọc ngoài repo). Ở đó `.claude/settings.json` của repo KHÔNG nạp: không có cổng nhánh, message,
memory, nhất quán và cũng không có `CLAUDE.md` của repo — đo được 0 hook trong cả 8 phiên kiểu này, so với hàng trăm lượt hook
ở phiên mở đúng thư mục repo. Phiên như vậy không tự biết mình đang thiếu hook, còn tầng git (`.githooks/pre-commit`) không
biết phiên là gì. Hai nửa nối nhau bằng một dấu nhỏ:

  1. `main()` — cổng ĐẦU TIÊN của chuỗi `hook_dispatch.py bash`: thấy lệnh `git commit` thì ghi dấu (id phiên + giờ) vào
     `<git-common-dir>/claude-hook-stamps/<id-phiên>` của ĐÚNG repo mà lệnh commit nhắm tới (`git -C <repo>` / `cd <repo>`
     cũng được tính). Không in gì, không bao giờ chặn.
  2. `--git-pre-commit` — gọi từ `.githooks/pre-commit`: commit đến từ một phiên Claude Code (có biến môi trường
     `CLAUDE_CODE_SESSION_ID`) mà KHÔNG có dấu của phiên đó → in NHẮC ra stderr: phiên có thể chưa đi qua hook của repo,
     mở lại Claude Code ở đúng thư mục repo. Commit gõ tay / bấm nút IDE / Codex (không có biến phiên) thì im. Luôn thoát 0 —
     chỉ nhắc, không bao giờ chặn commit.

Mỗi phiên MỘT file nhỏ (không có file chung để đọc-sửa-ghi nên hai phiên cùng commit không làm mất dấu của nhau), nằm trong
`.git/` (không bao giờ commit), giữ 30 phiên gần nhất. Một cổng hook bị tắt im lặng (lỗi nạp, thiếu Git Bash, hook chưa duyệt)
cũng để lại đúng dấu hiệu này: có commit mà không có dấu → nhắc. Commit gián tiếp (script tự gọi `git commit`, alias, `xargs`)
không được nhận ra nên cũng không có dấu — vì vậy lời nhắc chỉ là NHẮC, không khẳng định chắc.

FAIL-OPEN: mọi lỗi → cho qua, không in gì.

Dùng:
    python scripts/commit_hook_stamp.py --git-pre-commit    # (.githooks/pre-commit)
    python scripts/commit_hook_stamp.py --selftest
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

try:
    import git_command_parse as gcp
except Exception:  # pragma: no cover — cổng không được chết vì thiếu file phụ
    gcp = None  # type: ignore

if sys.platform == "win32":
    for _s in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

STAMP_DIR = "claude-hook-stamps"
KEEP = 30                      # số phiên giữ lại
FRESH_SECONDS = 6 * 3600       # dấu còn hiệu lực bao lâu
MAX_PARSE_CHARS = 50_000       # lệnh dài hơn thì khỏi tách cú pháp (một lần tách ~10 giây ở 300 KB), lùi về regex
# Khoảng cách giữa `git` và `commit` bị chặn trần: không có trần thì một dòng hàng nghìn chữ `git` mà `commit` nằm ngoài cụm
# làm regex chạy bậc hai (cổng này đứng đầu chuỗi, treo là cả chuỗi hết hạn 120 giây).
FALLBACK_COMMIT_RE = re.compile(r"\bgit\b[^\n;&|]{0,200}?\bcommit\b")


def commit_call_dirs(command: str, cwd: str | None) -> list:
    """Thư mục (hoặc None = dùng cwd) của từng lệnh `git commit` thật trong `command`; `[]` nếu không có lệnh commit.

    "Thật" = đúng cú pháp shell, không tính chữ "git commit" nằm trong nội dung (echo, heredoc, grep…).
    """
    if not command or "commit" not in command:
        return []
    if gcp is not None and len(command) <= MAX_PARSE_CHARS:
        try:
            stmts = gcp.parse(command, cwd)
        except Exception:
            stmts = None
        if stmts is not None:
            return [c.get("dir") for c in gcp.git_calls(stmts) if c.get("sub") == "commit"]
    # Không tách được (nháy lệch, lệnh quá dài): nới tay — ghi dấu thừa là vô hại.
    return [None] if FALLBACK_COMMIT_RE.search(command) else []


def is_commit_command(command: str, cwd: str | None) -> bool:
    return bool(commit_call_dirs(command, cwd))


def session_ids(event: dict | None = None) -> list[str]:
    out: list[str] = []
    for v in ((event or {}).get("session_id"), os.environ.get("CLAUDE_CODE_SESSION_ID"),
              os.environ.get("CLAUDE_CODE_HOST_SESSION_ID")):
        if isinstance(v, str) and v.strip() and v.strip() not in out:
            out.append(v.strip())
    return out


def git_common_dir(cwd: str | os.PathLike) -> Path | None:
    try:
        p = subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=str(cwd), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=10)
        d = p.stdout.strip()
        if p.returncode != 0 or not d:
            return None
        path = Path(d)
        return (path if path.is_absolute() else Path(cwd) / path).resolve()
    except Exception:
        return None


def _stamp_file(gitdir: Path, session_id: str) -> Path:
    return gitdir / STAMP_DIR / (re.sub(r"[^A-Za-z0-9._-]", "_", session_id)[:100] or "_")


def _read_ts(path: Path) -> float | None:
    try:
        return float(path.read_text(encoding="utf-8").strip())
    except (OSError, ValueError):
        return None


def load_stamps(gitdir: Path) -> dict[str, float]:
    """{tên file dấu: giờ ghi} của mọi phiên đang có dấu."""
    out: dict[str, float] = {}
    try:
        for p in (gitdir / STAMP_DIR).iterdir():
            ts = _read_ts(p)
            if ts is not None:
                out[p.name] = ts
    except OSError:
        pass
    return out


def write_stamp(gitdir: Path, ids: list[str], now: float | None = None) -> None:
    d = gitdir / STAMP_DIR
    try:
        d.mkdir(exist_ok=True)
    except OSError:
        return
    t = int(now if now is not None else time.time())
    for i in ids:
        target = _stamp_file(gitdir, i)
        fd, tmp = tempfile.mkstemp(prefix=".tmp-", dir=str(d))
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                fh.write(str(t))
            os.replace(tmp, target)
        except OSError:
            try:
                os.unlink(tmp)
            except OSError:
                pass
    stamps = load_stamps(gitdir)
    if len(stamps) > KEEP:
        for name, _ts in sorted(stamps.items(), key=lambda kv: kv[1], reverse=True)[KEEP:]:
            try:
                (d / name).unlink()
            except OSError:
                pass


def has_fresh_stamp(gitdir: Path, ids: list[str], now: float | None = None) -> bool:
    t = now if now is not None else time.time()
    for i in ids:
        ts = _read_ts(_stamp_file(gitdir, i))
        if ts is not None and t - ts <= FRESH_SECONDS:
            return True
    return False


# ── hook Claude Code (cổng đầu chuỗi bash) ─────────────────────────────────────────────────

def main() -> int:
    try:
        event = json.loads(sys.stdin.read())
        if not isinstance(event, dict) or event.get("tool_name") not in ("Bash", "PowerShell"):
            return 0
        command = (event.get("tool_input") or {}).get("command", "")
        cwd = event.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or str(ROOT)
        if not isinstance(command, str):
            return 0
        dirs = commit_call_dirs(command, cwd)
        if not dirs:
            return 0
        ids = session_ids(event)
        if not ids:
            return 0
        seen: set[Path] = set()
        for d in dirs:
            where = Path(d) if d else Path(cwd)
            if not where.is_absolute():
                where = Path(cwd) / where
            gitdir = git_common_dir(where) or (git_common_dir(cwd) if d else None)
            if gitdir is not None and gitdir not in seen:
                seen.add(gitdir)
                write_stamp(gitdir, ids)
    except Exception:
        pass
    return 0


# ── tầng git (.githooks/pre-commit) ────────────────────────────────────────────────────────

def warning_text(top: str) -> str:
    return (
        "[hook-coverage] NHẮC — lần commit này chạy trong một phiên Claude Code mà hook của repo CHƯA thấy lệnh commit "
        "(không có dấu của cổng PreToolUse). Thường do phiên mở từ thư mục CHA của repo: `.claude/settings.json` và CLAUDE.md "
        "của repo không nạp ở đó nên các cổng nhánh/message/memory/nhất quán của Claude Code không chạy trong phiên đó "
        "(cổng của tầng git vừa chạy xong vẫn có hiệu lực). Hook bị tắt im lặng hoặc commit do một script khác tự gọi cũng "
        "để lại đúng dấu hiệu này; tự gõ lệnh commit trong terminal tích hợp của Claude Code thì bỏ qua nhắc này. "
        f"Muốn phiên có đủ cổng: mở Claude Code ở đúng thư mục repo ({top}). Commit này vẫn đi tiếp."
    )


def git_pre_commit() -> int:
    try:
        ids = session_ids(None)
        if not ids:
            return 0                                   # commit gõ tay / IDE / Codex: không có phiên Claude Code để đối chiếu
        gitdir = git_common_dir(os.getcwd())
        if gitdir is None or has_fresh_stamp(gitdir, ids):
            return 0
        top = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, encoding="utf-8",
                             errors="replace", timeout=10).stdout.strip() or str(ROOT)
        print(warning_text(top), file=sys.stderr)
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

    for cmd, want in [
        ("git commit -m x", True), ("git -C sub commit -m x", True), ("cd a && git add . && git commit -m y", True),
        ("git -c user.name=a commit --amend --no-edit", True), ("(git commit -m z)", True),
        ("echo git commit", False), ("git log --grep=commit", False), ("git status", False),
        ("cat <<'EOF'\ngit commit -m trong-noi-dung\nEOF", False), ("python3 x.py --commit", False), ("", False),
    ]:
        check(f"nhận diện lệnh commit {'→ có' if want else '→ không'}: {cmd.splitlines()[0][:48] if cmd else '(rỗng)'}",
              is_commit_command(cmd, str(ROOT)) is want)

    # Nhánh lùi (không tách được cú pháp) không được chạy bậc hai: 8000 chữ `git` + nháy lệch, `commit` nằm xa.
    nasty = "echo 'x " + "git " * 8000 + "\n" + "z" * 300 + " commit"
    t0 = time.time()
    FALLBACK_COMMIT_RE.search(nasty)
    check("regex lùi chạy tuyến tính trên dòng hàng nghìn chữ git (dưới 0,5 giây)", time.time() - t0 < 0.5)
    check("lệnh quá dài → lùi về regex, vẫn nhận ra commit", is_commit_command("git commit -m " + "x" * (MAX_PARSE_CHARS + 10), str(ROOT)))

    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / "r"
        repo.mkdir()
        other = Path(tmp) / "o"
        other.mkdir()
        try:
            for r in (repo, other):
                subprocess.run(["git", "init", "-q"], cwd=str(r), check=True, capture_output=True, timeout=30)
        except Exception:
            print("  (bỏ qua phần dấu: không chạy được git init)")
            print(f"[commit-hook-stamp] selftest: {'PASS' if not bad else str(bad) + ' FAIL'}")
            return 1 if bad else 0
        gd = git_common_dir(repo)
        gd_other = git_common_dir(other)
        check("tìm được thư mục .git chung", gd is not None and gd.name == ".git")
        if gd is not None and gd_other is not None:
            check("chưa có dấu → chưa có phiên nào được thấy", not has_fresh_stamp(gd, ["s1"]))
            write_stamp(gd, ["s1"], now=1000.0)
            check("ghi dấu rồi thì thấy (còn hạn)", has_fresh_stamp(gd, ["s1"], now=1000.0 + 60))
            check("dấu quá hạn thì không tính", not has_fresh_stamp(gd, ["s1"], now=1000.0 + FRESH_SECONDS + 5))
            check("phiên khác không mượn dấu của phiên này", not has_fresh_stamp(gd, ["s2"], now=1000.0 + 60))
            write_stamp(gd, ["a/b c:d"], now=1000.0)
            check("id phiên có ký tự lạ vẫn ghi/đọc được", has_fresh_stamp(gd, ["a/b c:d"], now=1000.0 + 5))
            for n in range(KEEP + 5):
                write_stamp(gd, [f"p{n}"], now=2000.0 + n)
            check(f"chỉ giữ {KEEP} phiên mới nhất", len(load_stamps(gd)) == KEEP and not has_fresh_stamp(gd, ["s1"], now=1000.0 + 60))
            check("phiên mới nhất vẫn còn dấu", has_fresh_stamp(gd, [f"p{KEEP + 4}"], now=2000.0 + KEEP + 5))

            old = {k: os.environ.get(k) for k in ("CLAUDE_CODE_SESSION_ID", "CLAUDE_CODE_HOST_SESSION_ID")}
            os.environ.pop("CLAUDE_CODE_HOST_SESSION_ID", None)
            try:
                os.environ.pop("CLAUDE_CODE_SESSION_ID", None)
                check("hook gate: ghi dấu theo session_id của bản tin cho lệnh commit",
                      _run_main({"tool_name": "Bash", "tool_input": {"command": "git commit -m x"}, "cwd": str(repo),
                                 "session_id": "evt-1"}) == 0 and has_fresh_stamp(gd, ["evt-1"]))
                _run_main({"tool_name": "Bash", "tool_input": {"command": "git status"}, "cwd": str(repo), "session_id": "evt-2"})
                check("hook gate: lệnh không phải commit thì không ghi dấu", not has_fresh_stamp(gd, ["evt-2"]))
                _run_main({"tool_name": "Read", "tool_input": {}, "cwd": str(repo), "session_id": "evt-3"})
                check("hook gate: tool khác không ghi dấu", not has_fresh_stamp(gd, ["evt-3"]))
                check("hook gate: bản tin rác → thoát 0, không nổ", _run_main("không phải JSON") == 0)

                _run_main({"tool_name": "Bash", "tool_input": {"command": f"git -C {other.as_posix()} commit -m x"},
                           "cwd": str(repo), "session_id": "evt-4"})
                check("git -C <repo khác> commit → dấu nằm ở repo ĐƯỢC commit, không ở cwd",
                      has_fresh_stamp(gd_other, ["evt-4"]) and not has_fresh_stamp(gd, ["evt-4"]))
                _run_main({"tool_name": "Bash", "tool_input": {"command": f"cd {other.as_posix()} && git commit -m x"},
                           "cwd": str(repo), "session_id": "evt-5"})
                check("cd <repo khác> && git commit → dấu nằm ở repo đích",
                      has_fresh_stamp(gd_other, ["evt-5"]) and not has_fresh_stamp(gd, ["evt-5"]))

                cwd0 = os.getcwd()
                os.chdir(repo)
                try:
                    check("tầng git: không có biến phiên → im, thoát 0", _capture_git_pre_commit() == ("", 0))
                    os.environ["CLAUDE_CODE_SESSION_ID"] = "evt-1"
                    check("tầng git: phiên CÓ dấu → im", _capture_git_pre_commit() == ("", 0))
                    os.environ["CLAUDE_CODE_SESSION_ID"] = "khong-co-dau"
                    err, rc = _capture_git_pre_commit()
                    check("tầng git: phiên KHÔNG có dấu → nhắc (stderr) nhưng thoát 0, không chặn",
                          rc == 0 and "[hook-coverage]" in err and "thư mục CHA" in err)
                finally:
                    os.chdir(cwd0)
            finally:
                for k, v in old.items():
                    if v is None:
                        os.environ.pop(k, None)
                    else:
                        os.environ[k] = v
    print(f"[commit-hook-stamp] selftest: {'PASS' if not bad else str(bad) + ' FAIL'}")
    return 1 if bad else 0


def _run_main(event) -> int:
    import io
    saved = sys.stdin
    try:
        sys.stdin = io.StringIO(event if isinstance(event, str) else json.dumps(event))
        return main()
    finally:
        sys.stdin = saved


def _capture_git_pre_commit() -> tuple[str, int]:
    import io
    saved = sys.stderr
    buf = io.StringIO()
    try:
        sys.stderr = buf
        rc = git_pre_commit()
    finally:
        sys.stderr = saved
    return buf.getvalue(), rc


def _entry() -> int:
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--selftest":
        return selftest()
    if arg == "--git-pre-commit":
        return git_pre_commit()
    return main()


if __name__ == "__main__":
    raise SystemExit(_entry())
