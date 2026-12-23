#!/usr/bin/env python3
"""Claude Code PreToolUse hook — LUÔN pull trước khi push.

Bắt mọi lệnh `git push` chạy qua Bash/PowerShell. Trước khi cho push:
  1. `git fetch` nhánh hiện tại từ remote.
  2. Local KHÔNG tụt sau remote → cho push luôn (im lặng).
  3. Local tụt sau remote:
     - worktree sạch  → tự `git pull --rebase` rồi cho push (báo 1 dòng).
     - worktree bẩn / rebase dính conflict → CHẶN, báo rõ cần xử lý gì.
       (Conflict thì tự `git rebase --abort` để repo về trạng thái sạch —
        không để repo kẹt giữa chừng, theo luật "không tự vượt cổng".)

Fail-open by design: không phải repo git / chưa có upstream / lỗi mạng / exception
→ exit 0, KHÔNG chặn (tránh vỡ luồng làm việc bình thường).
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

REPO_ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parent.parent)

# `git push`, kể cả dạng `git -C <dir> push`. Không dính `echo "git push"` thường gặp
# vì vẫn cần token `git` đứng đầu cụm.
GIT_PUSH = re.compile(r"\bgit\s+(?:-[A-Za-z-]+(?:=\S+)?\s+|-C\s+\S+\s+)*push\b")
DRY_RUN = re.compile(r"\bgit\s[^|;&]*\bpush\b[^|;&]*--dry-run\b")

NET_TIMEOUT = 45

try:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import git_command_parse as _gcp
except Exception:  # pragma: no cover
    _gcp = None


def _is_real_push(command, cwd):
    """Có đúng là một lời gọi `git push` thật không (không tính dry-run)?

    Bộ lọc regex ở trên khớp chữ "git push" ở BẤT KỲ đâu trong lệnh nên chặn oan mọi lệnh chỉ NHẮC tới nó
    (grep, echo, ghi tài liệu về cổng này, heredoc). Tách lệnh đúng cú pháp rồi mới kết luận; không tách
    được thì giữ hành vi cũ (coi là push) để không nới lỏng cổng.
    """
    if _gcp is None:
        return True
    stmts = _gcp.parse(command, cwd)
    if stmts is None:
        return True
    for c in _gcp.git_calls(stmts):
        if c["sub"] == "push" and not any(a in ("--dry-run", "-n") for a in c["args"]):
            return True
    return False


def git(*args, timeout=15):
    """Chạy git trong repo root. Trả (rc, stdout+stderr). Lỗi hạ tầng → rc=-1."""
    try:
        p = subprocess.run(
            ["git", *args],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
        )
        return p.returncode, ((p.stdout or "") + (p.stderr or "")).strip()
    except Exception:
        return -1, ""


def deny(reason):
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": reason,
                }
            },
            ensure_ascii=False,
        )
    )
    return 0


def note(message):
    print(json.dumps({"systemMessage": message}, ensure_ascii=False))
    return 0


def main() -> int:
    try:
        event = json.loads(sys.stdin.read())
        if not isinstance(event, dict):
            return 0
        if event.get("tool_name") not in {"Bash", "PowerShell"}:
            return 0
        tool_input = event.get("tool_input") or {}
        command = tool_input.get("command") if isinstance(tool_input, dict) else None
        if not isinstance(command, str) or not command:
            return 0
        if not GIT_PUSH.search(command):
            return 0
        if not _is_real_push(command, event.get("cwd") or REPO_ROOT):
            return 0  # chữ "git push" chỉ nằm trong nội dung (echo, grep, văn bản, heredoc) — không phải lệnh push

        rc, branch = git("rev-parse", "--abbrev-ref", "HEAD")
        if rc != 0 or not branch or branch == "HEAD":
            return 0  # không phải repo git, hoặc detached HEAD → không can thiệp

        rc, upstream = git("rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}")
        if rc != 0 or "/" not in upstream:
            return 0  # nhánh chưa có upstream (push -u lần đầu) → cho qua

        remote = upstream.split("/", 1)[0]
        rc, _ = git("fetch", remote, branch, timeout=NET_TIMEOUT)
        if rc != 0:
            return 0  # không với được remote → để chính lệnh push báo lỗi

        rc, counts = git("rev-list", "--left-right", "--count", f"{upstream}...HEAD")
        if rc != 0:
            return 0
        try:
            behind = int(counts.split()[0])
        except (ValueError, IndexError):
            return 0
        if behind == 0:
            return 0  # đã bắt kịp remote → push thẳng

        rc, dirty = git("status", "--porcelain")
        if rc != 0:
            return 0
        if dirty:
            return deny(
                f"⛔ Chưa push được: nhánh `{branch}` đang tụt sau `{upstream}` {behind} commit, "
                "mà máy còn thay đổi chưa lưu (worktree dirty) nên không tự pull được.\n"
                "Xử lý: commit (hoặc `git stash`) các thay đổi đang dở → `git pull --rebase` → push lại."
            )

        rc, out = git("pull", "--rebase", remote, branch, timeout=NET_TIMEOUT)
        if rc != 0:
            git("rebase", "--abort")
            return deny(
                f"⛔ Chưa push được: `git pull --rebase` từ `{upstream}` thất bại "
                f"(nhánh đang tụt {behind} commit). Đã `rebase --abort` để repo về trạng thái sạch.\n"
                f"Git báo:\n{out[:800]}\n"
                "Xử lý xung đột trước rồi push lại — KHÔNG dùng --no-verify / force-push để vượt qua."
            )

        return note(f"Đã tự pull {behind} commit mới từ {upstream} trước khi push.")
    except Exception:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
