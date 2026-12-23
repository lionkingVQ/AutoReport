#!/usr/bin/env python3
"""Test cho cổng hình thức báo cáo (scripts/report_lint.py) ở chế độ CHẶN.

Vì sao có file này (23/08/2026): các luật hình thức báo cáo được rút khỏi CLAUDE.md và
chuyển hẳn sang cổng này — văn xuôi trong file luôn-nạp không tạo ra tuân thủ (quét 275
report: 650 lượt nhắc, riêng "từ cấm" 328 lượt, 0 lượt chặn vì cổng đang ở chế độ bóng).
Đã chuyển luật sang cổng thì cổng PHẢI có bài kiểm chứng minh nó cắn, và cắn đúng chỗ.

Hai hành vi cần chứng minh, ngược nhau:
  1. Vi phạm MỚI  → chặn (exit 2). Nếu không, việc rút prose khỏi CLAUDE.md là mất luật.
  2. Nợ TỒN ĐỌNG → cho qua. Nếu không, sửa một dòng trong report cũ cũng bị chặn vì lỗi
     của người khác, và cổng sẽ bị tắt sau nửa ngày.

Cổng Chốt (TL;DR) — check W17, thêm 28/10/2026: báo cáo phân tích MỚI (Business/UA/Social/
Performance) phải mở bằng khối "Chốt (TL;DR — đọc 30 giây)" — mục H2 đầu tiên, thân không
rỗng (Leader MKT đã phải nhắc nhiều lần). Bài kiểm chứng minh: thiếu / sai chỗ / rỗng thì CHẶN
kèm thông báo chỉ cách sửa; sửa file cũ và tài liệu không phải báo cáo phân tích (brief, đề
xuất, báo cáo tuần UA, ASO, Research, KB) thì KHÔNG chạm; cấu hình thiếu khối `tldr_gate`
thì cổng TẮT.

Chạy offline, không cần session/credential: python scripts/test_report_lint_gate.py
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

REPO = Path(__file__).resolve().parents[1]
LINT = REPO / "scripts" / "report_lint.py"

TLDR_HEAD = "## 0. Chốt (TL;DR — đọc 30 giây)"

TLDR_OK = TLDR_HEAD + """

- **Tình hình:** Doanh thu tháng 7 đạt 1.000.000 VND, tăng 3,2% so với tháng 6.
- **Nguyên nhân chính:** Số đơn tăng, ARPPU giữ nguyên.
- **Cần quyết:** Không — giữ trạng thái, theo dõi Re đến hết tháng 8.

"""

HEADER_OK = """# Báo cáo thử — thị trường JP

> **Report Date:** 23/08/2026 | **Period:** 2026-07
> **Nguồn:** Business Metrics, Play Console
> **Scope:** JP — iOS + Android
> **Sản phẩm:** Sản phẩm thử (MA)
> **Phân tích bởi:** leader-mkt
> **Yêu cầu bởi:** Leader MKT - LuongTD

---

""" + TLDR_OK + """## Kết quả

Doanh thu tháng 7 đạt 1.000.000 VND, tăng 3,2% so với tháng 6 và 5,1% so với cùng kỳ.
"""

# Cùng nội dung nhưng KHÔNG có khối Chốt — thứ cổng W17 phải chặn ở file mới.
NO_TLDR = HEADER_OK.replace(TLDR_OK, "")

KB_OK = """# Mục kiểm thử cổng

> **Cập nhật:** 28/10/2026
> **Nguồn:** bài kiểm cổng báo cáo

---

Nội dung ngắn.
"""


def run_hook(payload: dict, root: Path | None = None) -> tuple[int, str]:
    env = dict(os.environ)
    if root is not None:
        env["CLAUDE_PROJECT_DIR"] = str(root)  # cổng đọc cấu hình ở gốc này thay vì gốc repo thật
    proc = subprocess.run(
        [sys.executable, str(LINT)],
        input=json.dumps(payload, ensure_ascii=False),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        cwd=str(REPO),
        env=env,
    )
    return proc.returncode, (proc.stderr or "") + (proc.stdout or "")


def write_event(path: str, content: str) -> dict:
    return {
        "hook_event_name": "PreToolUse",
        "tool_name": "Write",
        "tool_input": {"file_path": path, "content": content},
    }


def edit_event(path: str, old: str, new: str) -> dict:
    return {
        "hook_event_name": "PreToolUse",
        "tool_name": "Edit",
        "tool_input": {"file_path": path, "old_string": old, "new_string": new},
    }


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def case(
        label: str,
        payload: dict,
        expect_block: bool,
        must_contain: tuple = (),
        must_not_contain: tuple = (),
        root: Path | None = None,
    ) -> None:
        rc, out = run_hook(payload, root=root)
        blocked = rc == 2
        ok = blocked == expect_block
        detail = ""
        if not ok:
            detail = f"(chờ {'CHẶN' if expect_block else 'cho qua'}, thực {'CHẶN' if blocked else 'cho qua'})"
            snippet = " ".join(out.split())[:120]
            if snippet:
                detail += f" — {snippet}"
        elif blocked:
            # Chặn đúng rồi — còn phải chặn kèm lời chỉ cách sửa, không phải một cú chặn câm.
            bad = [f"thiếu '{s}'" for s in must_contain if s not in out]
            bad += [f"không được có '{s}'" for s in must_not_contain if s in out]
            if bad:
                ok = False
                detail = "(thông báo chặn: " + "; ".join(bad) + ")"
        results.append((ok, label, detail))

    tmp = Path(tempfile.mkdtemp(prefix="report-lint-gate-"))
    # Đường dẫn phải nằm trong vùng cổng soi → dựng dưới cây sản phẩm thật của repo.
    product_dir = REPO / "products" / "MA"
    target_dir = product_dir / "Reports" / "Business" / "jp" / "2026" / "07"
    new_path = str(target_dir / "jp_business_all_20260823_gate-test_2026-07.md")

    # ── 1. File MỚI: phải đủ header, đúng ngôn ngữ ────────────────────────────────
    case("file mới đủ header + sạch → cho qua", write_event(new_path, HEADER_OK), False)

    case(
        "file mới thiếu trường header lõi → CHẶN",
        write_event(new_path, "# Báo cáo thử\n\n" + TLDR_OK + "Doanh thu tăng.\n"),
        True,
    )

    case(
        "file mới dùng từ cấm → CHẶN",
        write_event(new_path, HEADER_OK + "\nDoanh thu giảm mạnh trong tháng.\n"),
        True,
    )

    case(
        "file mới viết tiếng Việt không dấu → CHẶN",
        write_event(new_path, HEADER_OK + "\nDoanh thu thang nay tang so voi thang truoc.\n"),
        True,
    )

    case(
        "tên chỉ số bị dịch → NHẮC, chưa chặn (bộ dựng còn in nhãn cũ)",
        write_event(new_path, HEADER_OK + "\nPhần mua tăng còn phần tự nhiên giảm.\n"),
        False,
    )

    case(
        "file mới đẩy việc kiểm cho người đọc → CHẶN",
        write_event(new_path, HEADER_OK + "\nSố này cần kiểm tra thêm với bên vận hành.\n"),
        True,
    )

    case(
        "file mới gán nhãn hành động suy từ chỉ số → CHẶN",
        write_event(new_path, HEADER_OK + "\nĐội đã tắt campaign kém hiệu quả từ ngày 10.\n"),
        True,
    )

    # ── 2. BÁNH CÓC: nợ tồn đọng không được chặn ──────────────────────────────────
    legacy = tmp / "legacy.md"
    legacy_text = HEADER_OK + "\nDoanh thu giảm mạnh trong tháng, chi phí tăng mạnh theo.\n"
    legacy.write_text(legacy_text, encoding="utf-8")
    legacy_in_repo = target_dir / "_gate_test_legacy.md"
    legacy_in_repo.parent.mkdir(parents=True, exist_ok=True)
    legacy_in_repo.write_text(legacy_text, encoding="utf-8")
    try:
        case(
            "sửa file cũ vốn đã có từ cấm, không thêm mới → cho qua (mốc chỉ-giảm)",
            edit_event(str(legacy_in_repo), "chi phí tăng mạnh theo.", "chi phí tăng mạnh theo đó."),
            False,
        )
        case(
            "sửa file cũ và THÊM một từ cấm nữa → CHẶN",
            edit_event(
                str(legacy_in_repo),
                "chi phí tăng mạnh theo.",
                "chi phí tăng mạnh theo, đây là red flag rất xấu.",
            ),
            True,
        )
    finally:
        try:
            legacy_in_repo.unlink()
        except Exception:
            pass

    # ── 3. Ngoài phạm vi thì không đụng ───────────────────────────────────────────
    case(
        "file ngoài vùng report/KB → không đụng",
        write_event(str(REPO / "docs" / "_gate_test.md"), "Doanh thu giảm mạnh.\n"),
        False,
    )
    case(
        "ghi file không phải .md → không đụng",
        write_event(str(target_dir / "note.txt"), "Doanh thu giảm mạnh.\n"),
        False,
    )

    # ── 4. Cổng Chốt (TL;DR): báo cáo phân tích MỚI ───────────────────────────────
    fix_hint = ("W17", "Chốt (TL;DR)", "report-structure-v2")
    case(
        "file mới THIẾU khối Chốt (TL;DR) → CHẶN, nói rõ thiếu gì + cách sửa",
        write_event(new_path, NO_TLDR),
        True,
        must_contain=fix_hint + ("thiếu",),
        must_not_contain=("bổ sung header",),  # header đủ rồi — đừng chỉ sai hướng
    )
    case(
        "Chốt có nhưng đứng SAU mục khác → CHẶN (phải là mục H2 đầu tiên)",
        write_event(new_path, NO_TLDR + "\n" + TLDR_OK),
        True,
        must_contain=("W17", "sai chỗ"),
    )
    case(
        "Chốt chỉ có tiêu đề, thân rỗng → CHẶN",
        write_event(new_path, HEADER_OK.replace(TLDR_OK, TLDR_HEAD + "\n\n")),
        True,
        must_contain=("W17", "rỗng"),
    )
    case(
        "Chốt ghi ở cấp ### (không phải mục H2) → CHẶN",
        write_event(new_path, HEADER_OK.replace("## 0. Chốt", "### 0. Chốt")),
        True,
        must_contain=("W17",),
    )
    case(
        "'Chốt' chỉ nằm trong khối code → không tính → CHẶN",
        write_event(new_path, NO_TLDR + "\n```\n" + TLDR_OK + "```\n"),
        True,
        must_contain=("W17",),
    )
    for variant in ("## Chốt", "## 0. Chốt", "## §0. Chốt (đọc 30 giây)", "## TL;DR — Trả lời trực tiếp"):
        case(
            f"tiêu đề Chốt kiểu '{variant}' → cho qua",
            write_event(new_path, HEADER_OK.replace(TLDR_HEAD, variant)),
            False,
        )

    reports = product_dir / "Reports"
    for dept, dept_token in (("UA", "ua"), ("Social", "social"), ("Performance", "performance")):
        case(
            f"báo cáo mới thuộc bộ phận {dept} thiếu Chốt → CHẶN",
            write_event(
                str(reports / dept / "jp" / "2026" / "07" / f"jp_{dept_token}_all_20260823_gate-test_2026-07.md"),
                NO_TLDR,
            ),
            True,
            must_contain=("W17",),
        )

    # Tài liệu KHÔNG phải báo cáo phân tích, hoặc có khuôn riêng → cổng Chốt không đụng.
    case(
        "brief sản xuất thiếu Chốt → cho qua (không phải báo cáo phân tích)",
        write_event(str(target_dir / "jp_business_all_20260823_production-brief_2026-07.md"), NO_TLDR),
        False,
    )
    case(
        "đề xuất (proposal) thiếu Chốt → cho qua",
        write_event(str(target_dir / "jp_business_all_20260823_gate-proposal_2026-07.md"), NO_TLDR),
        False,
    )
    case(
        "báo cáo tuần UA (bộ dựng khoá cứng, khuôn riêng) thiếu Chốt → cho qua",
        write_event(str(reports / "UA" / "weekly" / "2026-W40" / "all_ua_all_20260823_gate-test_2026-W40.md"), NO_TLDR),
        False,
    )
    case(
        "ASO (khuôn riêng, chưa vào phạm vi) thiếu Chốt → cho qua",
        write_event(str(reports / "ASO" / "jp" / "2026" / "07" / "jp_aso_all_20260823_gate-test_2026-07.md"), NO_TLDR),
        False,
    )
    case(
        "Research (khuôn riêng) thiếu Chốt → cho qua",
        write_event(
            str(reports / "Research" / "jp" / "2026" / "07" / "jp_research_all_20260823_gate-test_2026-07.md"),
            NO_TLDR,
        ),
        False,
    )
    case(
        "KB entry mới (không phải báo cáo) → cổng Chốt không đụng",
        write_event(str(product_dir / "knowledge-base" / "insights" / "_gate_test_kb.md"), KB_OK),
        False,
    )

    # Chỉ file MỚI mới bị ép: file đã có chưa có Chốt thì sửa/ghi đè vẫn qua.
    legacy_no_tldr = target_dir / "_gate_test_legacy_notldr.md"
    legacy_no_tldr.parent.mkdir(parents=True, exist_ok=True)
    legacy_no_tldr.write_text(NO_TLDR, encoding="utf-8")
    try:
        case(
            "sửa file cũ chưa có Chốt → KHÔNG chặn (cổng này chỉ ép file mới)",
            edit_event(str(legacy_no_tldr), "Doanh thu tháng 7 đạt", "Re tháng 7 đạt"),
            False,
        )
        case(
            "ghi đè file cũ chưa có Chốt → KHÔNG chặn",
            write_event(str(legacy_no_tldr), NO_TLDR + "\nThêm một dòng.\n"),
            False,
        )
    finally:
        try:
            legacy_no_tldr.unlink()
        except Exception:
            pass

    # ── 5. Công tắc: cấu hình thiếu khối `tldr_gate` thì cổng TẮT ──────────────────
    # Mã đi trước cấu hình (hay ngược lại) không được làm đổi hành vi của cổng.
    full_cfg = json.loads((REPO / "config" / "report_lint.json").read_text(encoding="utf-8-sig"))
    rel_new = target_dir.relative_to(REPO) / "jp_business_all_20260823_gate-test_2026-07.md"
    for name, cfg in (("on", full_cfg), ("off", {k: v for k, v in full_cfg.items() if k != "tldr_gate"})):
        root = tmp / f"root_{name}"
        (root / "config").mkdir(parents=True)
        (root / "config" / "report_lint.json").write_text(json.dumps(cfg, ensure_ascii=False), encoding="utf-8")
        case(
            "đối chứng: cấu hình đủ → file mới thiếu Chốt bị CHẶN"
            if name == "on"
            else "cấu hình thiếu khối tldr_gate → cổng Chốt TẮT, file mới thiếu Chốt vẫn qua",
            write_event(str(root / rel_new), NO_TLDR),
            name == "on",
            must_contain=("W17",) if name == "on" else (),
            root=root,
        )

    print("[report-lint-gate] tự kiểm cổng hình thức báo cáo")
    for ok, label, detail in results:
        print(f"  {'PASS' if ok else 'FAIL'}  {label} {detail}".rstrip())
    passed = sum(1 for ok, _, _ in results if ok)
    print(f"\n{passed}/{len(results)} ca pass")
    shutil.rmtree(tmp, ignore_errors=True)
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
