"""Kiểu dữ liệu dùng chung của UAC Autopilot — HỢP ĐỒNG giữa các module (P0b).

File này chỉ dùng thư viện chuẩn và KHÔNG chứa giá trị riêng sản phẩm nào (mã sản phẩm, tài
khoản, app_id, thị trường, KPI, tiền tệ, tên người). Mọi module khác của gói import từ đây:

    from uac_autopilot import types as T

Quy ước chung (xem hợp đồng đầy đủ ở contract.md của P0b):
- Tiền luôn ở ĐƠN VỊ TIỀN CỦA TÀI KHOẢN (float), KHÔNG micros. Chỉ writer đổi sang micros.
- Thời điểm là `datetime` có múi giờ (UTC khi ghi sổ, ISO 8601 `+00:00`); ngày dữ liệu là
  `date` theo múi giờ TÀI KHOẢN.
- Trường đòn bẩy dùng đúng tên của writer: `target_cpa` · `daily_budget` · `status`.
- Enum là `str`, giá trị = tên (ghi JSON thẳng được).

Lưu ý tên file: `types.py` trùng tên module chuẩn `types`. Mọi file CHẠY TRỰC TIẾP trong
`scripts/uac_autopilot/` (run.py, selftest.py) PHẢI gỡ thư mục của chính nó khỏi `sys.path`
trước mọi import khác — xem `BOOTSTRAP_SNIPPET` bên dưới (đặt ngay sau docstring; vì thế file chạy
trực tiếp KHÔNG dùng `from __future__`). Module thường không có `__main__`. Không bao giờ chạy Python với
thư mục làm việc = scripts/uac_autopilot (`''` trên sys.path cũng che `types` chuẩn).
"""
from __future__ import annotations

import dataclasses
import enum
import hashlib
import hmac
import json
import re
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from typing import Any, Callable, Iterable, Mapping, NamedTuple, Optional, Protocol, TypedDict, runtime_checkable

SCHEMA_VERSION = 1
# Control file: v1 (chỉ camp + ô) và v2 (SPEC v3 §C.2: role / segment / ad_groups / ignore / unmanaged_assign /
# structure). Khoá v2 không làm hỏng file v1; file v1 vẫn hợp lệ nguyên văn (tương thích ngược).
CONTROL_SCHEMA_VERSIONS = (1, 2)

# Đoạn mở đầu BẮT BUỘC cho file chạy trực tiếp trong gói (run.py, selftest.py). Không import
# gì trước nó: `pathlib`, `re`, `dataclasses` đều kéo theo `types` của thư viện chuẩn.
BOOTSTRAP_SNIPPET = '''\
import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_sys.path[:] = [p for p in _sys.path
                if _os.path.normcase(_os.path.abspath(p or _os.curdir)) != _os.path.normcase(_HERE)]
_SCRIPTS = _os.path.dirname(_HERE)
if _SCRIPTS not in _sys.path:
    _sys.path.insert(0, _SCRIPTS)
'''

# ----------------------------------------------------------------------------- hằng số định dạng
# Chữ số ASCII + \Z (không nhận chữ số Unicode như '١٢٣', không nhận xuống dòng cuối chuỗi).
ACTION_ID_RE = re.compile(r"^GA-([A-Z0-9]{2,8})-([0-9]{8})-([0-9]{2,4})\Z")   # trùng writer
HANDLE_RE = re.compile(r"^[A-Za-z][A-Za-z0-9._-]{1,39}\Z")                    # trùng writer
TOKEN_RE = re.compile(r"^[A-Z2-7]{10}$")                                # base32 RFC 4648, 10 ký tự
CONFIRM_CODE_RE = re.compile(r"^[0-9]{6}\Z")                            # mã xác nhận lệnh tay
CELL_ID_RE = re.compile(r"^[A-Za-z0-9_-]{1,24}\|(android|ios)\|[a-z_]{2,24}$")
CAMPAIGN_ID_RE = re.compile(r"^[0-9]{1,20}$")
CUSTOMER_ID_RE = re.compile(r"^[0-9]{10}$")
MONTH_RE = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
GENESIS_HASH = "0" * 64

CONTROL_FILE_NAME = "google_uac_control.json"           # trong product_info_dir("ua-campaign-specs")
CONTROL_SUBDIR = "ua-campaign-specs"
POLICY_FILE_NAME = "uac_autopilot.json"                 # trong config/
AUDIT_AREA = "uac-autopilot"                            # products/<MÃ>/Audited/uac-autopilot/…
SECRETS_PARTS = (".secrets", "uac-autopilot")           # repo_root()/.secrets/uac-autopilot (khoá HMAC của MÁY, tự sinh khi install)
SECRET_KEY_NAMES = ("ledger", "approval", "permit", "account")  # <name>-hmac.key
APPROVERS_FILE = "approvers.json"
BOT_ACTOR_PREFIX = "uac-autopilot@"                     # actor của executor trong sổ: uac-autopilot@<host>
WRITER_SCRIPT_REL = "scripts/google_ads_update.py"


# ------------------------------------------------------------------------------------- enum
class Mode(str, enum.Enum):
    """Chế độ sản phẩm / camp. Thứ tự: OFF < SHADOW < APPROVE < AUTO; hiệu lực = min mọi tầng."""
    OFF = "OFF"
    SHADOW = "SHADOW"
    APPROVE = "APPROVE"
    AUTO = "AUTO"

    @property
    def rank(self) -> int:
        return _MODE_RANK[self]

    @classmethod
    def parse(cls, value: Any) -> "Mode":
        if isinstance(value, cls):
            return value
        if isinstance(value, enum.Enum):
            value = value.value
        return cls(str(value).strip().upper())


_MODE_RANK = {Mode.OFF: 0, Mode.SHADOW: 1, Mode.APPROVE: 2, Mode.AUTO: 3}


def mode_min(*modes: Mode) -> Mode:
    """Chế độ hiệu lực = chế độ THẤP nhất trong các tầng (global kill, control, camp, kích hoạt…)."""
    ms = [Mode.parse(m) for m in modes if m is not None]
    return min(ms, key=lambda m: m.rank) if ms else Mode.OFF


class Field(str, enum.Enum):
    TARGET_CPA = "target_cpa"
    DAILY_BUDGET = "daily_budget"
    STATUS = "status"
    # Chữ quảng cáo (headline/description) của MỘT ad — LuongTD mở ngoại lệ 10/11/2026 (SPEC v2 §E, rep_35). OPT-IN:
    # chỉ bật khi control khai tường minh trong `allowed_levers` + `text_languages` (mặc định = 3 đòn tiền/trạng thái,
    # DEFAULT_LEVERS). Giá trị before/after = {"ad_id", "field_type", "texts": [5 dòng]} — không phải số.
    TEXT_ASSETS = "text_assets"
    # Đòn CẤU TRÚC (SPEC v3 §A, LuongTD cấp quyền 11/11/2026: máy được tạo / tạm dừng / bật lại camp, ad group, ad;
    # KHÔNG BAO GIỜ xoá). OPT-IN theo camp như text_assets — không nằm trong DEFAULT_LEVERS. `end_date` chỉ có ở camp
    # máy tạo đăng ký purpose test / thematic (config.effective_control), control khai tay không được bật.
    CAMPAIGN_CLONE = "campaign_clone"       # camp này được làm NGUỒN nhân bản (lệnh ghi đặt campaign_id = nguồn)
    AD_GROUP_CREATE = "ad_group_create"     # tạo ad group trong camp này (campaign_id = camp chứa)
    AD_GROUP_STATUS = "ad_group_status"     # tạm dừng / bật MỘT ad group của camp
    AD_STATUS = "ad_status"                 # tạm dừng / bật MỘT ad của camp
    END_DATE = "end_date"                   # ngày kết thúc phía nền tảng (end_date_time) của camp máy tạo


# Đòn bẩy mặc định khi camp KHÔNG khai allowed_levers — KHÔNG gồm text_assets (thêm enum không được tự bật đòn mới).
DEFAULT_LEVERS = ("daily_budget", "target_cpa", "status")
TEXT_FIELD_TYPES = ("HEADLINE", "DESCRIPTION")
# Đòn cấu trúc (§A.5.3-a) — lệnh tạo (giá trị = spec JSON) · lệnh trạng thái thực thể con · hạn phía nền tảng.
CREATE_FIELDS = frozenset({Field.CAMPAIGN_CLONE, Field.AD_GROUP_CREATE})
ENTITY_STATUS_FIELDS = frozenset({Field.AD_GROUP_STATUS, Field.AD_STATUS})
STRUCT_FIELDS = CREATE_FIELDS | ENTITY_STATUS_FIELDS | frozenset({Field.END_DATE})
# Đòn control khai tay được bật (end_date KHÔNG — chỉ camp máy tạo purpose test / thematic có, qua effective_control).
DECLARABLE_STRUCT_LEVERS = ("ad_group_status", "ad_status", "ad_group_create", "campaign_clone")
STATUS_VALUES = ("ENABLED", "PAUSED")       # trạng thái máy được đặt — KHÔNG BAO GIỜ REMOVED (không bao giờ xoá)


def is_text_field(field_: Any) -> bool:
    try:
        return Field(field_) is Field.TEXT_ASSETS
    except (ValueError, TypeError):
        return False


def is_struct_field(field_: Any) -> bool:
    """Đòn cấu trúc (tạo camp / ad group, trạng thái ad group / ad, hạn camp) — không phải đòn tiền / trạng thái camp."""
    try:
        return Field(field_) in STRUCT_FIELDS
    except (ValueError, TypeError):
        return False


def _status_of(v: Any) -> str:
    """Trạng thái trong giá trị đòn: chuỗi ("ENABLED") hoặc dict {"status": …} của lệnh trạng thái ad group / ad."""
    if isinstance(v, Mapping):
        v = v.get("status")
    return str(v or "").strip().upper()


def _date_of(v: Any) -> Optional[date]:
    if isinstance(v, Mapping):
        v = v.get("end_date")
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    try:
        return date.fromisoformat(str(v or "")[:10])
    except ValueError:
        return None


class Direction(str, enum.Enum):
    """Chiều theo TÁC ĐỘNG LÊN CHI: UP = làm tăng chi (tăng ngân sách, tăng tCPA, bật camp)."""
    UP = "UP"
    DOWN = "DOWN"
    NONE = "NONE"


def direction_of(field_: "Field | str", before: Any, after: Any) -> Direction:
    f = Field(field_)
    if f is Field.TEXT_ASSETS:
        return Direction.NONE           # thay chữ không đổi chi (phân lớp riêng: text_swap.class + cửa sổ VETO)
    if f in CREATE_FIELDS:
        return Direction.NONE           # tạo ở trạng thái KHÔNG chi tiền (I3); BẬT là lệnh riêng chiều UP
    if f is Field.END_DATE:
        b, a = _date_of(before), _date_of(after)
        if a is None or a == b:
            return Direction.NONE
        if b is None:
            return Direction.DOWN       # đặt hạn cho camp chưa có hạn = rút ngắn (camp tự dừng sớm hơn)
        return Direction.UP if a > b else Direction.DOWN    # gia hạn = thêm ngày chi (I18: qua trần cam kết test)
    if f in (Field.STATUS, Field.AD_GROUP_STATUS, Field.AD_STATUS):
        b, a = _status_of(before), _status_of(after)
        if b == a:
            return Direction.NONE
        return Direction.UP if a == "ENABLED" else Direction.DOWN
    try:
        b, a = float(before), float(after)
    except (TypeError, ValueError):
        return Direction.NONE
    if a > b:
        return Direction.UP
    if a < b:
        return Direction.DOWN
    return Direction.NONE


class Platform(str, enum.Enum):
    ANDROID = "android"
    IOS = "ios"


class CellRegime(str, enum.Enum):
    SCALE = "SCALE"
    NEUTRAL = "NEUTRAL"
    CPI_DOWN = "CPI_DOWN"
    REPAIR = "REPAIR"


class BindingState(str, enum.Enum):
    BINDING = "BINDING"     # b = CPI14 / tCPA ≥ 0,92
    SLACK = "SLACK"         # b ≤ 0,87
    MIDDLE = "MIDDLE"
    UNKNOWN = "UNKNOWN"     # không có tCPA / không đủ conversion


class BudgetState(str, enum.Enum):
    LIMITED = "LIMITED"         # D01: U7 cao hoặc Google báo LIMITED_BY_BUDGET
    NOT_LIMITED = "NOT_LIMITED"
    UNKNOWN = "UNKNOWN"


class QualityState(str, enum.Enum):
    GREEN = "GREEN"                 # XANH
    AMBER = "AMBER"                 # VÀNG
    RED = "RED"                     # ĐỎ (xem QualityCause)
    INSUFFICIENT = "INSUFFICIENT"   # THIẾU MẪU (n < ngưỡng)
    DATA_MISSING = "DATA_MISSING"   # MẤT DỮ LIỆU
    NO_BASELINE = "NO_BASELINE"     # CHƯA CÓ NỀN
    NOT_MEASURED = "NOT_MEASURED"   # sản phẩm không có nguồn chất lượng cấp camp (dùng cấp ô)


QUALITY_LABEL_VI = {
    QualityState.GREEN: "XANH", QualityState.AMBER: "VÀNG", QualityState.RED: "ĐỎ",
    QualityState.INSUFFICIENT: "THIẾU MẪU", QualityState.DATA_MISSING: "MẤT DỮ LIỆU",
    QualityState.NO_BASELINE: "CHƯA CÓ NỀN", QualityState.NOT_MEASURED: "CHƯA ĐO CẤP CAMP",
}


class QualityCause(str, enum.Enum):
    TRAFFIC_QUALITY = "TRAFFIC_QUALITY"
    APP_OR_SEASON = "APP_OR_SEASON"
    APP_RELEASE = "APP_RELEASE"
    UNATTRIBUTED = "UNATTRIBUTED"
    NONE = "NONE"


class QualityLevel(str, enum.Enum):
    CAMPAIGN = "CAMPAIGN"   # GA4 (hoặc nguồn khai trong quality_sources) gắn được camp
    CELL = "CELL"           # productPerf cấp ô
    NONE = "NONE"


class ActionClass(str, enum.Enum):
    AUTO = "AUTO"
    T1 = "T1"
    T2 = "T2"
    T3 = "T3"
    MANUAL = "MANUAL"
    FORBIDDEN = "FORBIDDEN"     # CẤM


TIER_RANK = {ActionClass.AUTO: 0, ActionClass.T1: 1, ActionClass.T2: 2, ActionClass.T3: 3}


def tier_at_least(have: "ActionClass | str", need: "ActionClass | str") -> bool:
    """Người ở tier cao duyệt thay được tier thấp. MANUAL/FORBIDDEN không duyệt được."""
    h, n = ActionClass(have), ActionClass(need)
    if h not in TIER_RANK or n not in TIER_RANK:
        return False
    return TIER_RANK[h] >= TIER_RANK[n]


def max_class(*classes: "ActionClass | str") -> ActionClass:
    """Lớp chặt nhất: FORBIDDEN > MANUAL > T3 > T2 > T1 > AUTO."""
    order = [ActionClass.AUTO, ActionClass.T1, ActionClass.T2, ActionClass.T3,
             ActionClass.MANUAL, ActionClass.FORBIDDEN]
    cs = [ActionClass(c) for c in classes if c is not None]
    return max(cs, key=order.index) if cs else ActionClass.AUTO


class RuleId(str, enum.Enum):
    R0_FREEZE = "R0_FREEZE"
    R1_BRAKE = "R1_BRAKE"
    R1_RESTORE = "R1_RESTORE"
    R2_QUALITY_ROLLBACK = "R2_QUALITY_ROLLBACK"
    R2_QUALITY_HALF_ROLLBACK = "R2_QUALITY_HALF_ROLLBACK"
    R2_QUALITY_CUT = "R2_QUALITY_CUT"
    R3_REPAIR_TCPA = "R3_REPAIR_TCPA"
    R3_REPAIR_BUDGET = "R3_REPAIR_BUDGET"
    R3_PAUSE = "R3_PAUSE"
    R4_SCALE_BUDGET = "R4_SCALE_BUDGET"
    R4_SCALE_BEYOND = "R4_SCALE_BEYOND"
    R5_SCALE_BID = "R5_SCALE_BID"
    R5_BUDGET_TRIM = "R5_BUDGET_TRIM"
    R5B_VOLUME_TCPA = "R5B_VOLUME_TCPA"
    R5B_VOLUME_BUDGET = "R5B_VOLUME_BUDGET"
    R6_PRESSURE = "R6_PRESSURE"
    R6_PULL_TO_CAP = "R6_PULL_TO_CAP"
    R6_SLACK = "R6_SLACK"
    R8_REALLOC_CUT = "R8_REALLOC_CUT"
    R8_REALLOC_ADD = "R8_REALLOC_ADD"
    R9_ASSET = "R9_ASSET"
    R9_GEO = "R9_GEO"
    R9_FORMAT = "R9_FORMAT"
    R9_CONSOLIDATE = "R9_CONSOLIDATE"
    R9_QUALITY_GOAL = "R9_QUALITY_GOAL"
    ENVELOPE_EXPAND = "ENVELOPE_EXPAND"
    RATCHET = "RATCHET"
    WATCH_ROLLBACK = "WATCH_ROLLBACK"       # tự hoàn do watch (phán quyết HOÀN, mCPI, ĐỎ)
    WATCH_HALF_ROLLBACK = "WATCH_HALF_ROLLBACK"
    PACING_CUT = "PACING_CUT"
    INTEGRITY_BRAKE = "INTEGRITY_BRAKE"     # cả app 0 conversion mà vẫn chi (§3.1)
    EMAIL_ROLLBACK = "EMAIL_ROLLBACK"       # HOAN qua email
    STOP_ROLLBACK = "STOP_ROLLBACK"         # DUNG HOAN
    MANUAL_ORDER = "MANUAL_ORDER"           # lệnh tay của người (--manual-order)
    # KPI không khả thi (rep_39 §6, LuongTD 10/11/2026)
    KPI_REVIEW = "KPI_REVIEW"               # đề xuất xem lại KPI hai chiều (field=None; DUYET = kpi_override trên sổ)
    FLOOR_HOLD = "FLOOR_HOLD"               # lệnh giảm volume bị sàn volume giữ lại → việc của người (MANUAL)
    R3_REENABLE = "R3_REENABLE"             # bật lại camp do R3_PAUSE dừng sau repair.pause_days (T1)
    # Máy tự thay MỘT dòng chữ của một ad (SPEC v2 §E, rep_35 §6) — field=TEXT_ASSETS; hoàn = WATCH_ROLLBACK/EMAIL_ROLLBACK
    TEXT_SWAP = "TEXT_SWAP"
    # ---- đổi khung (SPEC v3 §A.5.3-a, LuongTD 11/11/2026: tạo / tạm dừng / bật lại; KHÔNG BAO GIỜ xoá)
    STRUCT_THEMATIC_CAMP = "STRUCT_THEMATIC_CAMP"         # nhân bản camp core cho ô thematic chưa có camp
    STRUCT_KEY_CONTENT = "STRUCT_KEY_CONTENT"             # tạo ad group cho key content còn thiếu theo ad_group_plan
    STRUCT_ENABLE = "STRUCT_ENABLE"                       # bật camp / ad group máy tạo (chiều TĂNG)
    STRUCT_PAUSE_LOSER = "STRUCT_PAUSE_LOSER"             # ad group / camp máy tạo thua sau new_thing_eval_days
    STRUCT_DISAPPROVED_PAUSE = "STRUCT_DISAPPROVED_PAUSE" # ad bị DISAPPROVED → tạm dừng ad group của nó
    STRUCT_OVERLAP_PAUSE = "STRUCT_OVERLAP_PAUSE"         # camp chuyên đề K qua 100 chuyển đổi → dừng ad group K ở core
    # ---- test key content theo yêu cầu (SPEC v3 §D) — test sống trên sổ (TEST_*), không trong control
    T_OPEN = "T_OPEN"                                     # tạo thực thể test
    T_BRAKE = "T_BRAKE"                                   # phanh / thua sớm trong lúc test
    T_EXTEND = "T_EXTEND"                                 # gia hạn (--end-date): kéo dài một lần / giữ camp test thắng
    T_MERGE = "T_MERGE"                                   # gộp khi thắng (lùi sau 42 ngày, hoặc người chọn gộp)
    T_CLOSE = "T_CLOSE"                                   # tạm dừng khi thua / hết hạn / kết thúc gộp
    # ---- ngân sách v3 (SPEC v3 §B)
    R4_SCALE_PROPOSE = "R4_SCALE_PROPOSE"                 # bước ngân sách > 20% (thang đã chạm +30%), T1
    R4_BUDGET_DOWN = "R4_BUDGET_DOWN"                     # giảm ngân sách đối xứng (−10% / −20%)


MANUAL_RULES = frozenset({RuleId.R9_ASSET, RuleId.R9_GEO, RuleId.R9_FORMAT, RuleId.R9_CONSOLIDATE,
                          RuleId.R9_QUALITY_GOAL, RuleId.FLOOR_HOLD})
ROLLBACK_RULES = frozenset({RuleId.R2_QUALITY_ROLLBACK, RuleId.R2_QUALITY_HALF_ROLLBACK,
                            RuleId.WATCH_ROLLBACK, RuleId.WATCH_HALF_ROLLBACK,
                            RuleId.EMAIL_ROLLBACK, RuleId.STOP_ROLLBACK})
# Luật đổi khung: 6 luật STRUCT_* + 5 luật T_* (§A.5.3-a). Mọi đề xuất của các luật này đều có `field` (đòn cấu trúc,
# hoặc status / daily_budget / end_date của camp máy tạo) và mang `evidence.delta_spend_day` khi là lệnh BẬT.
STRUCT_ONLY_RULES = frozenset({RuleId.STRUCT_THEMATIC_CAMP, RuleId.STRUCT_KEY_CONTENT, RuleId.STRUCT_ENABLE,
                               RuleId.STRUCT_PAUSE_LOSER, RuleId.STRUCT_DISAPPROVED_PAUSE,
                               RuleId.STRUCT_OVERLAP_PAUSE})
TEST_RULES = frozenset({RuleId.T_OPEN, RuleId.T_BRAKE, RuleId.T_EXTEND, RuleId.T_MERGE, RuleId.T_CLOSE})
STRUCT_RULES = STRUCT_ONLY_RULES | TEST_RULES


class DiagCode(str, enum.Enum):
    D01 = "D01"; D02 = "D02"; D03 = "D03"; D04 = "D04"; D05 = "D05"; D06 = "D06"  # noqa: E702
    D07 = "D07"; D08 = "D08"; D09 = "D09"; D10 = "D10"; D11 = "D11"; D12 = "D12"  # noqa: E702
    D13 = "D13"; D14 = "D14"; D15 = "D15"; D16 = "D16"; D17 = "D17"; D18 = "D18"  # noqa: E702
    D19 = "D19"; D20 = "D20"  # noqa: E702 — D19 KPI không khả thi · D20 UNDERDELIVERY (thiếu tiêu ở KPI)
    D21 = "D21"               # thiếu chủ đề cốt lõi (product_core) trong chữ quảng cáo của camp
    D22 = "D22"               # LTV/CAC thị trường dưới mục tiêu nhiều tuần liền — KPI Me/Re không khả thi (value_guard)
    D12T = "D12T"             # dòng chữ (headline/description) yếu của MỘT ad — chỗ máy được thay (text_swap.select_slots)


DIAG_LABEL_VI = {
    "D01": "Bị giới hạn ngân sách", "D02": "Bị target ràng buộc", "D03": "Vượt chỉ tiêu (slack)",
    "D04": "CPI vượt KPI", "D05": "CPI vượt target", "D06": "tCPA lệch thực tế > 20%",
    "D07": "Đang learning", "D08": "Chi mà 0 conversion", "D09": "Chất lượng VÀNG/ĐỎ",
    "D10": "Traffic rác", "D11": "Creative mỏi", "D12": "Asset yếu/thiếu", "D13": "Geo lệch",
    "D14": "Cơ cấu network trôi", "D15": "Thiếu ngân sách", "D16": "Có sửa từ ngoài",
    "D17": "Volume chậm kế hoạch", "D18": "Kẹt learning > 14 ngày",
    "D19": "KPI không khả thi", "D20": "Thiếu tiêu ngân sách ở KPI (UNDERDELIVERY)",
    "D21": "Thiếu chủ đề cốt lõi trong chữ quảng cáo",
    "D22": "LTV/CAC dưới mục tiêu kéo dài (KPI Me/Re không khả thi)",
    "D12T": "Dòng chữ quảng cáo yếu — máy đề xuất thay",
}


class Priority(str, enum.Enum):
    P1 = "P1"
    P2 = "P2"
    P3 = "P3"


class GuardId(str, enum.Enum):
    G01 = "G01"; G02 = "G02"; G03 = "G03"; G04 = "G04"; G05 = "G05"; G06 = "G06"  # noqa: E702
    G07 = "G07"; G08 = "G08"; G09 = "G09"; G10 = "G10"; G11 = "G11"; G12 = "G12"  # noqa: E702
    G13 = "G13"; G14 = "G14"; G15 = "G15"; G16 = "G16"; G17 = "G17"; G18 = "G18"  # noqa: E702
    G19 = "G19"; G20 = "G20"; G21 = "G21"; G22 = "G22"; G23 = "G23"; G24 = "G24"  # noqa: E702
    G25 = "G25"; G26 = "G26"  # noqa: E702
    G27 = "G27"               # ghi chữ quảng cáo (chỉ chạy cho Field.TEXT_ASSETS — guards.TEXT_PLAN_GUARDS)
    # SPEC v3 (LuongTD 11/11/2026): cổng đổi khung + lệnh test — chỉ chạy cho lệnh cấu trúc (guards.STRUCT_*_GUARDS)
    G28 = "G28"               # cổng đổi khung (G28_STRUCT)
    G29 = "G29"               # lệnh test: cam kết ≤ 20% ngân sách tháng ô (G29_TEST)


GUARD_LABEL_VI = {
    "G01": "Công tắc dừng", "G02": "Chế độ cho phép lớp hành động", "G03": "Máy giữ khoá sản phẩm + khoá lượt chạy",
    "G04": "Mã khoá kích hoạt (control + người duyệt)",
    "G05": "File đường ghi không sửa dở (bẩn → chỉ giảm/phanh/dừng)", "G06": "Sản phẩm + tài khoản + header",
    "G07": "Bộ ba tài khoản-camp-app trong danh sách cho phép", "G08": "Tiền tệ live khớp",
    "G09": "ENABLED, ngân sách riêng, TARGET_CPA, goal install", "G10": "Qua cổng toàn vẹn hôm nay",
    "G11": "Trạng thái camp cho phép; learning chỉ cho giảm", "G12": "Người vừa sửa → đóng băng",
    "G13": "Cooldown", "G14": "Trần AUTO + trần cứng + trần luỹ kế 28 ngày", "G15": "Chặn tuyệt đối (sàn, trần ngày, dự phóng tháng)",
    "G16": "Nhịp đổi theo camp/sản phẩm/tài khoản", "G17": "Trạng thái chất lượng cho phép đúng chiều",
    "G18": "So-và-đặt giá trị live", "G19": "Khung giờ / ngày", "G20": "Độ lớn hợp lý",
    "G21": "Dead-man người duyệt", "G22": "Duyệt hợp lệ và kế hoạch hôm nay vẫn sinh đúng",
    "G23": "validate_only trong 5 phút", "G24": "WAL + quota + idempotent", "G25": "Chống dao động",
    "G26": "Làm tròn về phía an toàn",
    "G27": "Ghi chữ quảng cáo (bộ kiểm chữ + độ phủ chủ đề + nhịp thay + người không sửa ad)",
    "G28": "Cổng đổi khung (opt-in ô, đòn bẩy, trần tạo, cây live, chữ + media của sản phẩm)",
    "G29": "Lệnh test (phiếu đã xác nhận, cam kết ≤ 20% ngân sách tháng ô)",
}


class GuardOutcome(str, enum.Enum):
    PASS = "PASS"
    BLOCK = "BLOCK"     # không làm (trạng thái cuối BLOCKED/ABORTED tuỳ pha)
    DEFER = "DEFER"     # chưa tới lúc (G19 khung giờ, cửa sổ VETO) — giữ nguyên trạng thái, thử lượt sau


class Phase(str, enum.Enum):
    PLAN = "PLAN"         # lúc lập kế hoạch (không đọc live)
    EXECUTE = "EXECUTE"   # ngay trước khi ghi (có đọc live)


class ActionState(str, enum.Enum):
    PROPOSED = "PROPOSED"
    SHADOW_ONLY = "SHADOW_ONLY"             # chế độ SHADOW: chỉ báo cáo, không bao giờ chạy
    MANUAL_OPEN = "MANUAL_OPEN"             # đề xuất cho người làm trên UI
    FORBIDDEN = "FORBIDDEN"                 # CẤM — chỉ ghi vào báo cáo
    BLOCKED = "BLOCKED"                     # guard chặn lúc lập kế hoạch
    PENDING_VETO = "PENDING_VETO"           # AUTO tăng, đang trong cửa sổ phủ quyết
    PENDING_APPROVAL = "PENDING_APPROVAL"   # T1/T2/T3 chờ DUYET
    APPROVED = "APPROVED"                   # được phép chạy (AUTO hết cửa sổ, hoặc đã DUYET)
    REJECTED = "REJECTED"                   # TUCHOI
    VETOED = "VETOED"                       # VETO
    EXPIRED = "EXPIRED"                     # quá 24 giờ chưa duyệt / chưa chạy
    STALE = "STALE"                         # G22: kế hoạch hôm nay không còn sinh ra đúng việc đó
    SUPERSEDED = "SUPERSEDED"               # bị đề xuất mới cùng camp/trường thay thế
    INTENT = "INTENT"                       # đã ghi dòng ý định (WAL), sắp gửi
    EXECUTED = "EXECUTED"                   # writer APPLIED, đọc lại khớp
    ALREADY_APPLIED = "ALREADY_APPLIED"     # live đã bằng đích (sau lỗi mạng / khôi phục WAL)
    ABORTED = "ABORTED"                     # guard live trượt / so-và-đặt lệch → huỷ, lập lại
    REFUSED = "REFUSED"                     # writer từ chối (guard cấp writer)
    FAILED = "FAILED"                       # Google từ chối / lỗi chắc chắn chưa áp
    UNKNOWN = "UNKNOWN"                     # không biết đã áp chưa → KILL tới khi đối soát
    READBACK_MISMATCH = "READBACK_MISMATCH" # đã gửi, đọc lại lệch → KILL sản phẩm
    VERIFIED = "VERIFIED"                   # watch phán GIỮ
    ROLLED_BACK = "ROLLED_BACK"             # đã hoàn (bằng một action con)
    REVERTED_BY_HUMAN = "REVERTED_BY_HUMAN" # người sửa lại giá trị sau khi bot ghi


TERMINAL_STATES = frozenset({
    ActionState.SHADOW_ONLY, ActionState.MANUAL_OPEN, ActionState.FORBIDDEN, ActionState.BLOCKED,
    ActionState.REJECTED, ActionState.VETOED, ActionState.EXPIRED, ActionState.STALE,
    ActionState.SUPERSEDED, ActionState.ABORTED, ActionState.REFUSED, ActionState.FAILED,
    ActionState.ROLLED_BACK, ActionState.REVERTED_BY_HUMAN,
})
APPLIED_STATES = frozenset({ActionState.EXECUTED, ActionState.ALREADY_APPLIED, ActionState.VERIFIED})

_S = ActionState
ALLOWED_TRANSITIONS: dict[ActionState, frozenset[ActionState]] = {
    _S.PROPOSED: frozenset({_S.SHADOW_ONLY, _S.MANUAL_OPEN, _S.FORBIDDEN, _S.BLOCKED, _S.PENDING_VETO,
                            _S.PENDING_APPROVAL, _S.APPROVED, _S.SUPERSEDED}),
    _S.PENDING_VETO: frozenset({_S.APPROVED, _S.VETOED, _S.STALE, _S.EXPIRED, _S.SUPERSEDED, _S.BLOCKED}),
    _S.PENDING_APPROVAL: frozenset({_S.APPROVED, _S.REJECTED, _S.EXPIRED, _S.STALE, _S.SUPERSEDED}),
    _S.APPROVED: frozenset({_S.INTENT, _S.STALE, _S.EXPIRED, _S.ABORTED, _S.SUPERSEDED, _S.VETOED}),
    _S.INTENT: frozenset({_S.EXECUTED, _S.ALREADY_APPLIED, _S.ABORTED, _S.REFUSED, _S.FAILED,
                          _S.UNKNOWN, _S.READBACK_MISMATCH}),
    _S.UNKNOWN: frozenset({_S.EXECUTED, _S.ALREADY_APPLIED, _S.FAILED}),           # sau đối soát
    _S.READBACK_MISMATCH: frozenset({_S.EXECUTED, _S.FAILED}),                     # sau đối soát của người
    _S.EXECUTED: frozenset({_S.VERIFIED, _S.ROLLED_BACK, _S.REVERTED_BY_HUMAN}),
    _S.ALREADY_APPLIED: frozenset({_S.VERIFIED, _S.ROLLED_BACK, _S.REVERTED_BY_HUMAN}),
    _S.VERIFIED: frozenset({_S.ROLLED_BACK, _S.REVERTED_BY_HUMAN}),
}
for _t in TERMINAL_STATES:
    ALLOWED_TRANSITIONS.setdefault(_t, frozenset())
del _t


def can_transition(src: "ActionState | str", dst: "ActionState | str") -> bool:
    return ActionState(dst) in ALLOWED_TRANSITIONS.get(ActionState(src), frozenset())


class LedgerEvent(str, enum.Enum):
    RUN_START = "RUN_START"
    RUN_DONE = "RUN_DONE"
    PROPOSED = "PROPOSED"           # một dòng/đề xuất, kèm class/tier/guard (state sau = PROPOSED→…)
    CLASSIFIED = "CLASSIFIED"       # đổi lớp/state sau phân loại
    NOTIFIED = "NOTIFIED"           # đã gửi email đề xuất (msg id băm)
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    VETOED = "VETOED"
    EXPIRED = "EXPIRED"
    STALE = "STALE"
    SUPERSEDED = "SUPERSEDED"
    BLOCKED = "BLOCKED"
    INTENT = "INTENT"
    VALIDATED = "VALIDATED"
    EXECUTED = "EXECUTED"
    ALREADY_APPLIED = "ALREADY_APPLIED"
    ABORTED = "ABORTED"
    REFUSED = "REFUSED"
    FAILED = "FAILED"
    UNKNOWN = "UNKNOWN"
    READBACK_MISMATCH = "READBACK_MISMATCH"
    WATCH_RESULT = "WATCH_RESULT"
    VERIFIED = "VERIFIED"
    ROLLED_BACK = "ROLLED_BACK"     # ghi trên action CHA khi action hoàn (con) đã chạy xong
    REVERTED_BY_HUMAN = "REVERTED_BY_HUMAN"
    HUMAN_EDIT = "HUMAN_EDIT"       # người sửa đòn bẩy (đóng băng G12)
    HUMAN_OWNED = "HUMAN_OWNED"
    RELEASED = "RELEASED"           # nhãn claude-release
    MEMORY_UPDATE = "MEMORY_UPDATE" # vòng học ngắn (ε, sàn nhớ, bão hoà)
    RULE_DISABLED = "RULE_DISABLED"
    KILL = "KILL"
    RESUME = "RESUME"
    CONTROL_ACTIVATE = "CONTROL_ACTIVATE"
    RECONCILE = "RECONCILE"
    MANUAL_ORDER = "MANUAL_ORDER"
    ALERT = "ALERT"                 # cảnh báo P1 đã phát
    VALUE_FACTOR = "VALUE_FACTOR"   # một lần tính hệ số trần chi k (LTV/CAC thị trường, value_guard) — đủ đầu vào để
                                    # tính lại đúng k (value_guard.replay_entry); không đổi state action
    NL_INTENT = "NL_INTENT"         # một thư trả lời NGÔN NGỮ TỰ NHIÊN đã đọc (autopilot_core.nl_intent): ý đã chuẩn hoá
                                    # + băm + câu gốc rút gọn đã lọc (excerpt); không đổi state action — lệnh dựng từ ý
                                    # đi qua apply_command
    NL_CONFIRM_PENDING = "NL_CONFIRM_PENDING"   # máy đã gửi thư xin "đúng" / thư HỎI LẠI đánh số — ý CHỜ người trả lời
    # ---- đổi khung + test (SPEC v3 §A.4, §D.2). Không đổi state action; mọi trường nằm trong `detail` (sổ là tập khoá
    # đóng): STRUCT_CREATED → autopilot_core.structops.STRUCT_CREATED_FIELDS; TEST_* → autopilot_core.testing.RECORDS.
    STRUCT_CREATED = "STRUCT_CREATED"   # một lần tạo đã EXECUTED (camp / ad group / ad) — sổ đăng ký thực thể máy tạo
    TEST_REQUEST = "TEST_REQUEST"
    TEST_PLAN = "TEST_PLAN"
    TEST_CONFIRM = "TEST_CONFIRM"
    TEST_OPEN = "TEST_OPEN"
    TEST_CHECK = "TEST_CHECK"
    TEST_RESULT = "TEST_RESULT"
    TEST_CLOSE = "TEST_CLOSE"
    TEST_ABORT = "TEST_ABORT"
    # ---- nhiều máy (14/11/2026 — D4/D5). Không đổi state action (ledger._NO_STATE_EVENTS / EXTRA_EVENTS).
    IMPORT = "IMPORT"                   # nhập bản sao sổ của máy giữ khoá trước (claims mirror) — mở đầu khối nhập
    ENGINE_UPDATE = "ENGINE_UPDATE"     # engine_sha đổi so với lần tự kiểm đạt gần nhất (kiểm toán, không chặn)
    POLICY_UPDATE = "POLICY_UPDATE"     # policy_sha đổi — kèm tóm tắt khoá nới/siết (kiểm toán, không chặn)
    SELFCHECK_OK = "SELFCHECK_OK"       # tự kiểm engine (selftest tiến trình con) đạt
    SELFCHECK_FAIL = "SELFCHECK_FAIL"   # tự kiểm trượt / quá giờ → lượt đó chỉ phanh/giảm + P1


TEST_EVENTS = frozenset({LedgerEvent.TEST_REQUEST, LedgerEvent.TEST_PLAN, LedgerEvent.TEST_CONFIRM,
                         LedgerEvent.TEST_OPEN, LedgerEvent.TEST_CHECK, LedgerEvent.TEST_RESULT,
                         LedgerEvent.TEST_CLOSE, LedgerEvent.TEST_ABORT})
STRUCT_LEDGER_EVENTS = TEST_EVENTS | frozenset({LedgerEvent.STRUCT_CREATED})

EVENT_TO_STATE: dict[LedgerEvent, ActionState] = {
    LedgerEvent.PROPOSED: ActionState.PROPOSED,
    LedgerEvent.APPROVED: ActionState.APPROVED,
    LedgerEvent.REJECTED: ActionState.REJECTED,
    LedgerEvent.VETOED: ActionState.VETOED,
    LedgerEvent.EXPIRED: ActionState.EXPIRED,
    LedgerEvent.STALE: ActionState.STALE,
    LedgerEvent.SUPERSEDED: ActionState.SUPERSEDED,
    LedgerEvent.BLOCKED: ActionState.BLOCKED,
    LedgerEvent.INTENT: ActionState.INTENT,
    LedgerEvent.EXECUTED: ActionState.EXECUTED,
    LedgerEvent.ALREADY_APPLIED: ActionState.ALREADY_APPLIED,
    LedgerEvent.ABORTED: ActionState.ABORTED,
    LedgerEvent.REFUSED: ActionState.REFUSED,
    LedgerEvent.FAILED: ActionState.FAILED,
    LedgerEvent.UNKNOWN: ActionState.UNKNOWN,
    LedgerEvent.READBACK_MISMATCH: ActionState.READBACK_MISMATCH,
    LedgerEvent.VERIFIED: ActionState.VERIFIED,
    LedgerEvent.ROLLED_BACK: ActionState.ROLLED_BACK,
    LedgerEvent.REVERTED_BY_HUMAN: ActionState.REVERTED_BY_HUMAN,
}
# CLASSIFIED mang state đích trong trường `state` của dòng sổ (SHADOW_ONLY/PENDING_*/APPROVED/…).

# Kết quả `outcome` của writer (google_ads_update.execute) → trạng thái action.
WRITER_OUTCOME_TO_STATE: dict[str, ActionState] = {
    "APPLIED": ActionState.EXECUTED,
    "ALREADY_APPLIED": ActionState.ALREADY_APPLIED,
    "NO_CHANGE": ActionState.ALREADY_APPLIED,
    "REFUSED": ActionState.REFUSED,              # refusal == "CAS_MISMATCH" → ABORTED (executor đổi)
    "VALIDATE_FAILED": ActionState.FAILED,
    "API_ERROR": ActionState.FAILED,
    "READBACK_MISMATCH": ActionState.READBACK_MISMATCH,
    "READBACK_UNKNOWN": ActionState.READBACK_MISMATCH,
    "UNKNOWN_NEEDS_RECONCILE": ActionState.UNKNOWN,
    "CRASH": ActionState.FAILED,                 # CRASH trước khi gửi; sau INTENT writer trả UNKNOWN
}
KILL_ON_STATES = frozenset({ActionState.UNKNOWN, ActionState.READBACK_MISMATCH})
# Action con (lệnh hoàn) còn sống hoặc đã áp — chỉ những trạng thái này mới tính là "đã có lệnh hoàn".
# Con kết thúc mà chưa từng ghi (SHADOW_ONLY, BLOCKED, FORBIDDEN, MANUAL_OPEN, EXPIRED, FAILED…) KHÔNG khoá việc
# hoàn lại sau này (vd DUNG HOAN ghi lúc sản phẩm đang dừng, rồi TIEPTUC).
LIVE_CHILD_STATES = frozenset({
    ActionState.PROPOSED, ActionState.PENDING_VETO, ActionState.PENDING_APPROVAL, ActionState.APPROVED,
    ActionState.INTENT, ActionState.EXECUTED, ActionState.ALREADY_APPLIED, ActionState.VERIFIED,
    ActionState.UNKNOWN, ActionState.READBACK_MISMATCH, ActionState.ROLLED_BACK, ActionState.REVERTED_BY_HUMAN,
})


class ApprovalVerb(str, enum.Enum):
    DUYET = "DUYET"
    TUCHOI = "TUCHOI"
    VETO = "VETO"
    HOAN = "HOAN"
    DUNG = "DUNG"
    DUNG_HOAN = "DUNG_HOAN"
    TIEPTUC = "TIEPTUC"
    KICHHOAT = "KICHHOAT"
    TEST = "TEST"           # yêu cầu test key content (SPEC v3 §D.2) — chỉ dựng phiếu; mở test cần DUYET <test_id>


# Lệnh nào cần mã HMAC; lệnh nào cần tier tối thiểu (None = theo tier của action).
# TEST không cần mã: dòng TEST chỉ sinh phiếu (TEST_REQUEST → TEST_PLAN); xác nhận `DUYET <test_id> <mã>` mới mang
# mã HMAC (scope loại "test", gắn plan_sha256). Người yêu cầu phải có tên trong approver_tiers (T1 chỉ ô mình phụ trách).
VERB_NEEDS_TOKEN = {ApprovalVerb.DUYET: True, ApprovalVerb.TUCHOI: False, ApprovalVerb.VETO: False,
                    ApprovalVerb.HOAN: True, ApprovalVerb.DUNG: False, ApprovalVerb.DUNG_HOAN: False,
                    ApprovalVerb.TIEPTUC: True, ApprovalVerb.KICHHOAT: True, ApprovalVerb.TEST: False}
VERB_MIN_TIER = {ApprovalVerb.TIEPTUC: ActionClass.T2, ApprovalVerb.KICHHOAT: ActionClass.T3,
                 ApprovalVerb.DUNG_HOAN: ActionClass.T1, ApprovalVerb.TEST: ActionClass.T1}
# Mã test dùng dải đuôi số 9000–9999 của action id (SPEC v3 §D.1; = autopilot_core.testing.TEST_SEQ_MIN): mọi bộ đọc
# lệnh hiện có (ACTION_ID_RE, commands._ID_RE) nhận mã test, còn bộ cấp action id thường (ledger.next_action_id) từ
# chối số ≥ TEST_SEQ_MIN — một mã không bao giờ vừa là action vừa là test.
TEST_SEQ_MIN = 9000
TEST_SEQ_MAX = 9999


def is_test_action_id(s: Any) -> bool:
    """Action id có đuôi số trong dải dành cho mã test (9000–9999)."""
    m = ACTION_ID_RE.match(str(s or ""))
    return bool(m) and TEST_SEQ_MIN <= int(m.group(3)) <= TEST_SEQ_MAX


class WatchVerdict(str, enum.Enum):
    PENDING = "PENDING"         # chưa đủ cửa sổ
    KEEP = "KEEP"               # GIỮ
    MARGINAL = "MARGINAL"       # BIÊN
    REVERT = "REVERT"           # HOÀN
    HALF_REVERT = "HALF_REVERT" # hoàn nửa (mCPI 1,0–1,2 × KPI)
    NO_CONTROL = "NO_CONTROL"   # không có đối chứng — không mở AUTO


WATCH_LABEL_VI = {"PENDING": "CHỜ", "KEEP": "GIỮ", "MARGINAL": "BIÊN", "REVERT": "HOÀN",
                  "HALF_REVERT": "HOÀN NỬA", "NO_CONTROL": "KHÔNG ĐỐI CHỨNG"}


class RunSlot(str, enum.Enum):
    MAIN = "MAIN"           # 10:00 lượt chính
    POLL = "POLL"           # 10:30–18:00 mỗi 30 phút
    AUTO_UP = "AUTO_UP"     # 12:00 AUTO tăng hết cửa sổ VETO
    REFRESH = "REFRESH"     # 13:30 nhịp + phanh + hoàn + đối soát (không kéo GA4 — chất lượng kéo theo tuần)
    QUALITY = "QUALITY"     # 1 lần/tuần (global.quality.weekly_run): kéo GA4 tuần cohort T2–CN vừa xong
    PACING = "PACING"       # 18:00 nhịp chi + phanh
    REPLAY = "REPLAY"       # chạy lại lịch sử (không ghi, không email)
    ADHOC = "ADHOC"


class ActivationStatus(str, enum.Enum):
    ACTIVE = "ACTIVE"
    NOT_ACTIVATED = "NOT_ACTIVATED"     # chưa có CONTROL_ACTIVATE
    HASH_MISMATCH = "HASH_MISMATCH"     # một trong 4 mã băm đã đổi → SHADOW
    UNVERIFIABLE = "UNVERIFIABLE"       # thiếu approvers.json/khoá của máy (chưa cài trên máy này) → SHADOW


class IntegrityCheckId(str, enum.Enum):
    DAILY_COVERAGE = "DAILY_COVERAGE"           # campaign_daily tới D-1, độ phủ ≥ 0,98
    SETTINGS_TODAY = "SETTINGS_TODAY"           # snapshot cài đặt hôm nay
    CHANGE_EVENTS_TODAY = "CHANGE_EVENTS_TODAY" # change_event hôm nay, không cắt cụt
    CURRENCY = "CURRENCY"                       # tiền tệ live = control
    INSTALL_ACTION = "INSTALL_ACTION"           # mỗi camp đúng 1 action install ≥ 98% conversion
    CONV_ACTION_HASH = "CONV_ACTION_HASH"       # cấu hình conversion_action không đổi
    GA4_RATIO = "GA4_RATIO"                     # install GA4 ÷ conversion Google: theo GA4_RATIO_MODES (dưới)
    GA4_TABLES = "GA4_TABLES"                   # bảng GA4 đủ (≥ 0,85 × TB 7 ngày)
    APP_ZERO_CONV = "APP_ZERO_CONV"             # cả app 0 conversion mà vẫn chi
    CELL_USER_ADS = "CELL_USER_ADS"             # sản phẩm không GA4: conversion Google vs `User Ads` lệch ≤ 5%


# Chế độ của phép GA4_RATIO (`integrity.ga4_ratio_mode`). LuongTD chốt 12/11/2026: số chất lượng user theo nguồn chỉ
# dùng được TƯƠNG QUAN vì GA4 không gắn install về camp Google 1:1. "correlational": dải ga4_ratio_bands chỉ để tham
# khảo; phép chỉ trượt khi tỉ lệ của một camp SỤT so với nền của chính camp (gắn GA4 hỏng). "absolute": luật cũ — tỉ lệ
# phải nằm trong dải. Thứ tự = lỏng → chặt: khối sản phẩm chỉ được đi về phía chặt (config.TIGHTEN_RULES).
GA4_RATIO_MODES = ("correlational", "absolute")
GA4_RATIO_MODE_FALLBACK = "absolute"            # policy thiếu khoá / giá trị lạ → luật chặt (fail-closed)


def ga4_ratio_mode(policy: Optional["PolicyBundle"]) -> str:
    """Chế độ GA4_RATIO hiệu lực của policy; thiếu/lạ → GA4_RATIO_MODE_FALLBACK (chặt)."""
    m = policy.get("integrity.ga4_ratio_mode", GA4_RATIO_MODE_FALLBACK) if policy is not None else None
    return m if m in GA4_RATIO_MODES else GA4_RATIO_MODE_FALLBACK


# ----------------------------------------------------------------------------- tiện ích JSON / băm
def to_jsonable(obj: Any) -> Any:
    """dataclass / enum / date / set → kiểu JSON. Dùng cho sổ, decisions JSON, băm."""
    if isinstance(obj, enum.Enum):
        return obj.value
    if dataclasses.is_dataclass(obj) and not isinstance(obj, type):
        return {f.name: to_jsonable(getattr(obj, f.name)) for f in dataclasses.fields(obj)}
    if isinstance(obj, Mapping):
        return {str(to_jsonable(k)) if not isinstance(k, str) else k: to_jsonable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [to_jsonable(x) for x in obj]
    if isinstance(obj, (set, frozenset)):
        return sorted(to_jsonable(x) for x in obj)
    if isinstance(obj, datetime):
        return obj.isoformat(timespec="seconds")
    if isinstance(obj, date):
        return obj.isoformat()
    if isinstance(obj, float) and (obj != obj or obj in (float("inf"), float("-inf"))):
        return None                             # NaN / ±inf → null (JSON không có NaN/inf — E2, rep_39 §4)
    return obj


def canonical_json(obj: Any) -> str:
    """JSON chuẩn tắc để băm: khoá sắp xếp, không khoảng trắng, giữ Unicode."""
    return json.dumps(to_jsonable(obj), sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False)


def sha256_hex(data: "bytes | str") -> str:
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def hmac_hex(key: bytes, data: "bytes | str") -> str:
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hmac.new(key, data, hashlib.sha256).hexdigest()


def _from(cls, d: Mapping[str, Any] | None):
    """Dựng dataclass từ dict, bỏ khoá lạ, đổi enum theo chú thích kiểu đơn giản."""
    if d is None:
        return None
    if isinstance(d, cls):
        return d
    kw = {}
    names = {f.name: f for f in dataclasses.fields(cls)}
    for k, v in dict(d).items():
        if k in names:
            kw[k] = v
    obj = cls(**kw)
    for f in dataclasses.fields(cls):
        conv = _ENUM_FIELDS.get((cls.__name__, f.name))
        val = getattr(obj, f.name)
        if conv is not None and val is not None and not isinstance(val, conv):
            setattr(obj, f.name, conv(val))
    return obj


# ----------------------------------------------------------------------------- khai báo sản phẩm
@dataclass
class ProductCtx:
    """Định danh sản phẩm suy từ config/projects.json (registry) — config.product_ctx(code)."""
    code: str
    name: str
    accounts: list[str]                         # customer_id 10 số, không gạch
    app_ids: dict[str, Platform]                # app_id → nền tảng (play_package→android, asc_app_id→ios)
    direct_accounts: set[str] = field(default_factory=set)   # tài khoản đăng nhập trực tiếp (không MCC)
    autopilot_enabled: bool = False             # projects.json `google_uac_autopilot: true`
    mailbox_account: Optional[str] = None       # projects.json `uac_autopilot_mailbox`
    quality_level: QualityLevel = QualityLevel.NONE
    ga4_dataset: Optional[str] = None           # chỉ để biết có nguồn; truy vấn qua registry.bq_defaults
    markets: list[str] = field(default_factory=list)


@dataclass
class PlanMonth:
    month: str                                  # YYYY-MM
    kpi_cpi: float                              # KPI CPI của ô, đơn vị tiền tài khoản
    monthly_budget: float                       # trần chi tháng của ô
    daily_budget_ceiling: Optional[float] = None  # Σ ngân sách ngày tối đa; None = suy từ monthly_budget
    seasonal_factor: float = 1.0


CELL_ROLES = ("core", "thematic")                          # control v2 (§C.2); thiếu = core (tương thích v1)
SEGMENT_KINDS = ("key_content", "audience_language")
SEGMENT_RE = re.compile(r"^[a-z][a-z_]{1,15}$")            # = tên chủ đề product_core (ghép được vào CELL_ID_RE)
ON_END_VALUES = ("pause",)                                 # không bao giờ remove / delete
STRUCT_PURPOSES = ("thematic", "key_content", "template", "split", "test", "merge")   # = structops.PURPOSES


@dataclass
class CellStructure:
    """Khối `structure` của một ô (opt-in đổi khung, §C.2). Mặc định: không tạo, không test."""
    allow_create: bool = False                  # cho phép STRUCT_THEMATIC_CAMP / STRUCT_KEY_CONTENT AUTO
    allow_test: bool = False                    # cho phép mở test với ô này làm ô cha
    create_campaign: bool = False               # chỉ ô thematic: nhân bản camp core của ô cha khi ô chưa có camp
    max_new_campaigns_month: int = 0            # ≤ trần policy (structure.caps.campaigns.30d) ≤ trần writer


@dataclass
class Cell:
    cell: str                                   # "<thị trường>|<android|ios>|<mục tiêu>[_<segment>]" — control khai
    market: str
    platform: Platform
    objective: str = "install"
    cpi_definition: str = "google_install_conversions"
    multi_country: bool = False
    countries: list[str] = field(default_factory=list)
    plan: list[PlanMonth] = field(default_factory=list)
    tcpa_floor: Optional[float] = None          # sàn của ô (tuỳ chọn)
    pre_autopilot_cpi: Optional[float] = None   # CPI trước autopilot (sàn 0,8 ×)
    owner_handle: Optional[str] = None
    min_installs_per_day: Optional[float] = None  # sàn volume của ô (ghi đè feasibility.volume_floor_x_baseline)
    # ---- control v2 (SPEC v3 §C.2) — thiếu khoá = hành vi v1
    role: str = "core"                          # core | thematic (không có role test: test sống trên sổ)
    segment: Optional[str] = None               # hậu tố id ô: <objective>_<segment>
    segment_kind: Optional[str] = None          # key_content | audience_language
    parent_cell: Optional[str] = None           # bắt buộc với thematic: ô core cùng thị trường + nền tảng
    key_content: tuple[str, ...] = ()           # tên chủ đề product_core (bắt buộc, không rỗng, với thematic)
    end_after: Optional[str] = None             # YYYY-MM-DD — camp của ô mang end_date phía nền tảng (I18)
    on_end: str = "pause"                       # chỉ "pause"
    structure: CellStructure = field(default_factory=CellStructure)

    def month_plan(self, month: str) -> Optional[PlanMonth]:
        for p in self.plan:
            if p.month == month:
                return p
        return None

    @property
    def is_thematic(self) -> bool:
        return self.role == "thematic"


@dataclass
class AdGroupDecl:
    """Một ad group khai trong control (`campaigns[].ad_groups[]`) — hoặc ad group máy tạo đăng ký qua STRUCT_CREATED.
    `key_content` (tập con chủ đề product_core) và `mixed` loại trừ nhau; ad group chưa khai → máy không thay chữ, không
    dừng vì thua, không làm nguồn media / chữ (chỉ báo cáo; tạm dừng vì DISAPPROVED vẫn được)."""
    ad_group_id: str
    name_hint: Optional[str] = None             # chỉ để hiển thị; KHÔNG dùng để khớp
    key_content: tuple[str, ...] = ()
    mixed: bool = False                         # ad group trộn → luật chủ đề cốt lõi v2
    language: Optional[str] = None              # thuộc text_languages của camp (chữ thường)
    registered: bool = False                    # máy tạo (STRUCT_CREATED), không do control khai


@dataclass
class ManagedCampaign:
    campaign_id: str
    customer_id: str
    app_id: str
    cell: str
    allowed_levers: list[Field] = field(default_factory=lambda: [Field.DAILY_BUDGET, Field.TARGET_CPA,
                                                                 Field.STATUS])
    text_languages: list[str] = field(default_factory=list)   # ngôn ngữ chữ máy được viết (rỗng = không thay chữ)
    mode: Mode = Mode.SHADOW
    owner_handle: Optional[str] = None
    name_hint: Optional[str] = None             # chỉ để hiển thị; KHÔNG dùng để khớp
    replaces: list[str] = field(default_factory=list)   # campaign_id cũ mà camp này thay thế
    pre_autopilot: dict[str, float] = field(default_factory=dict)  # {"cpi28":…, "tcpa":…, "budget":…}
    # ---- control v2 (SPEC v3 §C.2) + camp máy tạo (§A.5.3-b, I19)
    ad_groups: tuple[AdGroupDecl, ...] = ()
    ad_group_plan: tuple[dict[str, Any], ...] = ()   # [{"key_content": [..], "language": ".."}] người muốn camp có
    unlisted_ad_groups: str = "report_only"
    registered: bool = False                    # camp máy tạo, nhận qua STRUCT_CREATED (config.effective_control)
    purpose: Optional[str] = None               # camp đăng ký: STRUCT_PURPOSES
    test_id: Optional[str] = None               # camp đăng ký purpose = test
    struct_record: Optional[dict[str, Any]] = None   # bản ghi STRUCT_CREATED (detail) — writer kiểm I20 / I21

    def ad_group(self, ad_group_id: str) -> Optional[AdGroupDecl]:
        for ag in self.ad_groups:
            if ag.ad_group_id == str(ad_group_id):
                return ag
        return None


@dataclass
class ActivationBlock:
    """Khối `activation` trong control file: 4 mã băm người đề nghị kích hoạt khai."""
    control_sha: str = ""
    policy_sha: str = ""
    engine_sha: str = ""
    approvers_sha: str = ""
    requested_by: Optional[str] = None
    requested_at: Optional[str] = None
    note: str = ""


@dataclass
class ControlFile:
    product: str
    mode: Mode
    currency: str
    time_zone: Optional[str]
    accounts: list[str]
    cells: dict[str, Cell]
    campaigns: dict[str, ManagedCampaign]       # campaign_id → khai báo
    approver_tiers: dict[str, list[str]]        # "T1"/"T2"/"T3" → handle
    recipients: dict[str, list[str]]            # "to"/"cc"/"t3_cc" → handle
    no_campaign_quality_policy: str = "T1"      # "T1" | "T2" | "T3" | "BLOCK"
    quality_sources: Optional[list[str]] = None
    blackouts: list[dict[str, str]] = field(default_factory=list)
    season_events: list[str] = field(default_factory=list)   # ten_moc lịch mùa vụ RIÊNG ngành của sản phẩm (kỳ thi…)
    activation: ActivationBlock = field(default_factory=ActivationBlock)
    sha: str = ""                               # control_sha tính được (bỏ khối activation và khoá "_…") + băm product_core
    path: Optional[str] = None
    # Đặc tính cốt lõi theo sản phẩm (autopilot_core.product_core, SPEC v2 §A) — config.load_control nạp.
    # core_reason ≠ "" (thiếu/hỏng/sai file) → effective_mode tối đa SHADOW + lý do; guard ghi chữ từ chối.
    product_core: Any = None                    # ProductCore đã kiểm, hoặc None
    core_sha: Optional[str] = None              # sha256 nội dung file (None = không có file)
    core_status: Optional[str] = None           # "DRAFT" | "FINAL" | None
    core_reason: str = ""
    core_warnings: list[str] = field(default_factory=list)
    # Phanh giá trị LTV/CAC cấp thị trường (SPEC v2 §C, rep_37) — khối `value_guard` nguyên văn của control (đã băm
    # trong control_sha) + lỗi kiểm (autopilot_core.value.validate_cfg). Lỗi ≠ ConfigError: tính năng bị bỏ, đường
    # nới bị chặn nếu khối đang bật (fail-closed), báo cáo vẫn ra.
    value_guard: Optional[dict[str, Any]] = None
    value_guard_errors: list[str] = field(default_factory=list)
    # Hiểu thư trả lời ngôn ngữ tự nhiên (SPEC v2 §D, rep_36): khối `approval_nl` nguyên văn của control (đã băm trong
    # control_sha). Bật khi policy approval.nl.enabled VÀ approval_nl.enabled = true (autopilot_core.nl_intent.nl_enabled).
    approval_nl: Optional[dict[str, Any]] = None
    # Máy tự thay chữ (SPEC v2 §E, rep_35 §6): khối `copy_policy` nguyên văn của control (đã băm trong control_sha) —
    # anchor_terms / brand_terms / banned_terms / number_whitelist theo sản phẩm. None = không khai (copy_gate từ chối).
    copy_policy: Optional[dict[str, Any]] = None
    # ---- control v2 (SPEC v3 §C.2)
    ignore: list[str] = field(default_factory=list)                 # camp ENDED / không liên quan — bỏ qua hẳn
    unmanaged_assign: dict[str, str] = field(default_factory=dict)  # camp người quản → ô gánh tải (không được ghi)
    structure: dict[str, Any] = field(default_factory=dict)         # khối `structure` (create…) đã điền mặc định
    # ---- bản hiệu lực (config.effective_control, I19): camp máy tạo đã nhận vào `campaigns` (registered=True);
    # `sha` GIỮ NGUYÊN mã băm của file (đăng ký camp không đưa sản phẩm về SHADOW).
    effective: bool = False
    registered_ids: list[str] = field(default_factory=list)
    effective_warnings: list[str] = field(default_factory=list)     # bản ghi STRUCT_CREATED bị bỏ + lý do


@dataclass
class PolicyBundle:
    """config/uac_autopilot.json đã gộp sâu: `global` riêng, `_default` + khối sản phẩm (chỉ siết)."""
    product: str
    global_: dict[str, Any]
    params: dict[str, Any]
    sha: str                                    # sha256(canonical_json({"global":…, "params":…}))

    def get(self, dotted: str, default: Any = None) -> Any:
        cur: Any = self.params
        for part in dotted.split("."):
            if not isinstance(cur, Mapping) or part not in cur:
                return default
            cur = cur[part]
        return cur


@dataclass
class ApproverEntry:
    handle: str
    emails: list[str]
    max_tier: ActionClass
    products: list[str]                         # mã sản phẩm hoặc ["ALL"]


@dataclass
class ApproversDirectory:
    """Danh bạ HỢP NHẤT của phiên (MUST-1, 15/11/2026 — config.load_unified_approvers): danh bạ cục bộ của máy
    `.secrets/uac-autopilot/approvers.json` (không lên git) ∪ danh bạ chung config/autopilot_people.json. Email của một
    handle = GỘP cả hai nguồn (bỏ trùng). `origin[h]` ∈ {"local", "shared"}: "shared" = người CHỈ có trong danh bạ chung
    — bậc lấy theo control (approver_tiers đã gộp super_approvers), KHÔNG vào mã khoá kích hoạt (authority_limits).
    `known_emails` (thuộc tính) = mọi địa chỉ được ghi tên — verify_sender nhận cả địa chỉ ngoài allowed_domains khi nó
    được ghi rõ cho một người."""
    allowed_domains: list[str]
    approvers: dict[str, ApproverEntry]         # handle → entry
    sha: str = ""
    origin: dict[str, str] = field(default_factory=dict)

    @property
    def known_emails(self) -> set[str]:
        return {str(e).strip().lower() for x in (self.approvers or {}).values() for e in (x.emails or []) if e}


@dataclass
class Activation:
    status: ActivationStatus
    computed: dict[str, str]                    # {"control_sha","policy_sha","engine_sha","approvers_sha"}
    declared: dict[str, str]                    # khối activation của control
    ledger: Optional[dict[str, str]]            # dòng CONTROL_ACTIVATE cuối
    mismatched: list[str] = field(default_factory=list)
    activated_at: Optional[str] = None
    activated_by: Optional[str] = None


@dataclass
class KillState:
    active: bool = False
    scope: str = ""                             # mã sản phẩm hoặc "ALL"
    since: Optional[str] = None
    by: Optional[str] = None                    # handle / "auto"
    reason: str = ""
    source: str = ""                            # "global" | "control_off" | "ledger" | "email" | "cli" | "label"


@dataclass
class FreezeWindow:
    start: date
    end: date
    scope: str                                  # "ALL" | thị trường | ô
    why: str
    blocks_increase_only: bool = True           # lịch mùa vụ: chặn tăng + hoàn làm tăng chi


# ----------------------------------------------------------------------------- dữ kiện + chỉ số
FACT_COLUMNS = (
    "date", "customer_id", "campaign_id", "campaign_name", "app_id", "platform", "cell", "managed",
    "cost", "impressions", "clicks", "conversions", "installs", "install_share",
    "status", "primary_status", "primary_status_reasons", "bidding_strategy_type", "bidding_system_status",
    "goal_type", "tcpa", "budget", "budget_shared", "labels", "currency", "settled",
    "human_change", "bot_change", "lineage_root",
)


@dataclass
class CampaignDay:
    """Một dòng bảng sự kiện camp × ngày (facts.load_facts). Cột = FACT_COLUMNS."""
    date: date
    customer_id: str
    campaign_id: str
    campaign_name: str
    app_id: str
    platform: Optional[Platform]
    cell: Optional[str]                         # None = camp không khai trong control (tải cố định)
    managed: bool
    cost: float
    impressions: float
    clicks: float
    conversions: float                          # metrics.conversions (mọi action được tính)
    installs: float                             # chỉ action install (từ campaign_conv_action_daily)
    install_share: Optional[float]              # installs ÷ conversions; None nếu chưa kéo conv_action
    status: Optional[str] = None                # theo dòng thời gian cài đặt của NGÀY đó
    primary_status: Optional[str] = None
    primary_status_reasons: Optional[str] = None
    bidding_strategy_type: Optional[str] = None
    bidding_system_status: Optional[str] = None # LEARNING_* = đang learning
    goal_type: Optional[str] = None
    tcpa: Optional[float] = None
    budget: Optional[float] = None
    budget_shared: Optional[bool] = None
    labels: list[str] = field(default_factory=list)
    currency: Optional[str] = None
    settled: bool = False                       # ngày ≤ D-2 (iOS D-4) theo múi giờ tài khoản
    human_change: bool = False
    bot_change: bool = False
    lineage_root: Optional[str] = None          # campaign_id gốc khi có chuỗi `replaces`


@dataclass
class NetworkDay:
    date: date
    campaign_id: str
    network: str                                # segments.adNetworkType
    cost: float
    impressions: float
    clicks: float
    conversions: float
    installs: Optional[float] = None
    all_conversions: Optional[float] = None
    ad_group_id: Optional[str] = None


@dataclass
class ConvActionDay:
    date: date
    campaign_id: str
    conversion_action: str                      # resource name
    action_name: str
    category: str                               # vd DOWNLOAD
    network: str
    conversions: float
    all_conversions: float


@dataclass
class SettingChange:
    """Một mốc trên dòng thời gian cài đặt (facts.settings_timeline)."""
    ts: datetime
    campaign_id: str
    field: str                                  # target_cpa | daily_budget | status | labels | goal_type | …
    before: Any
    after: Any
    source: str                                 # "snapshot" | "change_event" | "ledger"
    actor_kind: str                             # "human" | "bot" | "google_auto" | "api_other" | "unknown"
    client_type: Optional[str] = None
    user_hash: Optional[str] = None             # sha256 email (không lưu địa chỉ)
    resource_type: Optional[str] = None


@dataclass
class ChangeEventRow:
    ts: datetime
    customer_id: str
    campaign_id: str
    resource_type: str
    operation: str
    client_type: str
    user_hash: str
    is_bot: bool
    changed_fields: str
    old_tcpa: Optional[float] = None
    new_tcpa: Optional[float] = None
    old_budget: Optional[float] = None
    new_budget: Optional[float] = None
    change_event: str = ""
    resource_name: str = ""     # change_event.change_resource_name (đối soát nhiều-một theo resource_names, I7)


@dataclass
class CheckResult:
    check: IntegrityCheckId
    ok: bool
    detail: str = ""
    numbers: dict[str, Any] = field(default_factory=dict)


@dataclass
class IntegrityResult:
    product: str
    as_of: date
    passed: bool
    checks: list[CheckResult]
    allowed_directions: list[Direction]         # trượt → [DOWN] (chỉ giảm + phanh)
    conv_action_changed: bool = False           # → chặn tăng + ép giá 14 ngày
    app_zero_conv: bool = False                 # → INTEGRITY_BRAKE AUTO + P1
    data_through: Optional[date] = None
    zero_conv_apps: list[str] = field(default_factory=list)   # app_id có chi mà 0 conversion — phanh CHỈ camp của app đó
    conv_action_rebuild: bool = False           # hết 14 ngày chặn, nền CPI còn dựng lại → tăng/ép giá cần T2
    conv_action_changed_on: Optional[date] = None   # ngày cấu hình conversion_action đổi gần nhất (từ sổ RUN_DONE)


@dataclass
class FactsBundle:
    product: str
    as_of: date                                 # ngày lượt chạy theo múi giờ tài khoản
    data_through: Optional[date]
    account_tz: Optional[str]
    currency: Optional[str]
    days: list[CampaignDay]
    network: list[NetworkDay]
    conv_actions: list[ConvActionDay]
    settings_latest: dict[str, dict[str, Any]]  # campaign_id → dòng snapshot mới nhất (cột gốc của pull)
    settings_snapshot_date: Optional[date]
    timeline: list[SettingChange]
    change_events: list[ChangeEventRow]
    lineage: dict[str, str]                     # campaign_id → lineage_root
    coverage: dict[str, Any]                    # khối của sản phẩm trong _pull_coverage.json
    sources: dict[str, list[str]]               # preset → file đã đọc (đường dẫn tương đối)
    warnings: list[str] = field(default_factory=list)
    tree: Optional["LiveTree"] = None           # cây camp → ad group → ad (facts.load_tree; load_facts(with_tree=True))


# ----------------------------------------------------------------------------- cây live (SPEC v3 §A.5.3-d)
@dataclass
class LiveAd:
    """Một ad App (preset ad_group_ad_media). Asset là resource name (customers/<id>/assets/<id>)."""
    ad_id: str
    ad_group_id: str
    campaign_id: str
    status: str                                 # ENABLED | PAUSED (REMOVED không kéo)
    approval_status: str = ""                   # APPROVED | DISAPPROVED | APPROVED_LIMITED | …
    ad_strength: str = ""
    images: tuple[str, ...] = ()
    videos: tuple[str, ...] = ()
    headlines: tuple[str, ...] = ()
    descriptions: tuple[str, ...] = ()


@dataclass
class LiveAdGroup:
    ad_group_id: str
    campaign_id: str
    name: str
    status: str                                 # ENABLED | PAUSED
    type: str = ""
    key_content: tuple[str, ...] = ()           # facts.ad_group_key_content
    kc_source: str = ""                         # "declared" | "registered" | "mixed" | "name" (chỉ báo cáo) | ""
    language: Optional[str] = None
    ads: list[LiveAd] = field(default_factory=list)


@dataclass
class LiveCampaign:
    campaign_id: str
    customer_id: str
    name: str
    status: str                                 # ENABLED | PAUSED | … (ảnh chụp cài đặt)
    app_id: str = ""
    budget: Optional[float] = None
    tcpa: Optional[float] = None
    end_date: Optional[str] = None              # YYYY-MM-DD từ campaign.end_date_time (None = không hạn)
    managed: bool = False                       # có trong control (bản hiệu lực)
    registered: bool = False                    # camp máy tạo (STRUCT_CREATED)
    cell: Optional[str] = None
    ignored: bool = False                       # control.ignore
    unmanaged_cell: Optional[str] = None        # control.unmanaged_assign
    ad_groups: dict[str, LiveAdGroup] = field(default_factory=dict)


@dataclass
class LiveTree:
    """Cây live dựng từ dữ liệu pull (không gọi API): camp (kể cả PAUSED) → ad group → ad + asset ảnh / video."""
    product: str
    as_of: date
    settings_date: Optional[date]               # ảnh chụp campaign_settings dùng
    ad_groups_date: Optional[date]              # bản chụp preset ad_groups
    ads_date: Optional[date]                    # bản chụp preset ad_group_ad_media
    campaigns: dict[str, LiveCampaign] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)
    sources: dict[str, list[str]] = field(default_factory=dict)

    def ad_group(self, ad_group_id: str) -> Optional[LiveAdGroup]:
        for c in self.campaigns.values():
            ag = c.ad_groups.get(str(ad_group_id))
            if ag is not None:
                return ag
        return None

    def enabled_ad_groups(self, campaign_id: str) -> list[LiveAdGroup]:
        c = self.campaigns.get(str(campaign_id))
        return [] if c is None else [g for g in c.ad_groups.values() if g.status == "ENABLED"]


@dataclass
class CI:
    value: Optional[float]
    lo: Optional[float]
    hi: Optional[float]


@dataclass
class MCPI:
    value: Optional[float]
    lo80: Optional[float]
    hi80: Optional[float]
    z_conv: Optional[float]                     # z của Δconversion; < mcpi_min_z → không dùng
    usable: bool
    method: str = ""                            # "control" | "pre_trend" | "expected_eps"


@dataclass
class CampaignMetrics:
    campaign_id: str
    cell: Optional[str]
    as_of: date
    window_end: date                            # D-2 (iOS D-4)
    spend7: float
    spend14: float
    installs7: float
    installs14: float
    conv7: float
    cpi7: CI
    cpi14: CI
    cpi28: Optional[float]
    phi: float                                  # hệ số phân tán quasi-Poisson đo theo camp
    installs_per_day: float
    tcpa: Optional[float]
    budget: Optional[float]
    spend_avg7: float
    u7: Optional[float]                         # chi 7 ngày ÷ Σ ngân sách theo snapshot
    binding_b: Optional[float]                  # CPI14 ÷ tCPA
    binding: BindingState
    budget_state: BudgetState
    learning: bool
    learning_days: int
    expected_spend: Optional[float]
    mcpi: Optional[MCPI]
    cpr3: Optional[float]
    eps_hat: float                              # độ co giãn ε (prior 2,0 tới khi đo được)
    eps_source: str                             # "prior" | "pooled" | "campaign"
    mde_rel: Optional[float]                    # mức phát hiện tối thiểu (tương đối) của CPI7
    ipm14: Optional[float] = None
    cvr_search14: Optional[float] = None
    network_share: dict[str, float] = field(default_factory=dict)
    extra: dict[str, Any] = field(default_factory=dict)


@dataclass
class CellMetrics:
    cell: str
    month: str
    kpi_cpi: Optional[float]
    monthly_budget: Optional[float]
    spend_mtd: float
    installs_mtd: float
    cpi_mtd: Optional[float]
    days_elapsed: int
    days_in_month: int
    envelope_day: Optional[float]               # min((trần − chi MTD)/ngày còn lại, 1,10 × trần/số ngày)
    expected_spend_day: float                   # Σ chi kỳ vọng (camp bot quản) + tải cố định (camp người)
    unmanaged_load: float
    b_ratio: Optional[float]                    # expected_spend_day ÷ envelope_day
    pace: Optional[float]                       # nhịp volume
    cpi7_lo80: Optional[float]
    cpi14_hi80: Optional[float]
    projected_month_spend: Optional[float]
    regime: Optional[CellRegime] = None         # policy.cell_regime gán
    valid: bool = True
    invalid_reason: str = ""
    unassigned_unmanaged: list[str] = field(default_factory=list)  # camp người quản cùng nền tảng chưa gán được ô
    kpi_control: Optional[float] = None         # KPI tháng khai trong control (kpi_cpi = KPI hiệu lực, có thể là
                                                # kpi_override đã DUYET trên sổ); trần cứng writer luôn theo KPI control
    feasibility: dict[str, Any] = field(default_factory=dict)  # kpi_feasibility.assess (FEASIBLE/AT_RISK/INFEASIBLE,
                                                # sàn volume, đường cong, phương án KPI_REVIEW, UNDERDELIVERY)
    budget_factor: Optional[float] = None       # k_m áp vào trần tháng (≤ 1; None = không áp) — value_guard
    monthly_budget_eff: Optional[float] = None  # trần tháng × k_m dùng cho phong bì ngày + nhịp volume (None = trần gốc)
    value_guard: dict[str, Any] = field(default_factory=dict)  # tóm tắt LTV/CAC thị trường của ô (value_guard.cell_view)


def test_reserve_offset(proposal: Any, cell: Any) -> float:
    """Phần Δ chi/ngày của lệnh BẬT camp test ĐÃ nằm trong dự phóng tháng của ô (money F3, §D.4.1): từ TEST_CONFIRM
    stats.apply_test_reserve cộng phần giữ chỗ chưa chi vào dự phóng, nên phép phong bì (classify.overspend_after, G15,
    executor) chỉ cộng thêm `delta_spend_day − offset`. `evidence.delta_spend_day` vẫn là ngân sách ngày LIVE (I3: không
    bao giờ coi là 0) — offset chỉ dùng cho phép phong bì. Offset = min(evidence.reserved_daily_counted, phần giữ chỗ chưa
    chi mà CHÍNH ô này đã cộng vào dự phóng); ô chưa áp giữ chỗ / số không đọc được → 0 (tính đủ Δ, chặt hơn)."""
    p_ev = getattr(proposal, "evidence", None) or {}
    try:
        claim = float(p_ev.get("reserved_daily_counted") or 0.0)
        have = getattr(cell, "test_reserve_unspent_daily", None)
        if have is None:
            have = getattr(cell, "test_reserved_daily", None)
        have = float(have or 0.0)
    except (TypeError, ValueError, AttributeError):
        return 0.0
    if not (claim == claim and have == have) or claim <= 0 or have <= 0:
        return 0.0
    return min(claim, have)


def extend_offset(proposal: Any, cell: Any, camp_metrics: Any = None) -> float:
    """money F3 (vòng chốt): phần Δ chi/ngày của lệnh GIA HẠN camp test (T_EXTEND) ĐÃ nằm trong dự phóng tháng của ô —
    dự phóng = chi MTD + Σ chi kỳ vọng / ngày của camp (gồm chính camp test) × ngày còn lại, không biết end_date, nên
    camp test đang chạy đã được tính tới hết tháng. Offset = min(evidence.in_projection_daily, chi kỳ vọng / ngày của
    ô, chi kỳ vọng / ngày của chính camp test nếu có chỉ số); lệnh khác / số không đọc được → 0 (tính đủ Δ, chặt hơn)."""
    if getattr(proposal, "rule_id", None) is not RuleId.T_EXTEND:
        return 0.0
    p_ev = getattr(proposal, "evidence", None) or {}
    try:
        claim = float(p_ev.get("in_projection_daily") or 0.0)
        bound = float(getattr(cell, "expected_spend_day", None) or 0.0)
        if camp_metrics is not None:
            v = getattr(camp_metrics, "expected_spend", None)
            v = getattr(camp_metrics, "spend_avg7", None) if v is None else v
            bound = min(bound, float(v or 0.0))
    except (TypeError, ValueError, AttributeError):
        return 0.0
    if not (claim == claim and bound == bound) or claim <= 0 or bound <= 0:
        return 0.0
    return min(claim, bound)


@dataclass
class Flag:
    """Cờ chẩn đoán — cùng hình {p, where, flag, detail} của meta_claude_camp_report.py."""
    code: DiagCode
    p: Priority
    where: str                                  # "camp <id> · <tên>" | "ô <cell>" | "sản phẩm"
    flag: str                                   # câu tiếng Việt, số trong detail
    detail: dict[str, Any] = field(default_factory=dict)
    campaign_id: Optional[str] = None
    cell: Optional[str] = None


QUALITY_COLUMNS = (
    "cohort_date", "traffic_group", "campaign_id", "ad_group", "country", "platform", "app_version",
    "n", "r1_users", "r3_users", "r7_users", "onboarding_users", "bounce_users", "app_remove_d0_users",
    "d0_active_events_median", "d0_engagement_ms_median", "d0_sessions_median",
    "active_rule", "extracted_at",
)


@dataclass
class QualityRow:
    """Một dòng `Raw Data/GA4/uac_quality/` (uac_quality_extract.py). Cột = QUALITY_COLUMNS."""
    cohort_date: date
    traffic_group: str                          # "uac" | "organic_play"
    campaign_id: str                            # "" với organic
    ad_group: str
    country: str
    platform: str
    app_version: str
    n: int
    r1_users: int
    r3_users: int
    r7_users: int
    onboarding_users: int
    bounce_users: int
    app_remove_d0_users: int
    d0_active_events_median: Optional[float]
    d0_engagement_ms_median: Optional[float]
    d0_sessions_median: Optional[float]
    active_rule: str                            # mã định nghĩa active-day đang dùng (băm 8 ký tự)
    extracted_at: str


# ---- nhịp TUẦN của chất lượng user (LuongTD chốt 07/11/2026: kéo GA4 1 lần/tuần, không hằng ngày)
QUALITY_R3_DAYS = 3                 # R3 chín khi có bảng event CN + 3
QUALITY_GA4_LAND_DAYS = 1           # bảng GA4 ngày D về trong ngày D + 1
QUALITY_WEEK_READY_DAYS = QUALITY_R3_DAYS + QUALITY_GA4_LAND_DAYS     # tuần T2–CN sẵn sàng từ CN + 4 (thứ Năm)
QUALITY_WEEK_STALENESS_DEFAULT = 5  # = _default.quality.week_staleness_days
QUALITY_GA4_READY_HHMM = "13:30"    # bảng GA4 ngày D-1 về ~13:15 (= uac_quality_extract.GA4_D1_READY_HHMM)
QUALITY_R3_ZERO_MIN_N = 50          # ngày cohort ≥ 50 người mà R3 = 0 → bảng event CN + 3 thiếu, không phải số thật


def week_monday(d: date) -> date:
    return d - timedelta(days=d.weekday())


def latest_week_with_lag(as_of: date, days_after_sunday: int) -> date:
    """T2 của tuần T2–CN mới nhất có CN + days_after_sunday ≤ as_of."""
    last_sun = as_of - timedelta(days=int(days_after_sunday))
    mon = week_monday(last_sun)
    return mon if last_sun.weekday() == 6 else mon - timedelta(days=7)


def quality_ready_week(as_of: date) -> date:
    """Tuần cohort mới nhất CÓ THỂ đã được kéo (R3 chín, bảng về): CN + 4 ≤ as_of — từ thứ Năm là tuần vừa rồi."""
    return latest_week_with_lag(as_of, QUALITY_WEEK_READY_DAYS)


def quality_required_week(as_of: date, staleness_days: int = QUALITY_WEEK_STALENESS_DEFAULT) -> date:
    """Tuần cohort cổng toàn vẹn BẮT BUỘC phải có: CN + staleness_days ≤ as_of. Mặc định 5 → T2–T5 (kể cả thứ Năm,
    vì lượt 10:00 chạy trước lượt kéo tuần 13:45) đòi tuần TRƯỚC NỮA; từ thứ Sáu đòi tuần vừa rồi."""
    return latest_week_with_lag(as_of, staleness_days)


def quality_week_complete(rows: Iterable["QualityRow"], monday: date) -> bool:
    """Tuần có đủ 7 ngày cohort (n > 0) trong bảng chất lượng (mọi nhóm traffic) — lượt tuần đã kéo trọn tuần."""
    days = {r.cohort_date for r in rows if r.n and monday <= r.cohort_date <= monday + timedelta(days=6)}
    return len(days) == 7


def quality_week_mature(rows: Iterable["QualityRow"], monday: date) -> bool:
    """Tuần đủ 7 ngày cohort VÀ R3 đã chín từng ngày: mỗi ngày có ô r3 không trống, và ngày đông người
    (n ≥ QUALITY_R3_ZERO_MIN_N) không có R3 = 0 — bảng event CN + 3 về trễ thì wildcard `events_*` bỏ qua bảng thiếu
    và R3 ra 0 thay vì trống. Chưa chín = coi như chưa kéo (lượt QUALITY kéo lại, cổng toàn vẹn không chấm tuần đó)."""
    end = monday + timedelta(days=6)
    n: dict[date, int] = {}
    r3: dict[date, Optional[int]] = {}
    for r in rows:
        if not (monday <= r.cohort_date <= end) or not r.n:
            continue
        n[r.cohort_date] = n.get(r.cohort_date, 0) + int(r.n)
        if r.r3_users is not None:
            r3[r.cohort_date] = (r3.get(r.cohort_date) or 0) + int(r.r3_users)
    if len(n) != 7:
        return False
    return all(d in r3 and not (r3[d] == 0 and n[d] >= QUALITY_R3_ZERO_MIN_N) for d in n)


def quality_verdict_week(as_of: date, rows: Iterable["QualityRow"],
                         staleness_days: int = QUALITY_WEEK_STALENESS_DEFAULT) -> tuple[date, date, bool]:
    """(tuần chấm, tuần bắt buộc, tuần chấm đã chín?) — tuần chấm = tuần sẵn sàng nếu đã kéo đủ và R3 chín
    (quality_week_mature), ngược lại tuần bắt buộc (≤ tuần sẵn sàng). Verdict của một tuần áp cho mọi ngày tới khi
    tuần sau được kéo."""
    rows = list(rows)
    ready = quality_ready_week(as_of)
    required = min(quality_required_week(as_of, staleness_days), ready)
    if quality_week_mature(rows, ready):
        return ready, required, True
    return required, required, quality_week_mature(rows, required)


def quality_week_pending_at(week: date, d0: date, staleness_days: int = QUALITY_WEEK_STALENESS_DEFAULT) -> bool:
    """Verdict tuần cohort `week` CHƯA chắc có khi thay đổi ngày d0 được làm: tuần đó đã kết thúc trước d0 nhưng chưa
    tới hạn bắt buộc (CN + staleness_days > d0) — vd thay đổi T2–T5 làm khi tuần vừa xong chưa được kéo (thứ Năm
    13:45). Thay đổi làm "mù" verdict đó vẫn phải chịu verdict đó (watch/R2 hoàn nếu nó ĐỎ)."""
    return week + timedelta(days=6) < d0 and week > quality_required_week(d0, staleness_days)


@dataclass
class QualityVerdict:
    campaign_id: Optional[str]
    cell: Optional[str]
    level: QualityLevel
    state: QualityState
    cause: QualityCause = QualityCause.NONE
    week: Optional[str] = None                  # tuần cohort T2 (YYYY-MM-DD) được chấm
    n: int = 0
    metrics: dict[str, dict[str, Any]] = field(default_factory=dict)  # "r1"→{p,p0,z,rel,abs_pp,state}
    shift_share: dict[str, Any] = field(default_factory=dict)
    season_capped: bool = False                 # trong cửa sổ lịch → tối đa VÀNG
    evidence_tier: str = ""                     # T1/T2/T3 theo analysis-integrity
    reasons: list[str] = field(default_factory=list)


# ----------------------------------------------------------------------------- đề xuất / hành động
@dataclass
class Expectation:
    metric: str                                 # "CPI7" | "installs_per_day" | "spend_per_day" | "CPR3"
    lo: Optional[float]
    hi: Optional[float]
    eval_dates: list[str]                       # YYYY-MM-DD (vd +3, +7 ngày đã chín)
    review_date: str


@dataclass
class RollbackCondition:
    text: str                                   # tiếng Việt, in vào email
    rules: list[dict[str, Any]] = field(default_factory=list)  # máy đọc: [{"kind":"mcpi_lo80_gt","x_kpi":1.2}, …]


@dataclass
class Proposal:
    """Đầu ra của policy/watch/approvals (rollback) — chưa phân lớp, chưa có action_id."""
    product: str
    customer_id: str
    campaign_id: str
    app_id: str
    cell: Optional[str]
    rule_id: RuleId
    field: Optional[Field]                      # None với MANUAL (R9)
    before: Any                                 # giá trị theo snapshot lúc lập kế hoạch
    after: Any
    step_pct: Optional[float]
    direction: Direction
    currency: str
    evidence: dict[str, Any]                    # chỉ số do máy tính — KHÔNG chữ do LLM viết
    expectation: Optional[Expectation]
    rollback_condition: Optional[RollbackCondition]
    review_date: Optional[str]
    diag_codes: list[DiagCode] = field(default_factory=list)
    quality_state: Optional[QualityState] = None
    campaign_name: str = ""
    parent_id: Optional[str] = None             # action được hoàn (rollback) hoặc cặp R8
    fraction: Optional[float] = None            # hoàn một phần (0,5)
    manual_text: str = ""                       # R9: mô tả việc người cần làm (máy dựng, Claude làm giàu ở report)
    is_increase: bool = False                   # direction == UP (tiện cho guard)
    source: str = "policy"                      # "policy" | "watch" | "pacing" | "email" | "manual_order" | "integrity"


@dataclass
class PlanResult:
    """Đầu ra của policy.plan() cho một sản phẩm, một lượt."""
    proposals: list[Proposal]                   # ≤ 1 đề xuất ghi / camp (trừ cặp R8 cắt+cộng)
    manual: list[Proposal]                      # R9 — MANUAL
    frozen: dict[str, list[str]]                # campaign_id → lý do R0 (tiếng Việt)
    regimes: dict[str, CellRegime]              # ô → chế độ lượt này
    envelope: list[Proposal] = field(default_factory=list)   # mở rộng phong bì / ratchet (T2/T3, field=None)
    notes: list[str] = field(default_factory=list)
    text_swaps: list[Proposal] = field(default_factory=list)  # TEXT_SWAP (field=TEXT_ASSETS) — text_swap.plan


@dataclass
class GuardResult:
    guard_id: GuardId
    outcome: GuardOutcome
    reason: str = ""                            # tiếng Việt khi BLOCK/DEFER
    detail: dict[str, Any] = field(default_factory=dict)
    phase: Phase = Phase.PLAN

    @property
    def passed(self) -> bool:
        return self.outcome is GuardOutcome.PASS


class GuardSummary(NamedTuple):
    passed: bool
    blocked: list[GuardResult]
    deferred: list[GuardResult]


def summarize_guards(results: Iterable[GuardResult]) -> GuardSummary:
    rs = list(results)
    blocked = [r for r in rs if r.outcome is GuardOutcome.BLOCK]
    deferred = [r for r in rs if r.outcome is GuardOutcome.DEFER]
    return GuardSummary(not blocked and not deferred, blocked, deferred)


@dataclass
class Classification:
    action_class: ActionClass
    reasons: list[str] = field(default_factory=list)   # vì sao ra lớp này (tiếng Việt)
    overspend_pct_after: Optional[float] = None         # vượt chi luỹ kế tháng sau hành động
    veto_minutes: Optional[int] = None                  # AUTO tăng: 120


@dataclass
class ApprovalRecord:
    verb: ApprovalVerb
    by_handle: str
    at: str                                     # ISO
    header_sha256: str                          # băm header xác thực thô (không lưu địa chỉ)
    message_id_sha256: str = ""
    reason: str = ""


@dataclass
class Action:
    action_id: str                              # GA-<MÃ>-<YYYYMMDD>-<nn>
    proposal: Proposal
    classification: Classification
    state: ActionState
    run_id: str
    created_at: str
    guards: list[GuardResult] = field(default_factory=list)
    expires_at: Optional[str] = None            # 24 giờ sau khi đề xuất
    veto_deadline: Optional[str] = None
    approvals: list[ApprovalRecord] = field(default_factory=list)
    executed_at: Optional[str] = None
    executed_after: Any = None                  # giá trị đọc lại sau ghi
    rolled_back_by: Optional[str] = None        # action_id con đã hoàn action này
    watch: list[dict[str, Any]] = field(default_factory=list)
    policy_sha: str = ""
    control_sha: str = ""

    @property
    def tier(self) -> Optional[ActionClass]:
        c = self.classification.action_class
        return c if c in (ActionClass.T1, ActionClass.T2, ActionClass.T3) else None


@dataclass
class WriteRequest:
    """Một lệnh ghi đã chốt — executor dựng argv của writer từ đây (không từ chữ tự do)."""
    product: str
    customer_id: str
    campaign_id: str
    field: Field
    after: Any                                  # đơn vị tiền tài khoản / "ENABLED"|"PAUSED"
    expect_before: Any
    currency: str
    kpi: Optional[float]                        # bắt buộc với target_cpa (writer: tCPA ≤ 1,2 × KPI)
    reason: str                                 # "<rule_id> <action_id>"
    action_id: Optional[str] = None
    manual_order: Optional[str] = None          # handle — loại trừ với action_id
    actor: str = ""
    text: Optional[dict[str, Any]] = None       # TEXT_ASSETS: {"ad_id", "field_type", "before": [5], "after": [5]}


@dataclass
class ExecResult:
    action_id: Optional[str]
    state: ActionState
    writer_outcome: str                         # outcome nguyên văn của writer
    exit_code: int                              # 0/2/3/4 của writer
    refusal: Optional[str] = None               # mã từ chối của writer (CAS_MISMATCH…)
    before_live: Any = None
    after_live: Any = None
    request_ids: list[str] = field(default_factory=list)
    writer_record: dict[str, Any] = field(default_factory=dict)
    kill: bool = False
    message: str = ""


@dataclass
class WatchResult:
    action_id: str
    verdict: WatchVerdict
    eval_day: Optional[int]                     # +3 / +7 / cuối cửa sổ
    eps: Optional[float] = None
    mcpi: Optional[MCPI] = None
    numbers: dict[str, Any] = field(default_factory=dict)
    rollback: Optional[Proposal] = None         # đề xuất hoàn kèm theo (nếu có)
    memory_update: dict[str, Any] = field(default_factory=dict)


@dataclass
class HumanEdit:
    ts: datetime
    campaign_id: str
    lever: str                                  # target_cpa | daily_budget | status | asset | ad_group | other
    before: Any
    after: Any
    user_hash: str
    client_type: str
    outside_policy_band: bool = False           # → HUMAN_OWNED


@dataclass
class ReconcileResult:
    ok: bool
    kill: bool
    mismatches: list[dict[str, Any]]            # {"kind": "bot_change_without_ledger"|"executed_without_change"|"api_non_bot"|…}
    automation_hits: list[dict[str, Any]]       # client_type RECOMMENDATIONS/AUTOMATED_RULE/SCRIPTS/INTERNAL_TOOL
    human_edits: list[HumanEdit] = field(default_factory=list)
    freeze_campaigns: list[str] = field(default_factory=list)
    # D4 (nhiều máy, 14/11/2026): change_event qua API của bot MÁY GIỮ KHOÁ TRƯỚC (danh tính khác bot máy này) khớp dòng
    # ghi đã NHẬP từ bản sao sổ (ts ≤ dòng IMPORT mới nhất) — không phải người sửa, không DỪNG; báo cáo nêu.
    former_bot: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class ApprovalCommand:
    verb: ApprovalVerb
    target: str                                 # action_id hoặc mã sản phẩm / "ALL"
    token: Optional[str] = None
    reason: str = ""
    line: str = ""                              # dòng gốc (đã gấp)
    network: Optional[str] = None               # DUNG / DUNG HOAN: "GG" | "ASA" | None = mọi network (autopilot_core)
    # TEST (SPEC v3 §D.2): tham số tách trên DÒNG GỐC chưa gấp (giữ hoa / thường, nháy cong) — cùng dạng
    # autopilot_core.commands.Command.params (khoá "errors" rỗng = đủ) → autopilot_core.testing.request_from_params
    params: Optional[dict[str, Any]] = None


# Kết quả của approvals.apply_command / testing_uac.handle_command: các dòng sổ cần ghi (chưa có run_id + 4 mã băm).
ApplyResult = list[dict[str, Any]]


@dataclass
class InboundMail:
    message_id: str
    thread_id: str
    received_at: datetime
    from_addr: str
    subject: str
    text: str
    html: str
    headers: list[tuple[str, str]]              # cặp header thô, đúng thứ tự


@dataclass
class SenderCheck:
    ok: bool
    handle: Optional[str]
    max_tier: Optional[ActionClass]
    reasons: list[str] = field(default_factory=list)
    header_sha256: str = ""


@dataclass
class CampaignMemory:
    """Vòng học ngắn — suy ra từ sổ (MEMORY_UPDATE), tái lập được bằng replay."""
    campaign_id: str
    eps_samples: list[float] = field(default_factory=list)
    floor_memory: Optional[float] = None
    floor_memory_until: Optional[str] = None
    saturation_until: Optional[str] = None
    pressure_stop_until: Optional[str] = None
    bad_verdicts_in_row: int = 0
    ladder_start: dict[str, Any] = field(default_factory=dict)   # {"tcpa":…, "ts":…, "conv_pd":…}
    reverted_values: list[dict[str, Any]] = field(default_factory=list)  # [{"field","value","until"}]
    rule_hits: dict[str, dict[str, int]] = field(default_factory=dict)  # rule → {"n":…, "keep":…}


@dataclass
class ChangeRecord:
    """Mỗi lần giá trị đòn bẩy đổi (bot hoặc người) — đầu vào cooldown/dao động/luỹ kế."""
    ts: str
    campaign_id: str
    field: Field
    before: Any
    after: Any
    actor_kind: str                             # "bot" | "human" | "google_auto"
    rule_id: Optional[str] = None
    action_id: Optional[str] = None
    is_rollback: bool = False


@dataclass
class LedgerState:
    """Mọi trạng thái suy ra từ sổ (ledger.derive_state). Không có nguồn trạng thái nào khác."""
    product: str
    last_seq: int = 0
    last_hash: str = GENESIS_HASH
    chain_ok: bool = True
    actions: dict[str, Action] = field(default_factory=dict)
    changes: list[ChangeRecord] = field(default_factory=list)
    kill: KillState = field(default_factory=KillState)
    activation: Optional[dict[str, str]] = None # hashes của CONTROL_ACTIVATE cuối
    activated_at: Optional[str] = None
    activated_by: Optional[str] = None
    run_done: set[str] = field(default_factory=set)          # "<YYYY-MM-DD>/<RunSlot>"
    human_owned: dict[str, str] = field(default_factory=dict)  # "<campaign_id>|<field>" → since
    human_ad_edits: dict[str, str] = field(default_factory=dict)  # campaign_id → ISO lần NGƯỜI sửa ad/asset gần nhất
    lever_frozen_until: dict[str, str] = field(default_factory=dict)  # "<campaign_id>|<field>" → ISO
    rule_disabled_until: dict[str, str] = field(default_factory=dict)  # "<campaign_id>|<rule_id>" → ISO
    suppressed_until: dict[str, str] = field(default_factory=dict)     # "<campaign_id>|<rule_id>|<dir>" → ISO
    memory: dict[str, CampaignMemory] = field(default_factory=dict)
    regimes: dict[str, CellRegime] = field(default_factory=dict)       # regime cuối theo ô (dải trễ)
    last_approver_activity: Optional[str] = None                       # G21 dead-man
    used_tokens: set[str] = field(default_factory=set)                 # sha256(token) đã dùng
    # SPEC v3: bản ghi STRUCT_CREATED (detail + "_ts", "_seq") và dòng TEST_* của phần sổ ĐÃ kiểm chuỗi HMAC —
    # config.effective_control / ledger.registered_campaigns / ledger.open_tests đọc từ đây.
    struct_created: list[dict[str, Any]] = field(default_factory=list)
    test_lines: list[dict[str, Any]] = field(default_factory=list)     # {"event","ts","seq","detail"}


@dataclass
class RunContext:
    run_id: str                                 # "<MÃ>-<YYYYMMDDTHHMMSS>-<slot>"
    product: str
    slot: RunSlot
    now: datetime                               # có múi giờ
    as_of: date                                 # ngày theo múi giờ tài khoản
    is_runner: bool                             # tên cũ: = máy này GIỮ khoá (GG, MÃ) còn hạn (claims.holds — D3)
    dry_run: bool                               # True: không ghi sổ, không email (máy không giữ khoá sản phẩm)
    host: str = ""                              # chỉ để hiển thị (không còn ràng buộc máy/người dùng nào)
    user: str = ""
    claim_note: str = ""                        # ai giữ khoá / hạn tới khi nào (run.open_session ghi, báo cáo đọc)


@dataclass
class GuardContext:
    """Mọi thứ guard cần — guard là hàm THUẦN trên đối tượng này (đọc lỗi = thiếu trường = BLOCK)."""
    run: RunContext
    ctx: ProductCtx
    control: ControlFile
    policy: PolicyBundle
    activation: Activation
    ledger: LedgerState
    integrity: Optional[IntegrityResult]
    metrics: dict[str, CampaignMetrics]
    cells: dict[str, CellMetrics]
    quality: dict[str, QualityVerdict]          # campaign_id → verdict (khoá "cell:<cell>" cho cấp ô)
    freeze_windows: list[FreezeWindow]
    account_changes_today: dict[str, int]       # customer_id → số lần đổi hôm nay (account_state)
    api_ops_left: Optional[int]
    effective_mode: Mode
    live: Optional[dict[str, Any]] = None       # google_ads_update.read_campaign(...) — chỉ pha EXECUTE
    live_change_events: Optional[list[ChangeEventRow]] = None
    validate_result: Optional[ExecResult] = None
    validated_at: Optional[datetime] = None
    worktree_clean: Optional[bool] = None
    worktree_commit: Optional[str] = None
    lock_held: bool = False
    todays_plan: Optional[list[Proposal]] = None  # G22: kế hoạch hôm nay sinh lại


# ----------------------------------------------------------------------------- dòng sổ máy
LEDGER_FIELDS = (
    "seq", "ts", "prev_hash", "hash", "event", "run_id", "action_id", "parent_id", "product",
    "customer_id", "campaign_id", "app_id", "cell", "rule_id", "policy_sha", "control_sha",
    "engine_sha", "approvers_sha", "class", "tier", "state", "field", "before", "after", "step_pct",
    "currency", "evidence", "expected", "revert_if", "actor", "approval", "google", "readback",
    "guards", "note", "detail",
)


class LedgerLine(TypedDict, total=False):
    """Một dòng JSONL `products/<MÃ>/Audited/uac-autopilot/ledger/<YYYY-MM>.jsonl`.

    `hash` = HMAC-SHA256(khoá ledger, prev_hash + canonical_json(dòng bỏ khoá "hash")).
    Dòng đầu file tháng mới nối `prev_hash` = hash cuối của tháng trước (chuỗi xuyên tháng);
    dòng đầu tiên của sản phẩm dùng GENESIS_HASH. Không lưu địa chỉ email, không lưu token."""
    seq: int
    ts: str
    prev_hash: str
    hash: str
    event: str                      # LedgerEvent
    run_id: str
    action_id: Optional[str]
    parent_id: Optional[str]
    product: str
    customer_id: Optional[str]
    campaign_id: Optional[str]
    app_id: Optional[str]
    cell: Optional[str]
    rule_id: Optional[str]
    policy_sha: str
    control_sha: str
    engine_sha: str
    approvers_sha: str
    # "class" là từ khoá Python → đọc bằng line["class"]
    tier: Optional[str]
    state: Optional[str]            # ActionState SAU sự kiện (với sự kiện gắn action)
    field: Optional[str]
    before: Any
    after: Any
    step_pct: Optional[float]
    currency: Optional[str]
    evidence: dict[str, Any]
    expected: Optional[dict[str, Any]]
    revert_if: Optional[dict[str, Any]]
    actor: str                      # "uac-autopilot@<host>" | "human:<handle>" | "system"
    approval: Optional[dict[str, Any]]  # {"verb","by","header_sha256","message_id_sha256"}
    google: Optional[dict[str, Any]]    # {"request_ids":[…],"validate":"OK","outcome":…,"exit_code":…}
    readback: Optional[dict[str, Any]]  # {"ok":bool,"value":…}
    guards: Optional[list[dict[str, Any]]]
    note: str
    detail: dict[str, Any]


# ----------------------------------------------------------------------------- hợp đồng sổ LỆNH CẤU TRÚC (I5, U2)
# Chốt ở gói U2 trước sóng 2 — writer (U1), executor / classify / guards (U3), structure / testing_uac (U5) dùng ĐÚNG
# hợp đồng này, không tự chế. Sổ là tập khoá đóng (LEDGER_FIELDS): không thêm khoá cấp đầu, mọi trường mới nằm trong
# `before` / `after` / `detail`. Mọi giá trị trên APPROVED biết được lúc lập kế hoạch từ CSV (không băm ảnh chụp live).
#
#   field            line.campaign_id     before                                      after
#   campaign_clone   camp NGUỒN           {"source_campaign_id", "absent": <tên đích>} {"spec", "spec_sha256", "intent_key"}
#   ad_group_create  camp CHỨA            {"container_campaign_id", "absent": <tên>}  {"spec", "spec_sha256", "intent_key"}
#   ad_group_status  camp chứa ad group   {"ad_group_id", "status"} (status từ CSV)    {"ad_group_id", "status"}
#   ad_status        camp chứa ad         {"ad_group_id", "ad_id", "status"}           {"ad_group_id", "ad_id", "status"}
#   end_date         camp máy tạo         "YYYY-MM-DD" | None (hạn hiện tại)           "YYYY-MM-DD"
#   status/daily_budget của camp máy tạo: như camp thường (STRUCT_ENABLE = status ENABLED, evidence.delta_spend_day).
#
# Thực thể đích nằm TRONG giá trị (khuôn text_assets): giấy phép băm before/after nên lệnh dừng ad group G không dùng
# lại được cho G2. `status` chỉ ENABLED / PAUSED (không bao giờ REMOVED).
# Dòng EXECUTED của lệnh tạo: detail.tree_sha256 + detail.resource_names (writer trả) — chỉ lưu vết, KHÔNG so trên
# APPROVED. Ngay sau đó executor ghi dòng STRUCT_CREATED: detail = đủ autopilot_core.structops.STRUCT_CREATED_FIELDS
# (ledger._check_entry từ chối thiếu trường). Dòng TEST_*: detail theo autopilot_core.testing.RECORDS, mã test ở
# detail.test_id (KHÔNG ở action_id cấp đầu). Lệnh ghi của test mang action id thường + evidence.test_id.
# Thông điệp giấy phép lệnh tạo: autopilot_core.structops.struct_permit_message(**struct_permit_fields(line)).
STRUCT_PERMIT_KEYS = ("product", "customer_id", "campaign_id", "field", "spec_sha256", "intent_key", "action_id")
STRUCT_CREATE_AFTER_KEYS = ("spec", "spec_sha256", "intent_key")
STRUCT_CREATE_BEFORE_KEYS: dict[Field, tuple[str, str]] = {
    Field.CAMPAIGN_CLONE: ("source_campaign_id", "absent"),
    Field.AD_GROUP_CREATE: ("container_campaign_id", "absent"),
}
ENTITY_STATUS_KEYS: dict[Field, tuple[str, ...]] = {
    Field.AD_GROUP_STATUS: ("ad_group_id", "status"),
    Field.AD_STATUS: ("ad_group_id", "ad_id", "status"),
}
STRUCT_EXECUTED_DETAIL_KEYS = ("tree_sha256", "resource_names")
_HEX10_RE = re.compile(r"^[0-9a-f]{10}$")
_DATE_ISO_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def spec_sha256(spec: Any) -> str:
    """sha256 hex của spec chuẩn tắc — cùng kết quả autopilot_core.structops.spec_sha256 cho spec JSON thuần."""
    return sha256_hex(canonical_json(spec))


def spec_target_name(field_: "Field | str", spec: Mapping[str, Any]) -> Optional[str]:
    """Tên thực thể đích của spec: camp (lệnh nhân bản) hoặc ad group duy nhất (lệnh tạo ad group)."""
    f = Field(field_)
    if not isinstance(spec, Mapping):
        return None
    if f is Field.CAMPAIGN_CLONE:
        return str(spec.get("name") or "") or None
    ags = spec.get("ad_groups")
    if f is Field.AD_GROUP_CREATE and isinstance(ags, list) and len(ags) == 1 and isinstance(ags[0], Mapping):
        return str(ags[0].get("name") or "") or None
    return None


def struct_create_values(field_: "Field | str", *, spec: Mapping[str, Any], intent_key: str,
                         parent_campaign_id: str) -> tuple[dict[str, Any], dict[str, Any]]:
    """(before, after) chuẩn của lệnh tạo (I5) — dựng lúc lập kế hoạch từ spec (dữ liệu CSV), không đọc live."""
    f = Field(field_)
    if f not in CREATE_FIELDS:
        raise ValueError(f"{f.value} không phải lệnh tạo")
    name = spec_target_name(f, spec)
    if not name:
        raise ValueError("spec thiếu tên thực thể đích")
    k_parent, k_absent = STRUCT_CREATE_BEFORE_KEYS[f]
    before = {k_parent: str(parent_campaign_id), k_absent: name}
    after = {"spec": dict(spec), "spec_sha256": spec_sha256(spec), "intent_key": str(intent_key)}
    return before, after


def entity_status_value(field_: "Field | str", *, ad_group_id: str, status: str,
                        ad_id: Optional[str] = None) -> dict[str, Any]:
    """Giá trị before / after của lệnh trạng thái ad group / ad (thực thể đích nằm trong giá trị)."""
    f = Field(field_)
    if f not in ENTITY_STATUS_FIELDS:
        raise ValueError(f"{f.value} không phải lệnh trạng thái ad group / ad")
    out: dict[str, Any] = {"ad_group_id": str(ad_group_id)}
    if f is Field.AD_STATUS:
        out["ad_id"] = str(ad_id or "")
    out["status"] = str(status or "").strip().upper()
    return out


def validate_struct_values(field_: "Field | str", before: Any, after: Any, *,
                           campaign_id: Optional[str] = None) -> list[str]:
    """Lỗi hình dạng before / after của một lệnh cấu trúc theo hợp đồng trên. Rỗng = đúng hợp đồng. Dùng chung cho
    executor (trước khi ghi PROPOSED / INTENT) và writer (so APPROVED + INTENT)."""
    try:
        f = Field(field_)
    except ValueError:
        return [f"field lạ: {field_!r}"]
    errs: list[str] = []
    if f in CREATE_FIELDS:
        k_parent, k_absent = STRUCT_CREATE_BEFORE_KEYS[f]
        if not isinstance(before, Mapping) or set(before) != {k_parent, k_absent}:
            errs.append(f"{f.value}: before phải đúng khoá {{{k_parent}, {k_absent}}}")
        else:
            if not CAMPAIGN_ID_RE.match(str(before.get(k_parent) or "")):
                errs.append(f"{f.value}: before.{k_parent} phải là campaign_id")
            elif campaign_id is not None and str(before[k_parent]) != str(campaign_id):
                errs.append(f"{f.value}: before.{k_parent} khác campaign_id của dòng sổ")
            if not str(before.get(k_absent) or "").strip():
                errs.append(f"{f.value}: before.{k_absent} (tên đích) rỗng")
        if not isinstance(after, Mapping) or set(after) != set(STRUCT_CREATE_AFTER_KEYS):
            errs.append(f"{f.value}: after phải đúng khoá {set(STRUCT_CREATE_AFTER_KEYS)}")
            return errs
        spec, sha, ik = after.get("spec"), str(after.get("spec_sha256") or ""), str(after.get("intent_key") or "")
        if not isinstance(spec, Mapping):
            errs.append(f"{f.value}: after.spec phải là object")
            return errs
        if not SHA256_RE.match(sha) or sha != spec_sha256(spec):
            errs.append(f"{f.value}: after.spec_sha256 không khớp spec")
        if not _HEX10_RE.match(ik):
            errs.append(f"{f.value}: after.intent_key phải là 10 ký tự hex")
        if str(spec.get("kind") or "") != f.value:
            errs.append(f"{f.value}: spec.kind = {spec.get('kind')!r} khác field")
        if spec.get("intent_key") is not None and str(spec.get("intent_key")) != ik:
            errs.append(f"{f.value}: spec.intent_key khác after.intent_key")
        name = spec_target_name(f, spec)
        if not name or not name.endswith(f"_ap{ik[:8]}"):
            errs.append(f"{f.value}: tên đích phải kết thúc bằng _ap<intent_key[:8]>")
        if isinstance(before, Mapping) and name and before.get(k_absent) != name:
            errs.append(f"{f.value}: before.{k_absent} khác tên đích trong spec")
        return errs
    if f in ENTITY_STATUS_FIELDS:
        keys = ENTITY_STATUS_KEYS[f]
        for side, v in (("before", before), ("after", after)):
            if not isinstance(v, Mapping) or set(v) != set(keys):
                errs.append(f"{f.value}: {side} phải đúng khoá {set(keys)}")
                continue
            for k in keys:
                if k != "status" and not CAMPAIGN_ID_RE.match(str(v.get(k) or "")):
                    errs.append(f"{f.value}: {side}.{k} phải là id số")
            if str(v.get("status") or "").upper() not in STATUS_VALUES:
                errs.append(f"{f.value}: {side}.status chỉ nhận {list(STATUS_VALUES)} (không bao giờ xoá)")
        if not errs and any(str(before[k]) != str(after[k]) for k in keys if k != "status"):
            errs.append(f"{f.value}: before / after trỏ hai thực thể khác nhau")
        return errs
    if f is Field.END_DATE:
        if before is not None and not (isinstance(before, str) and _DATE_ISO_RE.match(before)
                                       and _date_of(before) is not None):
            errs.append("end_date: before phải là YYYY-MM-DD hoặc null")
        if not (isinstance(after, str) and _DATE_ISO_RE.match(after) and _date_of(after) is not None):
            errs.append("end_date: after phải là YYYY-MM-DD")
        return errs
    return [f"{f.value} không phải đòn cấu trúc"]


def struct_permit_fields(line: Mapping[str, Any]) -> dict[str, Any]:
    """Các trường của thông điệp giấy phép lệnh TẠO lấy từ một dòng sổ (APPROVED / INTENT) — đối số của
    autopilot_core.structops.struct_permit_message. Dòng không phải lệnh tạo / thiếu trường → ValueError."""
    f = Field(line.get("field"))
    if f not in CREATE_FIELDS:
        raise ValueError(f"{f.value} không phải lệnh tạo")
    after = line.get("after") if isinstance(line.get("after"), Mapping) else {}
    out = {"product": line.get("product"), "customer_id": line.get("customer_id"),
           "campaign_id": line.get("campaign_id"), "field": f.value, "spec_sha256": after.get("spec_sha256"),
           "intent_key": after.get("intent_key"), "action_id": line.get("action_id")}
    missing = [k for k in STRUCT_PERMIT_KEYS if not out.get(k)]
    if missing:
        raise ValueError(f"dòng sổ thiếu {missing}")
    return out


# ----------------------------------------------------------------------------- JSON quyết định
DECISIONS_SCHEMA = "uac-decisions/1"


class ActionView(TypedDict, total=False):
    action_id: str
    state: str
    action_class: str
    rule_id: str
    campaign_id: str
    campaign_name: str
    cell: Optional[str]
    field: Optional[str]
    before: Any
    after: Any
    step_pct: Optional[float]
    direction: str
    evidence: dict[str, Any]
    expectation: Optional[dict[str, Any]]
    rollback_condition: Optional[dict[str, Any]]
    review_date: Optional[str]
    guards_blocked: list[dict[str, Any]]
    veto_deadline: Optional[str]
    expires_at: Optional[str]
    manual_text: str


class DecisionsDoc(TypedDict, total=False):
    """JSON quyết định của một lượt — đầu vào DUY NHẤT của report.py, uac_daily.py và `claude -p`.

    KHÔNG chứa token duyệt, địa chỉ email, hay khoá. Số là số của engine."""
    schema: str                     # DECISIONS_SCHEMA
    product: str
    product_name: str
    run_id: str
    slot: str
    generated_at: str
    as_of: str
    data_through: Optional[str]
    account_tz: Optional[str]
    currency: Optional[str]
    mode: dict[str, Any]            # {"effective","control","activation","kill":{…},"reasons":[…]}
    integrity: dict[str, Any]       # to_jsonable(IntegrityResult)
    cells: list[dict[str, Any]]     # to_jsonable(CellMetrics)
    campaigns: list[dict[str, Any]] # {"campaign_id","name","cell","managed","metrics","quality","frozen","flags"}
    actions: dict[str, list[ActionView]]  # executed | auto_rolled_back | pending_veto | pending_approval |
                                          # shadow | manual | forbidden | blocked | expired
    quality: dict[str, Any]         # {"level","verdicts":[…],"definition":active_rule}
    mde: list[dict[str, Any]]
    followups: list[dict[str, Any]] # {"action_id","target","result","verdict"} (email-report.md)
    alerts: list[dict[str, Any]]    # {"p","code","text"}
    data_gaps: list[dict[str, Any]] # {"field","source","why"}
    scorecard: Optional[dict[str, Any]]


DECISION_ACTION_BUCKETS = ("executed", "auto_rolled_back", "pending_veto", "pending_approval", "shadow",
                           "manual", "forbidden", "blocked", "expired")


# ----------------------------------------------------------------------------- client Google Ads
@runtime_checkable
class GoogleAdsClient(Protocol):
    """Lớp truy cập Google Ads mà engine thấy. Ghi KHÔNG nằm ở đây: executor gọi
    `google_ads_update.execute(ns, transport=client.transport, sleep=client.sleep, creds=client.creds, …)`
    — writer vẫn là đường ghi duy nhất, mọi trần cứng của nó còn nguyên.

    - `transport` cùng chữ ký với `google_ads_update.requests_transport` → (status, text, headers).
    - `read_campaign` trả đúng dict của `google_ads_update.read_campaign` (tiền ở MICROS như writer).
    - `read_change_events` trả dòng dạng `google_ads_pull.build_change_row` (tiền đã ra đơn vị tiền).
    Bản thật: `executor.live_client()` (chỉ máy giữ khoá (GG, MÃ) + có chìa ghi). Bản giả: `fakes.FakeGoogleAdsClient`."""
    creds: dict[str, Any]
    bot_identity: str

    def transport(self, url: str, *, headers: Optional[dict] = None, json_body: Optional[dict] = None,
                  data: Optional[dict] = None, timeout: float = 60) -> tuple[int, str, dict]: ...

    def sleep(self, seconds: float) -> None: ...

    def read_campaign(self, account: str, campaign_id: str) -> dict[str, Any]: ...

    def read_change_events(self, account: str, campaign_id: Optional[str], since: datetime) -> list[dict[str, Any]]: ...

    def read_campaign_labels(self, account: str, campaign_id: str) -> list[str]: ...


@runtime_checkable
class MailClient(Protocol):
    """Hộp thư bot. Bản thật bọc scripts/send_email.py (dựng bằng build_autopilot_message, gửi bằng
    send_built_message); bản giả: fakes.FakeMailbox. Selftest KHÔNG BAO GIỜ gửi thư thật."""

    def list_messages(self, query: str, since: Optional[datetime] = None) -> list[str]: ...

    def get_message(self, message_id: str) -> InboundMail: ...

    # `private=True`: thư mang bí mật (mã xác nhận 6 số) — KHÔNG Cc người `approval_people.always_cc`. Mặc định mọi thư
    # đi qua điểm gửi này đều được Cc họ (bản thật + bản giả cùng hành vi). Hộp thư hỏng → MailboxError (không SystemExit).
    def send(self, msg: Any, *, thread_id: Optional[str] = None, private: bool = False) -> dict[str, Any]: ...


# ----------------------------------------------------------------------------- selftest
class SelftestResult(NamedTuple):
    passed: int
    total: int
    failures: list[str]


SelftestFn = Callable[[Any], SelftestResult]


# ----------------------------------------------------------------------------- lỗi
class UacError(RuntimeError):
    """Gốc mọi lỗi của gói. Thông điệp tiếng Việt, nói rõ thiếu gì ở đâu."""


class ConfigError(UacError):
    """Khai báo thiếu/sai (projects.json, uac_autopilot.json, control file, approvers.json)."""


class LedgerError(UacError):
    """Sổ hỏng chuỗi băm / không ghi được → KILL, không làm gì."""


class DataError(UacError):
    """Dữ liệu thiếu/không đọc được → đọc lỗi = từ chối."""


class ApprovalError(UacError):
    pass


class NotRunnerError(UacError):
    """Thao tác chỉ máy GIỮ KHOÁ (GG, MÃ) được làm (ghi sổ, gửi thư, ghi Google Ads) — tên cũ giữ cho người gọi."""


class MailboxError(UacError):
    """Hộp thư bot không dùng được: send_email dừng bằng SystemExit (token hết hạn / bị thu hồi, hộp thư chưa gắn sản
    phẩm, Gmail trả lỗi HTTP, thư bị từ chối trước khi gửi) hoặc lỗi đường truyền / dữ liệu (mất kết nối, hết giờ, SSL,
    JSON hỏng, thư sai dạng). Điểm gọi Gmail của engine (run.GmailMailClient) đổi MỌI lỗi đó thành lỗi này để lượt chạy
    KHÔNG dừng ngang trước phanh: đọc hộp thư lỗi → cảnh báo P1 + lượt đó chỉ giảm.
    `origin` = tên lớp lỗi gốc (vd SendRefused), `status` = mã HTTP nếu có."""

    def __init__(self, message: str, *, origin: str = "", status: Optional[int] = None) -> None:
        super().__init__(message)
        self.origin = origin
        self.status = status


# ----------------------------------------------------------------------------- (de)serialize
_ENUM_FIELDS: dict[tuple[str, str], type] = {
    ("ManagedCampaign", "mode"): Mode,
    ("Cell", "platform"): Platform,
    ("ControlFile", "mode"): Mode,
    ("Proposal", "rule_id"): RuleId,
    ("Proposal", "field"): Field,
    ("Proposal", "direction"): Direction,
    ("Proposal", "quality_state"): QualityState,
    ("Classification", "action_class"): ActionClass,
    ("Action", "state"): ActionState,
    ("GuardResult", "guard_id"): GuardId,
    ("GuardResult", "outcome"): GuardOutcome,
    ("GuardResult", "phase"): Phase,
    ("ApprovalRecord", "verb"): ApprovalVerb,
    ("ChangeRecord", "field"): Field,
    ("QualityVerdict", "level"): QualityLevel,
    ("QualityVerdict", "state"): QualityState,
    ("QualityVerdict", "cause"): QualityCause,
    ("Flag", "code"): DiagCode,
    ("Flag", "p"): Priority,
    ("WatchResult", "verdict"): WatchVerdict,
    ("ExecResult", "state"): ActionState,
}


def ad_group_decl_from_dict(d: Mapping[str, Any]) -> AdGroupDecl:
    """AdGroupDecl từ dict control / JSON (key_content → tuple, language → chữ thường)."""
    return AdGroupDecl(ad_group_id=str(d.get("ad_group_id") or ""), name_hint=d.get("name_hint"),
                       key_content=tuple(str(x) for x in d.get("key_content") or ()), mixed=d.get("mixed") is True,
                       language=(str(d["language"]).strip().lower() if d.get("language") else None),
                       registered=d.get("registered") is True)


def proposal_from_dict(d: Mapping[str, Any]) -> Proposal:
    p = _from(Proposal, d)
    p.diag_codes = [DiagCode(x) for x in (p.diag_codes or [])]
    if isinstance(p.expectation, Mapping):
        p.expectation = _from(Expectation, p.expectation)
    if isinstance(p.rollback_condition, Mapping):
        p.rollback_condition = _from(RollbackCondition, p.rollback_condition)
    return p


def action_from_dict(d: Mapping[str, Any]) -> Action:
    a = _from(Action, d)
    a.proposal = proposal_from_dict(a.proposal) if isinstance(a.proposal, Mapping) else a.proposal
    if isinstance(a.classification, Mapping):
        a.classification = _from(Classification, a.classification)
    a.guards = [_from(GuardResult, g) if isinstance(g, Mapping) else g for g in (a.guards or [])]
    a.approvals = [_from(ApprovalRecord, x) if isinstance(x, Mapping) else x for x in (a.approvals or [])]
    return a


def guard_result_from_dict(d: Mapping[str, Any]) -> GuardResult:
    return _from(GuardResult, d)


def money_or_status(field_: "Field | str", value: Any) -> Any:
    """Chuẩn hoá giá trị đòn bẩy để so sánh/ghi sổ: float cho tiền, chuỗi HOA cho trạng thái; chữ quảng cáo giữ
    nguyên dict {ad_id, field_type, texts}; lệnh tạo giữ nguyên dict {spec…}; trạng thái ad group / ad giữ dict với
    status HOA; hạn camp = chuỗi YYYY-MM-DD."""
    f = Field(field_)
    if f is Field.TEXT_ASSETS or f in CREATE_FIELDS:
        return value
    if f is Field.STATUS:
        return None if value is None else str(value).upper()
    if f in ENTITY_STATUS_FIELDS:
        if not isinstance(value, Mapping):
            return value
        return {**dict(value), "status": str(value.get("status") or "").upper()}
    if f is Field.END_DATE:
        d = _date_of(value) if value not in (None, "") else None
        return None if d is None else d.isoformat()
    return None if value in (None, "") else float(value)


def step_pct(field_: "Field | str", before: Any, after: Any) -> Optional[float]:
    if Field(field_) in (Field.STATUS, Field.TEXT_ASSETS) or Field(field_) in STRUCT_FIELDS:
        return None
    try:
        b, a = float(before), float(after)
    except (TypeError, ValueError):
        return None
    if b <= 0:
        return None
    return round((a / b - 1.0) * 100.0, 2)


__all__ = [n for n, v in list(globals().items())
           if not n.startswith("_") and not isinstance(v, type(enum))
           and n not in ("annotations", "dataclass", "field", "date", "datetime", "Any", "Callable", "Iterable",
                         "Mapping", "NamedTuple", "Optional", "Protocol", "TypedDict", "runtime_checkable")]
