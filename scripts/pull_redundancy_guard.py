#!/usr/bin/env python3
"""Claude Code PreToolUse hook — soi KHO trước khi kéo lại một kỳ đã có.

VÌ SAO CÓ FILE NÀY. Repo đã có hai lớp gần giống nhưng không lớp nào trả lời được câu
"kỳ này đã có trên đĩa chưa":
  * `policy_guard` R4/R6 chỉ hỏi "phiên này đã đi qua Extractor chưa" — không soi đĩa.
  * `refresh_data.py --check` soi độ phủ thật, nhưng là LỆNH phải tự gõ, và nó mở thân
    hàng trăm CSV (đo thật: 4,64 giây cho 3 file Google Ads) nên không nhét vào hook được.
Kỷ luật CSV-first vì vậy chỉ sống ở văn bản. Cổng này biến nó thành phép kiểm chạy được.

BA TẦNG, KHÔNG HƠN:
  CHẶN MỘT LẦN (exit 2)  — chỉ khi SỔ ĐỘ PHỦ do CHÍNH bộ kéo ghi chứng minh cửa sổ đang
                           đòi đã phủ trọn. Chạy lại đúng lệnh đó là qua (dấu mốc theo
                           phiên) → không ai bị kẹt, không cần biết cấu hình để thoát.
  NHẮC (additionalContext) — trùng một phần, hoặc bằng chứng chỉ đến từ TÊN FILE.
  IM                      — mặc định cho mọi thứ còn lại.

VÌ SAO CÓ MỘT TẦNG CHẶN. Nhắc-vào-context KHÔNG ngăn được lượt kéo đang chạy (ask_mode
đang là auto_allow nên payload không mang permissionDecision, tool vẫn chạy); nó chỉ giúp
lần sau. Yêu cầu là *tránh kéo lại*, nên phải có một tầng thật sự dừng tay. Tầng đó chỉ
đứng trên bằng chứng máy-ghi (`complete: true` / `status: OK` + `days_missing: 0` +
`reportable: true`), không bao giờ đứng trên suy đoán từ tên file.

VÌ SAO KHÔNG DÙNG `ask`. `config/hook_gates.json` để `ask_mode: auto_allow` vì hộp thoại
lần nào cũng bị bấm Yes; và trong subagent `ask` biến thành chặn cứng không ai gỡ được.
Tên cổng này KHÔNG được đưa vào `keep_asking` — có ca thử cấu trúc canh điều đó.

VÌ SAO IM TRONG SUBAGENT. `source-extractor` bị cấm AskUserQuestion và cấm đổi scope. Ném
"cái này có sẵn rồi" vào đó là mời nó trả `files_written` rỗng, vòng điều phối đọc thành
"xong" — kéo hụt im lặng, lớp lỗi đắt nhất của repo. Im ở đó tệ nhất là kéo thừa (rẻ, đảo
ngược được). Thiếu `transcript_path` cũng coi như subagent.

VÌ SAO KHÔNG IMPORT `refresh_data` / `product_readiness`:
  * `refresh_data` pin `PROJECT = focus()` NGAY LÚC IMPORT — dưới `strict_product_scope`
    với 15 sản phẩm đang bật, import thôi đã ném `ProductAmbiguous`; và mọi probe của nó
    đọc thân CSV.
  * `product_readiness._coverage_latest` trả lời "data tươi tới đâu" (dùng `is not False`,
    lạc quan kèm ghi chú là đủ). Cổng này trả lời "có được phép bỏ việc không" — lạc quan
    ở đây gây hại, nên nó dùng `is True`.

KHÔNG BAO GIỜ: mở thân một CSV nào · `stat()` · `mtime` (git pull reset) · so kích thước
(CRLF làm lệch theo máy) · gọi `product.focus()`.

Tự kiểm: `python scripts/pull_redundancy_guard.py --selftest`
Bộ ca thử đầy đủ: `python scripts/test_pull_redundancy_gate.py`
Luật (thêm nguồn = sửa file này, KHÔNG sửa code): `config/pull_redundancy.json`
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import tempfile
import time
from datetime import date, timedelta
from pathlib import Path

if sys.platform == "win32":
    for _s in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Bộ nhận diện "lệnh này có phải pull không" dùng LẠI của policy_guard — cùng một nguồn
# với rule R4, nên thêm puller vào config/pull_tools.json là cả hai cổng cùng biết.
try:
    from policy_guard import (  # noqa: E402
        _ENV_ASSIGN,
        _SEGMENT_SPLIT,
        _STDIN_EXEC,
        command_scope_matches,
        first_prompt_text,
        get_repo_root,
        identity_text,
    )
except Exception:  # pragma: no cover — thiếu helper thì cổng thành vô hiệu, không thành lỗi
    _ENV_ASSIGN = _SEGMENT_SPLIT = _STDIN_EXEC = None
    command_scope_matches = first_prompt_text = get_repo_root = identity_text = None

# Đường dẫn dữ liệu PHẢI đi qua bộ giải phạm vi sản phẩm — gõ cứng là sản phẩm thứ hai
# đọc vào nhà sản phẩm thứ nhất (CLAUDE.md §Phạm vi sản phẩm).
try:
    from product import raw_dir  # noqa: E402
except Exception:  # pragma: no cover
    raw_dir = None

try:
    from registry import product_code_shape  # noqa: E402
except Exception:  # pragma: no cover
    def product_code_shape(code):
        c = str(code or "").strip().upper()
        return c if re.fullmatch(r"(?=[A-Z0-9]*[A-Z])[A-Z0-9]{2,8}", c) else None

try:
    from hook_gate import gate_payload  # noqa: E402
except Exception:  # pragma: no cover
    def gate_payload(reason, gate="", hook_event="PreToolUse"):
        return {"suppressOutput": True, "hookSpecificOutput": {
            "hookEventName": hook_event or "PreToolUse",
            "additionalContext": reason,
        }}

GATE = "pull_redundancy_guard"
LEDGER_NAME = "_pull_coverage.json"
CONFIG_REL = "config/pull_redundancy.json"

SHELL_TOOLS = {"Bash", "PowerShell"}
MONTH_RE = re.compile(r"20\d{2}-(?:0[1-9]|1[0-2])")
DAY_RE = re.compile(r"20\d{2}-\d{2}-\d{2}")
SPAN_RE = re.compile(r"^(20\d{2}-\d{2}(?:-\d{2})?):(20\d{2}-\d{2}(?:-\d{2})?)$")

DEFAULT_MIN_OVERLAP = 0.9
DEFAULT_DEADLINE_MS = 1500
DEFAULT_ENV_NAME = "PROJECT_CODE"


# ───────────────────────────── đọc khai báo ─────────────────────────────

def _load_json(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _config(root: Path) -> dict:
    return _load_json(root / CONFIG_REL)


def _env_var_name(root: Path) -> str:
    cfg = _load_json(root / "config" / "projects.json")
    name = ((cfg.get("env_overrides") or {}).get("project"))
    return name if isinstance(name, str) and name else DEFAULT_ENV_NAME


# ───────────────────────────── ngày tháng ─────────────────────────────

def _as_date(text: str):
    if not text or not DAY_RE.fullmatch(text):
        return None
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def _month_end(year: int, month: int) -> date:
    nxt = date(year + 1, 1, 1) if month == 12 else date(year, month + 1, 1)
    return nxt - timedelta(days=1)


def _month_window(token: str):
    """`2026-07` → (01/07, 31/07). Quý và năm trần CỐ TÌNH không nhận."""
    if not MONTH_RE.fullmatch(token):
        return None
    y, m = int(token[:4]), int(token[5:7])
    return date(y, m, 1), _month_end(y, m)


def _span_window(token: str):
    """`2025-01:2026-07` hoặc `2026-07-01:2026-07-31`."""
    m = SPAN_RE.fullmatch(token or "")
    if not m:
        return None
    a, b = m.group(1), m.group(2)
    lo = _as_date(a) or (_month_window(a) or (None, None))[0]
    hi_pair = _month_window(b)
    hi = _as_date(b) or (hi_pair[1] if hi_pair else None)
    return (lo, hi) if lo and hi else None


def _months_between(start: date, end: date) -> list:
    out, y, m = [], start.year, start.month
    while (y, m) <= (end.year, end.month):
        out.append(f"{y:04d}-{m:02d}")
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out


def _period_token(r0: date, r1: date) -> str:
    """Kỳ viết theo khuôn mà `filter_data.py` / `extract_bm_period.py` nhận được.

    Hai bộ đó nhận `YYYY-MM`, `YYYY-Qn`, `YYYY`, `YYYY-MM:YYYY-MM` — KHÔNG nhận dải NGÀY.
    In một dải ngày vào lời nhắc là đưa người đọc một lệnh chạy sẽ báo lỗi.
    """
    a, b = f"{r0.year:04d}-{r0.month:02d}", f"{r1.year:04d}-{r1.month:02d}"
    return a if a == b else f"{a}:{b}"


def _overlap_days(a0: date, a1: date, b0: date, b1: date) -> int:
    lo, hi = max(a0, b0), min(a1, b1)
    return (hi - lo).days + 1 if hi >= lo else 0


# ───────────────────────────── đọc lệnh ─────────────────────────────

def _tokens(segment: str) -> list:
    return [t for t in (segment or "").replace("\t", " ").split() if t]


def _value_after(tokens: list, aliases: list):
    """Giá trị của cờ, nhận cả `--co X` lẫn `--co=X`."""
    for i, tok in enumerate(tokens):
        for flag in aliases:
            if tok == flag and i + 1 < len(tokens):
                nxt = tokens[i + 1]
                return None if nxt.startswith("-") else nxt.strip("\"'")
            if tok.startswith(flag + "="):
                return tok.split("=", 1)[1].strip("\"'")
    return None


def _code_in(segment: str, aliases: list, env_name: str):
    tokens = _tokens(segment)
    raw = _value_after(tokens, aliases)
    if not raw:
        for tok in tokens:
            if _ENV_ASSIGN and _ENV_ASSIGN.match(tok) and tok.split("=", 1)[0] == env_name:
                raw = tok.split("=", 1)[1]
                break
            if not (_ENV_ASSIGN and _ENV_ASSIGN.match(tok)):
                break
    if not raw or "," in raw:
        return None  # nhiều mã một lệnh: sổ đo theo MỘT sản phẩm, không khớp
    return product_code_shape(raw)


def _window_in(segment: str, aliases: dict):
    tokens = _tokens(segment)
    start = _as_date(_value_after(tokens, aliases.get("period_start") or []) or "")
    end = _as_date(_value_after(tokens, aliases.get("period_end") or []) or "")
    if start and end:
        return start, end
    span = _value_after(tokens, aliases.get("period_span") or [])
    if span:
        got = _span_window(span) or _month_window(span)
        if got:
            return got
    return None


# ───────────────────────────── đo độ phủ ─────────────────────────────

def _ledger_path(spec: dict, code: str):
    parts = [str(p) for p in (spec.get("ledger_dir") or []) if p]
    if not parts or raw_dir is None:
        return None
    return raw_dir(parts[0], *parts[1:], code=code) / LEDGER_NAME


def _day_report_ok(rep: dict) -> bool:
    """Một channel chỉ được tính khi ĐỦ mọi khoá — thiếu khoá không phải là bằng chứng
    rằng không có lỗ hổng. Chính điều kiện `status` loại được sổ Meta (lược đồ khác, không
    có khoá này) mà không cần biết trước nó là Meta."""
    if not isinstance(rep, dict):
        return False
    win = rep.get("window")
    if not isinstance(win, dict):
        return False
    if not (DAY_RE.fullmatch(str(win.get("start") or "")) and DAY_RE.fullmatch(str(win.get("end") or ""))):
        return False
    if rep.get("status") != "OK" or rep.get("reportable") is not True:
        return False
    try:
        return int(rep.get("days_missing")) == 0 and int(rep.get("days_partial")) == 0
    except (TypeError, ValueError):
        return False


def _day_coverage(spec: dict, code: str, today: date):
    """(start, end, nhãn-bằng-chứng) của phần được sổ NGÀY chứng minh, hoặc None."""
    path = _ledger_path(spec, code)
    if path is None or not path.is_file():
        return None
    book = _load_json(path)
    node = book.get(code)
    if not isinstance(node, dict):
        return None
    reports = {"": node} if "window" in node else {
        k: v for k, v in node.items() if isinstance(v, dict) and not k.startswith("_")}
    prefix = str(spec.get("ledger_channel_prefix") or "")
    picked = {k: v for k, v in reports.items()
              if not prefix or k == prefix or k.startswith(prefix + ":")}
    if not picked:
        return None
    if not all(_day_report_ok(v) for v in picked.values()):
        return None  # một channel chưa đạt chuẩn ⇒ không khai gì cho cả nguồn
    # GIAO, không hợp: sổ là ảnh chụp lượt kéo CUỐI, không phải bằng chứng tích luỹ.
    lo = max(date.fromisoformat(v["window"]["start"]) for v in picked.values())
    hi = min(date.fromisoformat(v["window"]["end"]) for v in picked.values())
    hi = min(hi, today - timedelta(days=int(spec.get("lag_days") or 0)))
    if hi < lo:
        return None
    return lo, hi, f"sổ độ phủ ghi {lo} → {hi}, không thiếu ngày nào"


def _month_coverage(spec: dict, code: str, today: date, r0: date, r1: date):
    """(trạng thái, dữ liệu). Trạng thái: 'full' · 'partial' · 'veto' · None."""
    path = _ledger_path(spec, code)
    if path is None or not path.is_file():
        return None, None
    book = _load_json(path)
    months = {k: v for k, v in book.items()
              if isinstance(v, dict) and MONTH_RE.fullmatch(str(k))}
    if not months:
        return None, None
    span = _months_between(r0, r1)
    if f"{today.year:04d}-{today.month:02d}" in span:
        return "veto", None  # tháng đang chạy thì không bao giờ gọi là đã phủ
    if any(months.get(m, {}).get("complete") is False for m in span):
        return "veto", None  # đúng lượt kéo đi SỬA tháng cụt — không được cản
    done = [m for m in span if months.get(m, {}).get("complete") is True]
    if len(done) == len(span):
        return "full", done
    return ("partial", done) if done else (None, None)


def _filename_coverage(spec: dict, code: str, today: date):
    """Khoảng đọc từ TÊN FILE. Chỉ dùng cho tầng NHẮC — tên file nói về nhịp phủ, không
    chứng minh được lỗ hổng bên trong file."""
    parts = [str(p) for p in (spec.get("probe_dir") or []) if p]
    rx = spec.get("range_regex")
    if not parts or not rx or raw_dir is None:
        return None
    try:
        root = raw_dir(parts[0], *parts[1:], code=code)
    except Exception:
        return None
    if not root.is_dir():
        return None
    pattern = re.compile(rx)
    anchor = "_" + code + "_"
    best = None
    for f in sorted(root.glob(spec.get("probe_glob") or "*.csv"))[:400]:
        stem = f.stem
        if spec.get("require_code_prefix"):
            if anchor not in stem:
                continue
            # Đuôi NGAY SAU `_<MÃ>_` phải khớp toàn phần: lát theo thị trường
            # (`_<MÃ>_JP_<từ>_<đến>`) có ngày cuối mới hơn bản toàn dự án — khai khống.
            tail = stem.rsplit(anchor, 1)[1]
            if not pattern.fullmatch("_" + tail):
                continue
        m = pattern.search(stem)
        if not m:
            continue
        lo, hi = _as_date(m.group("start")), _as_date(m.group("end"))
        if not (lo and hi) or hi > today:
            continue
        if best is None or (hi - lo) > (best[1] - best[0]):
            best = (lo, hi, f.name)
    if best is None:
        return None
    lo, hi, name = best
    hi = min(hi, today - timedelta(days=int(spec.get("lag_days") or 0)))
    return (lo, hi, f"tên file {name} phủ {lo} → {hi}") if hi >= lo else None


# ───────────────────────────── dấu mốc theo phiên ─────────────────────────────

def _state_path(session_id: str) -> Path:
    slug = re.sub(r"[^A-Za-z0-9_-]", "", session_id or "nosession")[:64]
    return Path(tempfile.gettempdir()) / f"claude_pull_redundancy_{slug}.json"


def _already_told(session_id: str, key: str, remember: bool = True) -> bool:
    path = _state_path(session_id)
    try:
        seen = json.loads(path.read_text(encoding="utf-8"))
        seen = seen if isinstance(seen, list) else []
    except Exception:
        seen = []
    if key in seen:
        return True
    if remember:
        try:
            path.write_text(json.dumps((seen + [key])[-200:]), encoding="utf-8")
        except Exception:
            pass
    return False


# ───────────────────────────── chữ ─────────────────────────────

def _rel(path: Path, root: Path) -> str:
    try:
        return path.resolve(strict=False).relative_to(root.resolve(strict=False)).as_posix()
    except Exception:
        return path.as_posix()


def _block_message(label, r0, r1, evidence, where, hint) -> str:
    lines = [
        f"[data-san-co] {label}: khoảng sắp kéo ({r0} → {r1}) đã nằm đủ trong kho.",
        f"Đang có: {evidence} — kéo lại không thêm số mới.",
        f"Chỗ để: {where}",
        "",
    ]
    if hint:
        lines.append(f"• Cần số để phân tích → đọc thẳng bản đang có:\n  {hint}")
    else:
        lines.append("• Cần số để phân tích → đọc thẳng bản đang có ở thư mục trên.")
    lines.append("• Nghi số cũ sai, hoặc nguồn vừa chỉnh lại số → chạy lại đúng lệnh vừa "
                 "rồi, lần này sẽ cho qua.")
    lines.append("• Kỳ gần nhất chưa đóng KHÔNG nằm trong lời nhắc này — cứ kéo bình thường.")
    return "\n".join(lines)


def _note_message(label, r0, r1, evidence, where, next_start) -> str:
    lines = [
        f"[data-san-co] {label}: trong kho đã có {evidence}.",
        f"Khoảng vừa đặt là {r0} → {r1}, nên phần thật sự mới bắt đầu từ {next_start}.",
        f"Chỗ để: {where}",
        "",
        f"• Muốn nhanh → đặt mốc bắt đầu từ {next_start}.",
        "• Kéo cả khoảng cũng không sao: chỉ lâu hơn, số không hỏng.",
        "Lệnh KHÔNG bị chặn.",
    ]
    return "\n".join(lines)


def _block_once(event, source_key, code, r0, r1, label, evidence, where, hint):
    """Chặn ĐÚNG MỘT LẦN cho mỗi bộ (nguồn × sản phẩm × cửa sổ) trong một phiên.

    Đây là lối thoát duy nhất mà người dùng không cần biết cấu hình: chạy lại đúng lệnh
    vừa rồi. Mọi nhánh CHẶN phải đi qua đây — nhánh nào tự in thông điệp chặn là nhánh đó
    chặn mãi mãi, và lượt kéo lại có lý do chính đáng sẽ bị kẹt.
    """
    mark = hashlib.sha1(f"{source_key}|{code}|{r0}|{r1}".encode("utf-8")).hexdigest()[:16]
    if _already_told(event.get("session_id") or "", mark):
        return "silent", ""
    return "block", _block_message(label, r0, r1, evidence, where, hint)


# ───────────────────────────── quyết định ─────────────────────────────

def decide(event: dict):
    """('silent'|'note'|'block', thông điệp). Tách khỏi main() để bộ ca thử gọi thẳng."""
    silent = ("silent", "")
    if command_scope_matches is None or raw_dir is None:
        return silent
    if event.get("tool_name") not in SHELL_TOOLS:
        return silent
    tool_input = event.get("tool_input") or {}
    if not isinstance(tool_input, dict):
        return silent
    command = tool_input.get("command")
    if not isinstance(command, str) or not command.strip():
        return silent

    root = get_repo_root()
    # Cổng chuẩn, cờ chỉ-soi, lệnh đọc thuần, lệnh không phải pull: policy_guard đã biết.
    if not command_scope_matches({"command_regex_source": "pull_tools"}, command, root):
        return silent
    if _STDIN_EXEC and _STDIN_EXEC.search(command):
        return silent

    cfg = _config(root)
    sources = cfg.get("sources") or {}
    if not sources:
        return silent
    exempt = cfg.get("exempt") or {}
    for name in (exempt.get("scripts") or {}):
        if re.search(r"\b" + re.escape(str(name)), command):
            return silent
    for flag in (cfg.get("intent_flags") or []):
        if re.search(re.escape(str(flag)) + r"(?![\w-])", command):
            return silent

    # Đúng MỘT đoạn lệnh chạy đúng MỘT nguồn, nếu không thì không gán được cửa sổ.
    hits = []
    for segment in (_SEGMENT_SPLIT.split(command) if _SEGMENT_SPLIT else [command]):
        keys = {key for key, spec in sources.items()
                for script in (spec.get("scripts") or [])
                if re.search(r"\b" + re.escape(script), segment)}
        if keys:
            hits.append((segment, keys))
    if len(hits) != 1:
        return silent
    segment, keys = hits[0]
    if len(keys) != 1:
        return silent
    key = next(iter(keys))
    if key in (exempt.get("sources") or {}):
        return silent
    spec = sources.get(key) or {}
    evidence_kind = spec.get("evidence") or "none"
    if evidence_kind == "none":
        return silent

    # Subagent (và mọi ca không phân biệt được) → im.
    transcript = event.get("transcript_path")
    if not transcript:
        return silent
    rx = cfg.get("subagent_silent_first_prompt_regex")
    if rx and identity_text and re.search(rx, identity_text(event, transcript), re.IGNORECASE):
        return silent

    aliases = cfg.get("arg_aliases") or {}
    code = _code_in(segment, aliases.get("product") or [], _env_var_name(root))
    if not code:
        return silent
    try:
        product_dir = raw_dir(code=code)
    except Exception:
        return silent
    if not product_dir.is_dir():
        return silent

    window = _window_in(segment, aliases)
    if not window:
        return silent
    today = date.today()
    r0, r1 = window
    r1 = min(r1, today)
    if r0 > r1:
        return silent

    min_overlap = float(cfg.get("min_overlap_pct") or DEFAULT_MIN_OVERLAP)
    ledger = _ledger_path(spec, code)
    where = _rel(ledger.parent, root) if ledger is not None else _rel(product_dir, root)
    label = spec.get("label") or key
    total = (r1 - r0).days + 1

    if evidence_kind == "month_ledger":
        state, done = _month_coverage(spec, code, today, r0, r1)
        if state == "veto" or state is None:
            return silent
        span = _months_between(r0, r1)
        if state == "full":
            hint = (spec.get("read_hint") or "").format(
                code=code, period=done[0] if len(done) == 1 else f"{done[0]}:{done[-1]}") or ""
            evidence = ("tháng " + ", ".join(done)
                        + (" đều" if len(done) > 1 else "") + " đã kéo trọn tháng và ghi sổ")
            return _block_once(event, key, code, r0, r1, label, evidence, where, hint)
        # Trùng một phần: chỉ nhắc khi phần thiếu là ĐUÔI liền mạch.
        if done != span[:len(done)] or len(done) / len(span) < min_overlap:
            return silent
        y, m = int(done[-1][:4]), int(done[-1][5:7])
        nxt = (_month_end(y, m) + timedelta(days=1)).isoformat()
        return "note", _note_message(
            label, r0, r1, "tháng " + ", ".join(done) + " đã kéo trọn", where, nxt)

    if evidence_kind == "day_ledger":
        got = _day_coverage(spec, code, today)
        if got is None:
            fallback = _filename_coverage(spec, code, today)
            if fallback is None:
                return silent
            c0, c1, evidence = fallback
            if c0 <= r0 and c1 >= r1:
                return "note", _note_message(
                    label, r0, r1, evidence, where, (c1 + timedelta(days=1)).isoformat())
            if c0 > r0 or c1 <= r0 or _overlap_days(r0, r1, c0, c1) / total < min_overlap:
                return silent
            return "note", _note_message(
                label, r0, r1, evidence, where, (c1 + timedelta(days=1)).isoformat())
        c0, c1, evidence = got
        if c0 <= r0 and c1 >= r1:
            hint = (spec.get("read_hint") or "").format(
                code=code, period=_period_token(r0, r1)) or ""
            return _block_once(event, key, code, r0, r1, label, evidence, where, hint)
        if c0 > r0 or c1 <= r0 or _overlap_days(r0, r1, c0, c1) / total < min_overlap:
            return silent
        return "note", _note_message(
            label, r0, r1, evidence, where, (c1 + timedelta(days=1)).isoformat())

    return silent


def main() -> int:
    try:
        started = time.monotonic()
        event = json.loads(sys.stdin.read())
        if not isinstance(event, dict):
            return 0
        tier, message = decide(event)
        root = get_repo_root() if get_repo_root else Path(".")
        budget = float((_config(root).get("deadline_ms") or DEFAULT_DEADLINE_MS)) / 1000.0
        if (time.monotonic() - started) > budget:
            return 0  # vượt ngân sách tự áp → im, không cố đo cho xong
        if tier == "block":
            print(message, file=sys.stderr)
            return 2
        if tier == "note":
            print(json.dumps(gate_payload(message, gate=GATE), ensure_ascii=False))
        return 0
    except Exception:
        return 0


# ───────────────────────────── tự kiểm ─────────────────────────────

def selftest() -> int:
    bad = 0

    def check(label: str, ok: bool, detail: str = "") -> None:
        nonlocal bad
        if not ok:
            bad += 1
            print(f"  FAIL  {label}{(' — ' + detail) if detail else ''}")

    check("đọc được khai báo", bool(_config(get_repo_root()).get("sources")))
    check("tháng: 2026-07 → cả tháng",
          _month_window("2026-07") == (date(2026, 7, 1), date(2026, 7, 31)))
    check("quý KHÔNG được nhận", _month_window("2026-Q3") is None)
    check("năm trần KHÔNG được nhận", _month_window("2026") is None)
    check("dải tháng", _span_window("2025-01:2026-07") == (date(2025, 1, 1), date(2026, 7, 31)))
    check("dải ngày", _span_window("2026-07-01:2026-07-31") == (date(2026, 7, 1), date(2026, 7, 31)))
    check("chuỗi tháng chạm qua",
          _months_between(date(2026, 6, 15), date(2026, 8, 2)) == ["2026-06", "2026-07", "2026-08"])
    check("đếm ngày trùng", _overlap_days(date(2026, 1, 1), date(2026, 1, 10),
                                          date(2026, 1, 5), date(2026, 1, 20)) == 6)
    check("kỳ in ra đúng khuôn filter_data nhận được",
          _period_token(date(2026, 7, 1), date(2026, 7, 31)) == "2026-07"
          and _period_token(date(2026, 6, 1), date(2026, 8, 31)) == "2026-06:2026-08")
    check("đọc cờ dạng --co X",
          _value_after(_tokens("python x.py --product ZZ --start 2026-07-01"), ["--product"]) == "ZZ")
    check("đọc cờ dạng --co=X",
          _value_after(_tokens("python x.py --product=ZZ"), ["--product"]) == "ZZ")
    check("cờ không có giá trị → None",
          _value_after(_tokens("python x.py --product --start 2026-07-01"), ["--product"]) is None)
    check("nhiều mã một lệnh → bỏ", _code_in("python x.py --apps MJ,TJ", ["--apps"], "PROJECT_CODE") is None)
    check("mã qua biến môi trường",
          _code_in("PROJECT_CODE=ZZ python scripts/powerbi_pull.py --month 2026-07",
                   ["--product"], "PROJECT_CODE") == "ZZ")

    ok_rep = {"window": {"start": "2025-06-01", "end": "2026-09-15"}, "status": "OK",
              "days_missing": 0, "days_partial": 0, "reportable": True}
    check("sổ ngày đạt chuẩn", _day_report_ok(ok_rep))
    check("thiếu khoá status → loại",
          not _day_report_ok({k: v for k, v in ok_rep.items() if k != "status"}))
    check("còn ngày thiếu → loại", not _day_report_ok(dict(ok_rep, days_missing=126)))
    check("status THIẾU → loại", not _day_report_ok(dict(ok_rep, status="THIẾU")))
    check("reportable không phải True → loại", not _day_report_ok(dict(ok_rep, reportable=False)))

    # Soi PHẦN THÂN — bỏ docstring mở đầu và bỏ chính hàm tự kiểm này, nếu không thì mấy
    # chuỗi nhãn dưới đây tự làm chính nó đỏ.
    src = Path(__file__).read_text(encoding="utf-8")
    body = src.split('"""', 2)[-1].split("def selftest(", 1)[0]
    check("không bao giờ phát permissionDecision", "permissionDecision" not in body)
    check("không dùng mtime / kích thước file",
          not re.search(r"st_mtime|getmtime|st_size|os\.stat\(", body))
    check("không gọi focus()", "focus()" not in body)

    print(f"[pull-redundancy] selftest: {'PASS' if not bad else str(bad) + ' FAIL'}")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        raise SystemExit(selftest())
    raise SystemExit(main())
