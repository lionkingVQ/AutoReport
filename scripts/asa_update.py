#!/usr/bin/env python3
"""Apple Search Ads — WRITER DUY NHẤT (thư viện + CLI) của ASA Autopilot.

Đường GHI duy nhất được phép lên Apple Ads (Leader MKT cấp quyền ghi 05/11/2026, toàn quyền ASA Autopilot
06/11/2026). Mọi đường ghi khác bị `scripts/asa_write_guard.py` chặn. Executor của
`scripts/asa_autopilot/` gọi `write()`; người ra lệnh tay ở chính lượt đó dùng CLI `--manual-order`.

An toàn (HẰNG SỐ trong file này — cố ý không đọc config; đổi = sửa mã = đổi mã băm engine = KICHHOAT lại):
- Người có thẩm quyền cao nhất cấp quyền 11/11/2026 (SPEC v3): máy được TẠO camp / ad group / ad / keyword / negative và TẠM DỪNG /
  BẬT LẠI mọi thứ (kể cả negative); KHÔNG BAO GIỜ xoá — muốn "gỡ" thì tạm dừng để giữ lịch sử.
- Mặc định CHẠY THỬ (chỉ GET + kiểm trần). `--apply` đòi `--product` + `--reason` + đúng MỘT trong
  `--action-id AS-<MÃ>-<YYYYMMDD>-<nn>` (kèm giấy phép HMAC của runner) / `--manual-order <handle>`.
- CẤM: xoá (5 tầng: method ngoài GET/POST/PUT, cặp method + đường dẫn ngoài ENDPOINT_ALLOWLIST, đường xoá hàng
  loạt, khoá `deleted` trong body, trạng thái xoá) · tạo camp/ad group không ở PAUSED · đổi adamId / budget order /
  trường ngoài danh sách · negative trống hoặc không Exact · negative khớp brand nhà mình · từ khoá khớp brand app
  anh em (luật khớp dài nhất F1) · tiền tệ ≠ USD.
- Tạo camp: tên đúng MACHINE_CAMPAIGN_NAME_RE, tìm theo tên trước khi gửi (có rồi ⇒ ALREADY_APPLIED); trần số
  thực thể tạo 1/7/30 ngày = max(sổ writer, dòng STRUCT_CREATED trên sổ máy); camp test (`[TEST] ` ↔ `_test_id`)
  bắt buộc endTime, cam kết test ≤ 20% ngân sách tháng, ngân sách ngày ≤ 0,5 × Σ ngân sách ngày live cùng thị
  trường; camp test không tăng ngân sách, không bật lại sau khi đã tạm dừng (TEST_FROZEN). Mọi lệnh tăng ngân sách
  ngày: ≤ 2,0 × ngân sách thấp nhất 28 ngày (BUDGET_CUM_CAP).
- Nhiều máy (14/11/2026, D3): ghi thật CHỈ trên máy đang GIỮ khoá (ASA, MÃ) trong sổ khoá chung
  (scripts/autopilot_core/claims.py — đọc ref đã fetch, không mạng) — MỌI đường: executor lẫn lệnh tay
  `--manual-order`. Không giữ ⇒ NOT_CLAIM_HOLDER, không gửi gì (client giả `is_fake` không đụng Apple — bỏ qua).
- Chìa ghi theo org (D7, discover_write_key): `.secrets/asa-autopilot/asa-write-credentials-<orgId>.json` →
  `.secrets/asa-autopilot/asa-write-credentials.json` → `config/asa-write-*-credentials.json` có `orgId` = org của
  sản phẩm (chỉ đọc orgId; nhiều file khớp ⇒ không chọn, báo mơ hồ). Trước mọi đọc/ghi thực thể, chìa phải THẤY org
  của sản phẩm (GET /acls — có trong ENDPOINT_ALLOWLIST cả v5 lẫn v1) — không thấy ⇒ KEY_ORG_UNSEEN, không gửi gì.
  Vai trò của chìa trong org đọc từ /acls (roleNames): chỉ "Read Only" ⇒ engine coi là READ_ONLY_KEY (chỉ báo cáo).
  GET /me (chỉ đọc) lấy userId của chìa ghi → engine cache làm bot_user_ids (không ghi control).
- So-và-đặt: GET live trước; lệch `expect_before` → CAS_MISMATCH; live đã bằng đích → ALREADY_APPLIED.
- Trần: bước bid ≤ ±25%, CPA goal ≤ ±20%, ngân sách ngày ≤ ±50%; bid ≤ 1,0 × KPI CPI, CPA goal ≤ 1,2 × KPI
  (thiếu KPI ⇒ từ chối); độ lớn 0,02–50 × giá trị cũ; lệnh làm TĂNG chi đòi spend tháng dự phóng sau
  lệnh ≤ 1,5 × ngân sách tháng (thiếu số ⇒ từ chối).
- 429 / 5xx / mất kết nối: chờ Retry-After (≤ 15 phút) hoặc 5/30/120 giây; TRƯỚC khi gửi lại đọc live:
  đã bằng đích ⇒ ALREADY_APPLIED (không ghi đôi); khác giá trị trước ⇒ từ chối. Lệnh TẠO không gửi lại
  sau lỗi không rõ (chỉ gửi lại sau 429).
- Đọc lại sau 10 s và 60 s; vẫn lệch ⇒ READBACK_MISMATCH, KHÔNG ghi sửa.
- Mọi lượt (thử lẫn thật, kể cả bị từ chối) ghi một dòng JSONL vào
  `products/<MÃ>/Audited/asa-autopilot/writer_log/<YYYY-MM>.jsonl` (ghi thật thêm dòng INTENT trước khi gửi).

Mã thoát: 0 xong (APPLIED / ALREADY_APPLIED / DRY_RUN) · 2 từ chối · 3 đọc lại lệch · 4 Apple lỗi / chưa rõ.

Ví dụ:
  python scripts/asa_update.py --product <MÃ> --campaign-id <CID> --adgroup-id <AGID> --keyword-id <KID> \\
      --field bid --value <USD> --expect-before <USD> --kpi <USD>
  python scripts/asa_update.py --selftest
"""
from __future__ import annotations

import argparse
import getpass
import hashlib
import json
import math
import os
import platform
import re
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Optional, Protocol

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:
            pass

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot.model import (  # noqa: E402
    EntityKind, EntityRef, EntityState, Field, Op, WriteRequest, WriteResult, WriteStatus,
)
from autopilot_core import structops  # noqa: E402 — lõi chung (hàm thuần, không import engine)

# ============================================================== TRẦN CỨNG (hằng số, không đọc config)
HARD_BID_STEP = 0.25            # |mới/cũ − 1| ≤ 25% cho bid từ khoá + default bid ad group
HARD_CPA_STEP = 0.20            # CPA goal
HARD_BUDGET_STEP = 0.50         # ngân sách ngày camp
HARD_BID_MAX_X_KPI = 1.0        # bid ≤ 1,0 × KPI CPI
HARD_CPA_MAX_X_KPI = 1.2        # CPA goal ≤ 1,2 × KPI CPI
HARD_MONTH_CEILING = 1.5        # spend tháng dự phóng sau lệnh tăng chi ≤ 1,5 × ngân sách tháng
HARD_MAGNITUDE = (0.02, 50.0)   # mới/cũ ngoài dải → gần như chắc lỗi đơn vị
HARD_CURRENCY = "USD"
READBACK_WAITS = (10, 60)
BACKOFF_SECONDS = (5, 30, 120)
MAX_429_WAIT = 900
EXIT_OK, EXIT_REFUSED, EXIT_READBACK, EXIT_API = 0, 2, 3, 4

MONEY_TOL = 0.005               # hai số tiền coi là bằng khi lệch < nửa xu
STEP_TOL = 1e-9
ACTION_ID_RE = re.compile(r"^AS-([A-Z0-9]{2,8})-(\d{8})-(\d{2,4})$")
HANDLE_RE = re.compile(r"^[A-Za-z][A-Za-z0-9._-]{1,39}$")
STATUSES = ("ENABLED", "PAUSED")
DELETE_WORDS = ("DELETE", "DELETED", "REMOVE", "REMOVED")

# Trường được đổi theo loại thực thể (SET). Ngoài bảng này = CẤM.
ALLOWED_FIELDS: dict[EntityKind, frozenset] = {
    EntityKind.CAMPAIGN: frozenset({Field.DAILY_BUDGET, Field.STATUS}),
    EntityKind.ADGROUP: frozenset({Field.DEFAULT_BID, Field.CPA_GOAL, Field.STATUS, Field.SEARCH_MATCH}),
    EntityKind.KEYWORD: frozenset({Field.BID, Field.STATUS}),
    EntityKind.AD: frozenset({Field.STATUS}),
    EntityKind.NEGATIVE: frozenset({Field.STATUS}),    # F3 (SPEC v3): tạm dừng / bật lại negative thay cho xoá
}
# Trường endTime của camp (SPEC v3 I18 — hạn phía nền tảng của camp test / chuyên đề). So theo GIÁ TRỊ chuỗi để writer
# chạy được cả khi enum Field của engine chưa có END_TIME. Chỉ camp máy tạo (MACHINE_CAMPAIGN_NAME_RE) được đổi.
END_TIME = "end_time"
STEP_CAP = {Field.BID: HARD_BID_STEP, Field.DEFAULT_BID: HARD_BID_STEP, Field.CPA_GOAL: HARD_CPA_STEP,
            Field.DAILY_BUDGET: HARD_BUDGET_STEP}
KPI_CAP = {Field.BID: HARD_BID_MAX_X_KPI, Field.DEFAULT_BID: HARD_BID_MAX_X_KPI, Field.CPA_GOAL: HARD_CPA_MAX_X_KPI}

# Khoá payload TẠO được nhận (chuẩn hoá bí danh → tên chuẩn). Khoá lạ = từ chối; khoá bắt đầu "_" bỏ qua.
CREATE_KEYS: dict[EntityKind, dict[str, str]] = {
    EntityKind.KEYWORD: {"text": "text", "matchType": "matchType", "match_type": "matchType",
                         "bidAmount": "bidAmount", "bid": "bidAmount", "status": "status"},
    EntityKind.NEGATIVE: {"text": "text", "matchType": "matchType", "match_type": "matchType"},
    EntityKind.ADGROUP: {"name": "name", "status": "status", "defaultBidAmount": "defaultBidAmount",
                         "defaultBid": "defaultBidAmount", "default_bid": "defaultBidAmount",
                         "cpaGoal": "cpaGoal", "cpa_goal": "cpaGoal",
                         "automatedKeywordsOptIn": "automatedKeywordsOptIn", "search_match": "automatedKeywordsOptIn",
                         "startTime": "startTime", "targetingDimensions": "targetingDimensions",
                         "pricingModel": "pricingModel"},
    EntityKind.CAMPAIGN: {"name": "name", "status": "status", "adamId": "adamId", "adam_id": "adamId",
                          "countriesOrRegions": "countriesOrRegions", "countries": "countriesOrRegions",
                          "dailyBudgetAmount": "dailyBudgetAmount", "dailyBudget": "dailyBudgetAmount",
                          "daily_budget": "dailyBudgetAmount", "adChannelType": "adChannelType",
                          "supplySources": "supplySources", "billingEvent": "billingEvent",
                          "startTime": "startTime", "start_time": "startTime",
                          "endTime": "endTime", "end_time": "endTime"},
    EntityKind.AD: {"name": "name", "productPageId": "productPageId", "product_page_id": "productPageId",
                    "status": "status"},
}
CREATE_FORBIDDEN_KEYS = ("budgetOrders", "budgetAmount", "orgId", "lineItem", "paymentModel")
PRICING_MODELS = ("CPC", "CPT")       # ad group trong camp tính phí theo lượt chạm: v5 gửi CPC, v1 gửi CPT (F2)
BILLING_EVENTS = ("TAPS",)            # writer chỉ dựng camp Search Results tính phí theo lượt chạm

# ============================================================== SPEC v3 — tạo / tạm dừng, KHÔNG BAO GIỜ xoá (11/11/2026)
# Năm tầng chặn xoá: (1) method ngoài ALLOWED_METHODS, (2) đường xoá hàng loạt FORBIDDEN_PATH_RX, (3) khoá body
# FORBIDDEN_BODY_KEYS ở mọi độ sâu, (4) cặp (method, đường dẫn) ngoài ENDPOINT_ALLOWLIST — dựng từ chính bảng thao tác
# của writer, (5) trạng thái xoá (DELETE_WORDS) ở khoá `status`. Kiểm ở HttpAsaClient._request TRƯỚC khi mở kết nối
# (kể cả trước khi lấy token). Danh sách đen một mình không đủ: Apple v1 có lệnh xoá ở cả 8 nhóm endpoint và
# Campaign có trường `deleted` (xoá mềm).
ALLOWED_METHODS = ("GET", "POST", "PUT")
FORBIDDEN_PATH_RX = re.compile(r"/delete/bulk(?![\w-])|/bulk-delete(?![\w-])", re.I)
FORBIDDEN_BODY_KEYS = ("deleted",)
_ID = r"[0-9]{1,20}"
_AG = rf"(?:/adgroups/{_ID})?"
# (profile, method, mẫu đường dẫn khớp TRỌN, không gồm query string). Mỗi dòng là một thao tác writer dùng.
ENDPOINT_ALLOWLIST: tuple[tuple[str, str, str], ...] = (
    # ---- v5 (Campaign Management API) — đọc
    ("v5", "GET", rf"/campaigns/{_ID}"),
    ("v5", "GET", rf"/campaigns/{_ID}/adgroups/{_ID}"),
    ("v5", "GET", rf"/campaigns/{_ID}/adgroups/{_ID}/targetingkeywords(?:/{_ID})?"),
    ("v5", "GET", rf"/campaigns/{_ID}{_AG}/negativekeywords(?:/{_ID})?"),
    ("v5", "GET", rf"/campaigns/{_ID}/adgroups/{_ID}/ads/{_ID}"),
    ("v5", "POST", r"/campaigns/find"),
    # ---- v5 — sửa (một trường) + tạm dừng negative (F3)
    ("v5", "PUT", rf"/campaigns/{_ID}"),
    ("v5", "PUT", rf"/campaigns/{_ID}/adgroups/{_ID}"),
    ("v5", "PUT", rf"/campaigns/{_ID}/adgroups/{_ID}/targetingkeywords/bulk"),
    ("v5", "PUT", rf"/campaigns/{_ID}{_AG}/negativekeywords/bulk"),
    ("v5", "PUT", rf"/campaigns/{_ID}/adgroups/{_ID}/ads/{_ID}"),
    # ---- v5 — tạo
    ("v5", "POST", r"/campaigns"),
    ("v5", "POST", rf"/campaigns/{_ID}/adgroups"),
    ("v5", "POST", rf"/campaigns/{_ID}/adgroups/{_ID}/targetingkeywords/bulk"),
    ("v5", "POST", rf"/campaigns/{_ID}{_AG}/negativekeywords/bulk"),
    ("v5", "POST", r"/creatives"),
    ("v5", "POST", rf"/campaigns/{_ID}/adgroups/{_ID}/ads"),
    # ---- v5 + v1 — chìa có thấy org không (HttpAsaClient.verify_org_access, GET /acls không kèm ngữ cảnh; chỉ ĐỌC)
    ("v5", "GET", r"/acls"),
    # ---- v5 + v1 — userId của chìa (HttpAsaClient.me_user_id → bot_user_ids của máy, D7; chỉ ĐỌC)
    ("v5", "GET", r"/me"),
    ("v1", "GET", r"/me"),
    # ---- v1 (Ads Platform API) — đọc
    ("v1", "GET", r"/acls"),
    ("v1", "GET", rf"/(?:campaigns|adgroups|keywords|negative-keywords|ads)/{_ID}"),
    ("v1", "POST", r"/(?:campaigns|adgroups|keywords|negative-keywords)/query"),
    # ---- v1 — sửa (một trường, kể cả negative.status F3)
    ("v1", "PUT", rf"/(?:campaigns|adgroups|keywords|negative-keywords|ads)/{_ID}"),
    # ---- v1 — tạo
    ("v1", "POST", r"/(?:campaigns|adgroups|keywords|negative-keywords|creatives|ads)"),
)
_QUERY_OK = re.compile(r"[A-Za-z0-9_=&]+")

# Trần số thực thể TẠO theo sản phẩm. Đếm = max(sổ writer, dòng STRUCT_CREATED trên sổ máy đã kiểm HMAC); đọc lỗi
# → từ chối STRUCT_CAP_READ. Policy / control chỉ được siết thấp hơn.
MAX_NEW_CAMPAIGNS = {"1d": 2, "7d": 6, "30d": 15}
MAX_NEW_AD_GROUPS = {"1d": 6, "7d": 20, "30d": 60}
MAX_KEYWORD_CREATES_1D = 300           # keyword + bản Broad di trú
MAX_NEGATIVE_CREATES_1D = 300
CAP_WINDOWS = {"1d": 1, "7d": 7, "30d": 30}
CAP_CODES = {"1d": "STRUCT_CAP_DAY", "7d": "STRUCT_CAP_WEEK", "30d": "STRUCT_CAP_MONTH"}
# Test key content (SPEC v3 §D, I18, I21). Writer ASA KHÔNG đọc control: payload tạo mang `_month_budget`, `_market`,
# `_planned_days`, `_test_id` (khoá `_` không gửi Apple nhưng nằm trong băm giấy phép); lệnh sửa dùng month_budget.
TEST_SHARE_MAX = 0.20                  # cam kết test của sản phẩm (§A.5.1 bước 6) ≤ 20% × ngân sách tháng
TEST_DAILY_MAX_X_MARKET_LIVE = 0.5     # ngân sách ngày camp test ≤ 0,5 × Σ ngân sách ngày LIVE các camp ENABLED không
                                       # phải test cùng thị trường (đọc live bằng đường find) — trần theo thị trường
TEST_MAX_PLANNED_DAYS = 42
TEST_END_REQUIRED = True               # camp test bắt buộc endTime = ngày mở + _planned_days; gia hạn qua writer
MAX_BUDGET_CUM28_X = 2.0               # ngân sách ngày mới ≤ 2,0 × ngân sách thấp nhất 28 ngày (sổ writer + live)
TEST_LOG_LOOKBACK_MONTHS = 3
TEST_PREFIX = "[TEST] "
# Thị trường: mã 2 ký tự (chữ hoa đầu; thị trường giả của selftest dạng M1…M6). Loại camp = khuôn 5 nhóm.
MACHINE_CAMPAIGN_NAME_RE = (r"^(\[TEST\] )?[A-Z][A-Z0-9]_[A-Z0-9]{2,8}_(BRAND|COMPETITOR|CATEGORY|ADVANTAGE|DISCOVERY)"
                            r"(_[a-z_]{1,16})?_ap[0-9a-f]{8}$")
_MACHINE_NAME = re.compile(MACHINE_CAMPAIGN_NAME_RE)
_TEST_ID_RE = re.compile(r"^AS-([A-Z0-9]{2,8})-(\d{8})-(9\d{3})$")
_COUNTED_OUTCOMES = ("APPLIED", "UNKNOWN", "READBACK_MISMATCH")   # dòng sổ writer: Apple có thể đã áp


# ============================================================== lỗi + protocol client
class ApiError(Exception):
    """Apple trả lỗi. `status` HTTP (None khi không rõ). 4xx (trừ 429) = chắc chắn chưa áp."""

    def __init__(self, status: Optional[int], body: str = ""):
        super().__init__(f"HTTP {status}: {(body or '')[:500]}")
        self.status, self.body = status, body or ""

    @property
    def definitive(self) -> bool:
        return self.status is not None and 400 <= self.status < 500 and self.status != 429

    @property
    def retryable(self) -> bool:
        return self.status is not None and self.status >= 500


class PayloadError(ApiError):
    """HTTP 200 nhưng phản hồi có `error` (Apple: tạo keyword / negative trùng → lỗi trong payload, HTTP vẫn 200).
    Không rõ đã áp hay chưa (status None) — lệnh tạo keyword / negative tra lại bản cùng chữ + matchType."""

    def __init__(self, payload: Any):
        super().__init__(None, json.dumps(payload, ensure_ascii=False, default=str)[:2000])
        self.payload = payload


class _PayloadOnCreate(Exception):
    """Nội bộ: PayloadError của lệnh tạo keyword / negative — thoát vòng thử lại để tra bản trùng."""

    def __init__(self, err: Exception):
        super().__init__(str(err))
        self.err = err


class KeyOrgUnseen(ApiError):
    """GET /acls đọc được nhưng chìa KHÔNG thấy org của sản phẩm (chìa thuộc org khác) — writer từ chối
    KEY_ORG_UNSEEN, không gửi gì vào org mà chìa không quản."""

    def __init__(self, body: str = ""):
        super().__init__(None, body)


class RateLimited(Exception):
    """HTTP 429 — Apple chưa xử lý lệnh. `retry_after` giây (None khi Apple không nói)."""

    def __init__(self, retry_after: Optional[float] = None):
        super().__init__(f"429 rate limited (Retry-After={retry_after})")
        self.retry_after = retry_after


class TransportTimeout(Exception):
    """Mất kết nối / quá giờ — không biết Apple đã nhận lệnh hay chưa."""


class Refused(Exception):
    def __init__(self, code: str, msg: str):
        super().__init__(msg)
        self.code = code


class AsaClient(Protocol):
    """Giao diện chung của client thật (HttpAsaClient) và giả (asa_autopilot.fake_client.FakeAsaClient)."""
    verified: bool
    org_id: Optional[str]

    def get(self, ref: EntityRef) -> Optional[EntityState]: ...

    def set_field(self, ref: EntityRef, field: Field, value: Any) -> str: ...

    def create(self, kind: EntityKind, parent: Optional[EntityRef], payload: dict) -> tuple[str, str]: ...


# ============================================================== tiện ích giá trị
def _finite(x: Any) -> bool:
    try:
        return x is not None and not isinstance(x, bool) and math.isfinite(float(x))
    except (TypeError, ValueError, OverflowError):
        return False


def norm_status(v: Any) -> Optional[str]:
    """ACTIVE (keyword ở API) ↔ ENABLED. Trả chữ hoa hoặc None."""
    if v is None:
        return None
    s = str(v).strip().upper()
    return "ENABLED" if s == "ACTIVE" else s


def money(v: Any) -> Optional[float]:
    """Số tiền: số, chuỗi số hoặc {"amount": .., "currency": ..} → float (không kiểm tiền tệ ở đây)."""
    if isinstance(v, dict):
        v = v.get("amount")
    if v is None or isinstance(v, bool):
        return None
    if isinstance(v, str):
        s = v.strip()
        # Chỉ nhận dạng số thuần dấu chấm thập phân (Apple trả "1.20"). Có dấu phẩy ("120,5" kiểu Việt, "1,200.50"
        # kiểu Anh) là MƠ HỒ — bỏ phẩy từng biến 120,5 USD thành 1205 USD. Từ chối (None) để bên gọi báo lỗi.
        if not re.fullmatch(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?", s):
            return None
        v = s
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return f if math.isfinite(f) else None


def _currency_of(v: Any) -> Optional[str]:
    if isinstance(v, dict) and v.get("currency"):
        return str(v["currency"]).upper()
    return None


def round_money(v: float) -> float:
    return round(float(v) + 0.0, 2)


def same_value(f: Field, a: Any, b: Any) -> bool:
    if _fval(f) == END_TIME:
        ta, tb = _norm_time(a), _norm_time(b)
        return ta is not None and ta == tb
    if f in M.MONEY_FIELDS:
        fa, fb = money(a), money(b)
        if fa is None or fb is None:
            return fa is None and fb is None
        return abs(fa - fb) < MONEY_TOL
    if f == Field.STATUS:
        return norm_status(a) == norm_status(b) and a is not None
    if f == Field.SEARCH_MATCH:
        return a is not None and b is not None and bool(a) == bool(b)
    return a == b


def _as_bool(v: Any) -> Optional[bool]:
    if isinstance(v, bool):
        return v
    if isinstance(v, str) and v.strip().lower() in ("true", "1", "yes", "on"):
        return True
    if isinstance(v, str) and v.strip().lower() in ("false", "0", "no", "off"):
        return False
    return None


def _jsonable(v: Any) -> Any:
    if isinstance(v, (str, int, float, bool)) or v is None:
        return v
    if hasattr(v, "value") and not isinstance(v, dict):
        return v.value
    if isinstance(v, dict):
        return {str(k): _jsonable(x) for k, x in v.items()}
    if isinstance(v, (list, tuple, set)):
        return [_jsonable(x) for x in v]
    return str(v)


def permit_subject(req: WriteRequest) -> tuple[str, str, Any]:
    """(entity_key, field, after) mà giấy phép HMAC ký — executor (issue) và writer (verify) dùng CHUNG hàm này."""
    f = req.field.value if hasattr(req.field, "value") else str(req.field)
    after = req.create_payload if _op(req) == Op.CREATE else req.value
    return req.entity.key(), f, _jsonable(after)


def _op(req: WriteRequest) -> Any:
    try:
        return Op(req.op if not hasattr(req.op, "value") else req.op.value)
    except ValueError:
        return req.op


def writer_sha256() -> str:
    try:
        return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    except Exception:  # noqa: BLE001
        return ""


def _default_actor() -> str:
    try:
        user = getpass.getuser()
    except Exception:  # noqa: BLE001
        user = "unknown"
    return f"{user}@{platform.node() or 'unknown-host'}"


# ============================================================== sản phẩm + brand (đọc khai báo lúc chạy)
def product_spec(code: str) -> dict:
    """Định danh sản phẩm từ registry — thiếu ⇒ Refused (KHÔNG lùi về sản phẩm khác)."""
    import registry
    norm = registry.product_code_shape(code) if code else None
    if not norm:
        raise Refused("MISSING_PRODUCT", "Thiếu hoặc sai dạng mã sản phẩm — writer không đoán sản phẩm.")
    try:
        meta = registry.project(norm)
    except Exception as exc:  # noqa: BLE001
        raise Refused("PRODUCT_UNKNOWN", f"Sản phẩm {norm} chưa khai trong config/projects.json: {exc}") from exc
    adam = str(meta.get("asa_adam_id") or "").strip()
    org = str(meta.get("asa_org_id") or "").strip()
    if not adam or not org:
        raise Refused("PRODUCT_NO_ASA", f"Sản phẩm {norm} chưa khai asa_adam_id / asa_org_id.")
    return {"code": norm, "adam_id": adam, "org_id": org, "meta": meta}


def _brand_patterns(spec: dict) -> tuple[list[str], list[str], list[str]]:
    """(brand nhà mình mọi app, brand CHỦ của chính sản phẩm, brand app ANH EM) — regex, IGNORECASE.

    Nguồn: config/asa_portfolio.json (owner_brand_aliases + sibling_brand_aliases) + `brand_tokens` của các app cùng
    org trong projects.json. Không đọc được ⇒ Refused (fail-closed).
    F1 (luật khớp dài nhất, SPEC v3): brand chủ = token của sản phẩm + owner_brand_aliases + sibling_brand_aliases của
    CHÍNH nó; token anh em trùng NGUYÊN VĂN token brand chủ không tính là anh em (hai app cùng org khai cùng token —
    app anh em vẫn được nhận qua alias dài hơn của nó). Quyết định anh em ở `_is_sibling`."""
    import registry
    try:
        pf = registry._load("asa_portfolio.json")
        projects = (registry._load("projects.json").get("projects") or {})
    except Exception as exc:  # noqa: BLE001
        raise Refused("BRAND_LIST_MISSING", f"Không đọc được danh sách brand (asa_portfolio.json): {exc}") from exc
    own_code = spec["code"]
    own_meta = projects.get(own_code) if isinstance(projects.get(own_code), dict) else {}
    own_toks = {str(t).strip().lower() for t in (own_meta.get("brand_tokens") or []) if str(t).strip()}
    house, own, sibling = [], [], []
    for alias_key in ("owner_brand_aliases", "sibling_brand_aliases"):
        for code, rx in (pf.get(alias_key) or {}).items():
            if not rx:
                continue
            house.append(str(rx))
            (own if code == own_code else sibling).append(str(rx))
    for code, meta in projects.items():
        if not isinstance(meta, dict) or str(meta.get("asa_org_id") or "") != spec["org_id"]:
            continue
        for tok in meta.get("brand_tokens") or []:
            t = str(tok).strip()
            if not t:
                continue
            rx = re.escape(t)
            house.append(rx)
            if code == own_code:
                own.append(rx)
            elif t.lower() not in own_toks:        # F1: token trùng nguyên văn token brand chủ → không là anh em
                sibling.append(rx)
    return house, own, sibling


def _longest_match(patterns: list[str], text: str) -> int:
    """Độ dài đoạn khớp dài nhất của bộ mẫu trên `text` (0 = không khớp). Regex hỏng → so chuỗi con."""
    best = 0
    for rx in patterns:
        try:
            for m in re.finditer(rx, text, flags=re.IGNORECASE):
                best = max(best, len(m.group(0)))
        except re.error:
            if rx.lower() in text.lower():
                best = max(best, len(rx))
    return best


def _is_sibling(text: str, own: list[str], sibling: list[str]) -> Optional[str]:
    """F1: `text` là brand app anh em khi đoạn khớp anh em DÀI HƠN đoạn khớp brand chủ (vd "<brand> <tên app anh
    em>" → anh em; "<brand> <từ chung>" → brand chủ). Trả mẫu anh em đã khớp, hoặc None."""
    ls = _longest_match(sibling, text)
    if ls <= 0 or ls <= _longest_match(own, text):
        return None
    return _matches_any(text, sibling)


def _matches_any(text: str, patterns: list[str]) -> Optional[str]:
    for rx in patterns:
        try:
            if re.search(rx, text, flags=re.IGNORECASE):
                return rx
        except re.error:
            if rx.lower() in text.lower():
                return rx
    return None


# ============================================================== kiểm tĩnh (không mạng)
def _check_flags(req: WriteRequest, spec: dict, permit_key: Optional[bytes]) -> None:
    if req.apply:
        if not (req.reason or "").strip():
            raise Refused("MISSING_REASON", "Ghi thật đòi lý do (--reason).")
        if bool(req.action_id) == bool(req.manual_order):
            raise Refused("MISSING_AUTHORIZATION",
                          "Ghi thật đòi đúng MỘT trong hai: action_id (kèm giấy phép) hoặc manual_order <handle>.")
    if req.action_id:
        m = ACTION_ID_RE.match(str(req.action_id).strip())
        if not m or m.group(1) != spec["code"]:
            raise Refused("BAD_ACTION_ID", f"action_id phải dạng AS-{spec['code']}-<YYYYMMDD>-<nn> (đúng mã sản phẩm).")
        if req.apply:
            if not req.permit or permit_key is None:
                raise Refused("PERMIT_MISSING", "Ghi thật theo action_id đòi giấy phép HMAC của runner.")
            ek, f, after = permit_subject(req)
            try:
                from asa_autopilot.core import ledger
                ok = bool(ledger.verify_permit(permit_key, req.permit, req.action_id, ek, f, after))
            except Exception as exc:  # noqa: BLE001 — không kiểm được = không hợp lệ
                raise Refused("PERMIT_UNVERIFIABLE", f"Không kiểm được giấy phép: {exc}") from exc
            if not ok:
                raise Refused("PERMIT_INVALID", "Giấy phép HMAC không khớp action_id/thực thể/trường/giá trị.")
    if req.manual_order and not HANDLE_RE.match(str(req.manual_order).strip()):
        raise Refused("BAD_MANUAL_ORDER", "manual_order phải là handle (chữ, số, . _ -).")


def _check_static(req: WriteRequest) -> Any:
    """CẤM theo hình dạng lệnh. Trả giá trị đích đã chuẩn hoá (SET) hoặc payload chuẩn (CREATE)."""
    op = _op(req)
    if not isinstance(op, Op) or str(getattr(op, "value", op)).upper() in DELETE_WORDS:
        raise Refused("DELETE_FORBIDDEN", f"Thao tác '{getattr(req.op, 'value', req.op)}' bị CẤM — writer không xoá gì.")
    try:
        kind = EntityKind(req.entity.kind)
    except ValueError as exc:
        raise Refused("BAD_ENTITY", f"Loại thực thể lạ: {req.entity.kind}") from exc
    if not re.fullmatch(r"[0-9]{1,20}", str(req.entity.campaign_id or "")) and not (
            op == Op.CREATE and kind == EntityKind.CAMPAIGN):
        raise Refused("BAD_CAMPAIGN_ID", "campaign_id phải là dãy chữ số.")
    if op == Op.CREATE:
        if req.field != Field.EXISTENCE:
            raise Refused("BAD_FIELD", "Lệnh TẠO dùng field=existence.")
        return _normalize_payload(kind, req)
    if _fval(req.field) == END_TIME:
        # hạn phía nền tảng của camp (I18): chỉ camp; chỉ camp máy tạo (kiểm tên ở _write_set khi đọc live)
        if kind != EntityKind.CAMPAIGN:
            raise Refused("FIELD_NOT_ALLOWED", f"endTime chỉ có ở camp, không ở {kind.value}.")
        iso = _norm_time(req.value)
        if iso is None:
            raise Refused("BAD_VALUE", "endTime phải là thời điểm ISO (UTC) hoặc ngày YYYY-MM-DD.")
        return iso
    try:
        f = Field(req.field)
    except ValueError as exc:
        raise Refused("FIELD_NOT_ALLOWED", f"Trường lạ: {req.field}") from exc
    if f not in ALLOWED_FIELDS[kind]:
        raise Refused("FIELD_NOT_ALLOWED", f"Không được đổi {f.value} của {kind.value} (ngoài danh sách cho phép).")
    need = {EntityKind.ADGROUP: ("adgroup_id",), EntityKind.KEYWORD: ("adgroup_id", "keyword_id"),
            EntityKind.AD: ("adgroup_id", "keyword_id"), EntityKind.NEGATIVE: ("keyword_id",)}.get(kind, ())
    for attr in need:
        if not re.fullmatch(r"[0-9]{1,20}", str(getattr(req.entity, attr) or "")):
            raise Refused("BAD_ENTITY_ID", f"{attr} phải là dãy chữ số với {kind.value}.")
    if kind == EntityKind.NEGATIVE and req.entity.adgroup_id not in (None, "") \
            and not re.fullmatch(r"[0-9]{1,20}", str(req.entity.adgroup_id)):
        raise Refused("BAD_ENTITY_ID", "adgroup_id của negative cấp ad group phải là dãy chữ số.")
    v = req.value
    if f == Field.STATUS:
        s = norm_status(v)
        if s in DELETE_WORDS:
            raise Refused("DELETE_FORBIDDEN", "Đặt trạng thái xoá bị CẤM — chỉ tạm dừng (PAUSED).")
        if s not in STATUSES:
            raise Refused("BAD_STATUS", f"Trạng thái chỉ nhận {' / '.join(STATUSES)}.")
        return s
    if f == Field.SEARCH_MATCH:
        b = _as_bool(v)
        if b is None:
            raise Refused("BAD_VALUE", "search_match phải là true/false.")
        return b
    if isinstance(v, dict) and _currency_of(v) and _currency_of(v) != HARD_CURRENCY:
        raise Refused("CURRENCY_MISMATCH", f"Tiền tệ {_currency_of(v)} ≠ {HARD_CURRENCY}.")
    amt = money(v)
    if amt is None:
        raise Refused("BAD_VALUE", "Giá trị tiền phải là số hữu hạn.")
    if amt <= 0:
        raise Refused("VALUE_NONPOSITIVE", "Giá trị tiền phải > 0.")
    return round_money(amt)


def _normalize_payload(kind: EntityKind, req: WriteRequest) -> dict:
    raw = dict(req.create_payload or {})
    for k in CREATE_FORBIDDEN_KEYS:
        if k in raw:
            raise Refused("FORBIDDEN_KEY", f"Payload chứa '{k}' — đổi budget order/tài khoản bị CẤM.")
    # Khoá đi kèm do structure.py ghi cho người đọc: id cha (phải khớp thực thể hoặc là chỗ giữ "new:…" đã được
    # executor thay), tiền tệ (phải USD), trạng thái negative (phải ACTIVE/ENABLED) — kiểm rồi BỎ, không gửi Apple.
    for pk, attr in (("campaignId", "campaign_id"), ("adGroupId", "adgroup_id")):
        if pk in raw:
            pv = str(raw.pop(pk) or "").strip()
            rv = str(getattr(req.entity, attr) or "").strip()
            if pv and pv != rv and not pv.upper().startswith("NEW"):
                raise Refused("PARENT_MISMATCH", f"Payload {pk}={pv} khác thực thể ({rv}) — từ chối.")
    if "currency" in raw:
        cur = str(raw.pop("currency") or "").strip().upper()
        if cur != HARD_CURRENCY:
            raise Refused("CURRENCY_MISMATCH", f"Tiền tệ {cur or '?'} ≠ {HARD_CURRENCY}.")
    if kind == EntityKind.NEGATIVE and "status" in raw:
        if norm_status(raw.pop("status")) != "ENABLED":
            raise Refused("BAD_STATUS", "Negative mới chỉ tạo ở trạng thái ACTIVE.")
    keymap = CREATE_KEYS[kind]
    out: dict[str, Any] = {}
    for k, v in raw.items():
        if str(k).startswith("_"):
            continue
        if k not in keymap:
            raise Refused("PAYLOAD_KEY", f"Khoá payload lạ '{k}' cho {kind.value} — từ chối (fail-closed).")
        if isinstance(v, dict) and _currency_of(v) and _currency_of(v) != HARD_CURRENCY:
            raise Refused("CURRENCY_MISMATCH", f"Tiền tệ {_currency_of(v)} ≠ {HARD_CURRENCY} ở '{k}'.")
        out[keymap[k]] = v
    if kind in (EntityKind.KEYWORD, EntityKind.NEGATIVE):
        text = str(out.get("text") or req.entity.text or "").strip()
        if not text:
            raise Refused("EMPTY_TEXT", f"{kind.value} trống bị CẤM.")
        out["text"] = text
        mt = str(out.get("matchType") or req.entity.match_type or "").strip().upper()
        if kind == EntityKind.NEGATIVE and mt != "EXACT":
            raise Refused("NEGATIVE_NOT_EXACT", "Negative chỉ được Exact.")
        if mt not in ("EXACT", "BROAD"):
            raise Refused("BAD_MATCH_TYPE", "matchType chỉ nhận EXACT / BROAD.")
        out["matchType"] = mt
        if not re.fullmatch(r"[0-9]{1,20}", str(req.entity.adgroup_id or "")) and kind == EntityKind.KEYWORD:
            raise Refused("BAD_ENTITY_ID", "Tạo từ khoá cần adgroup_id cha.")
    if kind == EntityKind.KEYWORD:
        bid = money(out.get("bidAmount"))
        if bid is None or bid <= 0:
            raise Refused("BAD_VALUE", "Tạo từ khoá cần bidAmount > 0.")
        out["bidAmount"] = round_money(bid)
        st = norm_status(out.get("status") or "ENABLED")
        if st not in STATUSES:
            raise Refused("BAD_STATUS", "Trạng thái từ khoá chỉ nhận ENABLED / PAUSED.")
        out["status"] = st
    if kind == EntityKind.ADGROUP:
        if norm_status(out.get("status")) != "PAUSED":
            raise Refused("CREATE_NOT_PAUSED", "Ad group mới phải tạo ở PAUSED (bật ở lệnh riêng).")
        out["status"] = "PAUSED"
        if out.get("pricingModel") is not None:
            pm = str(out["pricingModel"]).strip().upper()
            if pm not in PRICING_MODELS:
                raise Refused("PRICING_MODEL", f"pricingModel '{out['pricingModel']}' — camp tính phí theo lượt chạm chỉ "
                                               "nhận CPC (v5) / CPT (v1).")
            out["pricingModel"] = pm
        if out.get("startTime") is not None:
            st_iso = _norm_time(out["startTime"])
            if st_iso is None:
                raise Refused("BAD_VALUE", "startTime của ad group phải là thời điểm ISO (UTC).")
            out["startTime"] = st_iso
        bid = money(out.get("defaultBidAmount"))
        if bid is None or bid <= 0:
            raise Refused("BAD_VALUE", "Tạo ad group cần defaultBidAmount > 0.")
        out["defaultBidAmount"] = round_money(bid)
        if out.get("cpaGoal") is not None:
            raise Refused("CPA_GOAL_ON_CREATE", "Ad group mới không đặt CPA goal (cpaGoal = None).")
        out.pop("cpaGoal", None)
        sm = _as_bool(out.get("automatedKeywordsOptIn", False))
        if sm is None:
            raise Refused("BAD_VALUE", "automatedKeywordsOptIn phải là true/false.")
        out["automatedKeywordsOptIn"] = sm
        if not str(out.get("name") or "").strip():
            raise Refused("BAD_VALUE", "Ad group mới cần tên.")
        if not re.fullmatch(r"[0-9]{1,20}", str(req.entity.campaign_id or "")):
            raise Refused("BAD_CAMPAIGN_ID", "Tạo ad group cần campaign_id cha.")
    if kind == EntityKind.CAMPAIGN:
        if norm_status(out.get("status")) != "PAUSED":
            raise Refused("CREATE_NOT_PAUSED", "Camp mới phải tạo ở PAUSED (bật ở lệnh riêng).")
        out["status"] = "PAUSED"
        bud = money(out.get("dailyBudgetAmount"))
        if bud is None or bud <= 0:
            raise Refused("BAD_VALUE", "Tạo camp cần dailyBudgetAmount > 0.")
        out["dailyBudgetAmount"] = round_money(bud)
        cc = out.get("countriesOrRegions")
        if isinstance(cc, str):
            cc = [cc]
        if not cc or not all(isinstance(c, str) and re.fullmatch(r"[A-Za-z0-9]{2}", c) for c in cc):
            raise Refused("BAD_COUNTRIES", "countriesOrRegions phải là danh sách mã nước 2 ký tự, không rỗng.")
        out["countriesOrRegions"] = [c.upper() for c in cc]
        if not str(out.get("name") or "").strip():
            raise Refused("BAD_VALUE", "Camp mới cần tên.")
        if not str(out.get("adamId") or "").strip():
            raise Refused("ADAM_ID_MISSING", "Camp mới cần adamId của sản phẩm.")
        out["adamId"] = str(out["adamId"]).strip()
        if out.get("billingEvent") is not None and str(out["billingEvent"]).strip().upper() not in BILLING_EVENTS:
            raise Refused("PRICING_MODEL", f"billingEvent '{out['billingEvent']}' — writer chỉ dựng camp tính phí theo "
                                           "lượt chạm (TAPS).")
        for tk in ("startTime", "endTime"):
            if out.get(tk) is not None:
                iso = _norm_time(out[tk])
                if iso is None:
                    raise Refused("BAD_VALUE", f"{tk} của camp phải là thời điểm ISO (UTC) hoặc ngày YYYY-MM-DD.")
                out[tk] = iso
    if kind == EntityKind.AD:
        if not str(out.get("productPageId") or "").strip():
            raise Refused("BAD_VALUE", "Ad mới cần productPageId của CPP có sẵn (không tạo CPP).")
        st = norm_status(out.get("status") or "ENABLED")
        if st not in STATUSES:
            raise Refused("BAD_STATUS", "Trạng thái ad chỉ nhận ENABLED / PAUSED.")
        out["status"] = st
        out.setdefault("name", f"cpp-{out['productPageId']}")
    return out


def _direction(req: WriteRequest, live_val: Any, target: Any) -> M.Direction:
    """Chiều chi tiêu writer TỰ suy (không tin người gọi)."""
    if _op(req) == Op.CREATE:
        return {EntityKind.KEYWORD: M.Direction.UP, EntityKind.NEGATIVE: M.Direction.DOWN}.get(
            EntityKind(req.entity.kind), M.Direction.NONE)
    if req.field in M.MONEY_FIELDS:
        lv = money(live_val)
        if lv is None:
            return M.Direction.UP
        return M.Direction.UP if target > lv + MONEY_TOL else M.Direction.DOWN
    if _fval(req.field) == END_TIME:
        lv = _norm_time(live_val)
        return M.Direction.UP if lv is None or str(target) > lv else M.Direction.DOWN
    if req.field == Field.STATUS:
        if EntityKind(req.entity.kind) == EntityKind.NEGATIVE:     # negative: bật = chặn thêm (giảm chi), dừng = mở ra
            return M.Direction.DOWN if target == "ENABLED" else M.Direction.UP
        return M.Direction.UP if target == "ENABLED" else M.Direction.DOWN
    if req.field == Field.SEARCH_MATCH:
        return M.Direction.UP if target else M.Direction.DOWN
    return M.Direction.UP


def _check_caps(req: WriteRequest, live: Optional[EntityState], target: Any, direction: M.Direction) -> Optional[float]:
    """Trần cứng. Trả % bước (tiền) hoặc None."""
    step = None
    kpi = req.kpi_cpi
    money_targets: list[tuple[Field, Optional[float], float]] = []
    if _op(req) == Op.SET and req.field in M.MONEY_FIELDS:
        money_targets.append((req.field, money(live.value(req.field)) if live else None, target))
    elif _op(req) == Op.CREATE:
        if req.entity.kind == EntityKind.KEYWORD:
            money_targets.append((Field.BID, None, target["bidAmount"]))
        elif req.entity.kind == EntityKind.ADGROUP:
            money_targets.append((Field.DEFAULT_BID, None, target["defaultBidAmount"]))
    for f, before, after in money_targets:
        if f in KPI_CAP:
            if not _finite(kpi) or float(kpi) <= 0:
                raise Refused("KPI_MISSING", f"Thiếu KPI CPI — không kiểm được trần tuyệt đối của {f.value}.")
            cap = KPI_CAP[f] * float(kpi)
            toward_safety = before is not None and after < before - MONEY_TOL
            if after > cap + MONEY_TOL and not toward_safety:
                raise Refused("ABS_CAP", f"{f.value} {after:.2f} vượt trần cứng {KPI_CAP[f]:g} × KPI ({cap:.2f}).")
        if _op(req) == Op.SET:
            if before is None or before <= 0:
                raise Refused("CURRENT_UNKNOWN", f"{f.value} hiện tại không đọc được / = 0 — không tính được bước.")
            ratio = after / before
            lo, hi = HARD_MAGNITUDE
            if ratio > hi or ratio < lo:
                raise Refused("MAGNITUDE", f"Giá trị mới gấp {ratio:.4g}× giá trị hiện tại — gần như chắc lỗi đơn vị.")
            s = ratio - 1
            if abs(s) > STEP_CAP[f] + STEP_TOL:
                raise Refused("STEP_CAP", f"Bước {s * 100:+.1f}% vượt trần cứng ±{STEP_CAP[f] * 100:.0f}% cho {f.value}.")
            step = round(s * 100, 2)
    if direction == M.Direction.UP:
        mb, mp = req.month_budget, req.month_projection_after
        if not _finite(mb) or not _finite(mp) or float(mb) <= 0:
            raise Refused("MONTH_PROJECTION_MISSING",
                          "Lệnh tăng chi đòi month_budget + month_projection_after — thiếu số thì từ chối.")
        if float(mp) / float(mb) > HARD_MONTH_CEILING + STEP_TOL:
            raise Refused("MONTH_CEILING", f"Spend tháng dự phóng sau lệnh {float(mp) / float(mb) * 100:.1f}% ngân "
                                           f"sách tháng > trần cứng {HARD_MONTH_CEILING * 100:.0f}%.")
    return step


def _parent_ref(req: WriteRequest) -> Optional[EntityRef]:
    e = req.entity
    if e.kind == EntityKind.CAMPAIGN:
        return None
    if e.kind == EntityKind.ADGROUP:
        return EntityRef(EntityKind.CAMPAIGN, e.campaign_id)
    if e.kind == EntityKind.NEGATIVE and not e.adgroup_id:
        return EntityRef(EntityKind.CAMPAIGN, e.campaign_id)
    return EntityRef(EntityKind.ADGROUP, e.campaign_id, e.adgroup_id)


def _new_ref(req: WriteRequest, new_id: str, payload: dict) -> EntityRef:
    e = req.entity
    if e.kind == EntityKind.CAMPAIGN:
        return EntityRef(EntityKind.CAMPAIGN, str(new_id))
    if e.kind == EntityKind.ADGROUP:
        return EntityRef(EntityKind.ADGROUP, e.campaign_id, str(new_id))
    return EntityRef(e.kind, e.campaign_id, e.adgroup_id, str(new_id), payload.get("text", e.text),
                     payload.get("matchType", e.match_type))


def _create_matches(kind: EntityKind, st: Optional[EntityState], payload: dict) -> bool:
    if st is None or st.deleted:
        return False
    if kind == EntityKind.KEYWORD:
        return same_value(Field.BID, st.bid, payload["bidAmount"]) and norm_status(st.status) == payload["status"]
    if kind == EntityKind.ADGROUP:
        return norm_status(st.status) == "PAUSED" and same_value(Field.DEFAULT_BID, st.default_bid,
                                                                 payload["defaultBidAmount"])
    if kind == EntityKind.CAMPAIGN:
        return (norm_status(st.status) == "PAUSED" and str(st.adam_id or "") == payload["adamId"]
                and same_value(Field.DAILY_BUDGET, st.daily_budget, payload["dailyBudgetAmount"]))
    return True


# ============================================================== sổ writer
def _log_path(log_dir: Optional[Path], code: Optional[str], ts: str) -> Path:
    name = f"{ts[:7]}.jsonl"
    if log_dir is not None:
        d = Path(log_dir)
    else:
        from asa_autopilot import paths
        d = paths.writer_log_dir(code, ensure=True)
    d.mkdir(parents=True, exist_ok=True)
    return d / name


def _append_log(path: Path, record: dict) -> None:
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(_jsonable(record), ensure_ascii=False, sort_keys=True) + "\n")
        f.flush()
        os.fsync(f.fileno())


def _months_back(now: datetime, n: int) -> list[str]:
    """n tháng gần nhất (kể cả tháng của `now`), dạng YYYY-MM, cũ → mới."""
    y, m = now.year, now.month
    out = []
    for _ in range(max(1, int(n))):
        out.append(f"{y:04d}-{m:02d}")
        y, m = (y, m - 1) if m > 1 else (y - 1, 12)
    return list(reversed(out))


def _read_writer_log(log_dir: Optional[Path], now: datetime, months: int, code: str = "WRITER_LOG_READ"
                     ) -> tuple[list[dict], set[str]]:
    """(dòng sổ writer của `months` tháng gần nhất, tập tháng THIẾU file). Dòng hỏng / không đọc được → Refused
    (đọc lỗi = từ chối): sổ writer là một trong hai nguồn đếm, sổ hỏng không được làm trần về 0."""
    if log_dir is None:
        raise Refused(code, "Không có sổ writer để đọc — từ chối (đọc lỗi = từ chối).")
    out: list[dict] = []
    missing: set[str] = set()
    for ym in _months_back(now, months):
        p = Path(log_dir) / f"{ym}.jsonl"
        if not p.exists():
            missing.add(ym)
            continue
        try:
            raw = p.read_text(encoding="utf-8")
        except OSError as exc:
            raise Refused(code, f"Không đọc được sổ writer {p.name}: {exc}") from exc
        n = 0
        for i, line in enumerate(raw.splitlines(), start=1):
            if not line.strip():
                continue
            try:
                obj = json.loads(line)
            except ValueError as exc:
                raise Refused(code, f"Sổ writer {p.name} dòng {i} hỏng — từ chối (đọc lỗi = từ chối).") from exc
            if not isinstance(obj, dict):
                raise Refused(code, f"Sổ writer {p.name} dòng {i} không phải object.")
            out.append(obj)
            n += 1
        if n == 0:
            missing.add(ym)
    return out, missing


def _ts_of(rec: dict) -> Optional[datetime]:
    v = rec.get("ts")
    if not isinstance(v, str) or not v.strip():
        return None
    try:
        dt = datetime.fromisoformat(v.strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def _applied(rec: dict, outcomes: tuple = _COUNTED_OUTCOMES) -> bool:
    return rec.get("event") == "RESULT" and rec.get("mode") == "apply" and rec.get("outcome") in outcomes


def _fval(f: Any) -> str:
    """Giá trị chuỗi của trường (enum Field hoặc chuỗi)."""
    return str(getattr(f, "value", f) or "")


def _norm_time(v: Any) -> Optional[str]:
    """Thời điểm ISO (UTC) → chuỗi Apple 'YYYY-MM-DDTHH:MM:SS.000'; ngày 'YYYY-MM-DD' → nửa đêm UTC. Sai → None."""
    if isinstance(v, datetime):
        dt = v
    elif isinstance(v, date):
        dt = datetime(v.year, v.month, v.day)
    elif isinstance(v, str) and v.strip():
        s = v.strip().replace("Z", "+00:00")
        try:
            dt = datetime.fromisoformat(s) if "T" in s or " " in s else datetime.combine(date.fromisoformat(s),
                                                                                        datetime.min.time())
        except ValueError:
            return None
    else:
        return None
    if dt.tzinfo is not None:
        dt = dt.astimezone(timezone.utc).replace(tzinfo=None)
    return dt.strftime("%Y-%m-%dT%H:%M:%S.000")


def _time_date(v: Any) -> Optional[date]:
    s = _norm_time(v)
    return date.fromisoformat(s[:10]) if s else None


def is_test_campaign_name(name: Any) -> bool:
    """Camp TEST do máy tạo: tên khớp MACHINE_CAMPAIGN_NAME_RE và mang tiền tố '[TEST] ' (I21)."""
    s = str(name or "")
    return s.startswith(TEST_PREFIX) and bool(_MACHINE_NAME.fullmatch(s))


def _live_value(st: Optional[EntityState], f: Any) -> Any:
    if st is None:
        return None
    if _fval(f) == END_TIME:
        return getattr(st, "end_time", None)
    return st.value(f)


def _machine_ledger(spec: dict, log_dir: Optional[Path], ledger_dir: Optional[Path], ledger_key: Optional[bytes],
                    client: Any) -> tuple[list[dict], bool]:
    """(dòng sổ máy ASA, đã kiểm HMAC?). Thư mục mặc định = thư mục `ledger` cạnh sổ writer (bố cục executor) hoặc
    paths.ledger_dir. Khoá: tham số `ledger_key` (executor truyền), không có thì đọc khoá runner. Sổ có dòng mà không
    kiểm được chuỗi băm → STRUCT_CAP_READ — trừ client GIẢ (chạy khô) không có khoá kiểm được: đếm không kiểm (dòng
    giả mạo chỉ làm trần CHẶT hơn). Sổ trống / chưa có → ([], True)."""
    from asa_autopilot.core import ledger as L
    try:
        if ledger_dir is not None:
            d = Path(ledger_dir)
        elif log_dir is not None:
            d = Path(log_dir).parent / M.LEDGER_SUBDIR
        else:
            from asa_autopilot import paths
            d = paths.ledger_dir(spec["code"])
        lines = L.read(d)
    except Exception as exc:  # noqa: BLE001
        raise Refused("STRUCT_CAP_READ", f"Không đọc được sổ máy: {exc}") from exc
    if not lines:
        return [], True
    if any("_corrupt" in x for x in lines):
        raise Refused("STRUCT_CAP_READ", "Sổ máy có dòng không đọc được — không đếm được trần tạo.")
    keys: list[tuple[bytes, bool]] = []
    if ledger_key:
        keys.append((ledger_key, True))
    else:
        try:
            from asa_autopilot import paths
            keys.append((L.read_key(paths.secrets_dir(), "ledger"), False))
        except Exception:  # noqa: BLE001 — không có khoá runner trên máy này
            pass
    for key, explicit in keys:
        ok, _i, why = L.verify(lines, key)
        if ok:
            return lines, True
        if explicit or not getattr(client, "is_fake", False):
            raise Refused("STRUCT_CAP_READ", f"Sổ máy sai chuỗi băm HMAC ({why}) — không đếm được trần tạo.")
    if getattr(client, "is_fake", False):
        return lines, False
    raise Refused("STRUCT_CAP_READ", "Không có khoá kiểm chuỗi băm sổ máy — không đếm được trần tạo.")


def _struct_records(lines: list[dict]) -> list[tuple[dict, Optional[datetime]]]:
    out = []
    for ln in lines:
        if not isinstance(ln, dict) or ln.get("event") != structops.STRUCT_EVENT:
            continue
        d = ln.get("detail") if isinstance(ln.get("detail"), dict) else ln
        out.append((d, _ts_of(ln) or _ts_of({"ts": d.get("created_at")})))
    return out


def _ledger_counts(lines: list[dict], kind: EntityKind, since: datetime, until: datetime) -> int:
    """Số thực thể `kind` máy đã tạo trong [since, until] theo dòng STRUCT_CREATED (dòng không rõ thời điểm vẫn đếm)."""
    if kind == EntityKind.CAMPAIGN:
        return structops.count_created(lines, kind="campaign", since=since, until=until)
    if kind == EntityKind.ADGROUP:
        return structops.count_created(lines, kind="ad_group", since=since, until=until)
    n = 0
    for rec, ts in _struct_records(lines):
        if ts is not None and not (since <= ts <= until):
            continue
        is_neg = rec.get("kind") == "negative_create"
        if (kind == EntityKind.NEGATIVE) != is_neg:
            continue
        ids = rec.get("keyword_ids") if isinstance(rec.get("keyword_ids"), list) else []
        n += len(ids) or (1 if rec.get("kind") in ("keyword_create", "negative_create") else 0)
    return n


def _cap_table(kind: EntityKind) -> dict[str, int]:
    return {EntityKind.CAMPAIGN: MAX_NEW_CAMPAIGNS, EntityKind.ADGROUP: MAX_NEW_AD_GROUPS,
            EntityKind.KEYWORD: {"1d": MAX_KEYWORD_CREATES_1D},
            EntityKind.NEGATIVE: {"1d": MAX_NEGATIVE_CREATES_1D}}.get(kind, {})


def _check_create_caps(req: WriteRequest, kind: EntityKind, spec: dict, log_dir: Optional[Path], now: datetime,
                       ledger_lines: list[dict]) -> dict[str, int]:
    """Trần số thực thể tạo 1/7/30 ngày (I9). Đếm = max(sổ writer, STRUCT_CREATED trên sổ máy). Sổ máy có INTENT tạo
    (lệnh khác lệnh này) trong cửa sổ mà sổ writer tháng đó rỗng / thiếu file → STRUCT_CAP_READ (mất sổ writer không
    được làm trần về 0). Trả số đã đếm theo cửa sổ (ghi vào dòng sổ writer)."""
    caps = _cap_table(kind)
    if not caps:
        return {}
    wlog, missing = _read_writer_log(log_dir, now, 2, code="STRUCT_CAP_READ")
    lim30 = now - timedelta(days=30)
    for ln in ledger_lines:
        if not isinstance(ln, dict) or ln.get("event") != "INTENT":
            continue
        a = ln.get("action") if isinstance(ln.get("action"), dict) else {}
        aid = ln.get("action_id") or a.get("action_id")
        if str(a.get("op") or "").upper() != Op.CREATE.value or (req.action_id and aid == req.action_id):
            continue
        ts = _ts_of(ln)
        if ts is None or ts < lim30:
            continue
        if f"{ts.year:04d}-{ts.month:02d}" in missing:
            raise Refused("STRUCT_CAP_READ", f"Sổ máy có lệnh tạo {aid} ({ts:%d/%m}) mà sổ writer tháng đó rỗng / mất "
                                             "file — không đếm được trần tạo.")
    counts: dict[str, int] = {}
    for win, cap in caps.items():
        since = now - timedelta(days=CAP_WINDOWS[win])
        n_log = 0
        for r in wlog:
            if not _applied(r) or str(r.get("op") or "") != Op.CREATE.value or r.get("kind") != kind.value:
                continue
            ts = _ts_of(r)
            if ts is None or ts >= since:
                n_log += 1
        n_led = _ledger_counts(ledger_lines, kind, since, now)
        n = max(n_log, n_led)
        counts[win] = n
        if n + 1 > cap:
            raise Refused(CAP_CODES[win], f"Đã tạo {n} {kind.value.lower()} trong {CAP_WINDOWS[win]} ngày (sổ writer "
                                          f"{n_log}, sổ máy {n_led}) — trần cứng {cap}.")
    return counts


def _create_meta(raw: dict) -> dict:
    """Khoá `_` của payload tạo camp (không gửi Apple, có trong băm giấy phép): _test_id, _month_budget, _market,
    _planned_days, _intent_key."""
    return {"test_id": str(raw.get("_test_id") or "").strip() or None,
            "month_budget": raw.get("_month_budget"), "market": str(raw.get("_market") or "").strip().upper() or None,
            "planned_days": raw.get("_planned_days"), "intent_key": str(raw.get("_intent_key") or "").strip() or None}


def _test_entries(wlog: list[dict]) -> dict[str, dict]:
    """Test mà writer đã tạo (sổ writer TEST_LOG_LOOKBACK_MONTHS tháng): id camp → {id, kind, daily_budget,
    daily_budget_max, start, end_date, closed_on, created_at} theo định nghĩa §A.5.1 bước 6 (structops.test_commitment).
    Ngân sách ngày = lần đổi gần nhất đã áp (camp test chỉ được giảm); daily_budget_max = mức lớn nhất từng đặt (phần
    "đã chạy" tính theo mức này — money F2); hạn = lần đổi endTime gần nhất; đóng = RESULT tạm dừng thành công."""
    tests: dict[str, dict] = {}
    for r in wlog:
        if not _applied(r, _COUNTED_OUTCOMES + ("ALREADY_APPLIED",)) or r.get("op") != Op.CREATE.value \
                or r.get("kind") != EntityKind.CAMPAIGN.value:
            continue
        cp = r.get("create_payload") if isinstance(r.get("create_payload"), dict) else {}
        if not str(cp.get("_test_id") or "").strip():
            continue
        ts = _ts_of(r)
        cid = str(r.get("created_id") or "") or f"pending:{r.get('action_id') or r.get('ts')}"
        if ts is None or cid in tests:
            continue
        daily = money(cp.get("dailyBudgetAmount", cp.get("dailyBudget", cp.get("daily_budget"))))
        end = _time_date(cp.get("endTime", cp.get("end_time")))
        if daily is None or end is None:
            raise Refused("WRITER_LOG_READ", f"Sổ writer: lệnh tạo camp test {cid} thiếu ngân sách / endTime.")
        start = _time_date(cp.get("startTime", cp.get("start_time"))) or ts.date()
        tests[cid] = {"id": cid, "kind": "campaign", "daily_budget": daily, "daily_budget_max": daily,
                      "start": min(start, ts.date()), "end_date": end, "closed_on": None, "created_at": ts}
    for r in wlog:
        if not _applied(r, ("APPLIED", "ALREADY_APPLIED")) or r.get("op") != Op.SET.value:
            continue
        ek = str(r.get("entity_key") or "")
        cid = ek[2:] if ek.startswith("C:") and "/" not in ek else None
        t = tests.get(cid) if cid else None
        ts = _ts_of(r)
        if t is None or ts is None or ts < t["created_at"]:
            continue
        fld = str(r.get("field") or "")
        if fld == Field.DAILY_BUDGET.value and money(r.get("value")) is not None:
            t["daily_budget"] = money(r.get("value"))
            t["daily_budget_max"] = max(t["daily_budget_max"], t["daily_budget"])
        elif fld == Field.STATUS.value and norm_status(r.get("value")) == "PAUSED" and t["closed_on"] is None:
            t["closed_on"] = ts.date()
        elif fld == END_TIME and _time_date(r.get("value")) is not None:
            t["end_date"] = _time_date(r.get("value"))
    return tests


def _ledger_or_refuse(spec: dict, ctx: dict, client: Any, code: str) -> list[dict]:
    """Sổ máy ĐÃ kiểm HMAC (như _machine_ledger) cho các trần đọc thêm sổ máy; đọc lỗi → Refused(code)."""
    try:
        lines, _verified = _machine_ledger(spec, ctx.get("log_dir"), ctx.get("ledger_dir"), ctx.get("ledger_key"),
                                           client)
    except Refused as exc:
        raise Refused(code, str(exc)) from exc
    return lines


def _check_tests_on_ledger(tests: dict[str, dict], ledger_lines: list[dict], now: datetime) -> None:
    """money F2: camp test có dòng STRUCT_CREATED (purpose test) trên sổ máy trong TEST_MAX_PLANNED_DAYS + 30 ngày mà sổ
    writer TEST_LOG_LOOKBACK_MONTHS tháng không có dòng tạo (file tháng mất / rỗng / thiếu dòng) → TEST_SHARE_CAP: test
    đó sẽ biến khỏi phép cộng cam kết (đọc lỗi = từ chối)."""
    lim = now - timedelta(days=TEST_MAX_PLANNED_DAYS + 30)
    known = {str(k) for k in tests}
    for rec, ts in _struct_records(ledger_lines):
        if rec.get("purpose") != "test" or rec.get("kind") not in structops.CAMPAIGN_KINDS:
            continue
        if ts is not None and ts < lim:
            continue
        cid = str(rec.get("campaign_id") or "")
        if not cid or cid not in known:
            raise Refused("TEST_SHARE_CAP", f"Sổ máy có camp test {rec.get('test_id') or '?'} (camp {cid or '?'}) mà sổ "
                                            f"writer {TEST_LOG_LOOKBACK_MONTHS} tháng không có dòng tạo — không tính đủ "
                                            "cam kết test (đọc lỗi = từ chối).")


def _lost_writer_month(log_dir: Optional[Path], now: datetime, missing: set[str], ledger_lines: list[dict],
                       days: int = 28) -> Optional[tuple[str, str]]:
    """money F4 (vòng chốt, phía ASA): (tháng, bằng chứng) của tháng sổ writer THIẾU chạm cửa sổ `days` ngày mà có bằng
    chứng là MẤT (không phải "chưa từng ghi"): (a) sổ máy có dòng INTENT trong tháng đó (writer chắc chắn đã ghi); (b)
    tháng trước tháng hiện tại mà sổ writer còn tháng CŨ HƠN (writer đã chạy trước đó); (c) sổ máy bắt đầu lại (sổ
    writer có dòng cũ hơn dòng sớm nhất của sổ máy) mà sổ máy không phủ max(đầu tháng, đầu cửa sổ); (d) sổ máy có dòng
    trong tháng đó và sổ writer có tháng sau. Lệnh tay ASA
    (--manual-order) chỉ ghi sổ writer → tháng mất sổ thì không biết các lần người đổi ngân sách → đọc lỗi = từ chối
    tăng. None = không có bằng chứng mất (sản phẩm mới: chỉ có sổ writer tháng hiện tại, sổ máy trống / chưa chạy tháng
    đó) — không phân biệt được với "mất sạch cả hai sổ", trần cứng 2,0 × ngân sách live vẫn áp."""
    lim = now - timedelta(days=int(days))
    cur = f"{now.year:04d}-{now.month:02d}"
    miss = sorted(m for m in (missing or ()) if m <= cur)
    if not miss:
        return None
    try:
        wl_long, miss_long = _read_writer_log(log_dir, now, TEST_LOG_LOOKBACK_MONTHS)
    except Refused:
        return miss[0], "không đọc được sổ writer các tháng trước"
    present = sorted(set(_months_back(now, TEST_LOG_LOOKBACK_MONTHS)) - set(miss_long))
    l_ts = [t for t in (_ts_of(ln) for ln in ledger_lines or () if isinstance(ln, dict)) if t is not None]
    w_ts = [t for t in (_ts_of(r) for r in wl_long if isinstance(r, dict)) if t is not None]
    l_first = min(l_ts) if l_ts else None
    w_first = min(w_ts) if w_ts else None
    for m in miss:
        ms = datetime.strptime(f"{m}-01", "%Y-%m-%d").replace(tzinfo=timezone.utc)
        nxt = (ms.replace(day=28) + timedelta(days=4)).replace(day=1)
        if nxt <= lim:
            continue                                         # tháng không chạm cửa sổ 28 ngày
        if any(isinstance(ln, dict) and ln.get("event") == "INTENT" and (t := _ts_of(ln)) is not None
               and ms <= t < nxt for ln in ledger_lines or ()):
            return m, "sổ máy có lệnh ghi trong tháng này"
        if m < cur and any(p < m for p in present):
            return m, "sổ writer còn tháng cũ hơn"
        if m < cur and any(p > m for p in present) and any(ms <= t < nxt for t in l_ts):
            # (d) máy đã chạy trong tháng đó (sổ máy có dòng) và writer đã ghi ở tháng sau: lệnh tay tháng đó (nếu có)
            # chỉ nằm ở sổ writer đã mất — không phân biệt được "không ai đổi" với "mất sổ" → từ chối tăng
            return m, "sổ máy có dòng trong tháng này, sổ writer có tháng sau"
        if w_first is not None and l_first is not None and w_first < l_first and l_first > max(ms, lim):
            return m, "sổ máy bắt đầu lại sau khi writer đã ghi, không phủ tháng này"
    return None


def _ledger_budget_befores(ledger_lines: list[dict], key: str, *, now: datetime, action_id: Optional[str],
                           missing_months: set[str]) -> list[tuple[datetime, Optional[float]]]:
    """money F4 (phía ASA): bổ sung sổ writer cho MAX_BUDGET_CUM28_X từ sổ máy đã kiểm HMAC — `before` của các dòng
    INTENT đổi ngân sách ngày ĐÚNG camp trong 28 ngày. Dòng nằm ở tháng sổ writer bị THIẾU mà không đọc được `before`
    hoặc thời điểm → BUDGET_CUM_CAP (mất sổ writer không được làm mốc thấp nhất 28 ngày cao lên)."""
    lim = now - timedelta(days=28)
    out: list[tuple[datetime, Optional[float]]] = []
    for ln in ledger_lines or ():
        if not isinstance(ln, dict) or ln.get("event") != "INTENT":
            continue
        a = ln.get("action") if isinstance(ln.get("action"), dict) else {}
        if str(a.get("field") or "") != Field.DAILY_BUDGET.value or str(a.get("entity_key") or "") != key:
            continue
        aid = str(ln.get("action_id") or a.get("action_id") or "")
        if action_id and aid == str(action_id):
            continue                                       # chính lệnh đang chạy
        ts = _ts_of(ln)
        b = money(a.get("before"))
        usable = ts is not None and b is not None and b > 0
        if not usable and (ts is None or f"{ts.year:04d}-{ts.month:02d}" in missing_months):
            raise Refused("BUDGET_CUM_CAP", f"Sổ writer tháng {', '.join(sorted(missing_months)) or '?'} không có và sổ "
                                            f"máy có lệnh đổi ngân sách {key} ({aid or '?'}) không đọc được giá trị trước "
                                            "— không tính được ngân sách thấp nhất 28 ngày, không tăng.")
        if usable and ts >= lim:
            out.append((ts, b))
    return out


def _test_commitment(tests: dict[str, dict], now: datetime) -> float:
    try:
        return structops.test_commitment([{k: v for k, v in t.items() if k != "created_at"} for t in tests.values()],
                                         now=now, spent={})
    except ValueError as exc:
        raise Refused("WRITER_LOG_READ", f"Không tính được cam kết test từ sổ writer: {exc}") from exc


def _find_campaigns(client: Any, name: Optional[str] = None) -> list[EntityState]:
    finder = getattr(client, "find_campaigns", None)
    if finder is None:
        raise Refused("NAME_LOOKUP_UNSUPPORTED", "Client không có đường tìm camp (find) — không tạo / kiểm trần thị "
                                                 "trường khi không đọc được live.")
    return list(finder(name=name) if name is not None else finder())


def _market_live_daily(client: Any, spec: dict, market: str, *, exclude_id: Optional[str] = None) -> float:
    """Σ ngân sách ngày LIVE các camp ENABLED cùng sản phẩm, cùng thị trường, không phải camp test (đọc bằng find).
    Đọc lỗi / thiếu ngân sách một camp → Refused TEST_MARKET_READ."""
    try:
        camps = _find_campaigns(client)
    except Refused as exc:
        raise Refused("TEST_MARKET_READ", str(exc)) from exc
    except (ApiError, RateLimited, TransportTimeout) as exc:
        raise Refused("TEST_MARKET_READ", f"Không đọc được ngân sách live các camp cùng thị trường: {exc}") from exc
    total = 0.0
    for c in camps:
        if c is None or c.deleted or str(c.adam_id or "") != spec["adam_id"] or norm_status(c.status) != "ENABLED":
            continue
        if market not in {str(x).upper() for x in (c.countries or ())} or is_test_campaign_name(c.name):
            continue
        if exclude_id and str(c.ref.campaign_id) == str(exclude_id):
            continue
        b = money(c.daily_budget)
        if b is None or b < 0:
            raise Refused("TEST_MARKET_READ", f"Không đọc được ngân sách ngày live của camp {c.ref.campaign_id}.")
        if c.currency and str(c.currency).upper() != HARD_CURRENCY:
            raise Refused("CURRENCY_MISMATCH", f"Camp {c.ref.campaign_id} cùng thị trường tính bằng {c.currency}.")
        total += b
    return total


def _check_test_caps(*, tests: dict[str, dict], now: datetime, month_budget: Any, daily: float, market: str,
                     client: Any, spec: dict, ledger_lines: list[dict], exclude_id: Optional[str] = None,
                     what: str, log_dir: Optional[Path] = None) -> dict[str, float]:
    """TEST_SHARE_MAX (cam kết sau lệnh ≤ 20% ngân sách tháng) + TEST_DAILY_MAX_X_MARKET_LIVE (ngân sách ngày test ≤
    0,5 × Σ ngân sách ngày live các camp ENABLED không phải test cùng thị trường). `tests` đã gồm thay đổi của lệnh.
    Test trên sổ máy (STRUCT_CREATED) mà sổ writer thiếu dòng tạo → TEST_SHARE_CAP (money F2). money F2 (vòng chốt):
    `log_dir` → tháng sổ writer THIẾU trong cửa sổ test (TEST_MAX_PLANNED_DAYS + 30 ngày) có bằng chứng là MẤT
    (_lost_writer_month) → TEST_SHARE_CAP: camp test tạo trong tháng đó (vd bằng lệnh tay) có thể biến khỏi phép cộng."""
    mb = money(month_budget)
    if mb is None or mb <= 0:
        raise Refused("TEST_SHARE_CAP", f"{what}: thiếu ngân sách tháng — không kiểm được trần test 20% (từ chối).")
    if log_dir is not None:
        _wl, miss_t = _read_writer_log(log_dir, now, TEST_LOG_LOOKBACK_MONTHS, code="TEST_SHARE_CAP")
        lost = _lost_writer_month(log_dir, now, miss_t, ledger_lines, days=TEST_MAX_PLANNED_DAYS + 30)
        if lost:
            raise Refused("TEST_SHARE_CAP", f"{what}: sổ writer tháng {lost[0]} bị mất ({lost[1]}) — camp test tạo trong "
                                            "tháng đó có thể không được cộng vào cam kết test (đọc lỗi = từ chối).")
    _check_tests_on_ledger(tests, ledger_lines, now)
    commit = _test_commitment(tests, now)
    cap = TEST_SHARE_MAX * mb
    if commit > cap + MONEY_TOL:
        raise Refused("TEST_SHARE_CAP", f"{what}: cam kết test sau lệnh {commit:.2f} USD > trần {TEST_SHARE_MAX:.0%} "
                                        f"ngân sách tháng ({cap:.2f} USD).")
    base = _market_live_daily(client, spec, market, exclude_id=exclude_id)
    lim = TEST_DAILY_MAX_X_MARKET_LIVE * base
    if daily > lim + MONEY_TOL:
        raise Refused("TEST_MARKET_CAP", f"{what}: ngân sách ngày test {daily:.2f} USD > {TEST_DAILY_MAX_X_MARKET_LIVE:g}"
                                         f" × Σ ngân sách ngày live cùng thị trường {market} ({base:.2f} USD).")
    return {"test_commitment": round(commit, 2), "test_cap": round(cap, 2), "market_live_daily": round(base, 2)}


# ============================================================== write()
def write(req: WriteRequest, client: AsaClient, *, now: Optional[datetime] = None, log_dir: Optional[Path] = None,
          permit_key: Optional[bytes] = None, sleep: Callable[[float], Any] = time.sleep,
          ledger_dir: Optional[Path] = None, ledger_key: Optional[bytes] = None) -> WriteResult:
    """Một lệnh ghi (một trường hoặc một lệnh TẠO). Không bao giờ ném lỗi — mọi kết cục vào WriteResult + sổ.

    `ledger_dir` / `ledger_key`: sổ máy ASA + khoá HMAC của nó (executor truyền) — nguồn thứ hai của trần số thực thể
    tạo (dòng STRUCT_CREATED). Thiếu thì lấy thư mục `ledger` cạnh sổ writer và khoá runner (xem `_machine_ledger`)."""
    now = now or datetime.now(timezone.utc)
    ts = now.isoformat(timespec="seconds")
    res = WriteResult(status=WriteStatus.REFUSED)
    rec: dict[str, Any] = {
        "ts": ts, "event": "RESULT", "mode": "apply" if req.apply else "dry_run", "product": None,
        "product_requested": req.product, "entity_key": None, "kind": getattr(req.entity.kind, "value", None),
        "field": getattr(req.field, "value", req.field), "op": getattr(req.op, "value", req.op),
        "value": _jsonable(req.value), "expect_before": _jsonable(req.expect_before),
        "create_payload": _jsonable(req.create_payload) or None, "kpi_cpi": req.kpi_cpi,
        "month_budget": req.month_budget, "month_projection_after": req.month_projection_after,
        "action_id": req.action_id, "manual_order": req.manual_order, "reason": req.reason,
        "actor": req.actor or _default_actor(), "host": platform.node(), "writer_sha256": writer_sha256(),
        "profile": getattr(client, "profile", None), "outcome": None, "refusal": None, "detail": "",
        "before_live": None, "after_live": None, "created_id": None, "request_ids": [], "sends": 0,
        "step_pct": None, "direction": None,
    }
    try:
        rec["entity_key"] = req.entity.key()
    except Exception:  # noqa: BLE001
        pass
    log_path: Optional[Path] = None
    spec = None
    pending: Optional[Refused] = None
    try:
        spec = product_spec(req.product)
        rec["product"] = spec["code"]
    except Refused as exc:
        pending = exc
    try:
        log_path = _log_path(log_dir, spec["code"] if spec else None, ts)
    except Exception as exc:  # noqa: BLE001
        if req.apply and pending is None:
            pending = Refused("LOG_UNWRITABLE", f"Không mở được sổ writer: {exc} — không ghi thật khi không có sổ.")

    def finish(status: WriteStatus, *, refusal: str = "", detail: str = "") -> WriteResult:
        res.status = status
        res.refused_reason = refusal or res.refused_reason
        res.detail = detail or res.detail
        rec.update(outcome=status.value, refusal=res.refused_reason or None, detail=res.detail,
                   before_live=_jsonable(res.before_live), after_live=_jsonable(res.after_live),
                   created_id=res.created_id, request_ids=list(res.request_ids), sends=res.sends)
        if log_path is not None:
            try:
                _append_log(log_path, rec)
            except Exception as exc:  # noqa: BLE001
                rec["log_error"] = str(exc)
                res.detail = (res.detail + f" | CẢNH BÁO: không ghi được sổ writer: {exc}").strip(" |")
        return res

    try:
        if pending is not None:
            raise pending
        _check_flags(req, spec, permit_key)
        if req.apply and getattr(client, "is_fake", False) is not True:
            held, why_held = claim_holder_check(spec["code"])
            if not held:
                raise Refused("NOT_CLAIM_HOLDER",
                              f"Máy này không giữ khoá ASA {spec['code']} ({why_held}) — chỉ máy giữ khoá mới ghi thật "
                              "(kể cả lệnh tay). Nhận khoá: python scripts/asa_autopilot/run.py --product "
                              f"{spec['code']} install --yes")
        target = _check_static(req)
        sunset = profile_sunset_refusal(getattr(client, "profile", None), now)
        if sunset:
            raise Refused("PROFILE_SUNSET", sunset)
        why = client.unsupported(req.entity.kind, req.field, _op(req)) if hasattr(client, "unsupported") else None
        if why:
            raise Refused("UNSUPPORTED_ON_PROFILE", f"Profile {getattr(client, 'profile', '?')}: {why}")
        if req.apply and not getattr(client, "verified", False):
            raise Refused("PROFILE_UNVERIFIED", f"Endpoint profile '{getattr(client, 'profile', '?')}' chưa kiểm "
                                                "(VERIFIED=False) — không ghi thật qua profile chưa kiểm.")
        unproven = client.unproven(req.entity.kind, req.field, _op(req)) if hasattr(client, "unproven") else None
        rec["write_unproven"] = bool(unproven)
        if req.apply and unproven and not req.allow_unproven:
            raise Refused("WRITE_UNPROVEN", f"Profile {getattr(client, 'profile', '?')}: {unproven} — ghi thật đòi "
                                            "xác nhận tường minh (executor: lệnh không tăng chi hoặc đã tự kiểm A6 "
                                            "cho đúng thao tác này; lệnh tay: --allow-unproven).")
        client_org = getattr(client, "org_id", None)
        if client_org not in (None, "") and str(client_org) != spec["org_id"]:
            raise Refused("ORG_MISMATCH", f"Client trỏ org {client_org}, sản phẩm {spec['code']} thuộc org khác.")
        _check_key_org(client, spec, apply=req.apply)
        op = _op(req)
        ctx = {"now": now, "log_dir": log_path.parent if log_path is not None else None, "ledger_dir": ledger_dir,
               "ledger_key": ledger_key}
        if op == Op.CREATE:
            return _write_create(req, client, spec, target, rec, res, log_path, finish, sleep, ctx)
        return _write_set(req, client, spec, target, rec, res, log_path, finish, sleep, ctx)
    except Refused as exc:
        return finish(WriteStatus.REFUSED, refusal=exc.code, detail=str(exc))
    except Exception as exc:  # noqa: BLE001 — lỗi ngoài dự kiến vẫn có dòng sổ + kết cục rõ
        if rec.get("intent_written"):
            return finish(WriteStatus.UNKNOWN, refusal="CRASH_AFTER_INTENT",
                          detail=f"Lỗi ngoài dự kiến SAU khi đã ghi ý định: {type(exc).__name__}: {exc}")
        return finish(WriteStatus.FAILED, refusal="CRASH", detail=f"{type(exc).__name__}: {exc} — chưa gửi lệnh ghi.")


def _check_key_org(client: AsaClient, spec: dict, *, apply: bool = False) -> None:
    """Chìa của client phải THẤY org của sản phẩm (GET /acls) trước mọi lệnh đọc/ghi thực thể. Không thấy ⇒
    KEY_ORG_UNSEEN; không kiểm được (lỗi HTTP/mạng) ⇒ READ_FAILED / READ_RATE_LIMITED — luôn từ chối, không gửi.
    Client KHÔNG có verify_org_access: chỉ client giả khai tường minh `is_fake = True` (hoặc lượt chạy thử, không ghi)
    được bỏ qua phép kiểm; ghi thật qua client khác (vd lớp bọc quanh HttpAsaClient quên chuyển phép kiểm) ⇒
    KEY_ORG_UNVERIFIED — không bao giờ coi là thấy org."""
    verify = getattr(client, "verify_org_access", None)
    if not callable(verify):
        if apply and getattr(client, "is_fake", False) is not True:
            raise Refused("KEY_ORG_UNVERIFIED", f"Client {type(client).__name__} không có phép kiểm chìa thấy org "
                                                f"(verify_org_access) — không ghi thật vào org {spec['org_id']} khi "
                                                "chưa kiểm được chìa thấy org.")
        return
    try:
        verify()
    except KeyOrgUnseen as exc:
        raise Refused("KEY_ORG_UNSEEN", f"{exc.body} — sản phẩm {spec['code']} thuộc org {spec['org_id']}; cần chìa "
                                        "Read & Write cấp trong org này "
                                        f"({M.WRITE_CREDENTIALS_ORG_FILE.format(org=spec['org_id'])}).") from exc
    except RateLimited as exc:
        raise Refused("READ_RATE_LIMITED", "Không kiểm được chìa thấy org (429) — không ghi khi chưa kiểm.") from exc
    except (ApiError, TransportTimeout) as exc:
        raise Refused("READ_FAILED", f"Không kiểm được chìa thấy org {spec['org_id']}: {exc}") from exc
    except OSError as exc:
        raise Refused("NO_CREDENTIALS", f"Không mở được file chìa Apple Ads: {type(exc).__name__}") from exc


def _read(client: AsaClient, ref: EntityRef, what: str) -> Optional[EntityState]:
    try:
        return client.get(ref)
    except RateLimited as exc:
        raise Refused("READ_RATE_LIMITED", f"Không đọc được {what} (429) — không ghi khi chưa đọc live.") from exc
    except (ApiError, TransportTimeout) as exc:
        raise Refused("READ_FAILED", f"Không đọc được {what}: {exc}") from exc


def _check_campaign(client: AsaClient, spec: dict, cid: str) -> EntityState:
    camp = _read(client, EntityRef(EntityKind.CAMPAIGN, str(cid)), "campaign")
    if camp is None or camp.deleted:
        raise Refused("CAMPAIGN_NOT_FOUND", f"Không thấy campaign {cid} (hoặc đã xoá).")
    if str(camp.adam_id or "").strip() != spec["adam_id"]:
        raise Refused("APP_NOT_IN_PRODUCT", f"Campaign {cid} chạy adamId {camp.adam_id or '?'} — không thuộc "
                                            f"sản phẩm {spec['code']}.")
    if camp.currency and str(camp.currency).upper() != HARD_CURRENCY:
        raise Refused("CURRENCY_MISMATCH", f"Tiền tệ campaign {camp.currency} ≠ {HARD_CURRENCY}.")
    return camp


def _check_v3_set(req: WriteRequest, f: Any, camp: EntityState, before: Any, target: Any, direction: M.Direction,
                  spec: dict, client: Any, rec: dict, ctx: dict) -> None:
    """Trần SPEC v3 cho lệnh SỬA camp (hằng số writer):
      · tăng ngân sách ngày (mọi camp): ≤ MAX_BUDGET_CUM28_X × ngân sách thấp nhất 28 ngày → BUDGET_CUM_CAP;
      · camp test (`[TEST] ` + MACHINE_CAMPAIGN_NAME_RE): tăng ngân sách → TEST_FROZEN; bật lại sau khi đã có RESULT tạm
        dừng thành công → TEST_FROZEN; bật lần đầu / gia hạn endTime → TEST_SHARE_CAP + TEST_MARKET_CAP;
      · endTime chỉ đổi ở camp máy tạo; gia hạn camp test ≤ ngày tạo + TEST_MAX_PLANNED_DAYS; rút ngắn luôn được.
    Đọc sổ writer lỗi → từ chối (đọc lỗi = từ chối cho mọi đường tăng / bật)."""
    if EntityKind(req.entity.kind) != EntityKind.CAMPAIGN:
        return
    now, log_dir = ctx["now"], ctx.get("log_dir")
    fv = _fval(f)
    cid = str(req.entity.campaign_id)
    is_test = is_test_campaign_name(camp.name)

    def market_of() -> str:
        cs = [str(c).upper() for c in (camp.countries or ())]
        if len(cs) != 1:
            raise Refused("TEST_MARKET_READ", f"Camp test {cid} phải chạy đúng một thị trường (live: {cs or '?'}).")
        return cs[0]

    if fv == END_TIME:
        if not _MACHINE_NAME.fullmatch(str(camp.name or "")):
            raise Refused("FIELD_NOT_ALLOWED", f"endTime chỉ đổi ở camp máy tạo (tên khớp MACHINE_CAMPAIGN_NAME_RE); "
                                               f"camp {cid} '{camp.name}' không phải.")
        if direction != M.Direction.UP or not is_test:
            return                          # rút ngắn luôn được; gia hạn camp chuyên đề → trần tháng ở _check_caps
        wlog, _ = _read_writer_log(log_dir, now, TEST_LOG_LOOKBACK_MONTHS)
        tests = _test_entries(wlog)
        t = tests.get(cid)
        if t is None:
            raise Refused("WRITER_LOG_READ", f"Không thấy lệnh tạo camp test {cid} trong sổ writer "
                                             f"{TEST_LOG_LOOKBACK_MONTHS} tháng — không kiểm được hạn tối đa / cam kết.")
        new_end = date.fromisoformat(str(target)[:10])
        last = t["created_at"].date() + timedelta(days=TEST_MAX_PLANNED_DAYS)
        if new_end > last:
            raise Refused("TEST_END_REQUIRED", f"Gia hạn camp test tới {new_end:%d/%m/%Y} vượt ngày tạo + "
                                               f"{TEST_MAX_PLANNED_DAYS} ngày ({last:%d/%m/%Y}).")
        t["end_date"] = new_end
        daily = money(camp.daily_budget)
        if daily is None:
            raise Refused("CURRENT_UNKNOWN", f"Không đọc được ngân sách ngày live của camp test {cid}.")
        t["daily_budget"] = daily
        t["daily_budget_max"] = max(t.get("daily_budget_max") or daily, daily)
        rec.update(_check_test_caps(tests=tests, now=now, month_budget=req.month_budget, daily=daily,
                                    market=market_of(), client=client, spec=spec, exclude_id=cid,
                                    ledger_lines=_ledger_or_refuse(spec, ctx, client, "TEST_SHARE_CAP"),
                                    what="Gia hạn camp test", log_dir=log_dir))
        return
    if fv == Field.DAILY_BUDGET.value and direction == M.Direction.UP:
        if is_test:
            raise Refused("TEST_FROZEN", f"Camp test {cid} không được tăng ngân sách (chỉ giảm / tạm dừng / đổi hạn).")
        wlog, missing = _read_writer_log(log_dir, now, 2)
        lim = now - timedelta(days=28)
        befores = []
        for r in wlog:
            if not _applied(r) or r.get("op") != Op.SET.value or r.get("field") != Field.DAILY_BUDGET.value \
                    or r.get("entity_key") != req.entity.key():
                continue
            ts = _ts_of(r)
            if ts is not None and ts >= lim and r.get("before_live") is not None:
                befores.append((ts, money(r.get("before_live"))))
        # money F4 (phía ASA): tháng sổ writer bị thiếu không được làm mốc thấp nhất 28 ngày cao lên — gộp `before` của
        # lệnh đổi ngân sách trên sổ máy (đã kiểm HMAC); thiếu `before` ở tháng mất sổ → từ chối
        led_b = _ledger_or_refuse(spec, ctx, client, "BUDGET_CUM_CAP")
        lost = _lost_writer_month(log_dir, now, missing, led_b)
        if lost:
            raise Refused("BUDGET_CUM_CAP", f"Sổ writer tháng {lost[0]} bị mất ({lost[1]}) — lệnh tay đổi ngân sách không "
                                            "ghi lên sổ máy nên không tính được ngân sách thấp nhất 28 ngày; không tăng "
                                            "ngân sách tới khi tháng đó ra khỏi cửa sổ 28 ngày.")
        befores += _ledger_budget_befores(led_b, req.entity.key(), now=now, action_id=req.action_id,
                                          missing_months=missing)
        try:
            floor = structops.budget_floor28(befores, money(before), now=now)
        except ValueError as exc:
            raise Refused("WRITER_LOG_READ", f"Không tính được ngân sách thấp nhất 28 ngày: {exc}") from exc
        rec["budget_floor28"] = round(floor, 2)
        if float(target) > MAX_BUDGET_CUM28_X * floor + MONEY_TOL:
            raise Refused("BUDGET_CUM_CAP", f"Ngân sách ngày mới {float(target):.2f} USD > {MAX_BUDGET_CUM28_X:g} × ngân "
                                            f"sách thấp nhất 28 ngày ({floor:.2f} USD) — trần luỹ kế 28 ngày.")
        return
    if fv == Field.STATUS.value and target == "ENABLED" and is_test:
        wlog, _ = _read_writer_log(log_dir, now, TEST_LOG_LOOKBACK_MONTHS)
        if any(_applied(r, ("APPLIED", "ALREADY_APPLIED")) and r.get("op") == Op.SET.value
               and r.get("field") == Field.STATUS.value and norm_status(r.get("value")) == "PAUSED"
               and r.get("entity_key") == req.entity.key() for r in wlog):
            raise Refused("TEST_FROZEN", f"Camp test {cid} đã tạm dừng (test đã đóng) — không bật lại.")
        tests = _test_entries(wlog)
        end = _time_date(getattr(camp, "end_time", None))
        if end is None:
            raise Refused("TEST_END_REQUIRED", f"Camp test {cid} không có endTime live — không bật camp test thiếu hạn "
                                               "phía nền tảng.")
        daily = money(camp.daily_budget)
        if daily is None:
            raise Refused("CURRENT_UNKNOWN", f"Không đọc được ngân sách ngày live của camp test {cid}.")
        t = tests.setdefault(cid, {"id": cid, "kind": "campaign", "start": now.date(), "closed_on": None,
                                   "created_at": now})
        t.update(daily_budget=daily, end_date=end, daily_budget_max=max(t.get("daily_budget_max") or daily, daily))
        rec.update(_check_test_caps(tests=tests, now=now, month_budget=req.month_budget, daily=daily,
                                    market=market_of(), client=client, spec=spec, exclude_id=cid,
                                    ledger_lines=_ledger_or_refuse(spec, ctx, client, "TEST_SHARE_CAP"),
                                    what="Bật camp test", log_dir=log_dir))


def _write_set(req, client, spec, target, rec, res, log_path, finish, sleep, ctx=None) -> WriteResult:
    ctx = dict(ctx or {})
    ctx.setdefault("now", datetime.now(timezone.utc))
    ctx.setdefault("log_dir", log_path.parent if log_path is not None else None)
    f: Any = END_TIME if _fval(req.field) == END_TIME else Field(req.field)
    camp = _check_campaign(client, spec, req.entity.campaign_id)
    live = camp if req.entity.kind == EntityKind.CAMPAIGN else _read(client, req.entity, "thực thể")
    if live is None or live.deleted:
        raise Refused("ENTITY_NOT_FOUND", f"Thực thể {req.entity.key()} không còn (đã xoá / biến mất).")
    if f in M.MONEY_FIELDS:
        cur = (live.currency or camp.currency or "").upper()
        if cur != HARD_CURRENCY:
            raise Refused("CURRENCY_MISMATCH" if cur else "CURRENCY_UNKNOWN",
                          f"Tiền tệ live '{cur or '?'}' — writer chỉ ghi {HARD_CURRENCY}.")
    before = _live_value(live, f)
    res.before_live = before
    if same_value(f, before, target):
        if not req.apply:
            return finish(WriteStatus.DRY_RUN, detail="Live đã bằng giá trị đích — không cần gửi.")
        res.after_live = before
        return finish(WriteStatus.ALREADY_APPLIED, detail="Live đã bằng giá trị đích — không gửi lệnh ghi.")
    if req.apply and req.expect_before is None:
        raise Refused("MISSING_EXPECT_BEFORE", "Ghi thật đòi expect_before (so-và-đặt).")
    if req.expect_before is not None and not same_value(f, _coerce(f, req.expect_before), before):
        raise Refused("CAS_MISMATCH", f"Giá trị live ({before}) khác giá trị trước đã lên kế hoạch "
                                      f"({req.expect_before}) — huỷ, lập lại kế hoạch.")
    direction = _direction(req, before, target)
    rec["direction"] = direction.value
    rec["step_pct"] = _check_caps(req, live, target, direction)
    _check_v3_set(req, f, camp, before, target, direction, spec, client, rec, ctx)
    if not req.apply:
        return finish(WriteStatus.DRY_RUN, detail=f"Chạy thử: {_fval(f)} {before} → {target} (chưa gửi).")
    if log_path is None:
        raise Refused("LOG_UNWRITABLE", "Không có sổ writer — không ghi thật.")
    _append_log(log_path, dict(rec, event="INTENT", outcome="INTENT"))
    rec["intent_written"] = True
    return _send_with_retry(
        send=lambda: client.set_field(req.entity, f, target),
        recheck=lambda: _recheck_set(client, req.entity, f, target, before),
        settle=lambda: _readback_set(client, req.entity, f, target, sleep),
        res=res, finish=finish, sleep=sleep, resend_after_unsure=True)


def _coerce(f: Field, v: Any) -> Any:
    if _fval(f) == END_TIME:
        return _norm_time(v)
    if f in M.MONEY_FIELDS:
        return money(v)
    if f == Field.STATUS:
        return norm_status(v)
    if f == Field.SEARCH_MATCH:
        return _as_bool(v)
    return v


def _recheck_set(client, ref, f, target, before) -> str:
    """Trước khi gửi lại: 'DONE' (đã đạt) · 'SAME' (còn nguyên) · 'OTHER' (người/chỗ khác đổi)."""
    st = client.get(ref)
    if st is None or st.deleted:
        return "GONE"
    v = _live_value(st, f)
    if same_value(f, v, target):
        return "DONE"
    if same_value(f, v, before):
        return "SAME"
    return "OTHER"


def _readback_set(client, ref, f, target, sleep) -> tuple[bool, Any]:
    live_v = None
    for wait in READBACK_WAITS:
        sleep(wait)
        try:
            st = client.get(ref)
        except Exception as exc:  # noqa: BLE001
            live_v = f"<đọc lỗi: {exc}>"
            continue
        live_v = None if st is None or st.deleted else _live_value(st, f)
        if st is not None and not st.deleted and same_value(f, live_v, target):
            return True, live_v
    return False, live_v


def _send_with_retry(*, send, recheck, settle, res: WriteResult, finish, sleep, resend_after_unsure: bool):
    """Gửi một lệnh; thử lại có kiểm. `recheck` → 'DONE'|'SAME'|'OTHER'|'GONE'. `settle` → (khớp, live)."""
    unsure = 0          # lượt gửi mà Apple có thể đã nhận (timeout / 5xx / lỗi lạ)
    last = ""
    attempts = len(BACKOFF_SECONDS) + 1
    for i in range(attempts):
        if i:
            try:
                r = recheck()
            except Exception as exc:  # noqa: BLE001
                status = WriteStatus.UNKNOWN if unsure else WriteStatus.FAILED
                return finish(status, refusal="RECHECK_FAILED", detail=f"Không đọc lại được trước khi gửi lại: {exc}")
            if r == "DONE":
                res.after_live = "<đạt>"
                return finish(WriteStatus.ALREADY_APPLIED,
                              detail=f"Sau lỗi ({last}) đọc lại thấy đã đạt đích — KHÔNG gửi lần hai.")
            if r != "SAME":
                status = WriteStatus.UNKNOWN if unsure else WriteStatus.REFUSED
                return finish(status, refusal="CHANGED_ELSEWHERE",
                              detail=f"Trước khi gửi lại: live {r} (khác cả giá trị trước lẫn đích) — dừng, không ghi đôi.")
        try:
            out = send()
        except RateLimited as exc:
            wait = exc.retry_after if exc.retry_after is not None else (
                BACKOFF_SECONDS[i] if i < len(BACKOFF_SECONDS) else None)
            last = f"429 Retry-After={exc.retry_after}"
            if wait is not None and wait > MAX_429_WAIT:
                return _give_up(unsure, settle, res, finish, f"429 đòi chờ {wait:.0f}s > {MAX_429_WAIT}s")
        except TransportTimeout as exc:
            unsure += 1
            res.sends += 1
            last = f"mất kết nối/quá giờ: {exc}"
            if not resend_after_unsure:
                return finish(WriteStatus.UNKNOWN, refusal="UNSURE_CREATE",
                              detail=f"Lệnh TẠO gặp lỗi không rõ ({last}) — không gửi lại để tránh tạo đôi; đối soát.")
            wait = BACKOFF_SECONDS[i] if i < len(BACKOFF_SECONDS) else None
        except ApiError as exc:
            res.sends += 1
            if exc.definitive and not unsure:
                return finish(WriteStatus.FAILED, refusal=f"HTTP_{exc.status}",
                              detail=f"Apple từ chối (chắc chắn chưa áp): {exc}")
            if exc.definitive:
                return _give_up(unsure, settle, res, finish, str(exc))
            unsure += 1
            last = str(exc)
            if not resend_after_unsure:
                return finish(WriteStatus.UNKNOWN, refusal="UNSURE_CREATE",
                              detail=f"Lệnh TẠO gặp lỗi không rõ ({last}) — không gửi lại để tránh tạo đôi; đối soát.")
            wait = BACKOFF_SECONDS[i] if i < len(BACKOFF_SECONDS) else None
        else:
            res.sends += 1
            if isinstance(out, tuple):          # TẠO: (new_id, request_id)
                res.created_id, rid = str(out[0]), out[1]
            else:                               # SET: request_id
                rid = out
            if rid:
                res.request_ids.append(str(rid))
            ok, live_v = settle()
            res.after_live = live_v
            if ok:
                return finish(WriteStatus.APPLIED, detail="Đã ghi và đọc lại khớp.")
            return finish(WriteStatus.READBACK_MISMATCH, refusal="READBACK_MISMATCH",
                          detail=f"Đã gửi nhưng đọc lại lệch sau {len(READBACK_WAITS)} lần (live = {live_v}) — "
                                 "KHÔNG ghi sửa.")
        if i < attempts - 1 and wait is not None:
            sleep(float(wait))
    return _give_up(unsure, settle, res, finish, f"hết {attempts} lượt — lỗi cuối: {last}")


def _give_up(unsure: int, settle, res: WriteResult, finish, why: str) -> WriteResult:
    if not unsure:
        return finish(WriteStatus.FAILED, refusal="NOT_APPLIED", detail=f"Chưa áp ({why}).")
    try:
        ok, live_v = settle()
    except Exception:  # noqa: BLE001
        ok, live_v = False, None
    if ok:
        res.after_live = live_v
        return finish(WriteStatus.APPLIED, detail=f"Lỗi khi ghi ({why}) nhưng đọc lại thấy ĐÃ đạt đích.")
    return finish(WriteStatus.UNKNOWN, refusal="UNKNOWN", detail=f"Không xác định Apple đã áp hay chưa ({why}) — đối soát.")


def _check_campaign_create(req: WriteRequest, payload: dict, spec: dict, now: datetime) -> dict:
    """Tên + nhãn test + hạn của lệnh tạo camp (I16, I18, I21): tên khớp MACHINE_CAMPAIGN_NAME_RE, mã sản phẩm trong
    tên = sản phẩm, đuôi ap<intent8> khớp `_intent_key` (nếu có) → NAME_FORMAT; tiền tố '[TEST] ' ↔ `_test_id` hai chiều
    → TEST_LABEL_MISMATCH; camp test: `_planned_days` 1…TEST_MAX_PLANNED_DAYS, endTime = ngày mở + `_planned_days`
    → TEST_END_REQUIRED. Trả meta (khoá `_`) + ngày mở / hạn."""
    name = str(payload.get("name") or "")
    if not _MACHINE_NAME.fullmatch(name):
        raise Refused("NAME_FORMAT", f"Tên camp '{name}' không khớp mẫu tên máy "
                                     "<MKT>_<MÃ>_<LOẠI>[_<key content>]_ap<intent8> (I16).")
    body = name[len(TEST_PREFIX):] if name.startswith(TEST_PREFIX) else name
    if body.split("_")[1] != spec["code"]:
        raise Refused("NAME_FORMAT", f"Mã sản phẩm trong tên camp '{name}' khác {spec['code']}.")
    meta = _create_meta(req.create_payload or {})
    if meta["intent_key"] and structops.name_intent(name) != meta["intent_key"][:8]:
        raise Refused("NAME_FORMAT", f"Đuôi tên camp '{name}' không khớp _intent_key {meta['intent_key']}.")
    if name.startswith(TEST_PREFIX) != bool(meta["test_id"]):
        raise Refused("TEST_LABEL_MISMATCH", "Tiền tố '[TEST] ' của tên camp và mã test (_test_id) phải đi cùng nhau.")
    meta["start"] = _time_date(payload.get("startTime")) or now.astimezone(timezone.utc).date()
    meta["end"] = _time_date(payload.get("endTime"))
    if not meta["test_id"]:
        return meta
    m = _TEST_ID_RE.match(meta["test_id"])
    if not m or m.group(1) != spec["code"]:
        raise Refused("TEST_LABEL_MISMATCH", f"_test_id '{meta['test_id']}' không phải mã test của {spec['code']} "
                                             "(AS-<MÃ>-<YYYYMMDD>-9xxx).")
    pd = meta["planned_days"]
    if isinstance(pd, bool) or not isinstance(pd, int) or not 1 <= pd <= TEST_MAX_PLANNED_DAYS:
        raise Refused("TEST_END_REQUIRED", f"_planned_days phải là số ngày 1…{TEST_MAX_PLANNED_DAYS} (gặp {pd!r}).")
    if TEST_END_REQUIRED and meta["end"] is None:
        raise Refused("TEST_END_REQUIRED", "Camp test bắt buộc endTime (hạn phía nền tảng, I18).")
    if meta["end"] != meta["start"] + timedelta(days=pd):
        raise Refused("TEST_END_REQUIRED", f"endTime {meta['end']} ≠ ngày mở {meta['start']} + {pd} ngày.")
    if not meta["market"] or meta["market"] not in payload.get("countriesOrRegions", []):
        raise Refused("BAD_COUNTRIES", f"_market '{meta['market'] or '?'}' của camp test phải nằm trong "
                                       "countriesOrRegions.")
    return meta


def _write_create(req, client, spec, payload, rec, res, log_path, finish, sleep, ctx=None) -> WriteResult:
    ctx = dict(ctx or {})
    now = ctx.get("now") or datetime.now(timezone.utc)
    log_dir = ctx.get("log_dir") or (log_path.parent if log_path is not None else None)
    kind = EntityKind(req.entity.kind)
    meta: dict = {}
    if kind == EntityKind.CAMPAIGN:
        if payload["adamId"] != spec["adam_id"]:
            raise Refused("ADAM_ID_MISMATCH", f"adamId {payload['adamId']} không phải app của sản phẩm {spec['code']}.")
        meta = _check_campaign_create(req, payload, spec, now)
    else:
        _check_campaign(client, spec, req.entity.campaign_id)
        parent = _parent_ref(req)
        if parent is not None and parent.kind == EntityKind.ADGROUP:
            pst = _read(client, parent, "ad group cha")
            if pst is None or pst.deleted:
                raise Refused("PARENT_NOT_FOUND", f"Không thấy ad group cha {parent.key()}.")
    if kind in (EntityKind.KEYWORD, EntityKind.NEGATIVE):
        house, own, sibling = _brand_patterns(spec)
        if kind == EntityKind.NEGATIVE:
            hit = _matches_any(payload["text"], house)
            if hit:
                raise Refused("NEGATIVE_BRAND", f"Negative '{payload['text']}' khớp brand nhà mình ({hit}) — CẤM.")
        else:
            hit = _is_sibling(payload["text"], own, sibling)
            if hit:
                raise Refused("SIBLING_BRAND", f"Từ khoá '{payload['text']}' khớp brand app anh em ({hit}) dài hơn brand "
                                               "chủ — CẤM.")
    direction = _direction(req, None, payload)
    rec["direction"] = direction.value
    _check_caps(req, None, payload, direction)
    # chống tạo trùng (I4): tìm camp theo tên TRƯỚC khi gửi — thấy ⇒ ALREADY_APPLIED kèm id; đọc lỗi ⇒ UNKNOWN (ghi
    # thật) vì không chắc lần trước chưa tạo
    if kind == EntityKind.CAMPAIGN:
        try:
            found = [c for c in _find_campaigns(client, name=payload["name"])
                     if c is not None and str(c.name or "") == payload["name"]]
        except (ApiError, RateLimited, TransportTimeout) as exc:
            if req.apply:
                return finish(WriteStatus.UNKNOWN, refusal="NAME_LOOKUP_FAILED",
                              detail=f"Không tìm được camp theo tên trước khi tạo ({exc}) — không gửi; đối soát.")
            raise Refused("NAME_LOOKUP_FAILED", f"Không tìm được camp theo tên: {exc}") from exc
        if found:
            c = found[0]
            if c.deleted or str(c.adam_id or "") != spec["adam_id"] or len(found) > 1:
                raise Refused("NAME_EXISTS", f"Đã có camp tên '{payload['name']}' nhưng không khớp (đã xoá / app khác / "
                                             "trùng nhiều) — không tạo.")
            res.created_id = str(c.ref.campaign_id)
            res.after_live = res.created_id
            if not req.apply:
                return finish(WriteStatus.DRY_RUN, detail=f"Chạy thử: đã có camp '{payload['name']}' (id {res.created_id})"
                                                          " — ghi thật sẽ ALREADY_APPLIED.")
            return finish(WriteStatus.ALREADY_APPLIED, detail=f"Đã có camp '{payload['name']}' (id {res.created_id}) — "
                                                              "không tạo lần hai.")
    # trần số thực thể tạo (I9): max(sổ writer, STRUCT_CREATED trên sổ máy)
    if _cap_table(kind):
        lines, verified = _machine_ledger(spec, log_dir, ctx.get("ledger_dir"), ctx.get("ledger_key"), client)
        rec["ledger_verified"] = verified
        rec["create_counts"] = _check_create_caps(req, kind, spec, log_dir, now, lines)
    # camp test: cam kết test ≤ 20% ngân sách tháng + ngân sách ngày ≤ 0,5 × Σ live cùng thị trường
    if kind == EntityKind.CAMPAIGN and meta.get("test_id"):
        wlog, _ = _read_writer_log(log_dir, now, TEST_LOG_LOOKBACK_MONTHS)
        tests = _test_entries(wlog)
        tests["new:" + payload["name"]] = {"id": "new:" + payload["name"], "kind": "campaign",
                                           "daily_budget": payload["dailyBudgetAmount"], "start": meta["start"],
                                           "end_date": meta["end"], "closed_on": None, "created_at": now}
        rec.update(_check_test_caps(tests=tests, now=now, month_budget=meta["month_budget"],
                                    daily=payload["dailyBudgetAmount"], market=meta["market"], client=client,
                                    spec=spec, ledger_lines=_ledger_or_refuse(
                                        spec, {**ctx, "log_dir": log_dir}, client, "TEST_SHARE_CAP"),
                                    what="Tạo camp test", log_dir=log_dir))
    if not req.apply:
        return finish(WriteStatus.DRY_RUN, detail=f"Chạy thử: tạo {kind.value} (chưa gửi).")
    if log_path is None:
        raise Refused("LOG_UNWRITABLE", "Không có sổ writer — không ghi thật.")
    _append_log(log_path, dict(rec, event="INTENT", outcome="INTENT"))
    rec["intent_written"] = True
    parent = _parent_ref(req)
    holder: dict[str, Any] = {}

    def send():
        try:
            new_id, rid = client.create(kind, parent, dict(payload))
        except PayloadError as exc:
            if kind in (EntityKind.KEYWORD, EntityKind.NEGATIVE):
                raise _PayloadOnCreate(exc) from exc        # HTTP 200 kèm lỗi: có thể là bản trùng → tra lại
            raise
        holder["id"] = str(new_id)
        return str(new_id), rid

    def recheck() -> str:
        """Trước khi gửi lại (sau 429): camp → tìm lại theo tên (thấy ⇒ đã tạo, không gửi lần hai)."""
        if kind != EntityKind.CAMPAIGN:
            return "SAME"
        hit = [c for c in _find_campaigns(client, name=payload["name"]) if c is not None
               and str(c.name or "") == payload["name"] and not c.deleted]
        if hit:
            holder["id"] = res.created_id = str(hit[0].ref.campaign_id)
            return "DONE"
        return "SAME"

    def settle():
        if "id" not in holder:
            return False, None
        ref = _new_ref(req, holder["id"], payload)
        st = None
        for wait in READBACK_WAITS:
            sleep(wait)
            try:
                st = client.get(ref)
            except Exception:  # noqa: BLE001
                st = None
            if _create_matches(kind, st, payload):
                return True, holder["id"]
        return False, None if st is None else holder["id"]

    try:
        return _send_with_retry(send=send, recheck=recheck, settle=settle, res=res, finish=finish,
                                sleep=sleep, resend_after_unsure=False)
    except _PayloadOnCreate as po:
        res.sends += 1
        return _resolve_duplicate(client, kind, parent, payload, res, finish, po.err)


def _resolve_duplicate(client: Any, kind: EntityKind, parent: Optional[EntityRef], payload: dict, res: WriteResult,
                       finish, err: Exception) -> WriteResult:
    """Keyword / negative: Apple trả lỗi TRONG payload mà HTTP vẫn 200 (vd bản trùng). Tra bản đang có cùng chữ +
    matchType: có và đúng trạng thái ⇒ ALREADY_APPLIED; có mà khác trạng thái ⇒ NEEDS_STATUS (lệnh trạng thái riêng);
    không có ⇒ FAILED (Apple báo lỗi, chưa tạo); không tra được ⇒ UNKNOWN (đối soát)."""
    finder = getattr(client, "find_keywords", None)
    if finder is None or parent is None:
        return finish(WriteStatus.UNKNOWN, refusal="DUPLICATE_LOOKUP_FAILED",
                      detail=f"Apple báo lỗi trong phản hồi (HTTP 200: {err}) và client không tra được bản trùng.")
    try:
        found = [s for s in finder(kind, parent, payload["text"], payload["matchType"]) if s is not None and not s.deleted]
    except Exception as exc:  # noqa: BLE001
        return finish(WriteStatus.UNKNOWN, refusal="DUPLICATE_LOOKUP_FAILED",
                      detail=f"Apple báo lỗi trong phản hồi (HTTP 200: {err}); tra bản trùng lỗi: {exc} — đối soát.")
    if not found:
        return finish(WriteStatus.FAILED, refusal="PAYLOAD_ERROR",
                      detail=f"Apple báo lỗi trong phản hồi (HTTP 200: {err}) và không có bản cùng chữ + matchType — "
                             "chưa tạo.")
    st = found[0]
    res.created_id = str(st.ref.keyword_id or "") or None
    res.after_live = norm_status(st.status)
    want = payload.get("status", "ENABLED") if kind == EntityKind.KEYWORD else "ENABLED"
    if norm_status(st.status) == norm_status(want):
        return finish(WriteStatus.ALREADY_APPLIED,
                      detail=f"Đã có {kind.value.lower()} '{payload['text']}' ({payload['matchType']}) id {res.created_id}"
                             " — không tạo lần hai.")
    return finish(WriteStatus.REFUSED, refusal="NEEDS_STATUS",
                  detail=f"Đã có {kind.value.lower()} '{payload['text']}' ({payload['matchType']}) id {res.created_id} ở "
                         f"trạng thái {norm_status(st.status)} ≠ {want} — cần lệnh đổi trạng thái riêng.")


# ============================================================== client HTTP thật
# Apple tắt Campaign Management API v5 ngày 26/01/2027 (changelog chính thức, kiểm 09/11/2026:
# https://developer.apple.com/documentation/apple-ads-platform-api/changelog-apple-ads-platform-api). Từ ngày đó
# writer mặc định Apple Ads Platform API v1 và TỪ CHỐI profile v5 (kể cả chạy thử).
V5_SUNSET = date(2027, 1, 26)
V1_DOC = "https://developer.apple.com/documentation/apple-ads-platform-api"
V1_CHECKED = "2026-11-09"

# Bản đồ thao tác của profile v1 — MỖI dòng một thao tác writer dùng: method + đường dẫn + nguồn tài liệu.
# `doc` = trang tài liệu chính thức đã đọc ngày V1_CHECKED. `live` = đã gọi THẬT bằng chìa Read Only của org
# (chỉ áp cho thao tác ĐỌC; chìa Read Only không gửi được lệnh ghi). Thao tác GHI chỉ có `doc` — CHƯA CHỨNG
# MINH trên Apple thật cho tới khi có chìa ghi: lượt ghi thật đầu tiên của mỗi (mã engine, profile) chạy tự
# kiểm writer A6 (executor: lệnh giảm nhỏ nhất → đọc lại → dòng SELFCHECK) trước mọi lệnh tăng chi.
V1_OPS: dict[str, dict[str, Any]] = {
    # ---- đọc (so-và-đặt + đọc lại) — tài liệu + gọi thật 09/11/2026
    "GET campaign": {"method": "GET", "path": "/campaigns/{campaign_id}", "doc": f"{V1_DOC}/get-campaigns-_id_",
                     "live": True},
    "GET adgroup": {"method": "GET", "path": "/adgroups/{adgroup_id}", "doc": f"{V1_DOC}/get-adgroups-_id_",
                    "live": True},
    "GET keyword": {"method": "GET", "path": "/keywords/{keyword_id}", "doc": f"{V1_DOC}/put-keywords-_id_",
                    "live": True},
    "GET negative": {"method": "GET", "path": "/negative-keywords/{keyword_id}",
                     "doc": f"{V1_DOC}/negative-keywords-endpoints", "live": True},
    "GET ad": {"method": "GET", "path": "/ads/{keyword_id}", "doc": f"{V1_DOC}/post-ads", "live": True},
    # CPA goal của ad group: GET theo id trả cpaCap=null, nhưng POST /adgroups/query (lọc campaignId) trả cpaCap
    # TRÙNG v5 ở 151/151 ad group (đọc thật 09–10/11/2026, cùng đường asa_pull.py dùng) → đọc lại CPA goal qua đây.
    "QUERY adgroup.cpa_goal": {"method": "POST", "path": "/adgroups/query", "read": True,
                               "body": {"filters": [{"field": "campaignId", "operator": "EQUALS", "value": "<id>"}]},
                               "doc": f"{V1_DOC}/adgroups-endpoints", "live": True},
    # SPEC v3 — đọc mới (tìm camp theo tên trước khi tạo, ngân sách live cùng thị trường; tra keyword / negative trùng).
    # Mới đối chiếu tài liệu, CHƯA gọi thật bằng chìa Read Only → live False (V1_UNPROVEN_READS).
    "QUERY campaigns": {"method": "POST", "path": "/campaigns/query", "read": True,
                        "body": {"filters": [{"field": "name", "operator": "EQUALS", "value": "<name>"}]},
                        "doc": f"{V1_DOC}/post-campaigns-query", "live": False},
    "QUERY keywords": {"method": "POST", "path": "/keywords/query", "read": True,
                       "body": {"filters": [{"field": "adGroupId", "operator": "EQUALS", "value": "<id>"}]},
                       "doc": f"{V1_DOC}/post-keywords-query", "live": False},
    "QUERY negatives": {"method": "POST", "path": "/negative-keywords/query", "read": True,
                        "body": {"filters": [{"field": "campaignId|adGroupId", "operator": "EQUALS", "value": "<id>"}]},
                        "doc": f"{V1_DOC}/post-negative-keywords-query", "live": False},
    # ---- ghi — chỉ tài liệu (CHƯA chứng minh trên Apple thật)
    "SET campaign.daily_budget": {"method": "PUT", "path": "/campaigns/{campaign_id}",
                                  "body": {"dailyBudget": {"value": "<Money>"}},
                                  "doc": f"{V1_DOC}/put-campaigns-_id_", "live": False},
    "SET campaign.status": {"method": "PUT", "path": "/campaigns/{campaign_id}", "body": {"status": "<ENABLED|PAUSED>"},
                            "doc": f"{V1_DOC}/put-campaigns-_id_", "live": False},
    "SET adgroup.default_bid": {"method": "PUT", "path": "/adgroups/{adgroup_id}",
                                "body": {"bidStrategy": {"bidStrategyType": "MANUAL_CPT", "bidStrategyGoal": "TAP",
                                                         "bid": "<Money>"}},
                                "doc": f"{V1_DOC}/put-adgroups-_id_ · {V1_DOC}/bidstrategyupdate", "live": False},
    "SET adgroup.status": {"method": "PUT", "path": "/adgroups/{adgroup_id}", "body": {"status": "<ENABLED|PAUSED>"},
                           "doc": f"{V1_DOC}/put-adgroups-_id_", "live": False},
    "SET adgroup.search_match": {"method": "PUT", "path": "/adgroups/{adgroup_id}",
                                 "body": {"automatedKeywordsOptIn": "<bool>"},
                                 "doc": f"{V1_DOC}/adgroups-endpoints", "live": False},
    "SET keyword.bid": {"method": "PUT", "path": "/keywords/{keyword_id}", "body": {"bid": "<Money>"},
                        "doc": f"{V1_DOC}/put-keywords-_id_", "live": False},
    "SET keyword.status": {"method": "PUT", "path": "/keywords/{keyword_id}", "body": {"status": "<ENABLED|PAUSED>"},
                           "doc": f"{V1_DOC}/put-keywords-_id_", "live": False},
    "SET ad.status": {"method": "PUT", "path": "/ads/{keyword_id}", "body": {"status": "<ENABLED|PAUSED>"},
                      "doc": f"{V1_DOC}/ads-endpoints", "live": False},
    # F3 (SPEC v3): tạm dừng / bật lại negative thay cho xoá — NegativeKeywordUpdate chỉ nhận `status`
    "SET negative.status": {"method": "PUT", "path": "/negative-keywords/{keyword_id}",
                            "body": {"status": "<ENABLED|PAUSED>"}, "doc": f"{V1_DOC}/put-negative-keywords-_id_",
                            "live": False},
    # I18 (SPEC v3): hạn phía nền tảng của camp test / chuyên đề ("endTime is updatable until … designated time")
    "SET campaign.end_time": {"method": "PUT", "path": "/campaigns/{campaign_id}", "body": {"endTime": "<ISO UTC>"},
                              "doc": f"{V1_DOC}/put-campaigns-_id_", "live": False},
    "CREATE keyword": {"method": "POST", "path": "/keywords", "doc": f"{V1_DOC}/post-keywords", "live": False},
    "CREATE negative": {"method": "POST", "path": "/negative-keywords", "doc": f"{V1_DOC}/post-negative-keywords",
                        "live": False},
    "CREATE adgroup": {"method": "POST", "path": "/adgroups", "doc": f"{V1_DOC}/adgroups-endpoints", "live": False},
    "CREATE campaign": {"method": "POST", "path": "/campaigns", "doc": f"{V1_DOC}/post-campaigns", "live": False},
    "CREATE ad": {"method": "POST", "path": "/creatives → /ads",
                  "doc": f"{V1_DOC}/post-creatives · {V1_DOC}/post-ads", "live": False},
}
# Thao tác v1 KHÔNG hỗ trợ trong writer (tài liệu + gọi thật cho thấy không so-và-đặt được an toàn):
V1_UNSUPPORTED: dict[str, str] = {
    "SET adgroup.cpa_goal": (
        "v1 bỏ CPA goal (`cpaCap` deprecated, thay bằng bidStrategy MAX_CONVERSIONS = đổi CHIẾN LƯỢC bid, writer CẤM) "
        "→ không có đường GHI CPA goal chưa-deprecated để so-và-đặt. ĐỌC thì được: GET /v1/adgroups/{id} trả "
        "cpaCap=null, nhưng POST /v1/adgroups/query trả cpaCap trùng v5 (151/151 ad group, đọc thật 09–10/11/2026) — "
        "writer đọc CPA goal qua query (QUERY adgroup.cpa_goal). Lệnh giảm CPA goal bị từ chối ⇒ run.py báo khẩn "
        "MAT_PHANH"),
}
V1_UNPROVEN_WRITES = tuple(k for k, v in V1_OPS.items()
                           if v["method"] != "GET" and not v.get("read") and not v["live"])
# Đường ĐỌC v1 mới đối chiếu tài liệu, chưa gọi thật (không nằm trong unproven_writes — đọc không đổi gì trên Apple)
V1_UNPROVEN_READS = tuple(k for k, v in V1_OPS.items() if (v["method"] == "GET" or v.get("read")) and not v["live"])
# Thao tác v5 KHÔNG hỗ trợ: CampaignUpdate của v5 không có endTime (tài liệu chỉ nêu "updatable" ở đối tượng Campaign)
V5_UNSUPPORTED: dict[str, str] = {
    "SET campaign.end_time": ("v5: thân lệnh sửa camp (CampaignUpdate) không có endTime theo tài liệu — không gia hạn / "
                              "rút ngắn hạn qua v5 (camp tự dừng đúng endTime đã đặt lúc tạo)."),
}

PROFILES: dict[str, dict[str, Any]] = {
    # Campaign Management API v5 — đã dùng thật cho đọc; tắt 26/01/2027.
    "v5": {"base": "https://api.searchads.apple.com/api/v5", "context": "orgId", "verified": True,
           "wrap_campaign_put": True, "sunset": V5_SUNSET},
    # Ads Platform API v1 — `verified` CHỈ nghĩa: mọi đường dẫn/trường writer dùng đã đối chiếu tài liệu chính thức
    # (V1_OPS) VÀ mọi đường ĐỌC dùng cho so-và-đặt/đọc lại đã gọi thật bằng chìa Read Only (09/11/2026, org của
    # sản phẩm thí điểm). KHÔNG nghĩa lệnh ghi đã chứng minh: mọi lệnh GHI v1 nằm trong `unproven_writes`
    # (= V1_UNPROVEN_WRITES) và write() từ chối WRITE_UNPROVEN nếu thiếu xác nhận tường minh (xem WriteRequest.
    # allow_unproven). Có chìa ghi + tự kiểm đọc lại khớp cho một thao tác → chuyển `live: True` ở V1_OPS (commit).
    "v1": {"base": "https://api.ads.apple.com/v1", "context": "adAccountId", "verified": True,
           "unproven_writes": V1_UNPROVEN_WRITES, "wrap_campaign_put": False, "sunset": None},
}
TOKEN_URL = "https://appleid.apple.com/auth/oauth2/token"
TOKEN_AUDIENCE = "https://appleid.apple.com"
TOKEN_SCOPE = "searchadsorg"


ORG_ID_RE = re.compile(r"^\d{1,20}$")


def write_credentials_path(secrets_dir: Path, org_id: Any) -> Path:
    """Chìa GHI cho org Apple Ads của sản phẩm (orgId từ registry): `<secrets>/asa-write-credentials-<orgId>.json`
    nếu có, không thì file mặc định `asa-write-credentials.json`. Chỉ chọn ĐƯỜNG DẪN (không đọc nội dung chìa);
    orgId không phải dãy số → chỉ xét file mặc định (không ghép chuỗi lạ vào tên file). Chìa có thấy org hay không
    do writer kiểm lúc chạy (HttpAsaClient.verify_org_access → KEY_ORG_UNSEEN)."""
    sd = Path(secrets_dir)
    org = str(org_id or "").strip()
    if ORG_ID_RE.match(org):
        per_org = sd / M.WRITE_CREDENTIALS_ORG_FILE.format(org=org)
        if per_org.exists():
            return per_org
    return sd / M.WRITE_CREDENTIALS_FILE


CONFIG_WRITE_KEY_GLOB = "asa-write-*-credentials.json"      # config/ — chìa ghi cá nhân (gitignore, quy ước cũ)


def _key_org(path: Path) -> Optional[str]:
    """orgId khai trong file chìa (chỉ đọc khoá `orgId` / `org_id` — không đọc gì khác, không in). Lỗi → None."""
    try:
        raw = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except Exception:  # noqa: BLE001
        return None
    if not isinstance(raw, dict):
        return None
    v = raw.get("orgId", raw.get("org_id"))
    s = str(v).strip() if v not in (None, "") else ""
    return s if ORG_ID_RE.match(s) else None


def discover_write_key(org_id: Any, *, secrets_dir: Optional[Path] = None,
                       config_dir: Optional[Path] = None) -> dict:
    """D7: tìm chìa GHI Apple Ads của MÁY NÀY cho org của sản phẩm. Thứ tự:
      1. `<secrets>/asa-write-credentials-<orgId>.json`  (riêng org)
      2. `<secrets>/asa-write-credentials.json`           (mặc định; bỏ qua nếu file khai `orgId` KHÁC org này)
      3. `config/asa-write-*-credentials.json` có `orgId` = org này (chìa cá nhân; nhiều file khớp ⇒ KHÔNG chọn, báo
         mơ hồ — writer không đoán chìa của ai).
    Chỉ đọc `orgId` để chọn (không đọc/in phần khác của chìa). Không bao giờ chọn chìa khai org khác (org chỉ đọc /
    org dự phòng như 8496940 không bao giờ thành đích ghi của sản phẩm org khác).
    → {"path": Path|None, "source": "secrets-org"|"secrets-default"|"config"|"", "org": org, "candidates": [tên],
       "error": lý do khi không chọn được}."""
    org = str(org_id or "").strip()
    out: dict = {"path": None, "source": "", "org": org, "candidates": [], "error": ""}
    if not ORG_ID_RE.match(org):
        out["error"] = f"asa_org_id {org!r} không phải dãy số"
        return out
    if secrets_dir is None or config_dir is None:
        import registry
        root = registry.repo_root()
        secrets_dir = Path(secrets_dir) if secrets_dir is not None else root.joinpath(*M.SECRETS_SUBDIR)
        config_dir = Path(config_dir) if config_dir is not None else root / "config"
    sd, cd = Path(secrets_dir), Path(config_dir)
    per_org = sd / M.WRITE_CREDENTIALS_ORG_FILE.format(org=org)
    if per_org.is_file():
        out.update(path=per_org, source="secrets-org", candidates=[per_org.name])
        return out
    default = sd / M.WRITE_CREDENTIALS_FILE
    if default.is_file():
        dorg = _key_org(default)
        if dorg is None or dorg == org:
            out.update(path=default, source="secrets-default", candidates=[default.name])
            return out
    hits = []
    try:
        cands = sorted(cd.glob(CONFIG_WRITE_KEY_GLOB)) if cd.is_dir() else []
    except OSError:
        cands = []
    for p in cands:
        if p.is_file() and _key_org(p) == org:
            hits.append(p)
    out["candidates"] = [p.name for p in hits]
    if len(hits) == 1:
        out.update(path=hits[0], source="config")
        return out
    if len(hits) > 1:
        out["error"] = (f"MƠ HỒ: {len(hits)} chìa trong config/ cùng khai org {org} ({', '.join(p.name for p in hits)})"
                        f" — không chọn; giữ một file, hoặc đặt chìa của bot vào "
                        f".secrets/asa-autopilot/{M.WRITE_CREDENTIALS_ORG_FILE.format(org=org)}")
        return out
    out["error"] = (f"không có chìa ghi cho org {org} trên máy này (.secrets/asa-autopilot/"
                    f"{M.WRITE_CREDENTIALS_ORG_FILE.format(org=org)}, .secrets/asa-autopilot/{M.WRITE_CREDENTIALS_FILE}"
                    f" hoặc config/{CONFIG_WRITE_KEY_GLOB} khai orgId {org})")
    return out


READ_ONLY_ROLE_RE = re.compile(r"read\s*only", re.I)


def key_read_only(roles: Any) -> bool:
    """Vai trò của chìa trong org (roleNames từ GET /acls) CHỈ gồm vai trò đọc ("API Read Only"). Rỗng / không rõ →
    False (không kết luận — writer vẫn tự kiểm từng lệnh)."""
    rs = [str(r) for r in (roles or []) if str(r).strip()] if isinstance(roles, (list, tuple, set)) else []
    return bool(rs) and all(READ_ONLY_ROLE_RE.search(r) for r in rs)


# ---- D3 (14/11/2026): máy GIỮ khoá (ASA, MÃ) mới được ghi thật — MỌI đường (executor, lệnh tay --manual-order).
CLAIM_NETWORK = "ASA"
CLAIMS_MOD: Any = None      # selftest tiêm sổ khoá GIẢ (trong tiến trình; không có đường tắt bằng file/biến môi trường)


HOLD_MAX_AGE_S = 900        # SAFETY-4: ref sổ khoá cục bộ cũ hơn 15 phút → fetch lại một lần trước lệnh ghi


def claim_holder_check(code: str) -> tuple[bool, str]:
    """(máy này giữ khoá (ASA, `code`) còn hạn?, lý do) — autopilot_core.claims.holds(fetch=False): đọc ref đã fetch,
    nhanh; lần fetch được cuối cũ hơn HOLD_MAX_AGE_S → lõi fetch lại một lần (SAFETY-4 — khoá máy này quá hạn có thể đã
    bị máy khác takeover; lỗi mạng → bản đã lưu). Lỗi → (False, lý do) — fail-closed."""
    try:
        cl = CLAIMS_MOD
        if cl is None:
            from autopilot_core import claims as cl   # noqa: PLC0415
        import inspect
        import registry
        try:
            ps = inspect.signature(cl.holds).parameters
            extra = {"max_age_s": float(HOLD_MAX_AGE_S)} if "max_age_s" in ps else {}
        except (TypeError, ValueError):
            extra = {}
        r = cl.holds(CLAIM_NETWORK, str(code).strip().upper(), fetch=False, root=registry.repo_root(), **extra)
    except Exception as exc:  # noqa: BLE001
        return False, f"không đọc được sổ khoá: {type(exc).__name__}: {str(exc)[:200]}"
    if r is True or r is False or r is None:
        return bool(r), ""
    return bool(getattr(r, "ok", False)), str(getattr(r, "reason", "") or "")


def default_profile(now: Optional[datetime] = None) -> str:
    """v5 trước ngày Apple tắt v5 (đường đã chứng minh), v1 từ 26/01/2027 (UTC)."""
    now = now or datetime.now(timezone.utc)
    return "v1" if now.astimezone(timezone.utc).date() >= V5_SUNSET else "v5"


def profile_sunset_refusal(profile: Optional[str], now: Optional[datetime] = None) -> Optional[str]:
    """Lý do từ chối nếu profile đã bị Apple tắt ở thời điểm `now` (None = dùng được)."""
    prof = PROFILES.get(str(profile or ""))
    sunset = (prof or {}).get("sunset")
    now = now or datetime.now(timezone.utc)
    if sunset and now.astimezone(timezone.utc).date() >= sunset:
        return (f"Profile {profile} đã bị Apple tắt từ {sunset:%d/%m/%Y} — writer chỉ dùng Ads Platform API v1 "
                "(--profile v1).")
    return None


def _op_key(kind: EntityKind, field: Optional[Field], op: Any) -> str:
    k = {EntityKind.CAMPAIGN: "campaign", EntityKind.ADGROUP: "adgroup", EntityKind.KEYWORD: "keyword",
         EntityKind.NEGATIVE: "negative", EntityKind.AD: "ad"}[EntityKind(kind)]
    if str(getattr(op, "value", op)) == Op.CREATE.value:
        return f"CREATE {k}"
    return f"SET {k}.{getattr(field, 'value', field)}"


def _amount(v: float) -> dict:
    return {"amount": f"{round_money(v):.2f}", "currency": HARD_CURRENCY}


def _v1_status(v: Any) -> str:
    return "ENABLED" if norm_status(v) == "ENABLED" else "PAUSED"


def _pricing_model(profile: str, v: Any) -> str:
    """F2: ad group trong camp tính phí theo lượt chạm — v5 nhận CPC, v1 nhận CPT (đi với billingEvent TAPS; v1 chỉ có
    CPA / CPM / CPT). Giá trị khác CPC / CPT → PRICING_MODEL."""
    pm = str(v or "").strip().upper()
    if pm and pm not in PRICING_MODELS:
        raise Refused("PRICING_MODEL", f"pricingModel '{v}' — camp tính phí theo lượt chạm chỉ nhận CPC (v5) / CPT (v1).")
    return "CPT" if profile == "v1" else "CPC"


def _delete_status_paths(body: Any, path: str = "$") -> list[str]:
    """Đường dẫn các khoá `status` mang trạng thái xoá (DELETE_WORDS) ở mọi độ sâu của body."""
    out: list[str] = []
    if isinstance(body, dict):
        for k, v in body.items():
            p = f"{path}.{k}"
            if str(k).lower() == "status" and isinstance(v, str) and v.strip().upper() in DELETE_WORDS:
                out.append(p)
            out.extend(_delete_status_paths(v, p))
    elif isinstance(body, (list, tuple)):
        for i, v in enumerate(body):
            out.extend(_delete_status_paths(v, f"{path}[{i}]"))
    return out


def endpoint_refusal(profile: str, method: str, path: str, body: Any = None) -> Optional[tuple[str, str]]:
    """(mã, lý do) nếu lời gọi HTTP bị CẤM; None = được gọi. Năm tầng, theo thứ tự: method ngoài ALLOWED_METHODS →
    METHOD_FORBIDDEN; đường xoá hàng loạt → DELETE_FORBIDDEN; khoá body cấm (`deleted`, mọi độ sâu) →
    DELETED_KEY_FORBIDDEN; trạng thái xoá trong body → DELETE_FORBIDDEN; cặp (method, đường dẫn) ngoài
    ENDPOINT_ALLOWLIST của profile → ENDPOINT_NOT_ALLOWED. Hàm thuần — HttpAsaClient gọi trước khi mở kết nối."""
    m = str(method or "").strip().upper()
    p = str(path or "")
    if m not in ALLOWED_METHODS:
        return "METHOD_FORBIDDEN", f"Method {m or '?'} bị CẤM — writer chỉ GET / POST / PUT, không bao giờ xoá."
    if FORBIDDEN_PATH_RX.search(p):
        return "DELETE_FORBIDDEN", f"Đường dẫn '{p}' là lệnh xoá hàng loạt — CẤM, writer không xoá gì."
    hits = [v.split(" ", 2)[1] for v in structops.scan_forbidden(body, op_keys=(), status_values=(),
                                                                  body_keys=FORBIDDEN_BODY_KEYS)]
    if hits:
        return "DELETED_KEY_FORBIDDEN", f"Body có khoá xoá mềm ({', '.join(hits[:3])}) — CẤM."
    bad = _delete_status_paths(body)
    if bad:
        return "DELETE_FORBIDDEN", f"Body đặt trạng thái xoá ({', '.join(bad[:3])}) — CẤM, chỉ tạm dừng."
    base, _, query = p.partition("?")
    if query and not _QUERY_OK.fullmatch(query):
        return "ENDPOINT_NOT_ALLOWED", f"Query string lạ ở '{p}'."
    if not any(pr == profile and me == m and re.fullmatch(rx, base) for pr, me, rx in ENDPOINT_ALLOWLIST):
        return "ENDPOINT_NOT_ALLOWED", (f"Cặp ({m}, {base}) không có trong bảng thao tác của writer (profile "
                                        f"{profile}) — CẤM.")
    return None


def check_payload_error(data: Any) -> None:
    """Phản hồi HTTP 2xx mà payload có `error` → PayloadError (không rõ đã áp)."""
    if isinstance(data, dict) and data.get("error"):
        raise PayloadError(data)


class HttpAsaClient:
    """Client Apple Ads thật. Token như scripts/asa_pull.py (JWT ES256 → appleid, scope searchadsorg). Hai profile:
    v5 (Campaign Management API, đường dẫn lồng camp/ad group) và v1 (Ads Platform API, thực thể cấp cao nhất,
    phong bì `result`, ngữ cảnh adAccountId tra theo orgId từ GET /v1/acls — ad_account_id(); không đoán = orgId)."""

    def __init__(self, creds_path: Path, org_id: str, *, profile: Optional[str] = None, timeout: int = 60,
                 now: Optional[datetime] = None, ad_account_id: Optional[str] = None):
        profile = profile or default_profile(now)
        if profile not in PROFILES:
            raise ValueError(f"profile lạ: {profile}")
        self.creds_path = Path(creds_path)
        self.org_id = str(org_id)
        self.profile = profile
        self.prof = PROFILES[profile]
        self.verified = bool(self.prof["verified"])
        self.timeout = timeout
        self._token: Optional[str] = None
        self._token_exp = 0.0
        self._session = None
        self._n = 0
        self._raw: dict[str, dict] = {}        # khoá thực thể → payload GET gần nhất (v1 cần bidStrategyType)
        self._ad_account: Optional[str] = str(ad_account_id) if ad_account_id not in (None, "") else None
        self._org_seen = False                 # verify_org_access đã thấy org (nhớ trong vòng đời client)
        self._org_unseen: Optional[str] = None  # /acls đã đọc được mà không thấy org → nhớ, không hỏi lại mỗi lệnh
        self._org_roles: Optional[list] = None  # roleNames của org trong /acls (None = chưa đọc / Apple không trả)

    # ---- năng lực theo profile
    def unsupported(self, kind: EntityKind, field: Optional[Field], op: Any) -> Optional[str]:
        """Lý do profile KHÔNG làm được thao tác này (None = làm được)."""
        if self.profile != "v1":
            return V5_UNSUPPORTED.get(_op_key(kind, field, op)) if self.profile == "v5" else None
        key = _op_key(kind, field, op)
        if key in V1_UNSUPPORTED:
            return V1_UNSUPPORTED[key]
        if key not in V1_OPS:
            return f"thao tác '{key}' chưa có trong bản đồ v1 đã đối chiếu tài liệu"
        return None

    def unproven(self, kind: EntityKind, field: Optional[Field], op: Any) -> Optional[str]:
        """Lý do thao tác ghi này CHƯA chứng minh trên Apple thật ở profile hiện tại (None = đã chứng minh)."""
        key = _op_key(kind, field, op)
        if key in (self.prof.get("unproven_writes") or ()):
            return f"thao tác ghi '{key}' mới đối chiếu tài liệu, chưa chứng minh trên Apple thật"
        return None

    # ---- token
    def _creds(self) -> dict:
        raw = json.loads(self.creds_path.read_text(encoding="utf-8"))
        miss = [k for k in ("clientId", "teamId", "keyId", "private_key_path") if not raw.get(k)]
        if miss:
            raise ApiError(None, f"chìa thiếu trường: {', '.join(miss)}")
        kp = Path(raw["private_key_path"])
        if not kp.is_absolute():
            cand = self.creds_path.parent / kp
            if not cand.exists():
                import registry
                cand = registry.repo_root() / kp
            kp = cand
        raw["_key"] = kp.read_text(encoding="utf-8")
        return raw

    def _ensure_token(self) -> str:
        if self._token and time.time() < self._token_exp:
            return self._token
        import jwt  # noqa: PLC0415 — import trễ
        c = self._creds()
        now = int(time.time())
        secret = jwt.encode({"sub": c["clientId"], "aud": TOKEN_AUDIENCE, "iss": c["teamId"], "iat": now,
                             "exp": now + 86400}, c["_key"], algorithm="ES256",
                            headers={"alg": "ES256", "kid": c["keyId"], "typ": "JWT"})
        sess = self._sess()
        try:
            r = sess.post(TOKEN_URL, data={"grant_type": "client_credentials", "client_id": c["clientId"],
                                           "client_secret": secret, "scope": TOKEN_SCOPE},
                          headers={"Host": "appleid.apple.com",
                                   "Content-Type": "application/x-www-form-urlencoded"}, timeout=self.timeout)
        except Exception as exc:  # noqa: BLE001
            raise ApiError(None, f"không lấy được token: {exc}") from exc
        if r.status_code >= 400:
            raise ApiError(r.status_code, f"token: {r.text[:300]}")
        data = r.json()
        self._token = data["access_token"]
        self._token_exp = time.time() + max(60, int(data.get("expires_in") or 3600) - 120)
        return self._token

    def _sess(self):
        if self._session is None:
            import requests  # noqa: PLC0415
            self._session = requests.Session()
        return self._session

    def ad_account_id(self) -> str:
        """Ngữ cảnh tài khoản: v5 = orgId; v1 = adAccountId tra từ GET /v1/acls (mỗi adAccount mang orgId — cùng cách
        scripts/asa_pull.py đọc). KHÔNG mặc định adAccountId = orgId: không thấy ad account của org ⇒ KeyOrgUnseen
        (một ApiError — writer từ chối KEY_ORG_UNSEEN / READ_FAILED), không gửi vào tài khoản đoán. Phản hồi không có
        danh sách acls ⇒ ApiError thường (không kết luận được chìa không thấy org)."""
        if self.profile != "v1":
            return self.org_id
        if self._ad_account:
            return self._ad_account
        data, _rid = self._request("GET", "/acls", None, context=False)
        res = data.get("result") if isinstance(data, dict) else None
        acls = res.get("acls") if isinstance(res, dict) else None
        if not isinstance(acls, list):
            raise ApiError(None, f"GET /v1/acls: phản hồi không có danh sách acls — không đoán adAccountId của org "
                                 f"{self.org_id}")
        for a in acls:
            acc = a.get("adAccount") if isinstance(a, dict) else None
            if not isinstance(acc, dict):
                continue
            if str(acc.get("orgId")) == self.org_id and acc.get("id") not in (None, ""):
                self._ad_account = str(acc["id"])
                rn = a.get("roleNames") if isinstance(a.get("roleNames"), list) else acc.get("roleNames")
                if isinstance(rn, list):
                    self._org_roles = [str(x) for x in rn]
                return self._ad_account
        raise KeyOrgUnseen(f"GET /v1/acls không có ad account nào thuộc org {self.org_id} — không đoán adAccountId "
                           f"(chìa {self.creds_path.name})")

    def verify_org_access(self) -> None:
        """Chìa có thấy org của sản phẩm không — đọc GET /acls MỘT lần, nhớ kết quả. v1: ad_account_id() (adAccount
        mang orgId); v5: GET /api/v5/acls, phần tử `data[].orgId`. Không thấy ⇒ KeyOrgUnseen (writer từ chối
        KEY_ORG_UNSEEN, không gửi gì). Lỗi HTTP/mạng khác ném như thường (ApiError/RateLimited/TransportTimeout) và
        KHÔNG được nhớ — lượt sau hỏi lại."""
        if self._org_seen:
            return
        if self._org_unseen:
            raise KeyOrgUnseen(self._org_unseen)
        try:
            if self.profile == "v1":
                self.ad_account_id()
            else:
                data, _rid = self._request("GET", "/acls", None, context=False)
                rows = (data or {}).get("data") if isinstance(data, dict) else None
                if not isinstance(rows, list):
                    raise ApiError(None, f"GET /acls (v5): phản hồi không có danh sách data — không xác nhận được "
                                         f"chìa {self.creds_path.name} thấy org {self.org_id}")
                mine = [a for a in rows if isinstance(a, dict) and str(a.get("orgId")) == self.org_id]
                if not mine:
                    raise KeyOrgUnseen(f"GET /acls (v5): chìa {self.creds_path.name} không thấy org {self.org_id}")
                rn = mine[0].get("roleNames")
                if isinstance(rn, list):
                    self._org_roles = [str(x) for x in rn]
        except KeyOrgUnseen as exc:
            self._org_unseen = exc.body
            raise
        self._org_seen = True

    def org_roles(self) -> Optional[list]:
        """roleNames của chìa trong org sản phẩm (đọc kèm verify_org_access; None = Apple không trả vai trò)."""
        self.verify_org_access()
        return list(self._org_roles) if self._org_roles is not None else None

    def me_user_id(self) -> Optional[str]:
        """userId Apple Ads của chìa (GET /me — chỉ ĐỌC; D7: bot_user_ids của máy). Không có / lỗi 404 → None."""
        data, _rid = self._request("GET", "/me", None, context=False)
        d = data if isinstance(data, dict) else {}
        d = d.get("data") if isinstance(d.get("data"), dict) else (d.get("result") if isinstance(d.get("result"), dict)
                                                                  else d)
        uid = d.get("userId") if isinstance(d, dict) else None
        s = str(uid).strip() if uid not in (None, "") else ""
        return s if re.fullmatch(r"\d{1,20}", s) else None

    def _request(self, method: str, path: str, body: Any = None, *, retry_401: bool = True,
                 context: bool = True) -> tuple[Any, str]:
        # F4 (SPEC v3): kiểm TRƯỚC khi mở kết nối (kể cả trước khi lấy token) — không bao giờ xoá
        why = endpoint_refusal(self.profile, method, path, body)
        if why:
            raise Refused(*why)
        import requests  # noqa: PLC0415
        headers = {"Authorization": f"Bearer {self._ensure_token()}", "Accept": "application/json",
                   "Content-Type": "application/json"}
        if context:
            headers["X-AP-Context"] = f"{self.prof['context']}={self.ad_account_id()}"
        url = f"{self.prof['base']}{path}"
        try:
            r = self._sess().request(method, url, json=body, headers=headers, timeout=self.timeout)
        except (requests.Timeout, requests.ConnectionError) as exc:
            raise TransportTimeout(f"{type(exc).__name__}: {exc}") from exc
        except requests.RequestException as exc:
            raise TransportTimeout(f"{type(exc).__name__}: {exc}") from exc
        rid = ""
        for k, v in (r.headers or {}).items():
            if "request-id" in k.lower():
                rid = str(v)
                break
        self._n += 1
        rid = rid or f"local-{self._n}"
        if r.status_code == 401 and retry_401:
            self._token = None
            return self._request(method, path, body, retry_401=False, context=context)
        if r.status_code == 429:
            ra = r.headers.get("Retry-After") or r.headers.get("RateLimit-Reset")
            try:
                ra_f = float(ra) if ra not in (None, "") else None
            except ValueError:
                ra_f = None
            raise RateLimited(ra_f)
        if r.status_code == 404 and method == "GET":
            return None, rid
        if r.status_code >= 400:
            raise ApiError(r.status_code, r.text[:2000])
        try:
            data = r.json() if (r.text or "").strip() else {}
        except ValueError as exc:
            raise ApiError(None, f"HTTP {r.status_code} nhưng phản hồi không phải JSON: {r.text[:200]}") from exc
        check_payload_error(data)      # 200 kèm lỗi → PayloadError (không rõ đã áp; tạo keyword trùng → tra lại)
        return data, rid

    # ---- đường dẫn
    def _path(self, ref: EntityRef) -> str:
        if self.profile == "v1":
            return {EntityKind.CAMPAIGN: f"/campaigns/{ref.campaign_id}",
                    EntityKind.ADGROUP: f"/adgroups/{ref.adgroup_id}",
                    EntityKind.KEYWORD: f"/keywords/{ref.keyword_id}",
                    EntityKind.NEGATIVE: f"/negative-keywords/{ref.keyword_id}",
                    EntityKind.AD: f"/ads/{ref.keyword_id}"}[ref.kind]
        c = f"/campaigns/{ref.campaign_id}"
        if ref.kind == EntityKind.CAMPAIGN:
            return c
        a = f"{c}/adgroups/{ref.adgroup_id}"
        if ref.kind == EntityKind.ADGROUP:
            return a
        if ref.kind == EntityKind.KEYWORD:
            return f"{a}/targetingkeywords/{ref.keyword_id}"
        if ref.kind == EntityKind.NEGATIVE:
            return f"{a if ref.adgroup_id else c}/negativekeywords/{ref.keyword_id}"
        return f"{a}/ads/{ref.keyword_id}"

    @staticmethod
    def _envelope(data: Any, profile: str) -> Optional[dict]:
        d = (data or {}).get("result" if profile == "v1" else "data") if isinstance(data, dict) else None
        if isinstance(d, list):
            d = d[0] if d else None
        return d if isinstance(d, dict) else None

    def get(self, ref: EntityRef) -> Optional[EntityState]:
        data, _ = self._request("GET", self._path(ref))
        if data is None:
            return None
        d = self._envelope(data, self.profile)
        if d is None:
            return None
        if self.profile == "v1":
            # v1 đánh địa chỉ phẳng theo id → kiểm id cha khớp thực thể (không để id lạc sang camp/ad group khác)
            for fld, want in (("campaignId", ref.campaign_id), ("adGroupId", ref.adgroup_id)):
                got = d.get(fld)
                if ref.kind != EntityKind.CAMPAIGN and want and got not in (None, "") and str(got) != str(want):
                    raise ApiError(None, f"PARENT_MISMATCH: {fld}={got} khác {want} ở {ref.key()}")
            self._raw[ref.key()] = d
            st = self.parse_state_v1(ref, d)
            if ref.kind == EntityKind.ADGROUP:
                st.cpa_goal = self._v1_cpa_goal(ref)
            return st
        return self.parse_state(ref, d)

    def _v1_cpa_goal(self, ref: EntityRef) -> Optional[float]:
        """CPA goal (cpaCap) của ad group qua POST /v1/adgroups/query lọc campaignId (GET theo id trả cpaCap=null —
        xem V1_OPS 'QUERY adgroup.cpa_goal'). Chỉ ĐỌC. Không đọc được / không thấy ad group → None (= không biết;
        thao tác CPA goal vốn bị từ chối ở v1, các thao tác khác không phụ thuộc giá trị này)."""
        if not ref.campaign_id or not ref.adgroup_id:
            return None
        offset = 0
        try:
            while True:
                body = {"filters": [{"field": "campaignId", "operator": "EQUALS", "value": int(ref.campaign_id)}],
                        "pagination": {"offset": offset, "pageSize": 1000, "fetchTotalCount": True}}
                data, _ = self._request("POST", "/adgroups/query", body)
                rows = [r for r in ((data or {}).get("result") or []) if isinstance(r, dict)]
                for r in rows:
                    if str(r.get("id")) == str(ref.adgroup_id):
                        cap = r.get("cpaCap") if isinstance(r.get("cpaCap"), dict) else {}
                        return money(cap.get("value"))
                total = ((data or {}).get("pagination") or {}).get("totalCount")
                offset += len(rows)
                if not rows or (total is not None and offset >= int(total)) or (total is None and len(rows) < 1000):
                    return None
        except (ApiError, TransportTimeout, RateLimited, ValueError):
            return None

    @staticmethod
    def parse_state(ref: EntityRef, d: dict) -> EntityState:
        st = EntityState(ref=ref, name=str(d.get("name") or d.get("text") or ""),
                         status=norm_status(d.get("status")), serving_status=d.get("servingStatus") or d.get("displayStatus"),
                         deleted=bool(d.get("deleted")), modified_at=d.get("modificationTime"))
        if ref.kind == EntityKind.CAMPAIGN:
            st.daily_budget = money(d.get("dailyBudgetAmount"))
            st.currency = _currency_of(d.get("dailyBudgetAmount")) or _currency_of(d.get("budgetAmount"))
            st.adam_id = str(d.get("adamId")) if d.get("adamId") is not None else None
            st.countries = tuple(d.get("countriesOrRegions") or ())
            st.end_time = _norm_time(d.get("endTime"))      # hạn phía nền tảng (I18); None = không đặt
        elif ref.kind == EntityKind.ADGROUP:
            st.default_bid = money(d.get("defaultBidAmount"))
            st.cpa_goal = money(d.get("cpaGoal"))
            st.search_match = d.get("automatedKeywordsOptIn")
            st.currency = _currency_of(d.get("defaultBidAmount"))
        elif ref.kind == EntityKind.KEYWORD:
            st.bid = money(d.get("bidAmount"))
            st.currency = _currency_of(d.get("bidAmount"))
        return st

    @staticmethod
    def parse_state_v1(ref: EntityRef, d: dict) -> EntityState:
        """Payload `result` của v1 → EntityState (hình dạng theo tài liệu + đối chiếu gọi thật 09/11/2026)."""
        st = EntityState(ref=ref, name=str(d.get("name") or d.get("text") or ""),
                         status=norm_status(d.get("status")),
                         serving_status=d.get("displayStatus") or d.get("systemStatus"),
                         deleted=bool(d.get("deleted")), modified_at=d.get("modificationTime"))
        if ref.kind == EntityKind.CAMPAIGN:
            budget = (d.get("dailyBudget") or {}).get("value") if isinstance(d.get("dailyBudget"), dict) else None
            st.daily_budget = money(budget)
            st.currency = _currency_of(budget)
            if str(d.get("promotedObjectType") or "APPSTORE_APP") == "APPSTORE_APP" and d.get("promotedObjectId") is not None:
                st.adam_id = str(d.get("promotedObjectId"))
            tg = d.get("targeting") if isinstance(d.get("targeting"), dict) else {}
            st.countries = tuple(((tg.get("countryOrRegion") or {}).get("include")) or ())
            st.end_time = _norm_time(d.get("endTime"))
        elif ref.kind == EntityKind.ADGROUP:
            bs = d.get("bidStrategy") if isinstance(d.get("bidStrategy"), dict) else {}
            # bid chỉ là "default bid" khi chiến lược là MANUAL_CPT (MAX_CONVERSIONS: bid = trần tự động, khác nghĩa)
            if str(bs.get("bidStrategyType") or "MANUAL_CPT") == "MANUAL_CPT":
                st.default_bid = money(bs.get("bid"))
                st.currency = _currency_of(bs.get("bid"))
            st.cpa_goal = None          # GET theo id trả cpaCap=null → get() đọc bù qua POST /adgroups/query
            st.search_match = d.get("automatedKeywordsOptIn")
        elif ref.kind == EntityKind.KEYWORD:
            st.bid = money(d.get("bid"))
            st.currency = _currency_of(d.get("bid"))
        return st

    def set_field(self, ref: EntityRef, field: Field, value: Any) -> str:
        method, path, body = self.build_set(ref, field, value)
        _, rid = self._request(method, path, body)
        return rid

    def build_set(self, ref: EntityRef, field: Field, value: Any) -> tuple[str, str, Any]:
        """(method, path, body) cho đúng MỘT trường — tách riêng để selftest kiểm hình dạng body."""
        if self.profile == "v1":
            return self._build_set_v1(ref, field, value)
        why = self.unsupported(ref.kind, field, Op.SET)
        if why:
            raise Refused("UNSUPPORTED_ON_PROFILE", why)
        if ref.kind == EntityKind.NEGATIVE:
            # F3: v5 sửa negative hàng loạt theo id (camp hoặc ad group) — chỉ `status` ACTIVE / PAUSED
            scope = (f"/campaigns/{ref.campaign_id}/adgroups/{ref.adgroup_id}" if ref.adgroup_id
                     else f"/campaigns/{ref.campaign_id}")
            return "PUT", f"{scope}/negativekeywords/bulk", [
                {"id": int(ref.keyword_id), "status": "ACTIVE" if norm_status(value) == "ENABLED" else "PAUSED"}]
        if ref.kind == EntityKind.CAMPAIGN:
            inner = ({"dailyBudgetAmount": _amount(value)} if field == Field.DAILY_BUDGET else {"status": value})
            body = {"campaign": inner} if self.prof["wrap_campaign_put"] else inner
            return "PUT", self._path(ref), body
        if ref.kind == EntityKind.ADGROUP:
            body = {Field.DEFAULT_BID: lambda: {"defaultBidAmount": _amount(value)},
                    Field.CPA_GOAL: lambda: {"cpaGoal": _amount(value)},
                    Field.STATUS: lambda: {"status": value},
                    Field.SEARCH_MATCH: lambda: {"automatedKeywordsOptIn": bool(value)}}[field]()
            return "PUT", self._path(ref), body
        if ref.kind == EntityKind.KEYWORD:
            item: dict[str, Any] = {"id": int(ref.keyword_id)}
            if field == Field.BID:
                item["bidAmount"] = _amount(value)
            else:
                item["status"] = "ACTIVE" if norm_status(value) == "ENABLED" else "PAUSED"
            return "PUT", f"/campaigns/{ref.campaign_id}/adgroups/{ref.adgroup_id}/targetingkeywords/bulk", [item]
        if ref.kind == EntityKind.AD:
            return "PUT", self._path(ref), {"status": value}
        raise ApiError(None, f"không có đường ghi cho {ref.kind}")

    def _build_set_v1(self, ref: EntityRef, field: Field, value: Any) -> tuple[str, str, Any]:
        why = self.unsupported(ref.kind, field, Op.SET)
        if why:
            raise Refused("UNSUPPORTED_ON_PROFILE", f"v1: {why}")
        path = self._path(ref)
        if ref.kind == EntityKind.NEGATIVE:
            return "PUT", path, {"status": _v1_status(value)}       # F3: NegativeKeywordUpdate chỉ nhận status
        if ref.kind == EntityKind.CAMPAIGN:
            if field == Field.DAILY_BUDGET:
                return "PUT", path, {"dailyBudget": {"value": _amount(value)}}
            if _fval(field) == END_TIME:
                iso = _norm_time(value)
                if iso is None:
                    raise Refused("BAD_VALUE", "endTime phải là thời điểm ISO (UTC).")
                return "PUT", path, {"endTime": iso}
            return "PUT", path, {"status": _v1_status(value)}
        if ref.kind == EntityKind.ADGROUP:
            if field == Field.DEFAULT_BID:
                raw = self._raw.get(ref.key()) or {}
                bs = raw.get("bidStrategy") if isinstance(raw.get("bidStrategy"), dict) else None
                typ = str((bs or {}).get("bidStrategyType") or "")
                if typ != "MANUAL_CPT":
                    # Gửi cặp MANUAL_CPT/TAP lên ad group đang chạy chiến lược khác = ĐỔI chiến lược bid (CẤM).
                    raise Refused("BID_STRATEGY_NOT_MANUAL",
                                  f"Ad group {ref.adgroup_id} đọc live có bidStrategyType={typ or '?'} — writer chỉ đổi "
                                  "bid khi chiến lược là MANUAL_CPT (không đổi chiến lược).")
                return "PUT", path, {"bidStrategy": {"bidStrategyType": "MANUAL_CPT", "bidStrategyGoal": "TAP",
                                                     "bid": _amount(value)}}
            if field == Field.SEARCH_MATCH:
                return "PUT", path, {"automatedKeywordsOptIn": bool(value)}
            return "PUT", path, {"status": _v1_status(value)}
        if ref.kind == EntityKind.KEYWORD:
            if field == Field.BID:
                return "PUT", path, {"bid": _amount(value)}
            return "PUT", path, {"status": _v1_status(value)}
        if ref.kind == EntityKind.AD:
            return "PUT", path, {"status": _v1_status(value)}
        raise ApiError(None, f"không có đường ghi v1 cho {ref.kind}")

    def build_create(self, kind: EntityKind, parent: Optional[EntityRef], payload: dict) -> list[tuple[str, str, Any]]:
        """Các lệnh (method, path, body) của một lần TẠO — selftest kiểm hình dạng, không mạng. Lệnh AD trả 2 bước
        (creative từ CPP có sẵn, rồi ad); body bước 2 dùng "<creativeId>" làm chỗ giữ."""
        p = payload
        if self.profile == "v1":
            if kind == EntityKind.KEYWORD:
                return [("POST", "/keywords", {"adGroupId": int(parent.adgroup_id), "text": p["text"],
                                               "matchType": p["matchType"], "bid": _amount(p["bidAmount"]),
                                               "status": _v1_status(p.get("status", "ENABLED"))})]
            if kind == EntityKind.NEGATIVE:
                scope = ({"adGroupId": int(parent.adgroup_id)} if parent.kind == EntityKind.ADGROUP
                         else {"campaignId": int(parent.campaign_id)})
                return [("POST", "/negative-keywords", {**scope, "text": p["text"], "matchType": "EXACT",
                                                        "status": "ENABLED"})]
            if kind == EntityKind.ADGROUP:
                targeting = None
                td = p.get("targetingDimensions")
                if td:
                    # Chỉ ánh xạ chiều đã đối chiếu tài liệu v1 (get-adgroups-_id_: targeting.appDownloader.include =
                    # adamId): v5 appDownloaders.included → v1 appDownloader.include. Chiều khác / có excluded → từ chối.
                    ad = td.get("appDownloaders") if isinstance(td, dict) else None
                    if set(td) != {"appDownloaders"} or not isinstance(ad, dict) or ad.get("excluded") \
                            or not ad.get("included"):
                        raise Refused("UNSUPPORTED_ON_PROFILE", "v1: chỉ ánh xạ targetingDimensions.appDownloaders"
                                                                ".included → targeting.appDownloader.include.")
                    targeting = {"appDownloader": {"include": [str(x) for x in ad["included"]]}}
                body = {"campaignId": int(parent.campaign_id), "name": p["name"], "status": "PAUSED",
                        "pricingModel": _pricing_model("v1", p.get("pricingModel")),
                        "bidStrategy": {"bidStrategyType": "MANUAL_CPT", "bidStrategyGoal": "TAP",
                                        "bid": _amount(p["defaultBidAmount"])},
                        "automatedKeywordsOptIn": bool(p.get("automatedKeywordsOptIn")),
                        "startTime": p.get("startTime") or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000")}
                if targeting:
                    body["targeting"] = targeting
                return [("POST", "/adgroups", body)]
            if kind == EntityKind.CAMPAIGN:
                start = datetime.now(timezone.utc)
                body = {"name": p["name"], "adAccountId": int(self.ad_account_id()), "status": "PAUSED",
                        "billingEvent": "TAPS",
                        "promotedObjectType": "APPSTORE_APP", "promotedObjectId": str(p["adamId"]),
                        "startTime": p.get("startTime") or start.strftime("%Y-%m-%dT%H:%M:%S.000"),
                        "endTime": p.get("endTime") or start.replace(year=start.year + 5).strftime("%Y-%m-%dT%H:%M:%S.000"),
                        "dailyBudget": {"value": _amount(p["dailyBudgetAmount"])},
                        "targeting": {"countryOrRegion": {"include": list(p["countriesOrRegions"])},
                                      "supplyPlacement": {"include": ["APPSTORE_SEARCH_RESULTS"]}},
                        "bidStrategy": {"bidStrategyType": "MANUAL_CPT", "bidStrategyGoal": "TAP"}}
                return [("POST", "/campaigns", body)]
            if kind == EntityKind.AD:
                return [("POST", "/creatives", {"name": p["name"], "creativeType": "CUSTOM_PRODUCT_PAGE",
                                                "creativeSpec": {},
                                                "destination": {"destinationType": "APP_STORE_PRODUCT_PAGE",
                                                                "parameters": {"adamId": "<adamId>",
                                                                               "productPageId": p["productPageId"]}}}),
                        ("POST", "/ads", {"name": p["name"], "adGroupId": int(parent.adgroup_id),
                                          "creativeId": "<creativeId>", "status": _v1_status(p.get("status", "ENABLED"))})]
            raise ApiError(None, f"không tạo được {kind}")
        if kind == EntityKind.KEYWORD:
            return [("POST", f"{self._path(parent)}/targetingkeywords/bulk",
                     [{"text": p["text"], "matchType": p["matchType"], "bidAmount": _amount(p["bidAmount"]),
                       "status": "ACTIVE" if p.get("status", "ENABLED") == "ENABLED" else "PAUSED"}])]
        if kind == EntityKind.NEGATIVE:
            return [("POST", f"{self._path(parent)}/negativekeywords/bulk", [{"text": p["text"], "matchType": "EXACT"}])]
        if kind == EntityKind.ADGROUP:
            body = {"name": p["name"], "status": "PAUSED", "pricingModel": _pricing_model("v5", p.get("pricingModel")),
                    "defaultBidAmount": _amount(p["defaultBidAmount"]),
                    "automatedKeywordsOptIn": bool(p.get("automatedKeywordsOptIn")),
                    "startTime": p.get("startTime") or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000")}
            if p.get("targetingDimensions"):
                body["targetingDimensions"] = p["targetingDimensions"]
            return [("POST", f"/campaigns/{parent.campaign_id}/adgroups", body)]
        if kind == EntityKind.CAMPAIGN:
            body = {"name": p["name"], "adamId": int(p["adamId"]), "countriesOrRegions": p["countriesOrRegions"],
                    "dailyBudgetAmount": _amount(p["dailyBudgetAmount"]), "status": "PAUSED",
                    "adChannelType": p.get("adChannelType", "SEARCH"),
                    "supplySources": p.get("supplySources", ["APPSTORE_SEARCH_RESULTS"]),
                    "billingEvent": p.get("billingEvent", "TAPS")}
            for tk in ("startTime", "endTime"):       # I18: hạn phía nền tảng (camp test / chuyên đề)
                if p.get(tk):
                    body[tk] = p[tk]
            return [("POST", "/campaigns", body)]
        if kind == EntityKind.AD:
            return [("POST", "/creatives", {"adamId": "<adamId>", "name": p["name"], "type": "CUSTOM_PRODUCT_PAGE",
                                            "productPageId": p["productPageId"]}),
                    ("POST", f"{self._path(parent)}/ads", {"name": p["name"], "creativeId": "<creativeId>",
                                                            "status": p.get("status", "ENABLED")})]
        raise ApiError(None, f"không tạo được {kind}")

    def create(self, kind: EntityKind, parent: Optional[EntityRef], payload: dict) -> tuple[str, str]:
        steps = self.build_create(kind, parent, payload)
        env = "result" if self.profile == "v1" else "data"
        if kind == EntityKind.AD:
            # ad tham chiếu creative; creative dựng từ CPP CÓ SẴN (productPageId) — không tạo CPP mới.
            camp = self.get(EntityRef(EntityKind.CAMPAIGN, parent.campaign_id))
            if camp is None or not camp.adam_id:
                raise ApiError(400, "không đọc được adamId của campaign cha")
            (m1, p1, b1), (m2, p2, b2) = steps
            b1 = json.loads(json.dumps(b1).replace('"<adamId>"', json.dumps(
                str(camp.adam_id) if self.profile == "v1" else int(camp.adam_id))))
            cdata, _ = self._request(m1, p1, b1)
            cid_ = ((cdata or {}).get(env) or {}).get("id")
            if cid_ is None:
                raise ApiError(None, f"tạo creative không có id: {json.dumps(cdata)[:300]}")
            b2 = dict(b2, creativeId=cid_)
            data, rid = self._request(m2, p2, b2)
        else:
            (m, path, body), = steps
            data, rid = self._request(m, path, body)
        d = (data or {}).get(env)
        if isinstance(d, list):
            d = d[0] if d else None
        if isinstance(d, dict) and "data" in d and isinstance(d.get("data"), dict) and d.get("id") is None:
            d = d["data"]
        if not isinstance(d, dict) or d.get("id") is None:
            raise ApiError(None, f"phản hồi tạo không có id: {json.dumps(data)[:300]}")
        return str(d["id"]), rid

    # ---- đọc danh sách (SPEC v3): tìm camp theo tên / ngân sách live cùng thị trường; tra keyword / negative trùng
    def _paged(self, method: str, path: str, body_of: Callable[[int], Any]) -> list[dict]:
        rows: list[dict] = []
        offset = 0
        env = "result" if self.profile == "v1" else "data"
        while True:
            data, _ = self._request(method, path if method == "POST" else f"{path}?limit=1000&offset={offset}",
                                    body_of(offset) if method == "POST" else None)
            page = (data or {}).get(env) if isinstance(data, dict) else None
            page = [r for r in (page or []) if isinstance(r, dict)] if isinstance(page, list) else []
            rows.extend(page)
            pg = (data or {}).get("pagination") if isinstance(data, dict) else None
            total = (pg or {}).get("totalCount", (pg or {}).get("totalResults")) if isinstance(pg, dict) else None
            offset += len(page)
            if not page or (total is not None and offset >= int(total)) or (total is None and len(page) < 1000):
                return rows
            if offset > 100_000:
                raise ApiError(None, "danh sách quá dài (> 100.000 dòng) — dừng đọc")

    def find_campaigns(self, name: Optional[str] = None) -> list[EntityState]:
        """Camp của org (lọc theo tên khi có). v5: POST /campaigns/find; v1: POST /campaigns/query. Chỉ ĐỌC."""
        if self.profile == "v1":
            flt = [{"field": "name", "operator": "EQUALS", "value": name}] if name is not None else []
            rows = self._paged("POST", "/campaigns/query", lambda off: {
                "filters": flt, "pagination": {"offset": off, "pageSize": 1000, "fetchTotalCount": True}})
            parse = self.parse_state_v1
        else:
            cond = [{"field": "name", "operator": "EQUALS", "values": [name]}] if name is not None else []
            rows = self._paged("POST", "/campaigns/find", lambda off: {
                "conditions": cond, "pagination": {"offset": off, "limit": 1000}})
            parse = self.parse_state
        out = []
        for r in rows:
            if r.get("id") is None:
                continue
            out.append(parse(EntityRef(EntityKind.CAMPAIGN, str(r["id"])), r))
        return out

    def find_keywords(self, kind: EntityKind, parent: EntityRef, text: str, match_type: str) -> list[EntityState]:
        """Keyword / negative cùng chữ + matchType dưới `parent` (tra bản trùng sau HTTP 200 kèm lỗi). Chỉ ĐỌC."""
        kind = EntityKind(kind)
        agid = parent.adgroup_id if parent.kind == EntityKind.ADGROUP else None
        if self.profile == "v1":
            field_, val = ("adGroupId", int(agid)) if agid else ("campaignId", int(parent.campaign_id))
            path = "/keywords/query" if kind == EntityKind.KEYWORD else "/negative-keywords/query"
            rows = self._paged("POST", path, lambda off: {
                "filters": [{"field": field_, "operator": "EQUALS", "value": val}],
                "pagination": {"offset": off, "pageSize": 1000, "fetchTotalCount": True}})
            parse = self.parse_state_v1
        else:
            base = f"/campaigns/{parent.campaign_id}" + (f"/adgroups/{agid}" if agid else "")
            path = f"{base}/targetingkeywords" if kind == EntityKind.KEYWORD else f"{base}/negativekeywords"
            rows = self._paged("GET", path, lambda off: None)
            parse = self.parse_state
        want_t, want_m = str(text or "").strip().lower(), str(match_type or "").strip().upper()
        out = []
        for r in rows:
            if r.get("id") is None or str(r.get("text") or "").strip().lower() != want_t \
                    or str(r.get("matchType") or "").strip().upper() != want_m:
                continue
            ref = EntityRef(kind, str(r.get("campaignId") or parent.campaign_id),
                            str(r.get("adGroupId")) if r.get("adGroupId") not in (None, "") else agid,
                            str(r["id"]), want_t, want_m)
            out.append(parse(ref, r))
        return out


# ============================================================== CLI
def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", "-P", help="Mã sản phẩm (bắt buộc)")
    ap.add_argument("--campaign-id")
    ap.add_argument("--adgroup-id")
    ap.add_argument("--keyword-id")
    ap.add_argument("--field", choices=[f.value for f in Field if f != Field.EXISTENCE])
    ap.add_argument("--value")
    ap.add_argument("--expect-before", help="So-và-đặt: live phải bằng số/trạng thái này")
    ap.add_argument("--kpi", type=float, help="KPI CPI (USD) — trần tuyệt đối bid/CPA goal")
    ap.add_argument("--month-budget", type=float, help="Ngân sách tháng (USD) — trần 150%% cho lệnh tăng chi")
    ap.add_argument("--month-projection-after", type=float, help="Spend tháng dự phóng SAU lệnh (USD)")
    ap.add_argument("--apply", action="store_true", help="GHI THẬT. Không có = chạy thử (chỉ đọc)")
    ap.add_argument("--reason")
    ap.add_argument("--action-id")
    ap.add_argument("--permit")
    ap.add_argument("--manual-order", help="Handle người ra lệnh tay (thay cho --action-id)")
    ap.add_argument("--actor")
    ap.add_argument("--allow-unproven", action="store_true",
                    help="Lệnh tay: chấp nhận gửi thao tác ghi CHƯA chứng minh trên profile (mọi lệnh ghi v1 tới khi "
                         "có chìa ghi + tự kiểm). Thiếu cờ này writer từ chối WRITE_UNPROVEN.")
    ap.add_argument("--profile", default=None, choices=sorted(PROFILES),
                    help="v5 (mặc định tới 25/01/2027) | v1 (mặc định từ 26/01/2027 — ngày Apple tắt v5; v5 bị từ chối)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--selftest", action="store_true", help="Kiểm offline (client giả, không mạng)")
    return ap


def _parse_value(field: Field, raw: Optional[str]) -> Any:
    if raw is None:
        return None
    if _fval(field) == END_TIME:
        iso = _norm_time(raw)
        if iso is None:
            raise Refused("BAD_VALUE", f"endTime {raw!r} không đọc được: dùng YYYY-MM-DD hoặc ISO (UTC).")
        return iso
    if field == Field.STATUS:
        return norm_status(raw)
    if field == Field.SEARCH_MATCH:
        return _as_bool(raw)
    v = money(raw)
    if v is None and str(raw).strip():
        raise Refused("BAD_VALUE", f"Số tiền {raw!r} không đọc được: chỉ nhận số dấu chấm thập phân (vd 120.50), "
                                   "không dấu phẩy (120,5 / 1,200.50 mơ hồ).")
    return v


def request_from_args(a: argparse.Namespace) -> WriteRequest:
    if a.keyword_id:
        ref = EntityRef(EntityKind.KEYWORD, str(a.campaign_id or ""), str(a.adgroup_id or ""), str(a.keyword_id))
    elif a.adgroup_id:
        ref = EntityRef(EntityKind.ADGROUP, str(a.campaign_id or ""), str(a.adgroup_id))
    else:
        ref = EntityRef(EntityKind.CAMPAIGN, str(a.campaign_id or ""))
    f = Field(a.field) if a.field else Field.STATUS
    return WriteRequest(product=a.product or "", entity=ref, field=f, op=Op.SET, value=_parse_value(f, a.value),
                        expect_before=_parse_value(f, a.expect_before), kpi_cpi=a.kpi, month_budget=a.month_budget,
                        month_projection_after=a.month_projection_after, apply=bool(a.apply), action_id=a.action_id,
                        permit=a.permit, manual_order=a.manual_order, reason=a.reason or "",
                        actor=a.actor or _default_actor(), allow_unproven=bool(getattr(a, "allow_unproven", False)))


def _cli_client(a: argparse.Namespace, spec: dict) -> HttpAsaClient:
    import registry
    if a.apply:
        found = discover_write_key(spec["org_id"])          # D7: .secrets riêng org > mặc định > config/ khớp orgId
        if found["path"] is None:
            raise Refused("NO_CREDENTIALS", f"Không có chìa Apple Ads ghi dùng được trên máy này: {found['error']}.")
        creds = Path(found["path"])
    else:
        rel = registry.project_field_or_none("asa_credentials", spec["code"])
        creds = registry.repo_root() / (str(rel) if rel else "config/asa-api-credentials.json")
    if not creds.exists():
        raise Refused("NO_CREDENTIALS", f"Không thấy chìa Apple Ads ({'ghi' if a.apply else 'đọc'}) trên máy này"
                      + (f" ({M.WRITE_CREDENTIALS_ORG_FILE.format(org=spec['org_id'])} hoặc "
                         f"{M.WRITE_CREDENTIALS_FILE})." if a.apply else "."))
    return HttpAsaClient(creds, spec["org_id"], profile=a.profile)


def _exit_code(status: WriteStatus) -> int:
    return {WriteStatus.APPLIED: EXIT_OK, WriteStatus.ALREADY_APPLIED: EXIT_OK, WriteStatus.DRY_RUN: EXIT_OK,
            WriteStatus.REFUSED: EXIT_REFUSED, WriteStatus.READBACK_MISMATCH: EXIT_READBACK}.get(status, EXIT_API)


def run_selftest() -> int:
    import shutil
    import tempfile
    from asa_autopilot._selftests import run_area
    tmp = Path(tempfile.mkdtemp(prefix="asa_writer_selftest_"))
    try:
        p, t, fails = run_area("writer", tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    for f in fails:
        print(f"  FAIL {f}")
    print(f"[{'OK ' if p == t and t else 'ĐỎ'}] writer: {p}/{t}")
    return 0 if p == t and t else 1


def main(argv: Optional[list[str]] = None) -> int:
    a = build_parser().parse_args(argv)
    if a.selftest:
        return run_selftest()
    try:
        req = request_from_args(a)
    except Refused as exc:
        _print(a, WriteResult(status=WriteStatus.REFUSED, refused_reason=exc.code, detail=str(exc)))
        return EXIT_REFUSED
    log_dir = None
    permit_key = None
    try:
        spec = product_spec(req.product)
        from asa_autopilot import paths
        log_dir = paths.writer_log_dir(spec["code"], ensure=True)
        if a.apply and a.action_id:
            try:
                from asa_autopilot.core import ledger
                permit_key = ledger.read_key(paths.secrets_dir(), "permit")
            except Exception:  # noqa: BLE001 — thiếu chìa = giấy phép không kiểm được → write() từ chối
                permit_key = None
        client = _cli_client(a, spec)
    except Refused as exc:
        if exc.code in ("MISSING_PRODUCT", "PRODUCT_UNKNOWN", "PRODUCT_NO_ASA"):
            client = _NullClient()          # write() tự từ chối lại và ghi sổ chung (Portfolio)
        else:
            _print(a, WriteResult(status=WriteStatus.REFUSED, refused_reason=exc.code, detail=str(exc)))
            return EXIT_REFUSED
    res = write(req, client, log_dir=log_dir, permit_key=permit_key)
    _print(a, res)
    return _exit_code(res.status)


class _NullClient:
    verified = False
    org_id = None
    profile = "none"

    def get(self, ref):
        raise ApiError(None, "không có client")

    def set_field(self, ref, field, value):
        raise ApiError(None, "không có client")

    def create(self, kind, parent, payload):
        raise ApiError(None, "không có client")


def _print(a: argparse.Namespace, res: WriteResult) -> None:
    d = {"status": res.status.value, "before_live": _jsonable(res.before_live), "after_live": _jsonable(res.after_live),
         "created_id": res.created_id, "request_ids": res.request_ids, "refused_reason": res.refused_reason,
         "detail": res.detail, "sends": res.sends}
    if a.json:
        print(json.dumps(d, ensure_ascii=False))
    else:
        print(f"{res.status.value}" + (f" [{res.refused_reason}]" if res.refused_reason else "") + f" — {res.detail}")


if __name__ == "__main__":
    sys.exit(main())
