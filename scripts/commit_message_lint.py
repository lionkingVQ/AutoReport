#!/usr/bin/env python3
"""Validator DÙNG CHUNG cho message của commit/push — "chi tiết và rõ ràng" thành luật kiểm được.

Ba nơi gọi cùng một logic ở đây (không nhân bản luật):
- `scripts/commit_message_guard.py` — hook PreToolUse của Claude Code, soi lệnh `git commit`/`git push`
  TRƯỚC khi chạy (chặn sớm, không tạo commit rác rồi phải sửa lịch sử).
- `.githooks/commit-msg` — commit gõ tay ngoài phiên Claude (git tự gọi, `core.hooksPath` do setup.py trỏ).
- `.githooks/pre-push` — chặn push khi có commit trong dải sắp đẩy không đạt chuẩn.

Luật KHÔNG nằm trong mã: đọc `config/commit_message_policy.json` lúc chạy (types, ngưỡng, danh sách
message rỗng nghĩa, mức block/warn). Thêm luật = thêm entry JSON.

Chuẩn kiểm (mức `block`):
1. Dòng đầu `type(scope): mô tả` — type thuộc danh sách khai báo, mô tả ≥ N từ, dài trong [min,max].
2. Dòng đầu không phải message rỗng nghĩa ("update", "fix", "cập nhật", "wip"...).
3. Có dòng trống ngăn dòng đầu với phần thân.
4. Có phần thân thực chất: ≥ N dòng và ≥ N ký tự (đã trừ trailer `Co-Authored-By:` và dòng `#`).
5. Thân không chỉ lặp lại dòng đầu.
Mức `warn` (in ra, không chặn): thân không có dấu tiếng Việt · dòng thân quá dài.

Merge/revert/fixup/squash được bỏ qua theo `skip_if_subject_matches`.

CLI:
  python scripts/commit_message_lint.py --file .git/COMMIT_EDITMSG   # kiểm 1 file message
  python scripts/commit_message_lint.py --text "feat(x): ..."        # kiểm 1 chuỗi
  python scripts/commit_message_lint.py --stdin                      # kiểm message qua stdin
  python scripts/commit_message_lint.py --range origin/main..HEAD    # kiểm mọi commit trong dải
  python scripts/commit_message_lint.py --unpushed                   # kiểm commit chưa đẩy của nhánh hiện tại
  python scripts/commit_message_lint.py --self-test                  # tự kiểm bộ luật
Exit 0 = đạt (có thể còn warn), 1 = có lỗi chặn, 2 = sai cách gọi.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

if sys.platform == "win32":  # console Windows mặc định cp1252 → chữ có dấu vỡ
    for _stream in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8")
        except Exception:
            pass

VIET_DIACRITICS = set(
    "àáảãạăằắẳẵặâầấẩẫậđèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ"
    "ÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬĐÈÉẺẼẸÊỀẾỂỄỆÌÍỈĨỊÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴ"
)

DEFAULT_POLICY = {
    "types": ["feat", "fix", "data", "docs", "refactor", "chore", "perf", "test",
              "build", "ops", "report", "revert", "style"],
    "subject": {"require_type_scope": True, "scope_required": False, "min_len": 20,
                "max_len": 110, "min_words_in_summary": 3, "forbid_trailing_period": True},
    "body": {"required": True, "min_nonempty_lines": 2, "min_chars": 120,
             "max_line_len": 100, "require_blank_line_after_subject": True},
    "vague_summaries": ["update", "fix", "wip", "misc", "cập nhật", "sửa"],
    "trailer_prefixes": ["Co-Authored-By:", "Co-authored-by:", "Signed-off-by:"],
    "block_no_verify": True,
    "severity": {"structure": "block", "vietnamese_diacritics": "warn", "max_line_len": "warn"},
    "skip_if_subject_matches": ["^Merge ", "^Revert \"", "^fixup! ", "^squash! "],
}

SUBJECT_RE = re.compile(r"^(?P<type>[a-z]+)(?:\((?P<scope>[^)]+)\))?(?P<bang>!)?:\s*(?P<summary>.+)$")


def repo_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env and Path(env).is_dir():
        return Path(env).resolve()
    return Path(__file__).resolve().parent.parent


def load_policy(root: Path | None = None) -> dict:
    root = root or repo_root()
    path = root / "config" / "commit_message_policy.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        if isinstance(data, dict):
            merged = dict(DEFAULT_POLICY)
            merged.update({k: v for k, v in data.items() if not k.startswith("_")})
            return merged
    except Exception:
        pass
    return dict(DEFAULT_POLICY)


def _norm_vague(text: str) -> str:
    return re.sub(r"[\s\.\-_:!,;\"'()\[\]]+", " ", text.strip().lower()).strip()


def split_message(message: str, policy: dict) -> tuple[str, list[str]]:
    """Tách message thành (dòng đầu, các dòng thân đã bỏ trailer + dòng `#`)."""
    lines = message.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    # Bỏ dòng hướng dẫn của git (`# Please enter the commit message...`) và dòng trắng cuối
    lines = [ln for ln in lines if not ln.startswith("#")]
    subject = lines[0].strip() if lines else ""
    rest = lines[1:]
    trailers = tuple(policy.get("trailer_prefixes") or ())
    body = [ln for ln in rest if not ln.strip().startswith(trailers)]
    while body and not body[-1].strip():
        body.pop()
    return subject, body


def _skip(subject: str, policy: dict) -> bool:
    for pat in policy.get("skip_if_subject_matches") or []:
        try:
            if re.search(pat, subject):
                return True
        except re.error:
            continue
    return False


def lint_message(message: str, policy: dict | None = None) -> tuple[list[str], list[str]]:
    """Trả (lỗi chặn, cảnh báo). Message rỗng → 1 lỗi chặn."""
    policy = policy or load_policy()
    sub_rules = policy.get("subject") or {}
    body_rules = policy.get("body") or {}
    errors: list[str] = []
    warns: list[str] = []

    if not message or not message.strip():
        return ["message trống — commit phải có dòng đầu `type(scope): mô tả` + phần thân giải thích"], []

    subject, body = split_message(message, policy)
    if _skip(subject, policy):
        return [], []

    # --- Dòng đầu ---
    if not subject:
        errors.append("thiếu dòng đầu (subject)")
    else:
        m = SUBJECT_RE.match(subject)
        if sub_rules.get("require_type_scope", True):
            if not m:
                errors.append(
                    "dòng đầu phải theo dạng `type(scope): mô tả` — đang là: {!r}".format(subject[:80]))
            else:
                ctype = m.group("type")
                allowed = policy.get("types") or []
                if allowed and ctype not in allowed:
                    errors.append("type `{}` không thuộc danh sách cho phép ({})".format(
                        ctype, ", ".join(allowed)))
                if sub_rules.get("scope_required") and not m.group("scope"):
                    errors.append("thiếu scope: dùng `{}(scope): ...`".format(ctype))
        summary = m.group("summary").strip() if m else subject
        min_words = int(sub_rules.get("min_words_in_summary", 3) or 0)
        if min_words and len(summary.split()) < min_words:
            errors.append("mô tả ở dòng đầu quá ngắn ({} từ, cần ≥ {}) — nói RÕ đã làm gì".format(
                len(summary.split()), min_words))
        vague = {_norm_vague(v) for v in (policy.get("vague_summaries") or [])}
        if _norm_vague(summary) in vague:
            errors.append("mô tả rỗng nghĩa: {!r} — phải nói cụ thể thay đổi gì, ở đâu".format(summary[:60]))
        min_len = int(sub_rules.get("min_len", 0) or 0)
        max_len = int(sub_rules.get("max_len", 0) or 0)
        if min_len and len(subject) < min_len:
            errors.append("dòng đầu {} ký tự, cần ≥ {}".format(len(subject), min_len))
        if max_len and len(subject) > max_len:
            errors.append("dòng đầu {} ký tự, vượt trần {} — chuyển chi tiết xuống thân".format(
                len(subject), max_len))
        if sub_rules.get("forbid_trailing_period", True) and subject.endswith("."):
            errors.append("dòng đầu không kết thúc bằng dấu chấm")

    # --- Phần thân ---
    if body_rules.get("required", True):
        nonempty = [ln for ln in body if ln.strip()]
        body_text = "\n".join(nonempty).strip()
        if not nonempty:
            errors.append(
                "thiếu phần thân — phải nói ĐÃ ĐỔI GÌ và VÌ SAO (số liệu/đường dẫn/hệ quả nếu có), "
                "không chỉ một dòng tiêu đề")
        else:
            if body_rules.get("require_blank_line_after_subject", True) and body and body[0].strip():
                errors.append("thiếu dòng trống giữa dòng đầu và phần thân")
            min_lines = int(body_rules.get("min_nonempty_lines", 0) or 0)
            if min_lines and len(nonempty) < min_lines:
                errors.append("phần thân {} dòng, cần ≥ {} dòng".format(len(nonempty), min_lines))
            min_chars = int(body_rules.get("min_chars", 0) or 0)
            if min_chars and len(body_text) < min_chars:
                errors.append("phần thân {} ký tự, cần ≥ {} — thêm bối cảnh, số liệu, hệ quả".format(
                    len(body_text), min_chars))
            if _norm_vague(body_text) == _norm_vague(subject):
                errors.append("phần thân chỉ lặp lại dòng đầu — không thêm thông tin nào")
            if not (set(body_text) & VIET_DIACRITICS):
                warns.append("phần thân không có chữ tiếng Việt có dấu (CLAUDE.md §Ngôn ngữ báo cáo)")
            max_line = int(body_rules.get("max_line_len", 0) or 0)
            if max_line:
                longest = max((len(ln) for ln in nonempty), default=0)
                if longest > max_line:
                    warns.append("dòng thân dài nhất {} ký tự (khuyến nghị ≤ {})".format(longest, max_line))

    return errors, warns


def format_report(label: str, errors: list[str], warns: list[str]) -> str:
    out = []
    if errors:
        out.append("[commit-msg] {} — KHÔNG ĐẠT:".format(label))
        out.extend("  ✗ " + e for e in errors)
    if warns:
        out.append("[commit-msg] {} — nhắc (không chặn):".format(label))
        out.extend("  • " + w for w in warns)
    return "\n".join(out)


TEMPLATE = """Mẫu đạt chuẩn:

  feat(aso): thêm cổng chuẩn message commit + push

  Vì sao: message kiểu "update"/"fix" làm không truy được vì sao một thay đổi
  tồn tại, nhất là khi báo cáo và data đi cùng commit.

  Đã làm:
  - scripts/commit_message_lint.py: validator dùng chung (luật đọc từ config/)
  - .githooks/{commit-msg,pre-push}: chặn cả commit gõ tay ngoài phiên

  Kiểm: self-test 12/12 · thử commit message rỗng nghĩa → bị chặn đúng.

Quy tắc: dòng đầu `type(scope): mô tả` (≥3 từ, ≤110 ký tự) · một dòng trống ·
thân ≥2 dòng và ≥120 ký tự, nói ĐÃ ĐỔI GÌ + VÌ SAO."""


# --------------------------------------------------------------------------- git helpers
def _git(root: Path, args: list[str]) -> tuple[int, str]:
    try:
        r = subprocess.run(["git"] + args, cwd=str(root), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=30)
        return r.returncode, (r.stdout or "").strip()
    except (OSError, subprocess.SubprocessError):
        return 1, ""


def commit_messages_in_range(root: Path, rev_range: str) -> list[tuple[str, str]]:
    """[(sha ngắn, message đầy đủ)] cho các commit trong dải, mới nhất trước.

    `rev_range` nhận cả dạng nhiều token (`"<sha> --not --remotes"` — pre-push dùng cho nhánh
    mới chưa có trên remote), nên phải tách khoảng trắng trước khi đưa vào git.
    """
    sep = "\x1e"
    parts = [p for p in rev_range.split() if p]
    rc, out = _git(root, ["log", "--no-merges", "--format=%h%x1f%B" + sep] + parts)
    if rc != 0 or not out:
        return []
    items = []
    for chunk in out.split(sep):
        chunk = chunk.strip("\n")
        if not chunk.strip():
            continue
        sha, _, msg = chunk.partition("\x1f")
        items.append((sha.strip(), msg))
    return items


def unpushed_range(root: Path, remote: str | None = None, branch: str | None = None) -> str | None:
    """Dải commit chưa có trên remote. None nếu không xác định được (nhánh mới chưa push...).

    Luôn kèm `--not --remotes` — cùng dải với `.githooks/pre-push`: commit đã nằm sẵn trên BẤT KỲ nhánh remote nào
    (vd lịch sử của `main` sau khi gộp `origin/main` vào nhánh cá nhân) đã qua ranh giới publish từ trước, soi lại
    chỉ chặn việc đẩy mà không sửa được gì (cách sửa duy nhất là viết lại lịch sử dùng chung với người khác).
    """
    rc, upstream = _git(root, ["rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}"])
    if rc == 0 and upstream:
        return "{}..HEAD --not --remotes".format(upstream)
    if remote and branch:
        rc, _ = _git(root, ["rev-parse", "--verify", "--quiet", "{}/{}".format(remote, branch)])
        if rc == 0:
            return "{}/{}..HEAD --not --remotes".format(remote, branch)
    return None


def lint_range(root: Path, rev_range: str, policy: dict | None = None) -> tuple[int, list[str]]:
    """Kiểm mọi commit trong dải. Trả (số commit lỗi, các dòng báo cáo)."""
    policy = policy or load_policy(root)
    lines: list[str] = []
    bad = 0
    for sha, msg in commit_messages_in_range(root, rev_range):
        errors, warns = lint_message(msg, policy)
        if errors:
            bad += 1
        subject = (msg.splitlines() or [""])[0][:60]
        if errors or warns:
            lines.append(format_report("{} {!r}".format(sha, subject), errors, warns))
    return bad, [ln for ln in lines if ln]


# --------------------------------------------------------------------------- self-test
SELF_TEST_CASES = [
    # (nhãn, message, có bị chặn không)
    ("chuẩn", "feat(aso): thêm cổng chuẩn message commit\n\nVì sao: message rỗng nghĩa làm không truy được lý do thay đổi.\n\nĐã làm:\n- validator dùng chung + hook git cho commit gõ tay ngoài phiên Claude Code\n", False),
    ("thiếu thân", "feat(aso): thêm cổng chuẩn message commit và push\n", True),
    ("thân quá ngắn", "feat(aso): thêm cổng chuẩn message commit\n\nSửa nhẹ.\n", True),
    ("rỗng nghĩa", "update\n\nCập nhật một số thứ trong repo cho gọn gàng hơn, không có gì đặc biệt cả đâu nhé bạn ơi.\n", True),
    ("rỗng nghĩa có type", "chore: cập nhật\n\nCập nhật một số thứ trong repo cho gọn gàng hơn, không có gì đặc biệt cả đâu nhé.\n", True),
    ("sai dạng dòng đầu", "them cong chuan message cho commit va push cua repo\n\nMô tả dài dòng nhưng dòng đầu không theo dạng type(scope) nên phải bị chặn lại ngay.\n", True),
    ("type lạ", "banana(aso): thêm cổng chuẩn message\n\nMô tả dài dòng đủ số ký tự cần thiết để vượt ngưỡng kiểm tra của phần thân message.\n", True),
    ("dòng đầu quá ngắn", "fix(a): vá lỗi\n\nMô tả dài dòng đủ số ký tự cần thiết để vượt ngưỡng kiểm tra của phần thân message.\n", True),
    ("thiếu dòng trống", "feat(aso): thêm cổng chuẩn message commit\nVì sao: message rỗng nghĩa làm không truy được lý do một thay đổi tồn tại trong repo.\n", True),
    ("kết thúc bằng dấu chấm", "feat(aso): thêm cổng chuẩn message commit cho repo.\n\nVì sao: message rỗng nghĩa làm không truy được lý do một thay đổi tồn tại ở đây.\n", True),
    ("merge được bỏ qua", "Merge branch 'main' into luongtd\n", False),
    ("revert được bỏ qua", "Revert \"feat(aso): thêm cổng\"\n", False),
    ("trailer không tính là thân", "feat(aso): thêm cổng chuẩn message commit\n\nCo-Authored-By: Claude Opus 5 (1M context) <noreply@anthropic.com>\n", True),
    ("thân lặp dòng đầu", "feat(aso): thêm cổng chuẩn message commit và push cho toàn repo\n\nfeat(aso): thêm cổng chuẩn message commit và push cho toàn repo\n", True),
]


def self_test() -> int:
    policy = load_policy()
    passed = failed = 0
    for label, msg, should_block in SELF_TEST_CASES:
        errors, _ = lint_message(msg, policy)
        blocked = bool(errors)
        if blocked == should_block:
            passed += 1
        else:
            failed += 1
            print("  ✗ {}: mong {}, thực tế {} ({})".format(
                label, "chặn" if should_block else "cho qua",
                "chặn" if blocked else "cho qua", "; ".join(errors) or "không lỗi"))
    print("[commit-msg] self-test {}/{} đạt".format(passed, passed + failed))
    return 0 if failed == 0 else 1


# --------------------------------------------------------------------------- CLI
def main(argv: list[str]) -> int:
    root = repo_root()
    policy = load_policy(root)
    if not argv:
        print(__doc__)
        return 2
    mode = argv[0]

    if mode == "--self-test":
        return self_test()

    if mode in {"--file", "--text", "--stdin"}:
        if mode == "--file":
            if len(argv) < 2:
                print("Thiếu đường dẫn file message", file=sys.stderr)
                return 2
            try:
                message = Path(argv[1]).read_text(encoding="utf-8-sig", errors="replace")
            except OSError as exc:
                print("Không đọc được {}: {}".format(argv[1], exc), file=sys.stderr)
                return 2
        elif mode == "--text":
            message = argv[1] if len(argv) > 1 else ""
        else:
            message = sys.stdin.read()
        errors, warns = lint_message(message, policy)
        report = format_report("message", errors, warns)
        if report:
            print(report, file=sys.stderr if errors else sys.stdout)
        if errors:
            print("\n" + TEMPLATE, file=sys.stderr)
            return 1
        if not warns:
            print("[commit-msg] OK")
        return 0

    if mode == "--range":
        if len(argv) < 2:
            print("Thiếu dải rev (ví dụ origin/main..HEAD)", file=sys.stderr)
            return 2
        rev_range = " ".join(argv[1:])  # pre-push có thể truyền "<sha> --not --remotes"
        bad, lines = lint_range(root, rev_range, policy)
        for ln in lines:
            print(ln, file=sys.stderr if bad else sys.stdout)
        if bad:
            print("\n[commit-msg] {} commit không đạt chuẩn trong {}".format(bad, argv[1]), file=sys.stderr)
            print("Sửa: `git commit --amend` (commit cuối) hoặc `git rebase -i` từng commit.\n", file=sys.stderr)
            print(TEMPLATE, file=sys.stderr)
            return 1
        print("[commit-msg] OK — mọi commit trong {} đạt chuẩn".format(rev_range))
        return 0

    if mode == "--unpushed":
        rng = unpushed_range(root)
        if not rng:
            print("[commit-msg] Không xác định được dải chưa push (nhánh chưa có upstream) — bỏ qua.")
            return 0
        return main(["--range", rng])

    print("Tham số không hiểu: {}".format(mode), file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
