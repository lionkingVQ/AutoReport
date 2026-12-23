#!/usr/bin/env python3
"""Test cho scripts/policy_guard.py — chạy offline, KHÔNG cần session/credential nào.

Bơm event PreToolUse tổng hợp qua stdin, đọc quyết định trả về. Bao gồm:
  - R4 (mới): lệnh pull phải đi qua Extractor
  - R1–R3 (cũ): bảo đảm nhánh `file_path` KHÔNG đổi hành vi sau khi thêm nhánh `command`

Chạy: python scripts/test_policy_guard.py
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

REPO = Path(__file__).resolve().parents[1]
GUARD = REPO / "scripts" / "policy_guard.py"


def write_transcript(tmp: Path, name: str, entries: list[dict]) -> str:
    path = tmp / name
    with path.open("w", encoding="utf-8") as fh:
        for entry in entries:
            fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return str(path)


def user_msg(text: str) -> dict:
    return {"message": {"role": "user", "content": [{"type": "text", "text": text}]}}


def tool_call(name: str, tool_input: dict) -> dict:
    return {
        "message": {
            "role": "assistant",
            "content": [{"type": "tool_use", "name": name, "input": tool_input}],
        }
    }


def run(event: dict) -> dict | None:
    proc = subprocess.run(
        [sys.executable, str(GUARD)],
        input=json.dumps(event, ensure_ascii=False),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        cwd=str(REPO),
    )
    assert proc.returncode == 0, f"guard phải luôn exit 0 (fail-open), got {proc.returncode}: {proc.stderr}"
    out = (proc.stdout or "").strip()
    if not out:
        return None
    return json.loads(out)


def bash_event(command: str, transcript: str) -> dict:
    return {
        "hook_event_name": "PreToolUse",
        "tool_name": "Bash",
        "tool_input": {"command": command},
        "transcript_path": transcript,
    }


sys.path.insert(0, str(Path(__file__).resolve().parent))
from hook_gate import ask_mode  # noqa: E402


def gate_fired(out) -> bool:
    """Cổng có bắt hay không — độc lập với chế độ hỏi (config/hook_gates.json).

    ask_mode=ask phát permissionDecision; ask_mode=auto_allow chỉ bơm additionalContext.
    Test phải soi HÀNH VI PHÁT HIỆN, không soi cách trình bày — đổi công tắc không được
    làm bộ test đỏ.
    """
    if not out:
        return False
    hso = out.get("hookSpecificOutput") or {}
    return hso.get("permissionDecision") == "ask" or bool(hso.get("additionalContext"))


def gate_reason(out) -> str:
    hso = (out or {}).get("hookSpecificOutput") or {}
    return hso.get("permissionDecisionReason") or hso.get("additionalContext") or ""


def main() -> int:
    results: list[tuple[bool, str]] = []

    def check(name: str, ok: bool, detail: str = "") -> None:
        results.append((ok, f"{name}{(' — ' + detail) if detail and not ok else ''}"))

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)

        plain = write_transcript(tmp, "plain.jsonl", [user_msg("điền sheet tháng 7 giúp anh")])
        with_extractor = write_transcript(
            tmp,
            "extractor.jsonl",
            [user_msg("kéo BusMetrics tháng 7"), tool_call("Skill", {"skill": "extractor", "args": "busmetrics 2026-07"})],
        )
        agent_transcript = write_transcript(
            tmp,
            "agent.jsonl",
            [user_msg("Bạn là agent source-extractor. Kéo nguồn busmetrics cho 2026-07.")],
        )

        # ── R4 ────────────────────────────────────────────────────────────────
        out = run(bash_event("python scripts/powerbi_pull.py --pull --month 2026-07", plain))
        asked = gate_fired(out)
        names_route = asked and "Extractor" in gate_reason(out)
        check("R4 bắt khi pull mà chưa qua Extractor", asked and names_route, f"out={out}")
        check("R4 không hiện hộp thoại khi ask_mode=auto_allow",
              ask_mode("policy_guard") == "ask"
              or "permissionDecision" not in (out or {}).get("hookSpecificOutput", {}),
              f"out={out}")

        out = run(bash_event("python scripts/powerbi_pull.py --pull --month 2026-07", with_extractor))
        check("R4 cho qua khi phiên đã gọi Skill(extractor)", out is None, f"out={out}")

        out = run(bash_event("python scripts/powerbi_pull.py --pull --month 2026-07", agent_transcript))
        check("R4 cho qua trong agent source-extractor (không tự chặn fan-out)", out is None, f"out={out}")

        out = run(bash_event("python scripts/powerbi_me_totals.py --months 2026-07 --dry-run", plain))
        check("R4 cho qua khi --dry-run", out is None, f"out={out}")

        out = run(bash_event("python scripts/refresh_data.py --check", plain))
        check("R4 cho qua refresh_data.py --check", out is None, f"out={out}")

        out = run(bash_event("python scripts/refresh_data.py", plain))
        check("R4 cho qua refresh_data.py (cổng chuẩn)", out is None, f"out={out}")

        out = run(bash_event("python scripts/filter_data.py paid_ads 2026-07", plain))
        check("R4 không đụng lệnh slice (filter_data)", out is None, f"out={out}")

        out = run(bash_event("python scripts/asa_pull.py --campaign-daily --start 2026-07-01 --end 2026-07-31", plain))
        check("R4 phủ puller khác (asa_pull)", bool(out), f"out={out}")

        out = run(bash_event("python scripts/extract_bm_period.py --market ID --period 2026-07", plain))
        check("R4 không bắt nhầm 'extract' của extract_bm_period", out is None, f"out={out}")

        # ── R1–R3 regression (nhánh file_path phải y như trước) ───────────────
        big = None
        for candidate in (REPO / "Raw Data" / "Business Metrics").rglob("*.csv"):
            try:
                if candidate.stat().st_size >= 50 * 1024:
                    big = candidate
                    break
            except OSError:
                continue
        if big is None:
            check("R1 (bỏ qua — không tìm thấy CSV ≥50KB để dựng ca)", True)
        else:
            out = run({
                "hook_event_name": "PreToolUse",
                "tool_name": "Read",
                "tool_input": {"file_path": str(big)},
                "transcript_path": plain,
            })
            check("R1 vẫn hỏi khi Read file Raw Data lớn chưa qua filter_data", bool(out), f"out={out}")

            filtered = write_transcript(
                tmp,
                "filtered.jsonl",
                [user_msg("phân tích"), tool_call("Bash", {"command": "python scripts/filter_data.py paid_ads 2026-07"})],
            )
            out = run({
                "hook_event_name": "PreToolUse",
                "tool_name": "Read",
                "tool_input": {"file_path": str(big)},
                "transcript_path": filtered,
            })
            check("R1 cho qua sau khi đã chạy filter_data", out is None, f"out={out}")

        # ── R1b: cùng luật, đường vào là SHELL ────────────────────────────────
        # R1 chỉ soi tool `Read`; đọc cả bảng bằng một dòng python qua Bash đi lọt hoàn toàn,
        # mà đó mới là đường hay dùng khi cần cả file.
        raw_read = ("python -c \"import pandas as pd; "
                    "d=pd.read_csv('Raw Data/UA/Paid Ads/x.csv')\"")
        out = run(bash_event(raw_read, plain))
        check("R1b hỏi khi đọc thẳng Raw Data bằng shell/python", bool(out), f"out={out}")

        out = run(bash_event("python scripts/filter_data.py paid_ads 2026-07 --market JP", plain))
        check("R1b KHÔNG hỏi bộ lát chuẩn", out is None, f"out={out}")

        out = run(bash_event("wc -l 'Raw Data/UA/Paid Ads/x.csv'", plain))
        check("R1b KHÔNG hỏi lệnh đếm dòng / xem đầu file", out is None, f"out={out}")

        filtered_sh = write_transcript(
            tmp, "filtered_sh.jsonl",
            [user_msg("phân tích"),
             tool_call("Bash", {"command": "python scripts/extract_bm_period.py --product MA --period 2026-07"})],
        )
        out = run(bash_event(raw_read, filtered_sh))
        check("R1b cho qua sau khi đã chạy bộ lát trong phiên", out is None, f"out={out}")

        out = run({
            "hook_event_name": "PreToolUse",
            "tool_name": "Write",
            "tool_input": {"file_path": str(REPO / "Reports" / "Business" / "zz_test_khong_ton_tai.md")},
            "transcript_path": plain,
        })
        check("R2/R3 vẫn hỏi khi tạo report mới thiếu identity + duplicate check", bool(out), f"out={out}")

        # ── R5: quét công cụ repo trước khi bóc nội dung nền tảng ─────────────
        def fetch_event(url, transcript):
            return {"hook_event_name": "PreToolUse", "tool_name": "WebFetch",
                    "tool_input": {"url": url, "prompt": "x"},
                    "transcript_path": str(transcript)}

        sweep = tmp / "sweep.jsonl"
        sweep.write_text(json.dumps({"message": {"content": [
            {"type": "tool_use", "name": "Glob", "input": {"pattern": "scripts/*social*"}}]}}) + "\n",
            encoding="utf-8")

        out = run(fetch_event("https://www.instagram.com/chartosaur/", plain))
        check("R5 hỏi khi WebFetch nền tảng social mà chưa quét scripts/", bool(out), f"out={out}")

        out = run(fetch_event("https://www.instagram.com/chartosaur/", sweep))
        check("R5 cho qua sau khi đã quét công cụ trong repo", out is None, f"out={out}")

        out = run(fetch_event("https://www.chartosaur.com/blog", plain))
        check("R5 không đụng WebFetch trang web thường", out is None, f"out={out}")

        # Fail-open
        out = run({"hook_event_name": "PreToolUse", "tool_name": "Bash",
                   "tool_input": {"command": "python scripts/powerbi_pull.py --pull"}})
        check("Fail-open khi thiếu transcript_path", out is None, f"out={out}")

    passed = sum(1 for ok, _ in results if ok)
    for ok, label in results:
        print(f"  {'PASS' if ok else 'FAIL'}  {label}")
    print(f"\n{passed}/{len(results)} ca pass")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
