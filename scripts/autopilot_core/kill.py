"""kill — công tắc dừng sản phẩm (network-agnostic, không import gì riêng ASA).

Ba nguồn, một nguồn bật là dừng:
1. policy["global"]["kill_switch"] (dừng toàn bộ);
2. sổ: state.killed (dòng KILL chưa có RESUME sau, hoặc UNKNOWN / READBACK_MISMATCH);
3. file dừng khẩn `kill_file` (run.py kill tạo, không cần khoá, không cần sổ).
Đọc lỗi = coi như đang dừng.
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def is_killed(*, policy: dict | None, state: Any, kill_file: Path | None) -> tuple[bool, str]:
    reasons: list[str] = []
    if not isinstance(policy, dict) or not isinstance(policy.get("global"), dict):
        reasons.append("policy thiếu khối global — coi như đang dừng")
    elif policy["global"].get("kill_switch"):
        reasons.append("policy.global.kill_switch đang bật")
    if state is None:
        reasons.append("không đọc được sổ — coi như đang dừng")
    elif getattr(state, "killed", False):
        reasons.append(f"sổ ghi dừng: {getattr(state, 'kill_reason', '') or 'không rõ lý do'}")
    if kill_file is not None:
        try:
            if Path(kill_file).exists():
                note = ""
                try:
                    note = Path(kill_file).read_text(encoding="utf-8").strip().splitlines()[0][:200]
                except Exception:  # noqa: BLE001
                    pass
                reasons.append(f"có file dừng khẩn {Path(kill_file).name}" + (f" ({note})" if note else ""))
        except OSError as e:
            reasons.append(f"không kiểm được file dừng khẩn: {e}")
    return (bool(reasons), "; ".join(reasons))


def touch_kill_file(kill_file: Path, reason: str, *, now: datetime | None = None) -> Path:
    """Tạo file dừng khẩn (ghi lý do + giờ). Không cần khoá, không đụng sổ."""
    p = Path(kill_file)
    p.parent.mkdir(parents=True, exist_ok=True)
    t = (now or datetime.now(timezone.utc)).astimezone(timezone.utc).isoformat(timespec="seconds")
    p.write_text(f"{reason or 'dừng khẩn'} @ {t}\n", encoding="utf-8")
    return p


def clear_kill_file(kill_file: Path) -> bool:
    """Gỡ file dừng khẩn (dùng khi TIEPTUC hợp lệ). Trả True nếu đã gỡ."""
    p = Path(kill_file)
    if p.exists():
        p.unlink()
        return True
    return False
