"""Bí danh tương thích: lõi đã dời sang scripts/autopilot_core/ (dùng chung với UAC Autopilot).

`from asa_autopilot.core import ledger` / `import asa_autopilot.core.ledger` vẫn chạy và trỏ ĐÚNG module của
autopilot_core (cùng một đối tượng module — không có bản sao thứ hai). Mã mới nhập thẳng `autopilot_core`.
"""
from __future__ import annotations

import importlib
import sys
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

_MODULES = ("activation", "clock", "commands", "kill", "ledger", "runner")
for _name in _MODULES:
    _mod = importlib.import_module(f"autopilot_core.{_name}")
    sys.modules[f"{__name__}.{_name}"] = _mod
    globals()[_name] = _mod
del _name, _mod
