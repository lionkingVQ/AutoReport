#!/usr/bin/env python3
"""Claude Code PreToolUse hook for BigQuery query governance.

Fail-open by design: any malformed input or runtime error exits 0 without
blocking. Real decisions are returned in hookSpecificOutput JSON.

Known limitations:
- The guard inspects only the command string. A brand-new script that queries
  BQ but whose filename is not in the known list and whose command shows no BQ
  signal (no dataset/project id, no inline bigquery import/client) is not
  caught; mitigated socially by CLAUDE.md "đăng ký vào registry, KHÔNG viết
  script query riêng".
- The hook matches Bash/PowerShell tools only. BQ run inside the Codex MCP
  sandbox is not intercepted.

Luật CHẶN (đổi 10/09/2026 theo Leader MKT): cổng chỉ dựng hộp thoại khi CHẶN TRÊN chi phí
vượt ngưỡng trong `config/hook_gates.json` -> `bq_cost_gate.threshold_usd` (mặc định 10 USD),
hoặc khi không đo được chặn trên. Dưới ngưỡng thì lời nhắc quy-trình-registry đi vào context
của Claude, không dựng hộp thoại chặn tay người dùng.

Vì sao đo bằng TRẦN BYTE chứ không đoán chi phí câu SQL: cổng là hook PreToolUse, không có
câu SQL trong tay (SQL nằm trong file, hoặc do script tự sinh) và cũng không nên tự gọi
BigQuery để dry-run (thêm một lượt gọi mạng vào mỗi lệnh, trong khi timeout hook là 15s).
Trần `maximum_bytes_billed` là chặn trên THẬT — BigQuery huỷ truy vấn khi vượt trần, nên
tiêu quá trần là chuyện không xảy ra được.
"""
import json
import re
import sys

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


def get_repo_root():
    import os
    from pathlib import Path

    env = os.environ.get("CLAUDE_PROJECT_DIR")
    return Path(env).resolve() if env else Path(__file__).resolve().parent.parent


BQ_PATTERNS = [
    re.compile(r"\bbq\b(?:[^\S\r\n]+--[A-Za-z0-9_-]+(?:=[^\s|;&]+|(?:[^\S\r\n]+(?!(?:query|head|extract|ls|show|cp|load|insert)\b|--|[|;&])(?:\"[^\"|;&]*\"|'[^'|;&]*'|[^\s|;&]+))?)?)*[^\S\r\n]+(?:query|head|extract|ls|show|cp|load|insert)\b", re.IGNORECASE),
    re.compile(
        r"\b(ga4_bq_query|ga4_extract_funnels|ga4_monet_funnel|ga4_single_pass_extract|user_quality_extract"
        r"|uqs_adgroup_extract|pfm_daily_ga4|uac_quality_extract)\.py\b",
        re.IGNORECASE,
    ),
    re.compile(r"google\.cloud\.bigquery", re.IGNORECASE),
    re.compile(r"from\s+google\.cloud\s+import\s+bigquery", re.IGNORECASE),
    re.compile(r"bigquery\.Client", re.IGNORECASE),
]


def _registry_identifiers() -> list:
    """Project id + dataset id GA4 của MỌI sản phẩm, đọc qua registry — không viết cứng.

    Trước đây 2 chuỗi này nằm cứng ở đây — nghĩa là dataset của dự án khác đi thẳng
    qua cổng mà không bị hỏi, và đây là cổng TIÊU TIỀN (BigQuery tính theo byte quét).
    Sau đó chúng chuyển vào `config/bq_query_registry.json` (khoá `project`/`dataset`), rồi
    ngày 21/08/2026 chuyển tiếp sang `config/projects.json` theo từng sản phẩm
    (`ga4_billing_project` + `ga4_dataset`) — bản đọc khoá cũ trả rỗng, cổng mất tín hiệu này.
    Fail-open: đọc lỗi thì trả rỗng, cổng vẫn bắt theo tên script / thư viện BQ.
    """
    out = []
    try:
        _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
        import registry as _registry

        for code in _registry.project_codes():
            for field in ("ga4_billing_project", "ga4_dataset"):
                val = str(_registry.project_field_or_none(field, code) or "").strip()
                if val:
                    out.append(val)
    except Exception:
        return []
    return sorted(set(out))


# Ranh giới định danh BQ: tên project có dấu '-', nên '\b' không đủ (svc-mazii-mkt.json).
_B = r"(?<![\w-])"
_E = r"(?![\w-])"
# Tên bảng export GA4 luôn kết thúc bằng _YYYYMMDD hoặc wildcard _* (events_*, events_intraday_2026…).
_GA4_TABLE = r"\.[A-Za-z_]\w*?_(?:\d{8}\b|\*)"
_DATASET_ONLY_RE = re.compile(r"^analytics_\d+$")


def _registry_patterns(idents) -> list:
    """Regex chỉ khớp khi định danh ở NGỮ CẢNH BigQuery, không khớp chuỗi trần.

    Tên project (vd billing project) trùng tên thư mục/file trong repo (Raw Data/…/<project>/,
    config/svc-<project>.json) — khớp chuỗi con thì lệnh ls/cat/grep thường cũng bị hỏi.
    Nên: `<project>.<dataset>` đầy đủ · `<project>.<dataset>.<bảng>` · `--project <id>` /
    `project="<id>"` · tên dataset `analytics_<số>` chỉ khi đi kèm tên bảng GA4. Phân biệt hoa thường.
    """
    pats = []
    for val in idents:
        esc = re.escape(val)
        if "." in val:  # ga4_dataset dạng "<project>.<dataset>"
            pats.append(re.compile(_B + esc + _E))
            ds = val.rsplit(".", 1)[1]
            if _DATASET_ONLY_RE.match(ds):
                pats.append(re.compile(_B + re.escape(ds) + _GA4_TABLE))
        else:  # project id trần (billing project)
            pats.append(re.compile(_B + esc + r"\.[A-Za-z_]\w*\.[A-Za-z_*]"))
            pats.append(re.compile(r"--project(?:[_-]id)?[=\s]+[\"']?" + esc + _E))
            pats.append(re.compile(r"\bproject\s*=\s*[\"']" + esc + r"[\"']"))
    return pats


BQ_PATTERNS.extend(_registry_patterns(_registry_identifiers()))

SANCTIONED_RUNNER_RE = re.compile(r"\bbq_extract\.py\b", re.IGNORECASE)
DRY_RUN_RE = re.compile(r"--dry[-_]run\b", re.IGNORECASE)

# --------------------------------------------------------------------- chặn trên chi phí
DEFAULT_THRESHOLD_USD = 10.0
DEFAULT_PRICE_USD_PER_TIB = 6.25
GIB = 1024 ** 3
TIB = 1024 ** 4

MAX_GB_RE = re.compile(r"--max[-_]gb(?:[=\s]+)([0-9]*\.?[0-9]+)", re.IGNORECASE)
MAX_BYTES_RE = re.compile(r"--maximum[-_]bytes[-_]billed(?:[=\s]+)([0-9]+)", re.IGNORECASE)
ONLY_RE = re.compile(r"--only(?:[=\s]+)([A-Za-z0-9_,\-]+)")
SCRIPT_RE = re.compile(r"\b([a-z0-9_]+)\.py\b", re.IGNORECASE)
# Trần mặc định đọc TỪ CHÍNH SCRIPT để hai nơi không trôi khỏi nhau.
SCRIPT_DEFAULT_RES = [
    re.compile(r"^DEFAULT_MAX_GB\s*=\s*([0-9]*\.?[0-9]+)", re.MULTILINE),
    re.compile(r'--max-gb",\s*type=float,\s*default=([0-9]*\.?[0-9]+)'),
]


def _cost_cfg():
    """(threshold_usd, price_usd_per_tib) — đọc config/hook_gates.json, fail-open về mặc định."""
    thr, price = DEFAULT_THRESHOLD_USD, DEFAULT_PRICE_USD_PER_TIB
    try:
        cfg = json.loads((get_repo_root() / "config" / "hook_gates.json").read_text(encoding="utf-8-sig"))
        blk = cfg.get("bq_cost_gate") or {}
        thr = float(blk.get("threshold_usd", thr) or thr)
        price = float(blk.get("price_usd_per_tib", price) or price)
    except Exception:
        pass
    return thr, price


def _usd(gib, price):
    return gib * GIB / TIB * price


def _script_default_gb(script_name):
    """Trần mặc định của một script, đọc từ mã nguồn của chính nó. None = không thấy."""
    try:
        src = (get_repo_root() / "scripts" / script_name).read_text(encoding="utf-8")
    except Exception:
        return None
    for rx in SCRIPT_DEFAULT_RES:
        m = rx.search(src)
        if m:
            return float(m.group(1))
    return None


def _registry_entries():
    try:
        reg = json.loads((get_repo_root() / "config" / "bq_query_registry.json").read_text(encoding="utf-8-sig"))
        return list(reg.get("entries") or [])
    except Exception:
        return []


def _entry_cap_gb(entry):
    """Trần của một entry registry: `max_gb` đã khai, hoặc trần mặc định của builder."""
    cap = entry.get("max_gb")
    if cap:
        return float(cap)
    for token in entry.get("builder") or []:
        m = SCRIPT_RE.search(str(token))
        if m:
            got = _script_default_gb(m.group(1) + ".py")
            if got:
                return got
    return None


def cost_ceiling_gb(command):
    """Chặn trên byte (GiB) của lệnh. None = KHÔNG đo được.

    Thứ tự: trần gõ thẳng trong lệnh -> tổng trần các entry registry (bq_extract.py) ->
    trần mặc định của script đơn lẻ mà lệnh gọi.
    """
    m = MAX_BYTES_RE.search(command)
    if m:
        return int(m.group(1)) / GIB
    m = MAX_GB_RE.search(command)
    if m:
        return float(m.group(1))

    if SANCTIONED_RUNNER_RE.search(command):
        entries = _registry_entries()
        if not entries:
            return None
        only = ONLY_RE.search(command)
        if only:
            wanted = set(x.strip() for x in only.group(1).split(",") if x.strip())
            entries = [e for e in entries if str(e.get("id")) in wanted]
        if not entries:
            return None
        caps = [_entry_cap_gb(e) for e in entries]
        if any(c is None for c in caps):
            return None
        return float(sum(caps))

    for name in SCRIPT_RE.findall(command):
        got = _script_default_gb(name + ".py")
        if got:
            return got
    return None

ASK_REASON = (
    "⚠️ Lệnh này query BigQuery TRỰC TIẾP, không qua registry. Quy ước dự án: "
    "nhu cầu BQ định kỳ phải khai trong config/bq_query_registry.json và chạy qua "
    "`python scripts/bq_extract.py` (extractor kéo theo kỳ) để khỏi quét BQ lặp (tốn tiền).\n"
    "• Đang NGHIÊN CỨU/khảo sát để tìm funnel cần extract định kỳ, hoặc cần query sâu 1 lần → DUYỆT để chạy.\n"
    "• Nhu cầu lặp lại → THÊM entry vào config/bq_query_registry.json rồi chạy bq_extract.py.\n"
    "• Chỉ ước tính dung lượng → thêm --dry-run (miễn phí, tự cho qua)."
)

# bq_extract.py là cổng registry hợp lệ, nhưng chạy THẬT (không --dry-run) vẫn quét BQ tốn tiền.
SANCTIONED_ASK_REASON = (
    "⚠️ `bq_extract.py` chạy query BigQuery THẬT (quét theo byte, tính tiền). "
    "DUYỆT nếu đã chủ đích kéo data (ở main-loop, đã cân nhắc chi phí). "
    "Chỉ ước tính dung lượng → thêm --dry-run ($0, tự cho qua).\n"
    "• Agent fan-out chạy nền KHÔNG được real-run — chỉ dry-run (ở đây không ai duyệt được → tool bị chặn, đúng ý)."
)


COST_LINE = (
    "Chặn trên chi phí truy vấn: {gb:,.1f} GiB ≈ {usd:,.2f} USD "
    "(ngưỡng chặn {threshold:,.0f} USD · giá {price:g} USD/TiB, khai ở "
    "config/hook_gates.json → bq_cost_gate)."
)

NO_CEILING_ASK_REASON = (
    "⚠️ KHÔNG đo được chặn trên chi phí của lệnh này, nên cổng phải hỏi (ngưỡng chặn hiện tại "
    "{threshold:,.0f} USD). Không có trần byte nghĩa là không có gì bảo đảm truy vấn không quét "
    "cả bộ dữ liệu.\n"
    "• Muốn hết bị hỏi: thêm `--max-gb <N>` (script của repo) hoặc `--maximum_bytes_billed <byte>` "
    "(`bq` CLI) — vừa là chặn trên chi phí, vừa là thứ cổng đọc được.\n"
    "• Chỉ ước lượng dung lượng → thêm `--dry-run` (miễn phí, tự cho qua)."
)


def touches_bigquery(command: str) -> bool:
    return any(pattern.search(command) for pattern in BQ_PATTERNS)


def main() -> int:
    try:
        raw = sys.stdin.read()
        event = json.loads(raw)
        if not isinstance(event, dict):
            return 0

        if event.get("tool_name") not in {"Bash", "PowerShell"}:
            return 0

        tool_input = event.get("tool_input") or {}
        if not isinstance(tool_input, dict):
            return 0

        command = tool_input.get("command")
        if not isinstance(command, str) or not command:
            return 0

        is_dry_run = bool(DRY_RUN_RE.search(command))

        # Nhánh sanctioned runner (bq_extract.py) xử TRƯỚC touches_bigquery():
        # touches_bigquery() KHÔNG nhận diện được "bq_extract.py" (không có tín hiệu BQ trong
        # command string), nên nếu để sau early-return thì real-run sẽ lọt qua không hỏi (tốn tiền).
        sanctioned = bool(SANCTIONED_RUNNER_RE.search(command))
        if sanctioned:
            if is_dry_run:
                return 0  # sizing $0 — tự cho qua
            reason = SANCTIONED_ASK_REASON
        else:
            if not touches_bigquery(command):
                return 0
            if is_dry_run:
                return 0
            reason = ASK_REASON

        # Chặn trên chi phí quyết định HỎI hay chỉ NHẮC. Trần byte là chặn trên thật
        # (BigQuery huỷ truy vấn khi vượt `maximum_bytes_billed`), nên dưới ngưỡng thì
        # không có gì để xác nhận — nhắc vào context là đủ.
        threshold_usd, price = _cost_cfg()
        ceiling_gb = cost_ceiling_gb(command)

        if ceiling_gb is None:
            print(json.dumps(gate_payload(
                NO_CEILING_ASK_REASON.format(threshold=threshold_usd) + "\n\n" + reason,
                gate="bq_query_guard"), ensure_ascii=False))
            return 0

        ceiling_usd = _usd(ceiling_gb, price)
        cost_line = COST_LINE.format(gb=ceiling_gb, usd=ceiling_usd,
                                     threshold=threshold_usd, price=price)

        if ceiling_usd > threshold_usd:
            print(json.dumps(gate_payload(cost_line + "\n" + reason, gate="bq_query_guard"),
                             ensure_ascii=False))
            return 0

        # Dưới ngưỡng: KHÔNG dựng hộp thoại. Lệnh qua registry thì im hẳn; lệnh ad-hoc vẫn
        # để lại lời nhắc quy trình trong context của Claude.
        if sanctioned:
            return 0
        print(json.dumps({"suppressOutput": True, "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "additionalContext": cost_line + "\n" + ASK_REASON,
        }}, ensure_ascii=False))
        return 0
    except Exception:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
