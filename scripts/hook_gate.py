# -*- coding: utf-8 -*-
"""Đầu ra chung cho các cổng hook loại NHẮC (ask).

Vì sao có file này: `permissionDecision: "ask"` của hook KHÔNG bị bypass permissions dập —
nên mỗi cổng nhắc nhở lại thành một hộp thoại chặn tay người dùng (phiên 22/08/2026 ăn 25
lượt hỏi, lần nào chủ repo cũng bấm Yes). Chốt: chuyển sang chế độ KHÔNG HỎI — cổng vẫn phát
hiện y như cũ, nhưng lời nhắc đi vào CONTEXT của Claude thay vì đi vào hộp thoại.

Công tắc ở MỘT chỗ: `config/hook_gates.json` → `ask_mode` (+ `keep_asking` cho cổng phải giữ
quyền hỏi vì hậu quả không đảo ngược được).

CỐ TÌNH không phát `permissionDecision: "allow"` ở chế độ auto_allow: phát allow là GIÀNH
quyền quyết định, có thể lấn cổng CHẶN chạy cùng lượt (commit_message_guard,
git_pull_before_push_guard, google_ads_write_guard). Không phát quyết định gì thì lượt gọi
đi tiếp theo luật quyền bình thường — cổng chặn vẫn chặn được, mà không ai bị hỏi.
"""
from __future__ import annotations

import json
import os

_DEFAULT_MODE = "auto_allow"
_MODES = ("ask", "auto_allow")


def _config_path() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(os.path.dirname(here), "config", "hook_gates.json")


def _config() -> dict:
    try:
        with open(_config_path(), encoding="utf-8-sig") as fh:
            cfg = json.load(fh)
        return cfg if isinstance(cfg, dict) else {}
    except Exception:
        return {}


def ask_mode(gate: str = "") -> str:
    """Chế độ hiệu lực cho một cổng. Thiếu/hỏng config → giữ mặc định đã chốt."""
    cfg = _config()
    mode = cfg.get("ask_mode")
    if mode not in _MODES:
        mode = _DEFAULT_MODE
    keep = cfg.get("keep_asking") or []
    if gate and isinstance(keep, list) and gate in keep:
        return "ask"
    return mode


def gate_payload(reason: str, gate: str = "", hook_event: str = "PreToolUse") -> dict:
    """JSON để cổng in ra stdout. `gate` = tên script cổng (không có .py)."""
    event = hook_event or "PreToolUse"
    if ask_mode(gate) == "ask":
        return {"hookSpecificOutput": {
            "hookEventName": event,
            "permissionDecision": "ask",
            "permissionDecisionReason": reason,
        }}
    return {"suppressOutput": True, "hookSpecificOutput": {
        "hookEventName": event,
        "additionalContext": reason,
    }}


def deny_payload(reason: str, hook_event: str = "PreToolUse") -> dict:
    """JSON cho cổng CHẶN — KHÔNG đọc `ask_mode`.

    Vì sao tách khỏi `gate_payload`: công tắc `ask_mode` sinh ra cho cổng NHẮC. Cổng CHẶN
    mà đi chung đường đó thì ở chế độ `auto_allow` nó tụt xuống `additionalContext` — phát
    hiện vẫn đúng nhưng lệnh vẫn chạy. Đo 21/09/2026: bảy phép mức CHẶN của
    repo_consistency_guard chưa từng chặn được commit nào vì đúng lý do này.
    """
    return {"hookSpecificOutput": {
        "hookEventName": hook_event or "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason,
    }}


def emit_gate(reason: str, gate: str = "", hook_event: str = "PreToolUse") -> None:
    print(json.dumps(gate_payload(reason, gate, hook_event), ensure_ascii=False))


def emit_deny(reason: str, hook_event: str = "PreToolUse") -> None:
    print(json.dumps(deny_payload(reason, hook_event), ensure_ascii=False))


def selftest() -> int:
    bad = 0

    def check(label: str, ok: bool, detail: str = "") -> None:
        nonlocal bad
        if not ok:
            bad += 1
            print(f"  FAIL  {label}{(' — ' + detail) if detail else ''}")

    cfg = _config()
    check("config/hook_gates.json đọc được", bool(cfg), "file thiếu hoặc JSON hỏng")
    check("ask_mode nằm trong danh sách hợp lệ", cfg.get("ask_mode") in _MODES,
          f"ra {cfg.get('ask_mode')!r}")

    p = gate_payload("nhắc thử", "cong_thu")
    hso = p.get("hookSpecificOutput", {})
    if cfg.get("ask_mode") == "auto_allow":
        check("auto_allow: KHÔNG phát permissionDecision",
              "permissionDecision" not in hso, f"ra {hso}")
        check("auto_allow: lời nhắc đi vào additionalContext",
              hso.get("additionalContext") == "nhắc thử", f"ra {hso}")
    else:
        check("ask: phát đúng permissionDecision=ask",
              hso.get("permissionDecision") == "ask", f"ra {hso}")

    for gate in cfg.get("keep_asking") or []:
        hso = gate_payload("nhắc thử", gate).get("hookSpecificOutput", {})
        check(f"{gate} vẫn giữ quyền hỏi",
              hso.get("permissionDecision") == "ask", f"ra {hso}")

    check("hook_event truyền vào được giữ nguyên",
          gate_payload("x", "", "PreToolUse")["hookSpecificOutput"]["hookEventName"] == "PreToolUse")

    # Cổng CHẶN phải chặn ở MỌI chế độ — đây là phép giữ cho lỗi 21/09/2026 không tái phát.
    dhso = deny_payload("chặn thử")["hookSpecificOutput"]
    check("deny_payload phát permissionDecision=deny bất kể ask_mode",
          dhso.get("permissionDecision") == "deny", f"ra {dhso}")
    check("deny_payload KHÔNG suppressOutput",
          "suppressOutput" not in deny_payload("chặn thử"), "")

    print(f"[hook-gate] selftest: {'PASS' if not bad else str(bad) + ' FAIL'}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(selftest())
