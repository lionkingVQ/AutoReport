"""Selftest nhóm `stress3` — nửa sau (E12–E22) của stress test UAC Autopilot trong `selftest_stress2.py` (tách để
mỗi nhóm < 60 giây). Chạy riêng: python scripts/uac_autopilot/_selftests/selftest_stress2.py --only E12,E13
"""
from __future__ import annotations

import sys
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot._selftests import selftest_stress2 as S2  # noqa: E402


def run(tmp: Path) -> T.SelftestResult:
    return S2.run(tmp, area="stress3")
