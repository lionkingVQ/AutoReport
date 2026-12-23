#!/usr/bin/env python3
"""Cổng chặn ĐĂNG báo cáo tuần UA khi bản đó chưa qua cổng kiểm cấu trúc.

VÌ SAO CẦN. Bộ dựng tự chạy cổng kiểm sau mỗi lượt dựng, nhưng cổng đỏ thì file HTML
vẫn nằm nguyên trong thư mục tuần — không có gì ngăn nó được đăng lên hay gửi đi. Và
không hook nào của repo phủ file `.html` trong thư mục báo cáo (`report_lint`
không nhận `.html`).

Cổng này chạy PreToolUse cho `Artifact` (đăng lên) và `Write` (ghi đè thủ công) và
CHẶN khi bản định đăng chưa có dấu niêm phong `gate.json` khớp mã băm của chính file
đó. Dấu niêm phong do `scripts/ua_weekly/run.py` ghi, chỉ khi cả ba tầng cổng đạt.

Bốn tình huống bị chặn:
  1. chưa có `gate.json`  → chưa từng qua cổng, hoặc cổng đỏ (có `GATE-FAILED.md`)
  2. `gate.json` ghi verdict khác "pass"
  3. mã băm trong `gate.json` KHÁC mã băm file hiện tại → file bị sửa tay sau khi kiểm
  4. có `GATE-FAILED.md` nằm cạnh → lần kiểm gần nhất chưa đạt

Cho qua: mọi thứ không phải `weekly-ua-report.html`.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path

TARGET = "weekly-ua-report.html"
STAMP = "gate.json"
FAILED = "GATE-FAILED.md"

# Lý do chặn viết bằng tiếng Việt có dấu; stdout mặc định của Windows là cp1252 nên
# in ra sẽ ném lỗi mã hoá, và cổng lặng lẽ cho qua đúng lúc lẽ ra phải chặn.
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def _out(decision: str, reason: str) -> None:
    """Giao thức hook: in JSON quyết định rồi thoát 0."""
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decision,
        "permissionDecisionReason": reason,
    }}, ensure_ascii=False))
    sys.exit(0)


def _sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        while True:
            b = fh.read(1 << 20)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def _candidates(tool: str, ti: dict) -> list:
    """Đường dẫn nào trong lệnh này là bản báo cáo tuần."""
    out = []
    for key in ("file_path", "path", "html", "url"):
        v = ti.get(key)
        if isinstance(v, str) and v.strip().lower().endswith(TARGET):
            out.append(v.strip())
    return out


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0
    tool = payload.get("tool_name") or ""
    ti = payload.get("tool_input") or {}
    if tool not in ("Artifact", "Write", "Edit"):
        return 0

    hits = _candidates(tool, ti)
    if not hits:
        return 0

    for raw in hits:
        p = Path(raw)
        if not p.is_absolute():
            root = os.environ.get("CLAUDE_PROJECT_DIR") or "."
            p = Path(root) / p
        wk = p.parent
        week = wk.name

        if tool in ("Write", "Edit"):
            _out("deny",
                 f"Không ghi tay vào bản báo cáo tuần UA ({week}). File này do bộ dựng "
                 f"sinh ra: sửa nội dung tuần trong `week-notes.json` rồi chạy "
                 f"`python scripts/ua_weekly/run.py --week {week}`. Sửa tay là bản in "
                 f"tuần sau khác bản tuần này mà không ai biết vì sao.")

        if not p.exists():
            _out("deny", f"Chưa có bản dựng cho tuần {week} — chạy "
                         f"`python scripts/ua_weekly/run.py --week {week}` trước.")
        if (wk / FAILED).exists():
            head = (wk / FAILED).read_text(encoding="utf-8").splitlines()
            n = next((x for x in head if x.startswith("## ")), "")
            _out("deny", f"Bản tuần {week} CHƯA ĐẠT cổng kiểm cấu trúc ({n.lstrip('# ')}). "
                         f"Xem `{(wk / FAILED).name}`, sửa rồi dựng lại. Không đăng bản chưa đạt.")
        st = wk / STAMP
        if not st.exists():
            _out("deny", f"Bản tuần {week} chưa có dấu niêm phong `{STAMP}` — nghĩa là chưa "
                         f"qua cổng kiểm. Chạy `python scripts/ua_weekly/run.py --week {week}`.")
        try:
            rec = json.loads(st.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            _out("deny", f"Dấu niêm phong của tuần {week} không đọc được — dựng lại để "
                         f"cổng kiểm ghi lại.")
        if rec.get("verdict") != "pass":
            _out("deny", f"Dấu niêm phong tuần {week} ghi verdict = {rec.get('verdict')!r}, "
                         f"không phải 'pass'.")
        want, got = rec.get("html_sha256"), _sha256(p)
        if want and want != got:
            _out("deny", f"Bản tuần {week} đã bị sửa SAU khi qua cổng kiểm "
                         f"(mã băm {got[:12]} ≠ {want[:12]} trong dấu niêm phong). "
                         f"Dựng lại rồi đăng: `python scripts/ua_weekly/run.py --week {week}`.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        # Cổng lỗi thì KHÔNG chặn việc của người dùng — im lặng cho qua.
        sys.exit(0)
