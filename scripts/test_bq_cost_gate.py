#!/usr/bin/env python3
"""Ca thử cho cổng chi phí BigQuery (`scripts/bq_query_guard.py`).

Vì sao có file này: từ 10/09/2026 cổng KHÔNG còn hỏi mọi lệnh BQ nữa — nó chỉ hỏi khi
CHẶN TRÊN chi phí vượt ngưỡng trong `config/hook_gates.json` → `bq_cost_gate`, hoặc khi
không đo được chặn trên. Luật đó là số học trên chuỗi lệnh nên rất dễ trôi khi ai đó đổi
regex, đổi trần mặc định của một script, hay thêm entry vào `config/bq_query_registry.json`.
Đây là cơ chế TIÊU TIỀN, không phải tài liệu — nên nó phải có ca thử chạy được.

Ba trạng thái đầu ra của cổng:
  silent  — không in gì (dry-run, lệnh không dính BQ, hoặc lệnh qua registry và dưới ngưỡng)
  note    — nhắc vào context, KHÔNG dựng hộp thoại (dưới ngưỡng, lệnh ad-hoc)
  ask     — dựng hộp thoại chặn tay người dùng (trên ngưỡng, hoặc không đo được trần)

Chạy:  python scripts/test_bq_cost_gate.py
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
GUARD = ROOT / "scripts" / "bq_query_guard.py"

# Một bảng thật trong dataset đã khai — để `touches_bigquery()` nhận ra là lệnh BQ.
BQ_TABLE = "handy-platform-656.analytics_151427231.events_20260901"

CASES = [
    ("script đơn, trần mặc định của chính nó (5 GiB)",
     "python scripts/ga4_bq_query.py --product AA --sql-file tmp/x.sql", "note"),
    ("cùng lệnh + --dry-run thì miễn phí",
     "python scripts/ga4_bq_query.py --product AA --sql-file tmp/x.sql --dry-run", "silent"),
    ("trần gõ tay 4000 GiB (~24 USD) — trên ngưỡng",
     "python scripts/ga4_bq_query.py --product AA --sql-file tmp/x.sql --max-gb 4000", "ask"),
    ("trần gõ tay 1000 GiB (~6 USD) — dưới ngưỡng",
     "python scripts/ga4_bq_query.py --product AA --sql-file tmp/x.sql --max-gb 1000", "note"),
    # "bq_extract chạy hết registry" phụ thuộc số entry đang khai (11/2026: 1.640 GiB ≈ 10,01 USD,
    # vừa vượt ngưỡng) → kiểm trên registry GIẢ cố định ở SANCTIONED_SYNTH_CASES, không ở đây.
    ("bq_extract --only một entry",
     "python scripts/bq_extract.py --period 2026-08 --only ga4_events_slim", "silent"),
    ("bq_extract --dry-run",
     "python scripts/bq_extract.py --period 2026-08 --dry-run", "silent"),
    ("bq CLI không có trần nào — KHÔNG đo được, phải hỏi",
     f"bq query --use_legacy_sql=false 'SELECT 1 FROM `{BQ_TABLE}`'", "ask"),
    ("bq CLI trần 2 TB (~11 USD) — trên ngưỡng",
     f"bq query --maximum_bytes_billed=2000000000000 --use_legacy_sql=false 'SELECT 1 FROM `{BQ_TABLE}`'", "ask"),
    ("bq CLI trần 100 GiB (~0,6 USD) — dưới ngưỡng",
     f"bq query --maximum_bytes_billed=107374182400 --use_legacy_sql=false 'SELECT 1 FROM `{BQ_TABLE}`'", "note"),
    ("script khai DEFAULT_MAX_GB nhỏ (12 GiB)",
     "python scripts/user_quality_extract.py --period 2026-08", "note"),
    ("lệnh không dính BigQuery thì cổng im",
     "python scripts/products_lint.py", "silent"),
    ("uqs_adgroup_extract — trần mặc định của chính nó (200 GiB ~1,2 USD)",
     "python scripts/uqs_adgroup_extract.py --product AA --cohort-start 2026-10-01", "note"),
    ("pfm_daily_ga4 — trần mặc định argparse (10 GiB)",
     "python scripts/pfm_daily_ga4.py --product AA --date 2026-10-01", "note"),
    ("uac_quality_extract (extract mới) có trần gõ tay — cổng phải nhận ra là lệnh BQ",
     "python scripts/uac_quality_extract.py --product MA --max-gb 50", "note"),
]

# bq_extract.py trên registry GIẢ cố định (ngưỡng 10 USD, giá 6,25 USD/TiB) — không phụ thuộc
# số entry đang khai, và kỳ vọng gõ cứng chứ không tính lại bằng chính hàm của cổng.
SYNTH_COST = (10.0, 6.25)
SANCTIONED_SYNTH_CASES = [
    ("bq_extract hết registry giả 1.100 GiB (~6,7 USD) — dưới ngưỡng, im",
     [{"id": "a", "max_gb": 500}, {"id": "b", "max_gb": 600}],
     "python scripts/bq_extract.py --period 2026-08", "silent"),
    ("bq_extract hết registry giả 1.700 GiB (~10,4 USD) — trên ngưỡng, hỏi",
     [{"id": "a", "max_gb": 1000}, {"id": "b", "max_gb": 700}],
     "python scripts/bq_extract.py --period 2026-08", "ask"),
    ("bq_extract --only một entry của registry giả trên ngưỡng — chỉ tính entry đó",
     [{"id": "a", "max_gb": 1000}, {"id": "b", "max_gb": 700}],
     "python scripts/bq_extract.py --period 2026-08 --only b", "silent"),
    ("bq_extract registry giả có entry không đo được trần — hỏi",
     [{"id": "a", "max_gb": 100}, {"id": "b", "builder": ["python", "scripts/khong_co.py"]}],
     "python scripts/bq_extract.py --period 2026-08", "ask"),
]


def _guard():
    sys.path.insert(0, str(ROOT / "scripts"))
    import importlib

    return importlib.import_module("bq_query_guard")


def registry_identifier_cases() -> list:
    """Ca dương/âm sinh từ định danh GA4 khai trong config/projects.json (qua registry).

    Dương: tham chiếu bảng đầy đủ, tên dataset trần + bảng GA4, `--project <billing>`.
    Âm: cùng chuỗi đó làm tên thư mục/file/đối số grep — lệnh file thường, cổng phải im
    (bản khớp chuỗi con trần từng dựng hộp thoại cho ls/cat trong thư mục brand, raw data).
    """
    registry = __import__("registry")
    out = []
    for code in registry.project_codes():
        billing = str(registry.project_field_or_none("ga4_billing_project", code) or "").strip()
        dataset = str(registry.project_field_or_none("ga4_dataset", code) or "").strip()
        if dataset:
            ds = dataset.rsplit(".", 1)[-1]
            out += [
                (f"{code}: bảng đầy đủ", f"echo 'SELECT 1 FROM `{dataset}.events_20260901`'", True),
                (f"{code}: dataset trần + events_*", f"echo 'SELECT 1 FROM `{ds}.events_*`' | python tmp/q.py", True),
                (f"{code}: ls thư mục trùng tên dataset", f'ls "products/{code}/Raw Data/GA4/{ds}"', False),
                (f"{code}: cat file trùng tên dataset", f'cat "products/{code}/Raw Data/GA4/{ds}.csv"', False),
            ]
            for half in dataset.split(".")[:-1]:
                out.append((f"{code}: ls thư mục trùng tên project dataset",
                            f'ls "products/{code}/Raw Data/raw/{half}/a.csv"', False))
        if billing:
            out += [
                (f"{code}: --project <billing>", f"python tmp/q.py --project {billing}", True),
                (f"{code}: <billing>.<dataset>.<bảng>", f"echo 'SELECT 1 FROM {billing}.ds_x.events_20260101'", True),
                (f"{code}: ls thư mục trùng tên billing", f'ls "products/{code}/Raw Data/raw/{billing}/a.csv"', False),
                (f"{code}: ls thư mục brand (khác hoa thường)",
                 f'ls "products/{code}/Raw Data/_drive-ref/brand/{billing.capitalize()}"', False),
                (f"{code}: cat file khoá svc-<billing>.json", f"cat config/svc-{billing}.json", False),
                (f"{code}: grep tên billing trong config", f"grep {billing} config/projects.json", False),
            ]
    return out


def check_registry_identifiers() -> tuple[bool, str, int]:
    """Đủ định danh của MỌI sản phẩm + mỗi ca dương/âm ra đúng. Trả (ok, chi tiết, số ca)."""
    guard = _guard()
    registry = __import__("registry")
    idents = set(guard._registry_identifiers())
    want = set()
    for code in registry.project_codes():
        for field in ("ga4_billing_project", "ga4_dataset"):
            val = registry.project_field_or_none(field, code)
            if val:
                want.add(str(val).strip())
    if not want:
        return False, "config/projects.json không khai ga4_dataset nào — không kiểm được", 1
    missing = sorted(want - idents)
    if missing:
        return False, f"thiếu {len(missing)}/{len(want)}: {', '.join(missing[:3])}", 1
    cases = registry_identifier_cases()
    wrong = [f"{label} — chờ {exp}, ra {not exp}: {cmd}"
             for label, cmd, exp in cases if guard.touches_bigquery(cmd) != exp]
    if wrong:
        return False, "; ".join(wrong[:4]) + (f" (+{len(wrong) - 4})" if len(wrong) > 4 else ""), len(cases)
    return True, f"{len(want)} định danh, {len(cases)} ca", len(cases)


def live_registry_ceiling_measurable() -> tuple[bool, str]:
    """Registry thật: tổng trần phải đo được và > 0 (hàm cộng hỏng trả 0/None thì đỏ)."""
    gb = _guard().cost_ceiling_gb("python scripts/bq_extract.py --period 2026-08")
    return (gb is not None and gb > 0), f"tổng trần registry = {gb!r} GiB"


def classify(out: str) -> tuple[str, str]:
    out = (out or "").strip()
    if not out:
        return "silent", ""
    try:
        payload = json.loads(out)
    except ValueError:
        return "khong-phai-json", out[:120]
    hso = payload.get("hookSpecificOutput") or {}
    if hso.get("permissionDecision") == "ask":
        return "ask", (hso.get("permissionDecisionReason") or "").split("\n")[0][:100]
    if hso.get("additionalContext"):
        return "note", hso["additionalContext"].split("\n")[0][:100]
    return "khong-ro", out[:120]


def run_case_synth(entries: list, command: str) -> tuple[str, str]:
    """Chạy main() của cổng trong tiến trình với registry + ngưỡng GIẢ."""
    import io

    guard = _guard()
    saved = (guard._registry_entries, guard._cost_cfg, sys.stdin, sys.stdout)
    guard._registry_entries = lambda: [dict(e) for e in entries]
    guard._cost_cfg = lambda: SYNTH_COST
    sys.stdin = io.StringIO(json.dumps({"tool_name": "Bash", "tool_input": {"command": command}}))
    buf = sys.stdout = io.StringIO()
    try:
        guard.main()
    finally:
        guard._registry_entries, guard._cost_cfg, sys.stdin, sys.stdout = saved
    return classify(buf.getvalue())


def ask_ceiling_is_read_from_source() -> tuple[bool, str]:
    """Trần mặc định phải đọc TỪ script, không gõ cứng trong cổng."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import importlib

    guard = importlib.import_module("bq_query_guard")
    got = guard._script_default_gb("ga4_single_pass_extract.py")
    return (got == 120.0), f"đọc ra {got!r}, chờ 120.0"


def run_case(command: str) -> tuple[str, str]:
    event = {"tool_name": "Bash", "tool_input": {"command": command}}
    proc = subprocess.run(
        [sys.executable, "-X", "utf8", str(GUARD)],
        input=json.dumps(event), capture_output=True, text=True,
        encoding="utf-8", cwd=str(ROOT),
    )
    return classify(proc.stdout)


def main() -> int:
    bad = 0
    for label, command, want in CASES:
        got, detail = run_case(command)
        if got != want:
            bad += 1
            print(f"  FAIL  {label} — chờ {want}, ra {got}. {detail}")
    for label, entries, command, want in SANCTIONED_SYNTH_CASES:
        got, detail = run_case_synth(entries, command)
        if got != want:
            bad += 1
            print(f"  FAIL  {label} — chờ {want}, ra {got}. {detail}")
    ok, detail = ask_ceiling_is_read_from_source()
    if not ok:
        bad += 1
        print(f"  FAIL  trần mặc định đọc từ mã nguồn script — {detail}")
    ok, detail = live_registry_ceiling_measurable()
    if not ok:
        bad += 1
        print(f"  FAIL  registry thật đo được tổng trần — {detail}")
    ok, detail, n_ident = check_registry_identifiers()
    if not ok:
        bad += 1
        print(f"  FAIL  định danh GA4 của mọi sản phẩm (registry) — {detail}")
    else:
        print(f"  ok    định danh GA4 theo ngữ cảnh BQ — {detail}")

    total = len(CASES) + len(SANCTIONED_SYNTH_CASES) + 3
    print(f"[bq-cost-gate] {total - bad}/{total} ca đúng"
          + ("" if not bad else f" — {bad} FAIL"))
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
