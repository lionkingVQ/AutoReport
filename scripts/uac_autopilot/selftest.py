"""selftest — gom selftest mọi nhóm module (offline, client Google giả, sản phẩm giả ZZ). Chủ: integrator
(khung gom do kiến trúc dựng sẵn để các nhóm chạy được bộ của mình ngay).

    python scripts/uac_autopilot/selftest.py                 # mọi nhóm
    python scripts/uac_autopilot/selftest.py --area guards   # một nhóm
    python scripts/uac_autopilot/selftest.py --json
    python scripts/uac_autopilot/selftest.py --strict-time   # nhóm quá trần thời gian cũng tính ĐỎ

Mỗi nhóm: `_selftests/selftest_<area>.py` có `run(tmp) -> (passed, total, failures)`; thư mục tạm riêng từng
nhóm; nhóm chưa làm (NotImplementedError) = trượt. Mã thoát 0 khi mọi phép đạt.
Trần BUDGET_S giây mỗi nhóm (hợp đồng P0b) là MỤC TIÊU cho người viết phép thử: đồng hồ tường tuỳ máy và tải
nên quá trần chỉ CẢNH BÁO (vẫn in "QUÁ 60 s", JSON vẫn có cờ `slow`); chỉ `--strict-time` mới tính là ĐỎ.
File chạy trực tiếp: KHÔNG `from __future__`, khối BOOTSTRAP đứng trước mọi import.
"""
import os as _os, sys as _sys  # BOOTSTRAP — gỡ thư mục gói khỏi sys.path (types.py trùng tên module chuẩn)
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_sys.path[:] = [p for p in _sys.path
                if _os.path.normcase(_os.path.abspath(p or _os.curdir)) != _os.path.normcase(_HERE)]
_SCRIPTS = _os.path.dirname(_HERE)
if _SCRIPTS not in _sys.path:
    _sys.path.insert(0, _SCRIPTS)

import argparse  # noqa: E402
import importlib  # noqa: E402
import json  # noqa: E402
import shutil  # noqa: E402
import sys  # noqa: E402
import tempfile  # noqa: E402
from pathlib import Path  # noqa: E402

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot._selftests import AREAS as MODULE_AREAS, run_area  # noqa: E402

# Nhóm module (contract) + e2e của integrator (trọn một ngày trên ZZ: SHADOW → kích hoạt giả → ghi qua client giả →
# hoàn → đọc lại lệch → DUNG; "mượn số"; quét chữ product-agnostic).
AREAS = tuple(MODULE_AREAS) + ("e2e",)
BUDGET_S = 60.0   # hợp đồng P0b (_selftests/__init__.py): mỗi nhóm < 60 giây — mục tiêu, không phải phép đúng/sai


def verdict(res: dict[str, dict], *, strict_time: bool = False) -> bool:
    """XANH khi mọi nhóm đạt đủ phép (total > 0). Quá trần thời gian chỉ tính ĐỎ khi `strict_time`."""
    return all(r["passed"] == r["total"] and r["total"] > 0 and not (strict_time and r.get("slow"))
               for r in res.values())


def run(areas: list[str], *, keep: bool = False, verbose: bool = False) -> dict[str, dict]:
    base = Path(tempfile.mkdtemp(prefix="uac_selftest_"))
    out: dict[str, dict] = {}
    try:
        for area in areas:
            try:
                mod = importlib.import_module(f"uac_autopilot._selftests.selftest_{area}")
                fn = getattr(mod, "run")
            except Exception as e:  # noqa: BLE001
                res, secs = T.SelftestResult(0, 1, [f"[{area}] không nạp được bộ tự kiểm: {type(e).__name__}: {e}"]), 0.0
            else:
                res, secs = run_area(area, fn, base / area)
            out[area] = {"passed": res.passed, "total": res.total, "failures": res.failures,
                         "seconds": round(secs, 2), "slow": secs > BUDGET_S}
            if verbose or res.failures:
                for f in res.failures:
                    print(f"  ✗ {f}")
            print(f"{area:<16} {res.passed:>4}/{res.total:<4} {'ĐẠT' if res.passed == res.total and res.total else 'TRƯỢT'}"
                  f"  ({secs:.1f} s{f', QUÁ {BUDGET_S:g} s' if secs > BUDGET_S else ''})")
    finally:
        if not keep:
            shutil.rmtree(base, ignore_errors=True)
    return out


def main(argv: "list[str] | None" = None) -> int:   # chuỗi: Python 3.9 (Mac Command Line Tools) đọc được
    # D5: đánh dấu "đang ở trong selftest" — run._dispatch bên trong không lồng thêm lượt tự kiểm engine (SELFCHECK_ENV)
    import os
    os.environ["UAC_AUTOPILOT_SELFCHECK_CHILD"] = "1"
    os.environ["AUTOPILOT_NL_NO_CLAUDE"] = "1"     # lưới an toàn: selftest không bao giờ gọi `claude` thật (nl_intent)
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Selftest UAC Autopilot")
    ap.add_argument("--area", action="append", choices=AREAS, help="Chỉ chạy nhóm này (lặp được)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--keep", action="store_true", help="Giữ thư mục tạm để soi")
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--strict-time", action="store_true",
                    help=f"Nhóm chạy quá {BUDGET_S:g} s cũng tính là ĐỎ (dùng khi thêm phép thử, trên máy không tải)")
    a = ap.parse_args(argv)
    res = run(a.area or list(AREAS), keep=a.keep, verbose=a.verbose)
    ok = verdict(res, strict_time=a.strict_time)
    slow = [k for k, r in res.items() if r["slow"]]
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    tp, tt = sum(r["passed"] for r in res.values()), sum(r["total"] for r in res.values())
    if slow:
        print(f"CẢNH BÁO: {len(slow)} nhóm quá {BUDGET_S:g} s ({', '.join(slow)}) — "
              + ("--strict-time: tính là ĐỎ" if a.strict_time
                 else "không tính vào kết quả (thời gian tuỳ máy và tải); thêm phép thử thì tách nhóm"))
    print(f"TỔNG: {tp}/{tt} phép đạt — {'XANH' if ok else 'ĐỎ'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
