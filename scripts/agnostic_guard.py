#!/usr/bin/env python3
"""PreToolUse hook — chặn ĐƯA THÊM token product-specific vào tầng generic.

Vì sao có hook này (docs/plan-product-agnostic-migration.md, P0-5):
audit 30/07 liệt kê 9 nhóm việc; 33 ngày sau chưa nhóm nào được làm. Danh sách không tự
chạy. Thứ khác biệt là một cái cổng bắt NGAY LÚC GHI — nợ ngừng tăng kể cả khi chưa ai
rảnh dọn nợ cũ.

Kế thừa `skill_creator_agnostic_guard.py` (chỉ bắn khi gọi Skill — tức bỏ lọt đúng cách
sửa phổ biến nhất là Write/Edit thẳng vào file). Hook này phủ cả hai.

**Lọc delta là mấu chốt**: chỉ hỏi khi lần ghi này ĐƯA THÊM token chưa có trước đó.
Nhờ vậy dọn dẹp/refactor một file vốn đã bẩn sẽ không bị hỏi lần nào — cổng chỉ đau
đúng lúc đáng đau. Cổng ồn = có người tắt hook = mất luôn cổng thật.

Bỏ qua hợp lệ: thêm ghi chú `agnostic-ok: <lý do>` trên cùng dòng.

Fail-open tuyệt đối: input lỗi / thiếu config / exception → exit 0, không chặn ai.

Tự kiểm tra: `python scripts/agnostic_guard.py --selftest`
"""
from __future__ import annotations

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
    for _s in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:
            pass

CONFIG_REL = "config/agnostic_tokens.json"
TARGET_SKILLS = {"skill-creator", "skill-creator-enhanced"}

SKILL_REMINDER = (
    "[SKILL-AGNOSTIC] Đang gọi skill-creator — skill mới/sửa BẮT BUỘC product-agnostic:\n"
    "1. KHÔNG hardcode trong SKILL.md/references: tên sản phẩm, danh sách thị trường, tên đối thủ, positioning, pricing, category, tên feature riêng.\n"
    "2. Thông tin đó → đọc từ knowledge-base/ tại RUNTIME.\n"
    "3. Giá trị riêng dự án (kênh, ngưỡng, trọng số, funnel, mã thị trường/dự án) → config/*.json qua scripts/registry.py.\n"
    "4. description/trigger mô tả theo VAI TRÒ, KHÔNG theo tên sản phẩm.\n"
    "5. references mô tả PHƯƠNG PHÁP, không nhồi số liệu sản phẩm cụ thể.\n"
    "Kiểm tra cuối: `python scripts/agnostic_census.py --baseline` phải không tăng."
)


def repo_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parent.parent


def load_cfg(root: Path):
    """Đọc khai báo token, ĐÃ bơm pattern sinh từ registry dự án (cùng bộ nạp với census).

    Fail-open tuyệt đối: khai báo hỏng thì cổng im lặng, không chặn ai làm việc.
    """
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        from lib.agnostic_tokens import load_tokens_config
        return load_tokens_config(root)
    except Exception:
        try:
            return json.loads((root / CONFIG_REL).read_text(encoding="utf-8-sig"))
        except Exception:
            return None


def glob_re(pat: str):
    i, n, out = 0, len(pat), ["^"]
    while i < n:
        if pat.startswith("**/", i):
            out.append("(?:.*/)?"); i += 3
        elif pat.startswith("**", i):
            out.append(".*"); i += 2
        elif pat[i] == "*":
            out.append("[^/]*"); i += 1
        elif pat[i] == "?":
            out.append("[^/]"); i += 1
        else:
            out.append(re.escape(pat[i])); i += 1
    out.append("$")
    return re.compile("".join(out))


def in_generic_layer(rel: str, cfg: dict) -> bool:
    for g in cfg.get("exclude_globs", []):
        if glob_re(g).match(rel):
            return False
    for layer in cfg.get("generic_layers", []):
        for inc in layer.get("include", []):
            if glob_re(inc).match(rel):
                return True
    return False


def skipped_classes(rel: str, cfg: dict) -> set:
    out = set()
    for rule in cfg.get("allowlist", []):
        if glob_re(rule.get("path_glob", "")).match(rel):
            out.update(rule.get("token_classes") or [])
    return out


def count_tokens(text: str, cfg: dict, skip: set) -> dict:
    marker = cfg.get("inline_skip_marker") or "agnostic-ok:"
    has_marker = marker in text
    counts = {}
    for cname, spec in (cfg.get("token_classes") or {}).items():
        if cname in skip:
            continue
        n = 0
        for pat in spec.get("patterns", []):
            try:
                rx = re.compile(pat)
            except re.error:
                continue
            if not has_marker:
                n += sum(1 for _ in rx.finditer(text))
                continue
            for m in rx.finditer(text):
                ls = text.rfind("\n", 0, m.start()) + 1
                le = text.find("\n", m.end())
                if marker in text[ls: le if le != -1 else len(text)]:
                    continue
                n += 1
        if n:
            counts[cname] = n
    return counts


def sample_lines(text: str, cfg: dict, cname: str, limit: int = 2) -> list:
    marker = cfg.get("inline_skip_marker") or "agnostic-ok:"
    out = []
    for pat in (cfg["token_classes"][cname].get("patterns") or []):
        try:
            rx = re.compile(pat)
        except re.error:
            continue
        for i, line in enumerate(text.split("\n"), 1):
            if rx.search(line) and marker not in line:
                out.append(f"dòng {i}: {line.strip()[:110]}")
                if len(out) >= limit:
                    return out
    return out


def analyze(root: Path, cfg: dict, rel: str, new_text: str, old_text: str):
    """Trả (message|None). Chỉ báo khi có token TĂNG so với bản cũ."""
    if not in_generic_layer(rel, cfg):
        return None
    skip = skipped_classes(rel, cfg)
    new_counts = count_tokens(new_text, cfg, skip)
    old_counts = count_tokens(old_text, cfg, skip)
    grown = {c: (old_counts.get(c, 0), n) for c, n in new_counts.items() if n > old_counts.get(c, 0)}
    if not grown:
        return None
    classes = cfg["token_classes"]
    lines = [f"[AGNOSTIC] `{rel}` nằm ở TẦNG DÙNG CHUNG mà lần ghi này đưa THÊM token riêng của sản phẩm hiện tại:"]
    for c, (old, new) in sorted(grown.items(), key=lambda x: -(x[1][1] - x[1][0])):
        spec = classes.get(c, {})
        lines.append(f"  • {spec.get('label', c)} ({spec.get('severity', '?')}): {old} → {new}")
        for s in sample_lines(new_text, cfg, c):
            lines.append(f"      {s}")
    lines.append("")
    lines.append("Cách xử lý (chọn 1):")
    lines.append("  1. Đọc giá trị lúc chạy: `scripts/registry.py` (thị trường/dự án/app id), `knowledge-base/` (positioning, benchmark), `config/*.json` (ngưỡng, funnel).")
    lines.append("  2. Nếu đây là VÍ DỤ minh hoạ có chủ đích → thêm `agnostic-ok: ví dụ minh hoạ` vào cuối dòng đó.")
    lines.append("  3. Nếu file này lẽ ra không thuộc tầng dùng chung → khai vào `exclude_globs` trong config/agnostic_tokens.json.")
    lines.append("Bối cảnh: docs/product-agnostic-audit.md · kế hoạch: docs/plan-product-agnostic-migration.md")
    return "\n".join(lines)


def handle_write_edit(event: dict, root: Path, cfg: dict):
    ti = event.get("tool_input") or {}
    if not isinstance(ti, dict):
        return None
    fp = ti.get("file_path")
    if not isinstance(fp, str) or not fp:
        return None
    try:
        rel = Path(fp).resolve().relative_to(root).as_posix()
    except Exception:
        return None

    try:
        old_text = Path(fp).read_text(encoding="utf-8", errors="ignore") if Path(fp).exists() else ""
    except Exception:
        old_text = ""

    name = event.get("tool_name")
    if name == "Write":
        new_text = ti.get("content")
        if not isinstance(new_text, str):
            return None
    else:  # Edit
        old_s, new_s = ti.get("old_string"), ti.get("new_string")
        if not isinstance(old_s, str) or not isinstance(new_s, str):
            return None
        if ti.get("replace_all"):
            new_text = old_text.replace(old_s, new_s)
        else:
            new_text = old_text.replace(old_s, new_s, 1)
    return analyze(root, cfg, rel, new_text, old_text)


def main() -> int:
    try:
        raw = sys.stdin.read()
        if not raw.strip():
            return 0
        event = json.loads(raw)
        if not isinstance(event, dict):
            return 0
        tool = event.get("tool_name")

        if tool == "Skill":
            ti = event.get("tool_input") or {}
            skill = (ti.get("skill") or ti.get("name") or "") if isinstance(ti, dict) else ""
            if isinstance(skill, str) and skill.strip().lower() in TARGET_SKILLS:
                print(json.dumps({"hookSpecificOutput": {
                    "hookEventName": "PreToolUse", "additionalContext": SKILL_REMINDER}}, ensure_ascii=False))
            return 0

        if tool not in {"Write", "Edit"}:
            return 0

        root = repo_root()
        cfg = load_cfg(root)
        if not cfg:
            return 0
        msg = handle_write_edit(event, root, cfg)
        if msg:
            print(json.dumps(gate_payload(msg, gate="agnostic_guard"), ensure_ascii=False))
        return 0
    except Exception:
        return 0


# ------------------------------------------------------------------ selftest

def _sample_token(cfg: dict, cname: str) -> str:
    """Lấy 1 chuỗi mẫu KHỚP pattern của lớp token — đọc từ config, không hardcode.

    Bóc phần literal khỏi regex (bỏ cờ, neo, nhóm, escape) rồi lấy mẩu dài nhất.
    """
    best = ""
    for pat in (cfg.get("token_classes", {}).get(cname, {}).get("patterns") or []):
        s = re.sub(r"\(\?[a-zA-Z:!=<]*\)?", " ", pat)
        s = re.sub(r"\\[bBdDsSwWAZ]", " ", s)
        s = re.sub(r"\\(.)", lambda m: m.group(1), s)
        s = re.sub(r"[\[\]{}()|^$*+?]", " ", s)
        for tok in s.split():
            if len(tok) > len(best):
                best = tok
    return best


def _token_is_live(cfg: dict, tok: str) -> bool:
    """Chuỗi mẫu có thật sự khớp một pattern nào của config không.

    Trên bản kiến trúc TRỐNG, registry chưa khai app id / tên sản phẩm / màu brand nào,
    nên pattern của lớp đó rỗng hoặc chỉ còn khung — chuỗi bóc ra không khớp lại chính nó.
    Khi đó ca kiểm tương ứng phải BỎ QUA, không phải trượt.
    """
    if not tok or not tok.strip():
        return False
    for cls in (cfg.get("token_classes") or {}).values():
        for pat in (cls.get("patterns") or []):
            try:
                if re.search(pat, tok):
                    return True
            except re.error:
                continue
    return False


def _selftest() -> int:
    """Tự kiểm tra hành vi cổng — mọi token mẫu ĐỌC TỪ CONFIG, không hardcode tên sản phẩm."""
    root = repo_root()
    cfg = load_cfg(root)
    if not cfg:
        print("FAIL: không đọc được config")
        return 1
    ok = True

    def case(label, rel, new_text, old_text, expect_flag, needs_token=None):
        """needs_token: chuỗi mẫu của lớp token mà ca này phụ thuộc. Registry chưa khai giá
        trị nào cho lớp đó (bản kiến trúc trống) → BỎ QUA, không tính trượt: không có gì
        để bắt thì cổng im lặng là ĐÚNG, báo FAIL ở đây sẽ làm nghiệm thu bản trống đỏ giả."""
        nonlocal ok
        if needs_token is not None and not _token_is_live(cfg, needs_token):
            print(f"  BỎ QUA {label}  (registry chưa khai giá trị nào cho lớp token này)")
            return
        msg = analyze(root, cfg, rel, new_text, old_text)
        got = msg is not None
        good = got == expect_flag
        ok = ok and good
        print(f"  {'OK  ' if good else 'FAIL'} {label}  (chờ {'BẮT' if expect_flag else 'im lặng'}, thực {'BẮT' if got else 'im lặng'})")

    name_tok = _sample_token(cfg, "product_name")
    app_tok = _sample_token(cfg, "app_identity")
    hex_tok = _sample_token(cfg, "brand_hex")
    marker = cfg.get("inline_skip_marker", "agnostic-ok:")

    print("[agnostic-guard] tự kiểm tra")
    case("1. thêm token tên sản phẩm vào SKILL.md dùng chung",
         ".claude/skills/researcher/SKILL.md", f"Phân tích cho {name_tok}", "Phân tích cho sản phẩm", True,
         needs_token=name_tok)
    case("2. sửa file vốn ĐÃ bẩn mà không thêm gì  ← ca quan trọng nhất",
         ".claude/skills/researcher/SKILL.md", name_tok + chr(10) + "thêm dòng mô tả phương pháp", name_tok, False)
    case("3. GỠ token khỏi file bẩn (đúng việc đang làm)",
         ".claude/skills/researcher/SKILL.md", "Phân tích cho sản phẩm", f"Phân tích cho {name_tok}", False)
    case("4. thêm định danh app vào script gốc",
         "scripts/asc_pull.py", f'APP_ID = "{app_tok}"', "APP_ID = registry.project_field('asc_app_id')", True,
         needs_token=app_tok)
    case("5. thêm mã màu brand vào template dùng chung",
         ".claude/skills/designer-aso/templates/frame.css", f"color:{hex_tok};", "color:var(--brand);", True,
         needs_token=hex_tok)
    case(f"6. có `{marker}` thì im lặng",
         ".claude/skills/researcher/SKILL.md", f"ví dụ: {name_tok}  <!-- {marker} ví dụ minh hoạ -->", "ví dụ", False)
    case("7. file NGOÀI tầng generic (knowledge-base) → không đụng tới",
         "knowledge-base/product/global.md", f"{name_tok} là sản phẩm chính", "", False)
    case("8. file trong allowlist (ví dụ copy)",
         ".claude/skills/copywriter/references/hooks.md", f"500K người đã chọn {name_tok}", "", False)
    return 0 if ok else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        raise SystemExit(_selftest())
    raise SystemExit(main())
