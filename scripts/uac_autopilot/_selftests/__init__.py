"""Bộ tự kiểm theo nhóm module của UAC Autopilot.

Quy ước (hợp đồng P0b):
- Mỗi nhóm có MỘT file `_selftests/selftest_<area>.py` (tên khớp mẫu file test của
  google_ads_write_guard) với hàm `run(tmp: Path) -> types.SelftestResult` = (passed, total, failures).
- `tmp` là thư mục tạm riêng của nhóm (selftest.py cấp); mọi sản phẩm giả dựng trong đó bằng
  `fakes.fake_root(tmp / "...")`. Không ghi vào cây dữ liệu thật, không mạng (`fakes.no_network()`),
  mỗi nhóm < 60 giây — MỤC TIÊU cho người viết phép thử: `selftest.py` chỉ CẢNH BÁO khi quá (thời gian tuỳ máy
  và tải), `--strict-time` mới tính ĐỎ; nhóm vượt trần trên máy không tải thì tách nửa như stress2/stress3.
- Không gọi writer với cờ ghi thật từ file selftest: muốn thử đường ghi thì gọi hàm của executor
  với `fakes.FakeGoogleAdsClient` (executor tự dựng tham số cho writer).
- `selftest.py` gom mọi nhóm; nhóm chưa làm (NotImplementedError) tính là trượt kèm lý do.
"""
from __future__ import annotations

import os
import time
import traceback
from pathlib import Path
from typing import Any, Callable

from uac_autopilot import types as T

# D5: tiến trình nạp bộ tự kiểm là tiến trình THỬ — run._dispatch trong đó không chạy tự kiểm engine lồng nhau
os.environ.setdefault("UAC_AUTOPILOT_SELFCHECK_CHILD", "1")
# E2E-REAL-4: giờ task trong selftest KHÔNG phụ thuộc múi giờ máy chạy thử (taskreg đổi giờ sổ lịch sang giờ máy lúc
# cài) — các phép so giờ lịch / crontab bằng chữ dùng giờ đúng như sổ lịch (như selftest_two_machines).
try:
    from autopilot_core import taskreg as _TASKREG  # noqa: E402
    _TASKREG.TZ_DELTA_OVERRIDE = 0
except Exception:  # noqa: BLE001 — lõi không nạp được: nhóm phép nào cần sẽ tự báo lỗi
    pass

AREAS = ("contract", "config_ledger", "facts_stats", "quality", "decide", "guards", "approvals_exec",
         "report", "loops", "ops", "shared", "review", "stress", "stress2", "stress3",
         "kpi_unreachable", "product_core", "value_guard", "nl_email", "text_swap",
         # 82d3335c/2fa050b9 (LuongTD 11-12/11/2026 — người duyệt/Cc toàn cục, thư KICHHOAT, hộp thư an toàn,
         # GA4_RATIO tương quan)
         "people_mail", "activation_request", "mailbox_safety", "ga4_ratio",
         # SPEC v3 (LuongTD 11/11/2026 — đổi khung, ngân sách v3, test key content). U2 dựng khung + facts_tree;
         # struct_exec → U3, budget_v3 → U4, structure + testing → U5 (§H)
         "facts_tree", "struct_exec", "budget_v3", "structure", "testing",
         # nhiều máy (14/11/2026 — D4): bàn giao sổ giữa hai máy qua bản sao trên nhánh khoá chung
         "handover",
         # nhiều máy (14/11/2026 — D3/D5/D6/D7/D8): run.py giữ khoá, install/uninstall, năng lực ghi, tự kiểm engine
         "multimachine",
         # vòng phản biện nhiều máy (15/11/2026 — MUST-1/2/3, SAFETY-5/6/7, MAIL-ACTIVATION-1, E2E-REAL-3/7)
         "multimachine_fix",
         # tự kích hoạt bởi máy giữ khoá, không qua thư KICHHOAT (16/11/2026 — LuongTD)
         "auto_activation",
         # hộp thư bot trên máy chủ thư nội bộ (IMAP/SMTP) thay Gmail (16/11/2026)
         "imap_mailbox")


class Harness:
    """Bộ đếm phép thử: `h.check(tên, điều_kiện, chi_tiết)` → cuối cùng `h.result()`."""

    def __init__(self, area: str, verbose: bool = False):
        self.area = area
        self.verbose = verbose
        self.passed = 0
        self.total = 0
        self.failures: list[str] = []

    def check(self, name: str, ok: Any, detail: str = "") -> bool:
        self.total += 1
        if ok:
            self.passed += 1
        else:
            self.failures.append(f"[{self.area}] {name}" + (f" — {detail}" if detail else ""))
        if self.verbose:
            print(f"  {'✓' if ok else '✗'} [{self.area}] {name}" + (f" — {detail}" if detail and not ok else ""))
        return bool(ok)

    def raises(self, name: str, exc: type[BaseException] | tuple[type[BaseException], ...],
               fn: Callable[..., Any], *a: Any, **k: Any) -> bool:
        try:
            fn(*a, **k)
        except exc:
            return self.check(name, True)
        except Exception as e:  # noqa: BLE001
            return self.check(name, False, f"ném {type(e).__name__}: {e}")
        return self.check(name, False, "không ném lỗi")

    def guarded(self, name: str, fn: Callable[[], Any]) -> Any:
        """Chạy một khối; lỗi ngoài dự kiến thành một phép trượt thay vì làm sập cả nhóm."""
        try:
            return fn()
        except Exception as e:  # noqa: BLE001
            self.check(name, False, f"{type(e).__name__}: {e}")
            return None

    def result(self) -> T.SelftestResult:
        return T.SelftestResult(self.passed, self.total, list(self.failures))


def run_area(area: str, fn: Callable[[Path], T.SelftestResult], tmp: Path) -> tuple[T.SelftestResult, float]:
    """Chạy một nhóm, bắt mọi lỗi (kể cả NotImplementedError của stub) thành trượt. Trả (kết quả, giây)."""
    t0 = time.monotonic()
    try:
        res = fn(tmp)
        if not isinstance(res, tuple) or len(res) != 3:
            res = T.SelftestResult(0, 1, [f"[{area}] run() không trả (passed, total, failures)"])
        res = T.SelftestResult(*res)
    except NotImplementedError as e:
        res = T.SelftestResult(0, 1, [f"[{area}] chưa làm: {e}"])
    except Exception as e:  # noqa: BLE001
        tb = traceback.format_exc(limit=3)
        res = T.SelftestResult(0, 1, [f"[{area}] lỗi ngoài dự kiến {type(e).__name__}: {e}\n{tb}"])
    return res, time.monotonic() - t0
