#!/usr/bin/env python3
"""PreToolUse guard — chuẩn hóa tên agent khi tạo file .claude/agents/*.md.

Khi Claude/Codex ghi 1 agent file mới mà `name:` không theo convention →
chặn (exit 2) + gợi ý sửa. Fail-open: mọi lỗi → cho qua (exit 0), không bao
giờ chặn nhầm việc khác.

Convention agent name (kebab-case, lowercase):
    [<scope>-]<object>-<role>
- <role> (segment CUỐI, bắt buộc): vai trò — xem ROLE_SUFFIXES.
- <object>: danh từ domain (creative, campaign, keyword, listing, review...).
- <scope> (prefix, tùy chọn): platform/nguồn khi đặc thù (meta-ads, tiktok-ads,
  google-ads, asa, play, asc, social...). BỎ prefix khi agent platform-agnostic.
Ví dụ: creative-analyzer (agnostic) · meta-ads-creative-extractor (Meta Ads).

Thêm role mới: bổ sung vào ROLE_SUFFIXES bên dưới.
"""
import json
import re
import sys
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

# Vai trò hợp lệ (segment cuối của tên agent). Mở rộng khi có vai mới chính đáng.
ROLE_SUFFIXES = {
    "extractor", "analyzer", "auditor", "reviewer", "specialist",
    "strategist", "researcher", "producer", "builder", "generator",
    "orchestrator", "planner", "classifier", "summarizer", "validator",
    "monitor", "consultant", "critic", "scorer", "synthesizer", "scout",
}

KEBAB_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
NAME_RE = re.compile(r"^name:\s*(.+?)\s*$", re.MULTILINE)


def is_agent_file(file_path: str) -> bool:
    """True nếu path là 1 agent definition: .../agents/<ten>.md (parent = 'agents')."""
    p = Path(file_path.replace("\\", "/"))
    return p.suffix == ".md" and p.parent.name == "agents"


def extract_name(content: str) -> str | None:
    """Lấy `name:` trong frontmatter (block giữa 2 dấu ---)."""
    if not content.lstrip().startswith("---"):
        return None
    body = content.lstrip()[3:]
    end = body.find("\n---")
    fm = body[:end] if end != -1 else body
    m = NAME_RE.search(fm)
    if not m:
        return None
    return m.group(1).strip().strip("'\"")


def violations(name: str) -> list[str]:
    errs = []
    if not KEBAB_RE.match(name):
        errs.append("phải kebab-case lowercase (chỉ a-z 0-9 và dấu '-', không hoa/gạch dưới/khoảng trắng)")
    segs = name.split("-")
    if len(segs) < 2:
        errs.append("phải có ít nhất <object>-<role> (≥2 segment)")
    role = segs[-1]
    if role not in ROLE_SUFFIXES:
        errs.append(
            f"segment cuối '{role}' không phải vai trò chuẩn. "
            f"Dùng 1 trong: {', '.join(sorted(ROLE_SUFFIXES))} "
            f"(hoặc thêm vai mới vào ROLE_SUFFIXES trong scripts/agent_name_guard.py)"
        )
    return errs


def main() -> int:
    try:
        raw = sys.stdin.read()
        event = json.loads(raw) if raw.strip() else {}
        if not isinstance(event, dict):
            return 0
        # Nhận cả `Edit`: đổi trường `name:` trong frontmatter agent bằng một lượt Edit là
        # đường vào phổ biến hơn Write (file đã tồn tại), mà cổng chỉ soi Write thì không
        # thấy gì. Với Edit, lấy nội dung file trên đĩa rồi áp mảnh vá để soi KẾT QUẢ.
        tool = event.get("tool_name")
        if tool not in {"Write", "Edit"}:
            return 0
        tool_input = event.get("tool_input") or {}
        file_path = tool_input.get("file_path") or ""
        if not is_agent_file(file_path):
            return 0
        if tool == "Edit":
            try:
                from pathlib import Path as _P
                _p = _P(file_path)
                content = _p.read_text(encoding="utf-8-sig", errors="replace")
            except Exception:
                return 0  # fail-open: không đọc được file thì không chặn
            old_s, new_s = tool_input.get("old_string"), tool_input.get("new_string")
            if isinstance(old_s, str) and isinstance(new_s, str) and old_s in content:
                content = content.replace(old_s, new_s, -1 if tool_input.get("replace_all") else 1)
        else:
            content = tool_input.get("content") or ""
        name = extract_name(content)
        if not name:
            return 0  # không parse được tên → fail-open
        errs = violations(name)
        if errs:
            msg = (
                f"[agent-name-guard] Tên agent '{name}' chưa theo convention:\n"
                + "\n".join(f"  - {e}" for e in errs)
                + "\n\nConvention: [<scope>-]<object>-<role> (kebab lowercase). "
                "Platform-agnostic → bỏ scope (vd creative-analyzer). "
                "Đặc thù nền tảng → có scope (vd meta-ads-creative-extractor). "
                "Sửa name cho đúng rồi ghi lại."
            )
            print(msg, file=sys.stderr)
            return 2  # chặn Write, feed message cho Claude
        return 0
    except Exception:
        return 0  # fail-open tuyệt đối


if __name__ == "__main__":
    raise SystemExit(main())
