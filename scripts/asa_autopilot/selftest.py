"""selftest — gom selftest mọi nhóm của ASA Autopilot (offline, client ASA giả, sản phẩm giả ZZ).

    python scripts/asa_autopilot/selftest.py                # mọi nhóm
    python scripts/asa_autopilot/selftest.py --area guards  # một nhóm
    python scripts/asa_autopilot/selftest.py --json
Mã thoát 0 khi mọi phép đạt."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
import tempfile
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))
if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:
            pass

from asa_autopilot._selftests import AREAS, run_area  # noqa: E402


def run(areas: list[str]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    base = Path(tempfile.mkdtemp(prefix="asa_selftest_"))
    try:
        for area in areas:
            tmp = base / area
            tmp.mkdir(parents=True, exist_ok=True)
            p, t, f = run_area(area, tmp)
            out[area] = {"passed": p, "total": t, "failures": f}
    finally:
        shutil.rmtree(base, ignore_errors=True)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--area", choices=AREAS, action="append")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    import os
    os.environ["AUTOPILOT_NL_NO_CLAUDE"] = "1"     # lưới an toàn: selftest không bao giờ gọi `claude` thật (nl_intent)
    res = run(a.area or list(AREAS))
    ok = all(r["passed"] == r["total"] and r["total"] > 0 for r in res.values())
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        for area, r in res.items():
            mark = "OK " if r["passed"] == r["total"] and r["total"] else "ĐỎ"
            print(f"[{mark}] {area}: {r['passed']}/{r['total']}")
        tp = sum(r["passed"] for r in res.values()); tt = sum(r["total"] for r in res.values())
        print(f"TỔNG: {tp}/{tt} — {'XANH' if ok else 'ĐỎ'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
