#!/usr/bin/env python3
"""Claude Code PreToolUse hook — chặn `git commit`/`git push` khi message không đủ chi tiết/rõ ràng.

Vì sao chặn TRƯỚC lệnh, không phải sau: message rác đã vào lịch sử thì phải `--amend`/`rebase`
mới sửa được, mà rewrite history là thứ CLAUDE.md cấm dùng để "cho qua" cổng. Chặn ở ranh giới
lệnh là chỗ rẻ nhất.

Phạm vi:
- `git commit`  → soi message lấy từ chính lệnh (`-m`, nhiều `-m`, `--message=`, `-F file`,
  heredoc bash `<<'EOF'`, here-string PowerShell `@'...'@`).
- `git push`    → soi message của MỌI commit trong dải sắp đẩy (upstream..HEAD).
- `--no-verify` → chặn (CLAUDE.md §Git: không bỏ qua hook để cho qua cổng).
- `git commit` không có message flag → chặn kèm hướng dẫn: môi trường này không mở được editor.
- `--amend --no-edit` / `-C <sha>` / `--squash|--fixup` → cho qua (dùng lại message đã kiểm).

Luật + ngưỡng: `config/commit_message_policy.json`. Logic kiểm: `scripts/commit_message_lint.py`
(dùng chung với `.githooks/commit-msg` để commit gõ tay ngoài phiên cũng bị soi cùng một chuẩn).

Fail-open: input lỗi/exception → exit 0 (không bao giờ khoá người dùng vì bug của hook).
CLI tự kiểm: `python scripts/commit_message_guard.py --self-test`
"""
from __future__ import annotations

import json
import re
import shlex
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from commit_message_lint import (  # noqa: E402
    TEMPLATE, format_report, lint_message, lint_range, load_policy, repo_root, unpushed_range,
)

if sys.platform == "win32":
    for _stream in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8")
        except Exception:
            pass

HEREDOC_RE = re.compile(r"<<-?\s*(['\"]?)(?P<tag>[A-Za-z_][A-Za-z0-9_]*)\1\s*\n(?P<body>.*?)\n[ \t]*(?P=tag)\b",
                        re.DOTALL)
PS_HERESTRING_RE = re.compile(r"@(['\"])\s*\n(?P<body>.*?)\n\1@", re.DOTALL)
# `git` phải ở VỊ TRÍ LỆNH (đầu chuỗi, hoặc sau ; && || | ( newline, cho phép tiền tố ENV=x / sudo).
# Nếu chỉ `\bgit\s+commit\b` thì mọi lệnh có chuỗi "git commit" trong nội dung (grep, echo, viết
# tài liệu về cổng này) đều bị chặn oan — đã mắc đúng lỗi đó lúc build.
_CMD_POS = r"(?:^|[\n;&|(])\s*(?:[A-Za-z_][A-Za-z0-9_]*=[^\s]*\s+)*(?:sudo\s+)?"
GIT_COMMIT_RE = re.compile(_CMD_POS + r"(?P<inv>git(?:\s+-[^\s]+)*\s+commit\b)")
GIT_PUSH_RE = re.compile(_CMD_POS + r"(?P<inv>git(?:\s+-[^\s]+)*\s+push\b)")
MARK_RE = re.compile(r"\x00HD(\d+)\x00")
SEP_TOKENS = {"&&", "||", ";", "|", "&"}
# flag của `git` (không phải của subcommand) có nhận thêm giá trị đứng sau
GIT_FLAGS_WITH_VALUE = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--exec-path"}
REUSE_FLAGS = ("-C", "--reuse-message", "--reuse-message=", "-c", "--reedit-message",
               "--squash", "--fixup", "--squash=", "--fixup=")


def strip_inline_bodies(command: str) -> tuple[str, list[str]]:
    """Bóc thân heredoc/here-string ra khỏi lệnh, thay bằng mốc `\\x00HD<i>\\x00`.

    Nhờ vậy (a) nội dung nhiều dòng không bị coi là cấu trúc lệnh, (b) chữ "git commit" nằm
    TRONG nội dung không kích hoạt cổng.
    """
    bodies: list[str] = []

    def _take(m: re.Match) -> str:
        bodies.append(m.group("body"))
        return "\x00HD{}\x00".format(len(bodies) - 1)

    stripped = HEREDOC_RE.sub(_take, command)
    stripped = PS_HERESTRING_RE.sub(_take, stripped)
    return stripped, bodies


def split_statements(stripped: str) -> list[list[str]] | None:
    """Tách lệnh thành từng statement dạng danh sách token. None khi không parse an toàn được.

    Dùng shlex (không phải cắt theo regex) vì message thật có `\\n` NẰM TRONG dấu ngoặc —
    cắt theo ký tự nối lệnh sẽ chặt đứt message rồi báo sai "thiếu thân".
    """
    try:
        tokens = shlex.split(stripped, posix=True)
    except ValueError:
        return None
    statements: list[list[str]] = []
    cur: list[str] = []
    for tok in tokens:
        if tok in SEP_TOKENS:
            if cur:
                statements.append(cur)
            cur = []
        else:
            cur.append(tok)
    if cur:
        statements.append(cur)
    return statements


def git_subcommand_args(statements: list[list[str]], subcommand: str) -> list[str] | None:
    """Tham số của `git <subcommand>` trong statement đầu tiên gọi đúng subcommand đó."""
    for st in statements:
        i = 0
        while i < len(st) and (st[i] == "sudo" or re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*=.*", st[i])):
            i += 1
        if i >= len(st) or st[i] != "git":
            continue
        j = i + 1
        while j < len(st) and st[j].startswith("-"):
            j += 2 if st[j] in GIT_FLAGS_WITH_VALUE else 1
        if j < len(st) and st[j] == subcommand:
            return st[j + 1:]
    return None


def extract_commit_message(statements: list[list[str]], bodies: list[str], root: Path) -> tuple[str | None, str]:
    """Trả (message, cách lấy). message=None khi lệnh không mang message (editor / dùng lại message cũ)."""
    tokens = git_subcommand_args(statements, "commit")
    if tokens is None:
        return None, "không-phải-commit"

    # Nội dung nhiều dòng ĐI CÙNG lệnh commit này (heredoc `-F -`, `-m "$(cat <<EOF)"`,
    # here-string PowerShell `-m @'...'@`) → đó chính là message.
    marks = [int(x) for tok in tokens for x in MARK_RE.findall(tok)]
    if marks:
        candidates = [bodies[i] for i in marks if 0 <= i < len(bodies)]
        if candidates:
            return max(candidates, key=len), "nội-dung-nhiều-dòng"

    messages: list[str] = []
    files: list[str] = []
    reuse = False
    amend = False
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if tok in {"-m", "--message"}:
            if i + 1 < len(tokens):
                messages.append(tokens[i + 1])
                i += 2
                continue
        elif tok.startswith("--message="):
            messages.append(tok.split("=", 1)[1])
        elif tok.startswith("-m") and len(tok) > 2 and not tok.startswith("--"):
            messages.append(tok[2:])
        elif tok in {"-F", "--file"}:
            if i + 1 < len(tokens):
                files.append(tokens[i + 1])
                i += 2
                continue
        elif tok.startswith("--file="):
            files.append(tok.split("=", 1)[1])
        elif tok == "--amend":
            amend = True
        elif tok.startswith(REUSE_FLAGS):
            reuse = True
        i += 1

    if messages:
        return "\n\n".join(messages), "-m"
    for candidate in files:
        if candidate == "-":
            return None, "stdin"
        path = Path(candidate)
        if not path.is_absolute():
            path = root / candidate
        try:
            return path.read_text(encoding="utf-8-sig", errors="replace"), "-F"
        except OSError:
            # Nói ĐÚNG chỗ hỏng: bản cũ trả về đây rồi in "không mang message", đọc như là lệnh
            # thiếu tham số — trong khi lệnh CÓ -F, chỉ là file chưa tồn tại (hay gặp nhất: cùng
            # một lượt vừa tạo file message bằng heredoc vừa commit, mà cổng chạy TRƯỚC lệnh).
            return None, f"-F:{path}"
    if reuse:
        return None, "reuse"
    if amend:
        return None, "amend"
    return None, "editor"


def _deny(reason: str) -> int:
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason,
    }}, ensure_ascii=False))
    return 0


def evaluate(command: str, root: Path, policy: dict) -> str | None:
    """Trả lý do CHẶN, hoặc None nếu cho qua. In warn ra stderr (không chặn)."""
    stripped, bodies = strip_inline_bodies(command)
    # Lọc nhanh bằng regex vị-trí-lệnh (99% lệnh Bash khác thoát ở đây), rồi mới parse token.
    if not (GIT_COMMIT_RE.search(stripped) or GIT_PUSH_RE.search(stripped)):
        return None
    statements = split_statements(stripped)
    if statements is None:
        return None  # không parse an toàn được (ngoặc lệch) → fail-open, git sẽ tự báo lỗi

    commit_args = git_subcommand_args(statements, "commit")
    push_args = git_subcommand_args(statements, "push")
    if commit_args is None and push_args is None:
        return None

    flags = (commit_args or []) + (push_args or [])
    if policy.get("block_no_verify", True) and "--no-verify" in flags:
        return ("[commit-msg] Cấm `--no-verify` (CLAUDE.md §Git: không bỏ qua hook để cho qua cổng). "
                "Hook đang báo gì thì sửa cái đó, đừng tắt hook.")
    is_commit = commit_args is not None
    is_push = push_args is not None

    if is_commit:
        message, how = extract_commit_message(statements, bodies, root)
        if message is None:
            if how in {"amend", "reuse"}:
                return None  # dùng lại message đã qua cổng
            if how == "stdin":
                return None  # message đi qua stdin runtime — commit-msg hook của git sẽ soi
            if how.startswith("-F:"):
                return (f"[commit-msg] không đọc được file message: {how[3:]} — cổng chạy TRƯỚC khi "
                        "lệnh chạy, nên đừng tạo file message trong cùng một lượt với `git commit`. "
                        "Ghi file ở lượt trước, commit ở lượt sau.")
            return ("[commit-msg] `git commit` không mang message. Môi trường này không mở được editor "
                    "(non-interactive) → dùng `-m` hoặc heredoc.\n\n" + TEMPLATE)
        errors, warns = lint_message(message, policy)
        if warns and not errors:
            print(format_report("message sắp commit", [], warns), file=sys.stderr)
        if errors:
            return format_report("message sắp commit", errors, warns) + "\n\n" + TEMPLATE

    if is_push:
        remote = branch = None
        positional = [t for t in (push_args or []) if not t.startswith("-")]
        if positional:
            remote = positional[0]
            if len(positional) > 1:
                branch = positional[1].split(":")[-1]
        rng = unpushed_range(root, remote, branch)
        if not rng:
            return None  # nhánh mới chưa có trên remote → không xác định được dải, để git hook lo
        bad, lines = lint_range(root, rng, policy)
        if bad:
            return ("[commit-msg] {} commit trong dải sắp đẩy ({}) không đạt chuẩn message:\n".format(bad, rng)
                    + "\n".join(lines)
                    + "\n\nSửa message rồi push lại: `git commit --amend` (commit cuối) "
                      "hoặc `git rebase -i {}` cho nhiều commit.\n\n".format(rng.split("..")[0]) + TEMPLATE)
        if lines:
            print("\n".join(lines), file=sys.stderr)
    return None


def main() -> int:
    try:
        event = json.loads(sys.stdin.read())
        if not isinstance(event, dict):
            return 0
        if event.get("tool_name") not in {"Bash", "PowerShell"}:
            return 0
        command = (event.get("tool_input") or {}).get("command", "")
        if not isinstance(command, str) or not command.strip():
            return 0
        root = repo_root()
        reason = evaluate(command, root, load_policy(root))
        if reason:
            return _deny(reason)
        return 0
    except Exception:
        return 0  # fail-open


SELF_TEST = [
    # (lệnh, có bị chặn không, nhãn)
    ("git commit -m \"update\"", True, "message rỗng nghĩa"),
    ("git commit -m \"feat(aso): thêm cổng chuẩn message commit\"", True, "thiếu thân"),
    ("git add -A && git commit -m \"feat(aso): thêm cổng chuẩn message commit\" -m \"Vì sao: message rỗng nghĩa làm không truy được lý do thay đổi.\nĐã làm: validator dùng chung + hook git cho commit gõ tay.\"", False, "hai -m ghép thành subject+body"),
    ("git commit", True, "không có message"),
    ("git commit --amend --no-edit", False, "amend giữ message cũ"),
    ("git commit -m \"feat(x): thêm cổng chuẩn message\" --no-verify", True, "cấm --no-verify"),
    ("ls -la", False, "lệnh không liên quan"),
    ("git commit -F - <<'EOF'\nfeat(aso): thêm cổng chuẩn message commit\n\nVì sao: message rỗng nghĩa làm không truy được lý do một thay đổi tồn tại.\nĐã làm: validator dùng chung + 2 git hook + config ngưỡng riêng.\nEOF", False, "heredoc đạt chuẩn"),
    ("git commit -m @'\nchore: cập nhật\n\nCập nhật vài thứ cho gọn, không nói rõ được là gì nhưng dài quá một trăm hai mươi ký tự để vượt ngưỡng thân.\n'@", True, "here-string PowerShell rỗng nghĩa"),
    # --- chống dương tính giả: chuỗi "git commit" nằm trong NỘI DUNG, không phải lệnh ---
    ("grep -rn \"git commit\" CLAUDE.md", False, "grep chuỗi git commit"),
    ("echo \"git commit -m 'update'\" > note.txt", False, "echo chuỗi git commit"),
    ("python - <<'EOF'\nt = t.replace(\"git commit\", \"x\")  # nói về `git commit` trong tài liệu\nprint('ok')\nEOF", False, "heredoc python nhắc git commit"),
    ("git log -5 --format=%s", False, "git log không phải commit/push"),
    ("git add -A && git commit -m \"data(aso): land 4 file keyword impact Android\" -m \"Đặt lại tên theo naming convention và ghi quy tắc đọc vào README của thư mục.\nĐã kiểm: registry sinh lại, validator self-test đạt.\"", False, "lệnh thật nhiều statement, đạt chuẩn"),
]


def self_test() -> int:
    root = repo_root()
    policy = load_policy(root)
    policy = dict(policy)
    passed = failed = 0
    for command, should_block, label in SELF_TEST:
        try:
            reason = evaluate(command, root, policy)
        except Exception as exc:  # pragma: no cover
            reason = "exception: {}".format(exc)
        blocked = reason is not None
        # bỏ qua ca push (phụ thuộc trạng thái repo) — kiểm riêng bằng --range
        if blocked == should_block:
            passed += 1
        else:
            failed += 1
            print("  ✗ {}: mong {}, thực tế {}".format(
                label, "chặn" if should_block else "cho qua", "chặn" if blocked else "cho qua"))
            if reason:
                print("     lý do: " + reason.splitlines()[0])
    print("[commit-msg-guard] self-test {}/{} đạt".format(passed, passed + failed))
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--self-test":
        raise SystemExit(self_test())
    raise SystemExit(main())
