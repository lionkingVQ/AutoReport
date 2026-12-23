# -*- coding: utf-8 -*-
"""Cổng CHIA CHUNG KHU VỰC CHUẨN BỊ COMMIT — nhiều session cùng một thư mục làm việc.

Vì sao có cổng này (24/08/2026): cả team mở nhiều session Claude trên CÙNG một thư mục
`arch`. Nhánh git và khu vực chuẩn bị commit (index) thuộc về THƯ MỤC, không thuộc về
session — nên mọi session đang dùng chung một hàng đợi commit.

Sự cố thực tế đã gặp: session A xếp sẵn 160 file cho một đợt bàn giao chưa chốt; session B
chạy `git commit -m "..."` cho việc của mình và git muốn kéo theo toàn bộ 160 file đó, dưới
một message không mô tả chúng. Phải chỉ đích danh từng đường dẫn mới tách ra được.

Cổng này nhắc đúng lúc đó: lệnh `git commit` KHÔNG chỉ định đường dẫn, mà hàng đợi đang có
nhiều file, thì nói rõ sẽ commit bao nhiêu file và cách chỉ đích danh.

CỐ TÌNH chỉ NHẮC, không chặn: có lúc commit cả hàng đợi là đúng ý (chốt đợt bàn giao), và
commit lỡ thì `git reset --soft HEAD~1` là xong. Mức nhắc đi theo công tắc chung ở
config/hook_gates.json.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys

if sys.platform == "win32":
    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
try:
    from hook_gate import gate_payload
except Exception:  # pragma: no cover — thiếu helper thì giữ hành vi hỏi
    def gate_payload(reason, gate="", hook_event="PreToolUse"):
        return {"hookSpecificOutput": {
            "hookEventName": hook_event or "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": reason,
        }}

DEFAULT_THRESHOLD = 10

# `git commit` ở đầu một đoạn lệnh, không tính `git commit-tree` hay chuỗi trong ngoặc kép.
GIT_COMMIT = re.compile(r"(?:^|[;&|]\s*)git\s+(?:-[^\s]+\s+|--\S+\s+)*commit(?![\w-])")
# Có chỉ đích danh đường dẫn: `git commit ... -- <path>` hoặc `git commit ... <path>` sau -m
PATHSPEC = re.compile(r"git\s+(?:[^;&|]*?)\s--\s+\S")
COMMIT_ALL = re.compile(r"git\s+commit[^;&|]*?\s-(?:[a-zA-Z]*a[a-zA-Z]*)(?![\w-])|--all(?![\w-])")


def repo_root() -> str:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env and os.path.isdir(os.path.join(env, ".claude")):
        return env
    return os.path.dirname(_HERE)


def threshold() -> int:
    try:
        with open(os.path.join(repo_root(), "config", "hook_gates.json"), encoding="utf-8-sig") as fh:
            v = json.load(fh).get("shared_index_warn_threshold")
        return int(v) if isinstance(v, (int, float)) and int(v) > 0 else DEFAULT_THRESHOLD
    except Exception:
        return DEFAULT_THRESHOLD


def staged_files(root: str) -> list:
    try:
        out = subprocess.run(["git", "diff", "--cached", "--name-only"], cwd=root,
                             capture_output=True, text=True, encoding="utf-8", timeout=20)
        return [l for l in (out.stdout or "").splitlines() if l.strip()]
    except Exception:
        return []


def wants_warning(command: str) -> bool:
    """Lệnh này có phải `git commit` KHÔNG chỉ đích danh đường dẫn?"""
    if not command or not GIT_COMMIT.search(command):
        return False
    if PATHSPEC.search(command):
        return False   # đã chỉ đích danh — đúng cách làm, không nhắc
    if COMMIT_ALL.search(command):
        return True    # -a còn rộng hơn: gom cả file chưa xếp hàng
    return True


def build_reason(files: list) -> str:
    head = ", ".join(files[:6])
    more = "" if len(files) <= 6 else " … (+{} file nữa)".format(len(files) - 6)
    return (
        "[chia-chung-hàng-đợi] Thư mục này đang được nhiều session Claude dùng chung, nên "
        "khu vực chuẩn bị commit cũng dùng chung. Hiện có **{n} file** đang xếp hàng, phần lớn "
        "có thể do session khác xếp cho việc khác.{nl}"
        "Lệnh `git commit` không chỉ định đường dẫn sẽ commit **cả {n} file** đó dưới message "
        "của lượt này.{nl}"
        "• Chỉ commit việc của mình → chỉ đích danh: `git commit -m \"…\" -- <đường dẫn> …`{nl}"
        "• Thật sự muốn chốt cả hàng đợi → cứ chạy, nhưng message phải mô tả đúng những gì "
        "trong đó.{nl}"
        "• Commit lỡ rồi → `git reset --soft HEAD~1` là quay lại.{nl}"
        "Đang xếp hàng: {head}{more}"
    ).format(n=len(files), nl=chr(10), head=head, more=more)


def main() -> int:
    try:
        event = json.loads(sys.stdin.read())
        if not isinstance(event, dict):
            return 0
        command = (event.get("tool_input") or {}).get("command")
        if not isinstance(command, str) or not wants_warning(command):
            return 0
        root = repo_root()
        files = staged_files(root)
        if len(files) < threshold():
            return 0
        hook = event.get("hook_event_name") or event.get("hookEventName") or "PreToolUse"
        print(json.dumps(gate_payload(build_reason(files), "shared_index_guard", hook),
                         ensure_ascii=False))
        return 0
    except Exception:
        return 0


def selftest() -> int:
    cases = [
        ("git commit -m 'feat(x): y'", True),
        ("git commit", True),
        ("git commit -am 'feat(x): y'", True),
        ("git commit --amend -m 'feat(x): y'", True),
        ("cd /d/repo && git commit -m 'feat(x): y'", True),
        # đã chỉ đích danh → không nhắc
        ("git commit -m 'feat(x): y' -- scripts/a.py scripts/b.py", False),
        ("git commit -F - -- CLAUDE.md AGENTS.md", False),
        # không phải commit
        ("git status", False),
        ("git add scripts/a.py", False),
        ("git push -u origin arch", False),
        ("git log --oneline -4", False),
        ("echo 'git commit-tree'", False),
        ("", False),
    ]
    bad = 0
    for cmd, expect in cases:
        got = wants_warning(cmd)
        if got != expect:
            bad += 1
            print("  FAIL  {!r} — chờ {}, ra {}".format(cmd, expect, got))
    reason = build_reason(["a.py", "b.py", "c.py", "d.py", "e.py", "f.py", "g.py"])
    for needle in ["chia-chung-hàng-đợi", "7 file", "reset --soft", "+1 file nữa"]:
        if needle not in reason:
            bad += 1
            print("  FAIL  lời nhắc thiếu:", needle)
    print("[shared-index] selftest: {}/{} PASS".format(
        len(cases) + 4 - bad, len(cases) + 4))
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        raise SystemExit(selftest())
    raise SystemExit(main())
