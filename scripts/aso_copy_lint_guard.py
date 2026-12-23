#!/usr/bin/env python3
"""Claude Code PreToolUse hook for ASO copy lint before store writes.

Fail-open by design: malformed hook input, runtime errors, missing content file,
or linter failures all exit 0 without blocking. Real decisions are returned via
hookSpecificOutput with permissionDecision=ask.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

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


SCRIPT_DIR = Path(__file__).resolve().parent
CONTENT_FILE = SCRIPT_DIR / "aso_copy_content.json"

SCRIPT_PATTERNS = {
    "asc_non_en": re.compile(r"(?:^|[\s\"'])\.?[\\/]*(?:scripts[\\/])?asc_push_aso_metadata\.mjs\b", re.IGNORECASE),
    "asc_en": re.compile(r"(?:^|[\s\"'])\.?[\\/]*(?:scripts[\\/])?asc_push_aso_metadata_en\.mjs\b", re.IGNORECASE),
    "play": re.compile(r"(?:^|[\s\"'])\.?[\\/]*(?:scripts[\\/])?play_push_store_listing\.mjs\b", re.IGNORECASE),
}

DRY_RUN_RE = re.compile(r"--dry[-_]run\b", re.IGNORECASE)
NODE_CHECK_RE = re.compile(r"\bnode(?:\.exe)?\s+--check\b", re.IGNORECASE)
HELP_RE = re.compile(r"(?:^|\s)(?:--help|-h)(?:\s|$)", re.IGNORECASE)
AUDIT_ONLY_RE = re.compile(r"--audit-only\b", re.IGNORECASE)
PLAY_WRITE_MODE_RE = re.compile(r"--mode(?:=|\s+)(?:push|commit)\b", re.IGNORECASE)
PLAY_READ_MODE_RE = re.compile(r"--mode(?:=|\s+)(?:audit|verify|lengthcheck)\b", re.IGNORECASE)

CHECK_LABELS = {
    "monetization_inline_tag": "monetization-tag inline",
    "cta_cliche_universal": "CTA cliché universal",
    "redundant_counter_candidate": "số đếm/mạo từ candidate",
    "restate_candidate": "restate candidate",
}


def command_targets_write(command: str) -> bool:
    if DRY_RUN_RE.search(command) or NODE_CHECK_RE.search(command) or HELP_RE.search(command):
        return False

    if SCRIPT_PATTERNS["asc_non_en"].search(command):
        return True

    if SCRIPT_PATTERNS["asc_en"].search(command):
        return not AUDIT_ONLY_RE.search(command)

    if SCRIPT_PATTERNS["play"].search(command):
        if PLAY_READ_MODE_RE.search(command):
            return False
        return bool(PLAY_WRITE_MODE_RE.search(command))

    return False


def load_lint_report() -> dict[str, Any] | None:
    if not CONTENT_FILE.exists():
        return None

    sys.path.insert(0, str(SCRIPT_DIR))
    import aso_copy_lint  # type: ignore

    content = aso_copy_lint.load_content(CONTENT_FILE)
    return aso_copy_lint.lint_content(content)


def summarize_warnings(report: dict[str, Any]) -> str:
    parts: list[str] = []
    for check in report.get("checks", []):
        warnings = check.get("warnings") or []
        if warnings:
            label = CHECK_LABELS.get(check.get("id"), str(check.get("id")))
            high = sum(1 for item in warnings if item.get("severity") == "WARN_HIGH")
            suffix = f", {high} high" if high else ""
            parts.append(f"{label}: {len(warnings)}{suffix}")
    return "; ".join(parts) if parts else "(none)"


def ask(reason: str) -> None:
    print(json.dumps(gate_payload(reason, gate="aso_copy_lint_guard"), ensure_ascii=False))


def main() -> int:
    try:
        raw = sys.stdin.read()
        event = json.loads(raw) if raw.strip() else {}
        if not isinstance(event, dict):
            return 0

        if event.get("tool_name") not in {"Bash", "PowerShell"}:
            return 0

        tool_input = event.get("tool_input") or {}
        if not isinstance(tool_input, dict):
            return 0

        command = tool_input.get("command")
        if not isinstance(command, str) or not command_targets_write(command):
            return 0

        report = load_lint_report()
        if not report or report.get("summary", {}).get("warning_count", 0) <= 0:
            return 0

        warning_count = report["summary"]["warning_count"]
        reason = (
            f"ASO copy lint phát hiện {warning_count} WARN trước lệnh ghi store. "
            f"Tóm tắt: {summarize_warnings(report)}. "
            "Chạy `python scripts/aso_copy_lint.py --content-file scripts/aso_copy_content.json` "
            "để xem trích dẫn đầy đủ trước khi duyệt."
        )
        ask(reason)
        return 0
    except Exception:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
