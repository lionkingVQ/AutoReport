#!/usr/bin/env python3
"""Claude Code PreToolUse hook — policy engine khai báo (OPA-style: policy = DATA, evaluator
= 1 file code cố định). Enforce các rule TRÌNH TỰ ("phải làm X trước khi làm Y trong phiên")
mà 8 guard cũ không làm được (chúng chỉ soi 1 tool-call, không biết việc gì đã xảy ra trước).

Khác 8 guard hiện có (mỗi rule 1 file .py): loại rule "trình tự" sẽ còn tăng → gom 1 evaluator
chung + config/policy_rules.json (thêm rule = thêm 1 JSON entry, KHÔNG viết code mới).

Cơ chế: đọc event PreToolUse → tìm rule áp dụng (khớp hook + tool + when) → đọc transcript
phiên (event["transcript_path"], JSONL, ĐÃ verify có ở PreToolUse 25/07) → kiểm tra tiền-điều-kiện
(require_prior_in_session: đã có tool-call khớp trong phiên chưa) → nếu thiếu → permissionDecision.

QUYẾT ĐỊNH CỐ ĐỊNH: decision LUÔN "ask", KHÔNG BAO GIỜ "deny" — vì đây là heuristic suy đoán
từ transcript (agent có thể "diễn" đúng pattern mà không thực làm); hard-block dễ false-positive.
Fail-open triệt để: bất kỳ lỗi/thiếu transcript → return 0 (không chặn).

Giới hạn: là detection heuristic, KHÔNG phải formal verification.
"""
import fnmatch
import json
import os
import re
import sys
from pathlib import Path

import os as _os
import sys as _sys

# Chế độ hỏi / không-hỏi của cổng nhắc — công tắc ở config/hook_gates.json.
try:  # fail-open: thiếu helper thì giữ nguyên hành vi cũ (hỏi)
    _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
    from hook_gate import gate_payload
except Exception:  # pragma: no cover
    def gate_payload(reason, gate="", hook_event="PreToolUse"):
        return {"hookSpecificOutput": {
            "hookEventName": hook_event or "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": reason,
        }}



if sys.platform == "win32":
    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass


def get_repo_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parent.parent


def _globstar_match(rel: str, pattern: str) -> bool:
    """Khớp glob có '**' xuyên thư mục (fnmatch không hiểu **)."""
    if "**" not in pattern:
        return fnmatch.fnmatch(rel, pattern)
    regex = re.escape(pattern).replace(r"\*\*/", "(?:.*/)?").replace(r"\*\*", ".*").replace(r"\*", "[^/]*")
    return re.fullmatch(regex, rel) is not None


# Tiền tố BỐ CỤC — phần đường dẫn nói "của sản phẩm nào / tầng nào", không nói "loại gì".
# Rule trong config/policy_rules.json viết theo NGHĨA ("Reports/**/*.md", "Raw Data/…") nên
# phải bóc tiền tố này ra rồi mới đối chiếu; nếu không, mỗi lần bố cục dời là mọi rule chết
# lặng lẽ — đúng thứ đã xảy ra với luật hỏi danh tính phiên và luật kiểm báo cáo trùng khi
# Reports/ và Raw Data/ dời vào products/<MÃ>/ (lỗi N10 · N12, sửa 22/08/2026).
# Hình dạng mã PHẢI khớp registry._PRODUCT_CODE_SHAPE (chữ/số, 2–8 ký tự, có ít nhất một
# chữ cái). Bản cũ đòi ký tự ĐẦU là chữ cái nên mọi sản phẩm mã bắt đầu bằng số (4E, 4U)
# rơi khỏi mọi rule mà không một tiếng động — R1/R2/R3 im lặng không gác cây của chúng
# (đo 21/09/2026: when_matches trả False cho products/4E/Raw Data/Business Metrics/...).
LAYOUT_PREFIX_RE = re.compile(
    r"^(?:products/(?=[A-Za-z0-9]*[A-Za-z])[A-Za-z0-9]{2,8}|Portfolio)/")


def logical_forms(rel: str) -> tuple:
    """Đường dẫn ở dạng gốc + dạng đã bóc tiền tố bố cục (nếu có)."""
    m = LAYOUT_PREFIX_RE.match(rel or "")
    tail = rel[m.end():] if m else ""
    return (rel, tail) if tail else (rel,)


def matches_any(rel: str, globs) -> bool:
    """Khớp glob trên MỌI bố cục: gốc repo (di sản), products/<MÃ>/, tầng danh mục."""
    return any(_globstar_match(form, g) or fnmatch.fnmatch(form, g)
               for g in (globs or []) for form in logical_forms(rel))


def to_rel(file_path: str, root: Path) -> str:
    try:
        p = Path(file_path)
        if not p.is_absolute():
            p = root / p
        return p.resolve(strict=False).relative_to(root.resolve(strict=False)).as_posix()
    except Exception:
        return (file_path or "").replace("\\", "/")


def _pull_tools(root: Path) -> dict:
    """Danh sách công cụ pull — đọc từ config/pull_tools.json, KHÔNG viết cứng ở đây.

    Danh sách này từng nằm rải 3 chỗ trong tài liệu và đã lệch (thiếu 6 script) — chính lớp
    lỗi mà rule R4 sinh ra để chặn. Nên chỉ có MỘT nguồn, và nó là file config.
    """
    try:
        return json.loads((root / "config" / "pull_tools.json").read_text(encoding="utf-8-sig"))
    except Exception:
        return {}


_SEGMENT_SPLIT = re.compile(r"&&|\|\||[;|&\n\r]")
_ENV_ASSIGN = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=\S*$")
_STDIN_EXEC = re.compile(
    r"\b(?:python[0-9.]*|py|node|bun|deno|bash|sh|pwsh|powershell)\b"
    r"(?:\s+-\S+)*\s+-(?=\s|$)|\b(?:bash|sh)\s+-s\b"
)


def only_reads_puller(command: str, pullers: list, cfg: dict) -> bool:
    """True khi mọi lần NHẮC tên script pull trong lệnh chỉ là ĐỌC FILE, không phải CHẠY nó.

    `sed -n '336,360p' scripts/asc_pull.py` không kéo một byte data nào, nhưng regex
    "có nhắc tên script" vẫn bắt → hỏi oan (phiên 22/08/2026 ăn 25 lượt hỏi kiểu này, mà
    bypass permissions KHÔNG dập được ask của hook). Chỉ miễn khi TẤT CẢ đoạn lệnh có nhắc
    script đều mở đầu bằng một lệnh đọc thuần — còn `cat script.py | python -` vẫn là CHẠY.
    """
    readers = {str(c).lower() for c in (cfg.get("reader_commands") or []) if c}
    if not readers:
        return False
    if _STDIN_EXEC.search(command):
        return False
    mentions = 0
    for segment in _SEGMENT_SPLIT.split(command):
        if not any(re.search(r"\b" + re.escape(pl), segment) for pl in pullers):
            continue
        mentions += 1
        tokens = [t for t in segment.strip().split() if not _ENV_ASSIGN.match(t)]
        if not tokens:
            return False
        head = tokens[0].replace("\\", "/").rsplit("/", 1)[-1].lower()
        if head not in readers:
            return False
    return mentions > 0


def command_scope_matches(when: dict, command: str, root: Path) -> bool:
    """Nhánh rule soi LỆNH (Bash/PowerShell) thay vì đường dẫn file.

    Trước đây engine chỉ match được tool có `file_path` (Read/Write) nên không viết được
    rule cho lệnh chạy script — đó là lý do main loop pull thẳng mà không cổng nào thấy.
    """
    source = when.get("command_regex_source")
    if source == "pull_tools":
        cfg = _pull_tools(root)
        pullers = [str(p.get("script") or "") for p in cfg.get("pullers") or []]
        pullers = [p for p in pullers if p]
        if not pullers:
            return False  # fail-open: thiếu/hỏng config thì không chặn ai
        if not any(re.search(r"\b" + re.escape(p), command) for p in pullers):
            return False
        # Cổng chuẩn + lệnh chỉ-soi: cho qua, không hỏi.
        for gate in cfg.get("sanctioned_gates") or []:
            if re.search(r"\b" + re.escape(str(gate)), command):
                return False
        for flag in cfg.get("readonly_flags") or []:
            if re.search(re.escape(str(flag)) + r"(?![\w-])", command):
                return False
        # Lệnh chỉ ĐỌC nội dung script (sed/cat/grep/...) không phải là pull → không hỏi.
        if only_reads_puller(command, pullers, cfg):
            return False
        return True
    for pattern in when.get("command_regex") or []:
        if re.search(pattern, command, re.IGNORECASE):
            break
    else:
        if when.get("command_regex"):
            return False
    for pattern in when.get("command_exclude_regex") or []:
        if re.search(pattern, command, re.IGNORECASE):
            return False
    return bool(when.get("command_regex") or source)


def input_scope_matches(when: dict, tool_input: dict) -> bool:
    """Nhánh rule soi TOÀN BỘ input của tool (JSON), không chỉ file_path hay command.

    Cần cho tool mà trường quan trọng không phải path/command — ví dụ `url` của WebFetch.
    Trước đây engine mù với nhóm này nên không viết được rule cho việc "bóc nội dung nền
    tảng bằng đường tự phát trong khi repo đã có công cụ chuyên dụng".
    """
    blob = json.dumps(tool_input, ensure_ascii=False)
    for pattern in when.get("input_regex") or []:
        if re.search(pattern, blob, re.IGNORECASE):
            break
    else:
        return False
    for pattern in when.get("input_exclude_regex") or []:
        if re.search(pattern, blob, re.IGNORECASE):
            return False
    return True


def when_matches(when: dict, tool_input: dict, root: Path) -> bool:
    """True nếu tool-call hiện tại rơi vào phạm vi rule (when)."""
    if not isinstance(tool_input, dict):
        return False
    if when.get("input_regex"):
        return input_scope_matches(when, tool_input)
    if when.get("command_regex") or when.get("command_regex_source"):
        command = tool_input.get("command")
        if not isinstance(command, str) or not command:
            return False
        return command_scope_matches(when, command, root)
    file_path = tool_input.get("file_path") or tool_input.get("path") or ""
    if not file_path:
        return False
    rel = to_rel(file_path, root)
    if when.get("path_glob") and not matches_any(rel, when["path_glob"]):
        return False
    if when.get("path_exclude_glob") and matches_any(rel, when["path_exclude_glob"]):
        return False
    abs_p = (root / rel)
    if when.get("file_must_not_exist") and abs_p.exists():
        return False
    min_kb = when.get("min_size_kb")
    if min_kb is not None:
        try:
            if not abs_p.exists() or abs_p.stat().st_size < min_kb * 1024:
                return False
        except Exception:
            return False
    return True


def tool_name_matches(matcher: str, tool_name: str) -> bool:
    # matcher dạng "Bash|PowerShell" (regex alternation) hoặc tên đơn
    return bool(re.fullmatch(matcher, tool_name or ""))


def extract_tool_calls(transcript_path: str):
    """Trả list (tool_name, input_as_json_str) mọi tool_use trong transcript phiên."""
    calls = []
    try:
        p = Path(transcript_path).expanduser()
        if not p.exists():
            return calls
        with p.open("r", encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    entry = json.loads(line)
                except Exception:
                    continue
                msg = entry.get("message")
                content = msg.get("content") if isinstance(msg, dict) else entry.get("content")
                if not isinstance(content, list):
                    continue
                for block in content:
                    if isinstance(block, dict) and block.get("type") == "tool_use":
                        name = block.get("name", "")
                        try:
                            inp = json.dumps(block.get("input", {}), ensure_ascii=False)
                        except Exception:
                            inp = str(block.get("input", ""))
                        calls.append((name, inp))
    except Exception:
        return calls
    return calls


def first_prompt_text(transcript_path: str) -> str:
    """Text của message user ĐẦU TIÊN trong transcript.

    Dùng để nhận diện transcript của SUBAGENT: message đầu của nó là prompt giao việc (có tên
    agent), còn transcript phiên chính thì message đầu là câu của người dùng. Không quét cả
    transcript vì tên agent có thể được NHẮC TỚI trong hội thoại thường → dương tính giả.
    """
    try:
        p = Path(transcript_path).expanduser()
        if not p.exists():
            return ""
        with p.open("r", encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    entry = json.loads(line)
                except Exception:
                    continue
                msg = entry.get("message")
                if not isinstance(msg, dict) or msg.get("role") != "user":
                    continue
                content = msg.get("content")
                if isinstance(content, str):
                    return content[:8000]
                if isinstance(content, list):
                    parts = [b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text"]
                    if parts:
                        return " ".join(parts)[:8000]
    except Exception:
        return ""
    return ""


def identity_text(event: dict, transcript_path: str = "") -> str:
    """Chữ nhận diện NGƯỜI đang gọi hook: agent con hay phiên chính.

    Hook chạy trong agent con mang `agent_id` (và `agent_type` nếu có) nhưng `transcript_path` vẫn là của PHIÊN CHÍNH — nên
    `first_prompt_text(transcript_path)` đọc câu của người dùng chứ không phải prompt giao việc của agent, và regex nhận
    'source-extractor' trượt (đo 08/11/2026: cổng R4 hỏi agent không trả lời được, pull_redundancy_guard chặn agent). Có
    `agent_id` → đọc prompt đầu trong transcript RIÊNG của agent (`<phiên>/subagents/**/agent-<id>.jsonl`); không thì dùng
    transcript đưa vào như cũ."""
    parts = []
    agent_id = str(event.get("agent_id") or "")
    if event.get("agent_type"):
        parts.append(str(event["agent_type"]))
    if agent_id and transcript_path:
        try:
            session_dir = Path(transcript_path).expanduser().with_suffix("")
            for cand in session_dir.glob(f"subagents/**/agent-{agent_id}.jsonl"):
                parts.append(first_prompt_text(str(cand)))
                break
        except Exception:
            pass
    if not agent_id and transcript_path:
        parts.append(first_prompt_text(transcript_path))
    return " ".join(p for p in parts if p)


def prior_satisfied(require: dict, tool_calls, transcript_path: str = "", event: "dict | None" = None) -> bool:
    tool_matcher = require.get("tool", "")
    input_regex = require.get("input_regex", "")
    rx = re.compile(input_regex, re.IGNORECASE) if input_regex else None
    for name, inp in tool_calls:
        if not tool_name_matches(tool_matcher, name):
            continue
        if rx is None or rx.search(inp):
            return True
    # Thoát cho subagent: agent nền KHÔNG trả lời được AskUserQuestion, nên nếu bị "ask" thì
    # tool bị chặn và cả mẻ pull fail. Agent đã được giao đúng việc pull thì coi như đủ điều kiện.
    escape = require.get("or_first_prompt_regex")
    if escape and transcript_path:
        if re.search(escape, identity_text(event or {}, transcript_path), re.IGNORECASE):
            return True
    return False


def evaluate(event: dict) -> list:
    """Danh sách id rule bị vi phạm cho một event. Rỗng = cho qua.

    Tách khỏi main() để bộ tự kiểm gọi thẳng — không phải dựng tiến trình con, và ca thử
    soi được ĐÚNG rule nào bắt, không chỉ "có hỏi hay không".
    """
    hook_name = event.get("hook_event_name") or event.get("hookEventName")
    tool_name = event.get("tool_name")
    tool_input = event.get("tool_input") or {}
    root = get_repo_root()

    try:
        rules = json.loads((root / "config" / "policy_rules.json").read_text(encoding="utf-8"))
    except Exception:
        return []

    applicable = [
        r for r in rules
        if r.get("hook") == hook_name
        and tool_name_matches(r.get("tool_matcher", ""), tool_name)
        and when_matches(r.get("when", {}), tool_input, root)
    ]
    if not applicable:
        return []

    transcript_path = event.get("transcript_path")
    if not transcript_path:
        return []  # fail-open: không có transcript thì không suy đoán được

    tool_calls = extract_tool_calls(transcript_path)
    return [
        r for r in applicable
        if not prior_satisfied(r.get("require_prior_in_session", {}), tool_calls, transcript_path, event)
    ]


def main() -> int:
    try:
        event = json.loads(sys.stdin.read())
        if not isinstance(event, dict):
            return 0
        violations = [r["message"] for r in evaluate(event)]
        if violations:
            hook_name = event.get("hook_event_name") or event.get("hookEventName")
            print(json.dumps(gate_payload(
                "[policy] " + "\n- ".join(violations),
                gate="policy_guard",
                hook_event=hook_name or "PreToolUse",
            ), ensure_ascii=False))
        return 0
    except Exception:
        return 0


def selftest() -> int:
    """Ca thử của chính cổng — bắt buộc có đường dẫn products/<MÃ>/.

    Bộ test cũ (scripts/test_policy_guard.py) chỉ dựng ca ở GỐC repo nên vẫn báo đủ điểm
    trong khi rule đã chết dưới bố cục mới: report thật nằm ở products/<MÃ>/Reports/ và
    dữ liệu thô nằm ở products/<MÃ>/Raw Data/. Thiếu đúng nhóm ca này là thứ đã che lỗi.
    """
    import tempfile

    root = get_repo_root()
    bad = 0
    checks = []

    def check(label: str, ok: bool, detail: str = "") -> None:
        nonlocal bad
        checks.append(ok)
        if not ok:
            bad += 1
            print(f"  FAIL  {label}{(' — ' + detail) if detail else ''}")

    def ids(event: dict) -> set:
        return {r.get("id") for r in evaluate(event)}

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        plain = tmp / "plain.jsonl"
        plain.write_text(json.dumps({"message": {"role": "user", "content": [
            {"type": "text", "text": "làm báo cáo UA tháng 7"}]}}, ensure_ascii=False) + "\n",
            encoding="utf-8")
        done = tmp / "done.jsonl"
        done.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in [
            {"message": {"role": "user", "content": [{"type": "text", "text": "làm báo cáo"}]}},
            {"message": {"role": "assistant", "content": [{"type": "tool_use", "name": "AskUserQuestion",
             "input": {"questions": [{"header": "Identity", "question": "Vị trí - Tên?"}]}}]}},
            {"message": {"role": "assistant", "content": [{"type": "tool_use", "name": "Glob",
             "input": {"pattern": "products/MA/Reports/**/*.md"}}]}},
            {"message": {"role": "assistant", "content": [{"type": "tool_use", "name": "Bash",
             "input": {"command": "python scripts/filter_data.py paid_ads 2026-07"}}]}},
        ]) + "\n", encoding="utf-8")

        def write_ev(rel: str, transcript: Path) -> dict:
            return {"hook_event_name": "PreToolUse", "tool_name": "Write",
                    "tool_input": {"file_path": str(root / rel)},
                    "transcript_path": str(transcript)}

        def read_ev(rel: str, transcript: Path) -> dict:
            return {"hook_event_name": "PreToolUse", "tool_name": "Read",
                    "tool_input": {"file_path": str(root / rel)},
                    "transcript_path": str(transcript)}

        new_md = "Reports/UA/vn/2026/07/zz_ca_thu_khong_ton_tai.md"
        got = ids(write_ev("products/MA/" + new_md, plain))
        check("R2+R3 bắt report mới ở products/<MÃ>/Reports",
              {"R2-session-identity-before-report", "R3-duplicate-report-check"} <= got, f"ra {got}")
        got = ids(write_ev(new_md, plain))
        check("R2+R3 vẫn bắt ở gốc repo (di sản)",
              {"R2-session-identity-before-report", "R3-duplicate-report-check"} <= got, f"ra {got}")
        got = ids(write_ev("Portfolio/" + new_md, plain))
        check("R2+R3 bắt ở tầng danh mục",
              {"R2-session-identity-before-report", "R3-duplicate-report-check"} <= got, f"ra {got}")
        # Mã sản phẩm MỞ ĐẦU BẰNG SỐ: bản cũ của LAYOUT_PREFIX_RE đòi ký tự đầu là chữ cái
        # nên cây của chúng rơi khỏi MỌI rule mà không một tiếng động (sửa 21/09/2026).
        got = ids(write_ev("products/9X/" + new_md, plain))
        check("R2+R3 bắt cả sản phẩm có mã bắt đầu bằng số",
              {"R2-session-identity-before-report", "R3-duplicate-report-check"} <= got, f"ra {got}")
        got = ids(write_ev("products/MA/" + new_md, done))
        check("Cho qua khi phiên đã hỏi danh tính + đã quét Reports", not got, f"ra {got}")
        got = ids(write_ev("products/MA/knowledge-base/actions/vn/ua.md", plain))
        check("Không đụng file ngoài vùng report", not got, f"ra {got}")

        # R1 — đọc dữ liệu thô lớn. Cần file có thật ≥ min_size_kb để dựng ca.
        big = None
        for cand in sorted(root.glob("products/*/Raw Data/Business Metrics/**/*.csv")):
            try:
                if cand.stat().st_size >= 50 * 1024:
                    big = cand.resolve().relative_to(root.resolve()).as_posix()
                    break
            except OSError:
                continue
        if big is None:
            check("R1 (không dựng được ca — không có CSV ≥50KB dưới products/*/Raw Data)", False)
        else:
            got = ids(read_ev(big, plain))
            check("R1 bắt khi đọc dữ liệu thô lớn ở products/<MÃ>/",
                  "R1-filter-before-raw-read" in got, f"ra {got} ({big})")
            got = ids(read_ev(big, done))
            check("R1 cho qua sau khi đã chạy filter_data", not got, f"ra {got}")

        # R4 — chay script pull vs chi doc noi dung script.
        def bash_ev(command: str, transcript: Path) -> dict:
            return {"hook_event_name": "PreToolUse", "tool_name": "Bash",
                    "tool_input": {"command": command},
                    "transcript_path": str(transcript)}

        got = ids(bash_ev("python scripts/asc_pull.py --market JP --period 2026-07", plain))
        check("R4 bắt lệnh CHẠY script pull khi phiên chưa qua Extractor",
              "R4-extractor-before-pull" in got, f"ra {got}")
        got = ids(bash_ev(
            "cd /d/repo && PYTHONIOENCODING=utf-8 sed -n '336,360p' scripts/asc_pull.py; "
            "echo mốc; sed -n '440,475p' scripts/asc_pull.py", plain))
        check("R4 KHÔNG hỏi khi chỉ ĐỌC nội dung script pull (sed)", not got, f"ra {got}")
        got = ids(bash_ev("grep -n 'def ' scripts/asc_pull.py | head -20", plain))
        check("R4 không hỏi với grep | head trên script pull", not got, f"ra {got}")
        got = ids(bash_ev("cat scripts/asc_pull.py | python -", plain))
        check("R4 vẫn hỏi khi nạp script qua stdin (cat | python -)",
              "R4-extractor-before-pull" in got, f"ra {got}")
        got = ids(bash_ev("sed -n '1,20p' scripts/asc_pull.py && python scripts/asc_pull.py", plain))
        check("R4 vẫn hỏi khi lệnh vừa đọc vừa chạy",
              "R4-extractor-before-pull" in got, f"ra {got}")
        got = ids(bash_ev("python scripts/refresh_data.py --all", plain))
        check("R4 cho qua cổng chuẩn refresh_data.py", not got, f"ra {got}")
        got = ids(bash_ev("python scripts/asc_pull.py --dry-run", plain))
        check("R4 cho qua cờ chỉ-soi --dry-run", not got, f"ra {got}")

        # R7 — cấm endpoint AppTweak/Sensor Tower, trừ khi prompt đầu của phiên đích danh nguồn đó.
        named = tmp / "named_st.jsonl"
        named.write_text(json.dumps({"message": {"role": "user", "content": [
            {"type": "text", "text": "kéo Sensor Tower đối thủ JP"}]}}, ensure_ascii=False) + "\n",
            encoding="utf-8")
        got = ids(bash_ev("python scripts/apptweak_pull.py --pull rankings --apps 123", plain))
        check("R7 bắt chạy apptweak_pull khi user chưa đích danh",
              "R7-no-apptweak-sensortower-endpoint" in got, f"ra {got}")
        got = ids(bash_ev("python scripts/sensortower_login.py", plain))
        check("R7 bắt cả lệnh đăng nhập sensortower_login",
              "R7-no-apptweak-sensortower-endpoint" in got, f"ra {got}")
        got = ids(bash_ev("python scripts/sensortower_pull.py --countries JP", named))
        check("R7 cho qua khi prompt đầu đích danh Sensor Tower",
              "R7-no-apptweak-sensortower-endpoint" not in got, f"ra {got}")
        got = ids(bash_ev("python scripts/apptweak_pull.py --help", plain))
        check("R7 KHÔNG hỏi với --help",
              "R7-no-apptweak-sensortower-endpoint" not in got, f"ra {got}")
        got = ids(bash_ev("grep -n 'def ' scripts/apptweak_pull.py | head -20", plain))
        check("R7 KHÔNG hỏi khi chỉ đọc nội dung script (grep)",
              "R7-no-apptweak-sensortower-endpoint" not in got, f"ra {got}")

        # R6 — pull qua MCP. Vùng mù cũ: tool MCP không phải Bash nên không cổng nào thấy.
        pulled = tmp / "pulled.jsonl"
        pulled.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in [
            {"message": {"role": "user", "content": [{"type": "text", "text": "làm báo cáo"}]}},
            {"message": {"role": "assistant", "content": [{"type": "tool_use", "name": "Skill",
             "input": {"skill": "extractor", "args": "ASO Android 2026-07"}}]}},
        ]) + "\n", encoding="utf-8")

        def mcp_ev(tool: str, transcript: Path) -> dict:
            return {"hook_event_name": "PreToolUse", "tool_name": tool,
                    "tool_input": {"package_name": "com.example", "start_date": "2026-07-01"},
                    "transcript_path": str(transcript)}

        got = ids(mcp_ev("mcp__play-console__play_get_installs_detail", plain))
        check("R6 bắt pull qua MCP khi phiên chưa qua Extractor",
              "R6-extractor-before-mcp-pull" in got, f"ra {got}")
        got = ids(mcp_ev("mcp__meta-ads__meta_get_insights", plain))
        check("R6 bắt meta_get_insights (nguồn đã có CSV land)",
              "R6-extractor-before-mcp-pull" in got, f"ra {got}")
        got = ids(mcp_ev("mcp__play-console__play_get_installs_detail", pulled))
        check("R6 cho qua sau khi phiên đã gọi Extractor", not got, f"ra {got}")
        got = ids(mcp_ev("mcp__play-console__play_get_crash_rate", plain))
        check("R6 KHÔNG đụng nguồn carve-out chưa có đường land (crash)", not got, f"ra {got}")
        got = ids(mcp_ev("mcp__app-store-connect__asc_list_apps", plain))
        check("R6 KHÔNG đụng tra cứu metadata vô hại (list apps)", not got, f"ra {got}")

        got = ids({"hook_event_name": "PreToolUse", "tool_name": "Write",
                   "tool_input": {"file_path": str(root / "products/MA" / new_md)}})
        check("Fail-open khi thiếu transcript_path", not got, f"ra {got}")

    total = len(checks)
    print(f"[policy-guard] selftest: {total - bad}/{total} PASS")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        raise SystemExit(selftest())
    raise SystemExit(main())
