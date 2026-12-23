#!/usr/bin/env python3
"""testing — lõi TEST KEY CONTENT theo yêu cầu (UAC + ASA, network-agnostic, không import engine nào).

SPEC v3.1 §D.1 (LuongTD 11/11/2026: "tách campaign ra và phân bổ tối đa 20% budget theo KPI để testing các key content
mới khi được user yêu cầu"). Hàm THUẦN: không I/O mạng, không đọc file sản phẩm, không ghi sổ. Engine
(uac_autopilot.testing_uac, asa_autopilot.testing_asa) dựng DesignContext / TestObs từ dữ liệu của mình rồi gọi:

    design(req, ctx, cfg)  → TestPlan (phiếu) | Refusal          — tất định, số do Python tính
    interim(obs, plan, cfg) → KEEP | PAUSE_ZERO | PAUSE_EARLY_LOSE | PAUSE_RED | PAUSE_BUDGET | CUT_HALF_CORE | JUDGE_NOW
    judge(obs, plan, cfg)  → Verdict(WIN | WIN_UNMEASURED | LOSE | LOSE_VOLUME | INCONCLUSIVE, cờ, số)

Thống kê (disc_testing §3.1): chuyển đổi/ngày quasi-Poisson, Var(log CPI) ≈ φ/n; một phía α 10%, lực 80% — cùng hệ số
với `uac_autopilot.stats.mde_rel` / `cpi_ci` (z 1,28 và 0,84): n = φ·(1,28+0,84)²/ln²(1+δ) ≈ 135,2·φ ở δ 20%.

Mã test: tiền tố network (GA / AS) + đuôi số trong dải dành riêng 9000–9999 (GA-ZZ-20261111-9001) — mọi bộ đọc lệnh
hiện có (UAC types.ACTION_ID_RE, lõi commands._ID_RE) chỉ nhận đuôi số; action id thường của một ngày còn rất xa 9000.

Sổ: TEST_REQUEST → TEST_PLAN (phiếu + plan_sha256) → TEST_CONFIRM → TEST_OPEN → TEST_CHECK (mỗi lượt) → TEST_RESULT
→ TEST_CLOSE / TEST_ABORT. Sổ UAC là tập khoá đóng: các trường này nằm trong `detail`; validate_record kiểm `detail`.

    python scripts/autopilot_core/testing.py --selftest
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
import unicodedata
from dataclasses import asdict, dataclass, field, fields
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional, Union

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))
if sys.platform == "win32" and __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass

from autopilot_core import networks as NET  # noqa: E402

# ================================================================================================ hằng số
Z_ALPHA = 1.28            # một phía α 10% — cùng hệ số stats.mde_rel / stats.cpi_ci của UAC (CI80 = exp(±1,28·√(φ/n)))
Z_POWER = 0.84            # lực 80%
Z_CI80 = 1.28
TEST_SEQ_MIN = 9000       # dải đuôi số dành riêng cho mã test (bộ cấp action id thường phải từ chối số ≥ 9000)
TEST_SEQ_MAX = 9999
TEST_SHARE_MAX = 0.20                 # trần 20% ngân sách tháng ô (cùng hằng số writer — policy chỉ được siết thấp hơn)
TEST_DAILY_MAX_X_CELL_DAILY = 0.5     # ngân sách ngày camp test ≤ 0,5 × ngân sách ngày bình quân ô (cùng hằng số writer)
TEST_MAX_PLANNED_DAYS = 42            # 28 + một lần kéo dài 14 (cùng hằng số writer)
CAMP_MIN_BUDGET_X_TCPA_FLOOR = 50     # Google: ngân sách App campaign cài đặt ≥ 50 × giá thầu — policy không được nới
MAX_LANG_ADGROUP = 3                  # cách A: ≤ 3 ad group (mỗi ngôn ngữ một)
MAX_AD_GROUPS_PER_CLONE = 5           # cách B: cùng hằng số writer

NETWORK_CODES = ("GG", "ASA")
SPLITS = ("ADGROUP", "CAMP")
SOURCES = ("email", "nl", "manual")
NETWORK_SCOPES = ("all", "search_play")
QUALITY = ("GREEN", "AMBER", "RED", "MISSING")
VERDICTS = ("WIN", "WIN_UNMEASURED", "LOSE", "LOSE_VOLUME", "INCONCLUSIVE")
INTERIMS = ("KEEP", "PAUSE_ZERO", "PAUSE_EARLY_LOSE", "PAUSE_RED", "PAUSE_BUDGET", "CUT_HALF_CORE", "JUDGE_NOW")
BRAKES = ("PAUSE_ZERO", "PAUSE_EARLY_LOSE", "PAUSE_RED", "PAUSE_BUDGET", "CUT_HALF_CORE")
NEEDS_TIER = {"GG": "T3", "ASA": "OWNER"}      # xin > 20%: bậc đề xuất (máy không mở)

# Khoá `_default.testing` (§D.10) — mặc định của cả hai engine; ASA bỏ camp_min_budget_x_tcpa, thêm hai khoá.
DEFAULTS: dict[str, Any] = {
    "enabled": True, "max_share_month": 0.20, "default_days": 21, "min_days": 21, "max_days": 28,
    "extend_once": True, "extend_max_days": 14, "extend_step_days": 7, "delta_target": 0.20, "win_margin_x_kpi": 1.20,
    "kill_cpi_x_kpi": 1.5, "kill_min_matured_days": 7, "zero_conv_spend_x_tcpa": 10,
    "burn_in_days": 7, "data_lag_days": 3, "camp_min_budget_x_tcpa": 50,
    "adgroup_share_prior": 0.05, "adgroup_min_share_x_equal": 0.5, "volume_min_ratio": 0.5,
    "volume_min_scored_days": 7, "cannibal_min_incr_ratio": 0.5, "require_media": True,
    "win_keep_until_decision": True, "merge_fallback_after_days": 42, "max_open_per_cell": 1,
    "max_open_per_product": 2, "warn_mde_max": 0.50, "confirm_ttl_hours": 72, "core_protect_cpi7_x_kpi": 1.15,
}
ASA_DEFAULTS: dict[str, Any] = {**{k: v for k, v in DEFAULTS.items() if k != "camp_min_budget_x_tcpa"},
                                "min_daily_x_kpi_cell": 10, "asa_exact_only": True}
# Chiều siết (§D.10) — engine đăng ký vào TIGHTEN_RULES của config.py mình: "up" = tăng là siết, "down" = giảm là siết,
# "true_only" = chỉ nhận true, "true_to_false" = chỉ được true → false.
TIGHTEN: dict[str, str] = {
    **{k: "up" for k in ("burn_in_days", "min_days", "default_days", "kill_min_matured_days", "volume_min_scored_days",
                         "camp_min_budget_x_tcpa", "adgroup_min_share_x_equal", "volume_min_ratio",
                         "cannibal_min_incr_ratio", "data_lag_days", "min_daily_x_kpi_cell")},
    **{k: "down" for k in ("core_protect_cpi7_x_kpi", "max_share_month", "max_days", "max_open_per_cell",
                           "max_open_per_product", "extend_max_days", "extend_step_days", "merge_fallback_after_days",
                           "win_margin_x_kpi", "kill_cpi_x_kpi", "zero_conv_spend_x_tcpa", "warn_mde_max",
                           "confirm_ttl_hours",
                           # hai khoá §D.10 không nêu chiều: δ nhỏ hơn = đòi mẫu lớn hơn (chặt hơn); tỉ trọng giả định
                           # nhỏ hơn = ước lượng bi quan hơn cho cách A (ít khi chọn ad group "đủ mẫu")
                           "delta_target", "adgroup_share_prior")},
    "require_media": "true_only", "extend_once": "true_to_false", "enabled": "true_to_false",
    "asa_exact_only": "true_to_false", "win_keep_until_decision": "true_to_false",
}

STATES = ("REQUESTED", "PLANNED", "CONFIRMED", "OPENING", "RUNNING", "EXTENDED", "JUDGED", "CLOSING", "CLOSED",
          "ABORTED", "EXPIRED")
TERMINAL = frozenset({"CLOSED", "ABORTED", "EXPIRED"})
_NEXT: dict[str, frozenset] = {
    "REQUESTED": frozenset({"PLANNED", "ABORTED", "EXPIRED"}),
    "PLANNED": frozenset({"CONFIRMED", "ABORTED", "EXPIRED"}),
    "CONFIRMED": frozenset({"OPENING", "ABORTED"}),
    "OPENING": frozenset({"RUNNING", "CLOSING", "CLOSED", "ABORTED"}),
    "RUNNING": frozenset({"EXTENDED", "JUDGED", "CLOSING", "CLOSED", "ABORTED"}),
    "EXTENDED": frozenset({"JUDGED", "CLOSING", "CLOSED", "ABORTED"}),
    "JUDGED": frozenset({"CLOSING", "CLOSED", "ABORTED"}),
    "CLOSING": frozenset({"CLOSED", "ABORTED"}),
}

# Trường bắt buộc trong `detail` của từng dòng sổ test (sổ UAC: tập khoá đóng → mọi trường mới nằm trong detail).
RECORDS: dict[str, tuple[str, ...]] = {
    "TEST_REQUEST": ("test_id", "product", "network", "market", "requester", "source", "request"),
    "TEST_PLAN": ("test_id", "plan", "plan_sha256", "confirm_expires_at"),
    "TEST_CONFIRM": ("test_id", "plan_sha256", "by", "channel"),
    "TEST_OPEN": ("test_id", "action_ids", "split", "end_date"),
    "TEST_CHECK": ("test_id", "day", "interim"),
    "TEST_RESULT": ("test_id", "verdict", "flags", "numbers"),
    "TEST_CLOSE": ("test_id", "reason"),
    "TEST_ABORT": ("test_id", "reason", "by"),
}
EVENT_STATE = {"TEST_REQUEST": "REQUESTED", "TEST_PLAN": "PLANNED", "TEST_CONFIRM": "CONFIRMED", "TEST_OPEN": "OPENING",
               "TEST_CHECK": "RUNNING", "TEST_RESULT": "JUDGED", "TEST_CLOSE": "CLOSED", "TEST_ABORT": "ABORTED"}
CONFIRM_CHANNELS = ("email", "nl", "manual_email")
_TEST_ID_RE = re.compile(r"^([A-Z]{1,6})-([A-Z0-9]{2,8})-(\d{8})-(\d{4})$")
_SHA_RE = re.compile(r"^[0-9a-f]{64}$")


# ================================================================================================ thống kê
def _ln2(delta: float) -> float:
    return math.log1p(float(delta)) ** 2


def n_required(phi: float, delta: float) -> int:
    """Số chuyển đổi (trên NGÀY ĐƯỢC CHẤM) để phân biệt chênh tương đối δ với mốc KPI: φ·(z_α+z_β)²/ln²(1+δ),
    làm tròn tới số nguyên gần nhất (δ 20% → ≈ 135,2·φ; φ 6,2 → 838). φ < 1 coi là 1 (quasi-Poisson không dưới Poisson)."""
    if delta is None or not math.isfinite(float(delta)) or float(delta) <= 0:
        raise ValueError("delta phải > 0")
    p = max(1.0, float(phi or 0.0))
    return max(1, int(round(p * (Z_ALPHA + Z_POWER) ** 2 / _ln2(delta))))


def mde_for_n(phi: float, n: float) -> float:
    """Chênh tương đối nhỏ nhất phát hiện được với n chuyển đổi: exp((z_α+z_β)·√(φ/n)) − 1. n ≤ 0 → vô cùng."""
    if n is None or not math.isfinite(float(n)) or float(n) <= 0:
        return math.inf
    return math.exp((Z_ALPHA + Z_POWER) * math.sqrt(max(1.0, float(phi or 0.0)) / float(n))) - 1.0


def ci80(cpi: float, phi: float, n: float) -> tuple[float, float]:
    """CI80 của CPI: cpi × exp(∓1,28·√(φ/n)). n ≤ 0 → (0, ∞)."""
    if n is None or float(n) <= 0 or cpi is None:
        return 0.0, math.inf
    w = math.exp(Z_CI80 * math.sqrt(max(1.0, float(phi or 0.0)) / float(n)))
    return float(cpi) / w, float(cpi) * w


def ratio_ci80(cpi_a: float, n_a: float, cpi_b: float, n_b: float, phi: float) -> tuple[float, float, float]:
    """Tỉ số CPI test ÷ CPI camp chính kèm CI80: Var(log tỉ số) = φ/n_a + φ/n_b. Thiếu số → (nan, nan, nan)."""
    try:
        a, b, na, nb = float(cpi_a), float(cpi_b), float(n_a), float(n_b)
    except (TypeError, ValueError):
        return math.nan, math.nan, math.nan
    if a <= 0 or b <= 0 or na <= 0 or nb <= 0:
        return math.nan, math.nan, math.nan
    r = a / b
    w = math.exp(Z_CI80 * math.sqrt(max(1.0, float(phi or 0.0)) * (1.0 / na + 1.0 / nb)))
    return r, r / w, r * w


# ================================================================================================ cấu hình
def config_for(network: str, cfg: Optional[Mapping] = None) -> dict:
    """Khối `testing` hiệu lực: mặc định §D.10 của network + giá trị engine truyền (policy đã siết theo control).
    Trần cứng không nới được ở đây: max_share_month ≤ 0,20; camp_min_budget_x_tcpa ≥ 50; require_media luôn true."""
    net = NET.check_network(network)
    base = dict(ASA_DEFAULTS if net == "ASA" else DEFAULTS)
    for k, v in (cfg or {}).items():
        if k in base and not str(k).startswith("_"):
            base[k] = v
    base["max_share_month"] = min(float(base["max_share_month"]), TEST_SHARE_MAX)
    if "camp_min_budget_x_tcpa" in base:
        base["camp_min_budget_x_tcpa"] = max(float(base["camp_min_budget_x_tcpa"]), CAMP_MIN_BUDGET_X_TCPA_FLOOR)
    base["require_media"] = True
    base["max_days"] = min(int(base["max_days"]), TEST_MAX_PLANNED_DAYS)
    return base


# ================================================================================================ kiểu dữ liệu
@dataclass
class TestRequest:
    product: str
    network: str                          # "GG" | "ASA"
    market: str
    cell: Optional[str] = None            # UAC: ô cha (core/thematic); ASA: thị trường
    theme: Optional[str] = None           # tên content theme đã khai, hoặc None
    terms: dict = field(default_factory=dict)          # thuật ngữ NGUYÊN VĂN ({"*": [...]} hoặc theo ngôn ngữ)
    seed_keywords: list = field(default_factory=list)  # ASA: keyword nguyên văn người đưa
    share_pct: Optional[float] = None
    days: Optional[int] = None
    split_pref: Optional[str] = None      # "ADGROUP" | "CAMP" | None
    media: list = field(default_factory=list)          # asset id / link YouTube người đưa (UAC)
    requester: str = ""
    source: str = "email"                 # "email" | "nl" | "manual"
    raw_quote: str = ""                   # chuỗi gốc trong thư (để kiểm trích dẫn)
    network_scope: str = "all"            # "all" | "search_play" (cú pháp `chỉ search`)
    test_id: str = ""


@dataclass
class DesignContext:
    kpi: float                            # UAC: KPI tháng ô cha; ASA: KPI ô CATEGORY của thị trường (đã kẹp)
    tcpa: Optional[float]                 # UAC: tCPA camp cha; ASA: CPA goal (None = không có)
    monthly_budget: float                 # ngân sách tháng ô (UAC) / phần chia thị trường (ASA)
    days_in_month: int
    envelope_remaining: float             # phong bì còn lại tới hết tháng (đã trừ test khác)
    parent_conv_per_day: float            # chuyển đổi/ngày 28 ngày của camp cha (UAC) / thị trường (ASA)
    adgroup_share_hist: Optional[float]   # trung vị tỉ trọng 28 ngày đầu của ad group từng tạo trong camp cha
    phi_cell: float
    phi_floor: float
    network: str
    today: date                           # ngày mở dự kiến
    parent_camp_daily_budget: Optional[float] = None
    languages: list = field(default_factory=list)       # UAC: ngôn ngữ ad group cùng thị trường trong camp cha
    req_media_kinds: dict = field(default_factory=dict)  # UAC: {id người đưa: "image"|"video"|None (không có/không thuộc SP)}
    available_media: dict = field(default_factory=dict)  # UAC: {"images": [...], "videos": [...]} đang gắn ad group cùng chủ đề
    market_lang: Optional[str] = None                    # ASA: ngôn ngữ thị trường (chọn terms)
    theme_seeds: list = field(default_factory=list)      # ASA: protected_keywords[].seeds[M] của chủ đề đã khai
    blocked_terms: list = field(default_factory=list)    # ASA: brand anh em, đối thủ, forbidden_terms (engine đưa)
    cpp: Optional[str] = None                            # ASA: CPP có sẵn khớp chủ đề


@dataclass
class TestPlan:
    test_id: str
    network: str
    cell: Optional[str]
    market: str
    theme: Optional[str]
    terms: dict
    split: str                            # "ADGROUP" | "CAMP"
    phi: float
    delta_target: float
    n_target: int
    budget_total: float
    budget_daily: Optional[float]
    days_planned: int
    mde_at_end: float                     # chênh nhỏ nhất phát hiện được (n chỉ đếm ngày được chấm)
    end_date: date                        # ngày kết thúc phía nền tảng = ngày mở + days_planned (I18)
    criteria: dict
    warnings: list = field(default_factory=list)
    needs_reconfirm: bool = False
    needs_tier: Optional[str] = None      # "T3" / "OWNER" khi xin > 20%
    content: dict = field(default_factory=dict)
    numbers: dict = field(default_factory=dict)      # số phụ cho phiếu (n đạt được, ngày tới n của cách A, …)
    product: str = ""
    requester: str = ""


@dataclass
class Refusal:
    code: str                             # NEEDS_MEDIA | CAMP_BELOW_MIN | NO_KEYWORDS | NO_TERMS | NO_BUDGET | ...
    reason_vi: str
    options: list = field(default_factory=list)
    numbers: dict = field(default_factory=dict)


@dataclass
class TestObs:
    """Số của MỘT lượt trên thực thể test (engine dựng). `conversions` / `cpi` / `spend_scored` chỉ trên NGÀY ĐƯỢC CHẤM
    đã chín (sau burn-in, tới D-data_lag); `spend` là chi từ lúc mở (kể cả giai đoạn học) cho trần tiền."""
    days_run: int = 0
    days_scored: int = 0
    matured_scored_days: int = 0
    spend: float = 0.0
    spend_projected: Optional[float] = None    # chi đã đo + chi TB 3 ngày × data_lag_days
    conversions: float = 0.0
    cpi: Optional[float] = None
    phi_obs: Optional[float] = None
    quality: str = "MISSING"                   # GREEN | AMBER | RED | MISSING
    volume_ratio: Optional[float] = None       # CAMP: chi thực ÷ chi kế hoạch trên ngày được chấm
    budget_constrained: bool = False           # CAMP: bị ngân sách giữ (D01 / BUDGET_CONSTRAINED) trong ngày được chấm
    spend_share: Optional[float] = None        # ADGROUP: tỉ trọng chi của ad group test trong camp cha
    equal_share: Optional[float] = None        # 1 ÷ số ad group ENABLED của camp cha
    parent_cpi7: Optional[float] = None
    parent_cpi7_pre: Optional[float] = None    # CPI14 camp cha trước test
    parent_search_cpi: Optional[float] = None  # CPI network Search của camp cha 28 ngày trước test
    cell_installs_pre: Optional[float] = None  # install ô (cha + test) cùng độ dài trước test
    cell_installs_post: Optional[float] = None
    parent_budget_cut_daily: Optional[float] = None
    parent_cpi_pre: Optional[float] = None
    cell_mode: Optional[str] = None
    human_edited: bool = False
    spend_share_of_budget: Optional[float] = None
    conversions_total: Optional[float] = None  # chuyển đổi từ lúc mở (phanh 0 chuyển đổi); None → dùng conversions
    spend_scored: Optional[float] = None
    parent_cpi: Optional[float] = None         # CPI camp chính cùng cửa sổ chấm (tỉ số, thông tin phụ)
    parent_conversions: Optional[float] = None
    cell_spend_pre: Optional[float] = None
    cell_spend_post: Optional[float] = None


@dataclass
class Verdict:
    verdict: str
    flags: dict = field(default_factory=dict)
    numbers: dict = field(default_factory=dict)
    reasons: list = field(default_factory=list)


# ================================================================================================ mã test
def make_test_id(action_prefix: str, product: str, day: date, seq: int) -> str:
    """"GA-ZZ-20261111-9001". `seq` ngoài dải 9000–9999 → ValueError (dải dành riêng, không đụng action id thường)."""
    p, c = str(action_prefix or "").upper(), str(product or "").upper()
    if not re.fullmatch(r"[A-Z]{1,6}", p) or p not in {s["action_prefix"] for s in NET.NETWORKS.values()}:
        raise ValueError(f"tiền tố network không hợp lệ: {action_prefix!r}")
    if not re.fullmatch(r"[A-Z0-9]{2,8}", c):
        raise ValueError(f"mã sản phẩm không hợp lệ: {product!r}")
    if isinstance(seq, bool) or not isinstance(seq, int) or not TEST_SEQ_MIN <= seq <= TEST_SEQ_MAX:
        raise ValueError(f"số thứ tự test phải trong {TEST_SEQ_MIN}–{TEST_SEQ_MAX}: {seq!r}")
    d = day.date() if isinstance(day, datetime) else day
    return f"{p}-{c}-{d:%Y%m%d}-{seq}"


def is_test_id(s: Any) -> bool:
    m = _TEST_ID_RE.match(str(s or "").strip().upper())
    return bool(m) and TEST_SEQ_MIN <= int(m.group(4)) <= TEST_SEQ_MAX


def next_test_seq(existing_ids: Iterable[str], day: date, product: str, action_prefix: str) -> int:
    """Số thứ tự test kế tiếp của (network, sản phẩm, ngày) — bắt đầu 9001."""
    head = f"{str(action_prefix).upper()}-{str(product).upper()}-{(day.date() if isinstance(day, datetime) else day):%Y%m%d}-"
    used = [int(x[len(head):]) for x in (str(i).upper() for i in existing_ids or []) if x.startswith(head) and is_test_id(x)]
    nxt = max(used) + 1 if used else TEST_SEQ_MIN + 1
    if nxt > TEST_SEQ_MAX:
        raise ValueError("hết dải số thứ tự test trong ngày")
    return nxt


# ================================================================================================ sổ + trạng thái
def can_transition(src: str, dst: str) -> bool:
    """Chỉ đi tới (không đi lùi, không ra khỏi trạng thái cuối)."""
    return dst in _NEXT.get(str(src or ""), frozenset())


def _jsonable(v: Any) -> Any:
    if isinstance(v, (datetime, date)):
        return v.isoformat()
    if isinstance(v, float) and not math.isfinite(v):
        return None
    if isinstance(v, Mapping):
        return {str(k): _jsonable(x) for k, x in v.items()}
    if isinstance(v, (list, tuple, set)):
        return [_jsonable(x) for x in v]
    return v


def plan_to_dict(plan: TestPlan) -> dict:
    return _jsonable(asdict(plan))


def plan_from_dict(d: Mapping) -> TestPlan:
    kw = {f.name: d.get(f.name) for f in fields(TestPlan) if f.name in d}
    ed = kw.get("end_date")
    if isinstance(ed, str):
        kw["end_date"] = date.fromisoformat(ed[:10])
    if kw.get("mde_at_end") is None:
        kw["mde_at_end"] = math.inf
    for k in ("warnings",):
        kw[k] = list(kw.get(k) or [])
    for k in ("criteria", "content", "numbers", "terms"):
        kw[k] = dict(kw.get(k) or {})
    return TestPlan(**kw)


def plan_sha256(plan: Union[TestPlan, Mapping]) -> str:
    """Băm chuẩn tắc của phiếu (khoá sắp xếp, không khoảng trắng) — TEST_CONFIRM / writer so đúng giá trị này."""
    d = plan_to_dict(plan) if isinstance(plan, TestPlan) else _jsonable(dict(plan))
    raw = json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def validate_record(event: str, rec: Mapping) -> list[str]:
    """Lỗi của một bản ghi test (là `detail` của dòng sổ). Rỗng = hợp lệ."""
    ev = str(event or "").upper()
    if ev not in RECORDS:
        return [f"sự kiện test lạ: {event!r}"]
    if not isinstance(rec, Mapping):
        return [f"{ev}: bản ghi không phải đối tượng"]
    errs = [f"{ev}: thiếu trường {k}" for k in RECORDS[ev] if rec.get(k) in (None, "", [], {})
            and not (k == "action_ids" and isinstance(rec.get(k), list))]
    tid = rec.get("test_id")
    if tid not in (None, "") and not is_test_id(tid):
        errs.append(f"{ev}: test_id sai dạng {tid!r} (đuôi số phải trong {TEST_SEQ_MIN}–{TEST_SEQ_MAX})")
    if rec.get("network") not in (None, "") and NET.normalize_network(rec.get("network")) not in NETWORK_CODES:
        errs.append(f"{ev}: network lạ {rec.get('network')!r}")
    if ev == "TEST_REQUEST" and rec.get("source") not in (None, "") and rec.get("source") not in SOURCES:
        errs.append(f"{ev}: nguồn lạ {rec.get('source')!r}")
    if ev in ("TEST_PLAN", "TEST_CONFIRM") and rec.get("plan_sha256") not in (None, "") \
            and not _SHA_RE.match(str(rec.get("plan_sha256"))):
        errs.append(f"{ev}: plan_sha256 sai dạng")
    if ev == "TEST_PLAN" and isinstance(rec.get("plan"), Mapping) and _SHA_RE.match(str(rec.get("plan_sha256") or "")):
        if plan_sha256(rec["plan"]) != rec.get("plan_sha256"):
            errs.append(f"{ev}: plan_sha256 không khớp nội dung phiếu")
    if ev == "TEST_CONFIRM" and rec.get("channel") not in (None, "") and rec.get("channel") not in CONFIRM_CHANNELS:
        errs.append(f"{ev}: kênh xác nhận lạ {rec.get('channel')!r}")
    if ev == "TEST_OPEN":
        if rec.get("split") not in (None, "") and rec.get("split") not in SPLITS:
            errs.append(f"{ev}: cách tách lạ {rec.get('split')!r}")
        if not isinstance(rec.get("action_ids"), list):
            errs.append(f"{ev}: action_ids phải là danh sách")
    if ev == "TEST_CHECK" and rec.get("interim") not in (None, "") and rec.get("interim") not in INTERIMS:
        errs.append(f"{ev}: kết quả giữa kỳ lạ {rec.get('interim')!r}")
    if ev == "TEST_RESULT" and rec.get("verdict") not in (None, "") and rec.get("verdict") not in VERDICTS:
        errs.append(f"{ev}: phán quyết lạ {rec.get('verdict')!r}")
    return errs


def _rec_parts(line: Mapping) -> tuple[str, dict]:
    ev = str(line.get("event") or "").upper()
    det = line.get("detail") if isinstance(line.get("detail"), Mapping) else {}
    merged = {**{k: v for k, v in line.items() if k != "detail"}, **dict(det)}
    if not merged.get("test_id"):
        for src in (line.get("evidence"), det.get("evidence")):
            if isinstance(src, Mapping) and src.get("test_id"):
                merged["test_id"] = src.get("test_id")
                break
    return ev, merged


def test_state(lines: Iterable[Mapping], test_id: str, *, now: Optional[datetime] = None) -> str:
    """Dựng trạng thái test từ sổ (UAC: trường trong `detail`; ASA: trường phẳng). Dòng đi lùi / sai bị bỏ qua.
    TEST_CHECK mang `state` (RUNNING | EXTENDED) thì theo đó; TEST_CLOSE có `closing: true` → CLOSING.
    Quy ước ghi: phán quyết CHƯA KẾT LUẬN dẫn tới kéo dài một lần ghi bằng TEST_CHECK(state=EXTENDED, verdict=…);
    TEST_RESULT chỉ dành cho phán quyết cuối (sau đó không quay lại RUNNING / EXTENDED). Giữ camp test thắng chạy
    tiếp (T_EXTEND 7 ngày / lần) không đổi trạng thái JUDGED.
    `now` cho trước + phiếu chưa xác nhận đã quá `confirm_expires_at` → EXPIRED. Không có dòng nào → "" (không có)."""
    tid = str(test_id or "").upper()
    state = ""
    confirm_exp: Optional[datetime] = None
    for line in lines or []:
        if not isinstance(line, Mapping):
            continue
        ev, rec = _rec_parts(line)
        if ev not in EVENT_STATE or str(rec.get("test_id") or "").upper() != tid:
            continue
        dst = EVENT_STATE[ev]
        if ev == "TEST_CHECK" and str(rec.get("state") or "").upper() in ("RUNNING", "EXTENDED"):
            dst = str(rec["state"]).upper()
        if ev == "TEST_CLOSE" and rec.get("closing") is True:
            dst = "CLOSING"
        if ev == "TEST_PLAN":
            confirm_exp = _parse_dt(rec.get("confirm_expires_at"))
        if state == "":
            if ev == "TEST_REQUEST":
                state = dst
            continue
        if dst == state and dst in ("RUNNING", "EXTENDED"):
            continue                                   # lượt kiểm thường ngày
        if can_transition(state, dst):
            state = dst
    if now is not None and state in ("REQUESTED", "PLANNED") and confirm_exp is not None and now >= confirm_exp:
        return "EXPIRED"
    return state


def _parse_dt(v: Any) -> Optional[datetime]:
    if isinstance(v, datetime):
        return v if v.tzinfo else v.replace(tzinfo=timezone.utc)
    try:
        d = datetime.fromisoformat(str(v).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


# ================================================================================================ tham số yêu cầu
_PCT_RE = re.compile(r"(\d+(?:[.,]\d+)?)\s*(?:%|phần\s*trăm|phan\s*tram|percent\b)", re.I)
_DAYS_RE = re.compile(r"(\d{1,3})\s*(ngày|ngay|days?)(?!\w)", re.I)
_WEEKS_RE = re.compile(r"(\d{1,2})\s*(tuần|tuan|weeks?)(?!\w)", re.I)
_QUOTED_RE = re.compile(r"[“\"„«]([^“”\"„«»]+)[”\"“»]")
_ADGROUP_RE = re.compile(r"(?<!\w)(ad\s*group|adgroup|nhóm\s+quảng\s+cáo|nhom\s+quang\s+cao)(?!\w)", re.I)
_CAMP_RE = re.compile(r"(?<!\w)(camp|campaign|chiến\s+dịch|chien\s+dich)\s+(riêng|rieng|mới|moi|tách|tach)(?!\w)|"
                      r"(?<!\w)separate\s+campaign(?!\w)", re.I)
_SEARCH_ONLY_RE = re.compile(r"(?<!\w)(chỉ|chi|only)\s+(trên\s+|tren\s+|on\s+)?search(?!\w)", re.I)
_TEST_NEG_RE = re.compile(r"(?<!\w)(đừng|không|khỏi|chưa|thôi|ko|khong|chua|dont|don't|not|no|never)\s+(\w+\s+){0,2}"
                          r"(test|thử)(?!\w)", re.I)
_NET_WORD_RE = re.compile(r"(?<![\w-])(GG|GOOGLE|UAC|ASA|APPLE)(?![\w-])", re.I)


def test_negated(text: str) -> bool:
    """Câu có ý KHÔNG test ("đừng test", "chưa test", "không thử")."""
    return bool(_TEST_NEG_RE.search(_nfc(text)))


def _wch(c: str) -> bool:
    return c.isalnum() and ord(c) < 0x2E80


def _nfc(s: Any) -> str:
    return unicodedata.normalize("NFC", unicodedata.normalize("NFKC", str(s or "")))


def term_hit(term: str, text: str, case_sensitive: bool = False) -> bool:
    """Thuật ngữ có trong chữ theo ranh giới từ (chữ Latin); chữ viết liền (Hán, Hangul…) khớp chuỗi con.
    case_sensitive: "AI" khớp "AI Kaiwa" nhưng không khớp "Ai cũng học"."""
    q, t = _nfc(term).strip(), _nfc(text)
    if not q:
        return False
    if not case_sensitive:
        q, t = q.casefold(), t.casefold()
    start = 0
    while True:
        k = t.find(q, start)
        if k < 0:
            return False
        start = k + 1
        if k > 0 and _wch(q[0]) and _wch(t[k - 1]):
            continue
        if k + len(q) < len(t) and _wch(q[-1]) and _wch(t[k + len(q)]):
            continue
        return True


def _theme_matches(text: str, themes: Iterable[Mapping]) -> list[str]:
    out = []
    for th in themes or []:
        if not isinstance(th, Mapping) or not th.get("name"):
            continue
        cs = th.get("case_sensitive") is True
        cands = [(str(th.get("label") or ""), False)]
        if not cs:
            cands.append((str(th["name"]), False))
        terms = th.get("terms") if isinstance(th.get("terms"), Mapping) else {}
        cands += [(str(x), cs) for lst in terms.values() for x in (lst or [])]
        if any(c and term_hit(c, text, s) for c, s in cands):
            out.append(str(th["name"]))
    return out


def resolve_quoted_theme(params: Mapping[str, Any], themes: Optional[Iterable[Mapping[str, Any]]]) -> dict[str, Any]:
    """Tham số TEST cú pháp cứng (commands._parse_test): chủ đề trong ngoặc kép trùng tên / nhãn (casefold) một content
    theme ĐÃ KHAI → là chủ đề đó (theme = tên, bỏ chuỗi ngoặc kép khỏi thuật ngữ nguyên văn; giữ `chữ:` người đưa) —
    cùng luật parse_test_text của câu tự nhiên (testing F7). Không khớp / đã có theme → trả bản sao nguyên."""
    out = dict(params or {})
    q = str(out.get("theme_quoted") or "").strip()
    if not q or out.get("theme"):
        return out
    for th in themes or ():
        if not isinstance(th, Mapping) or not th.get("name"):
            continue
        name = str(th["name"])
        if q.casefold() in (name.casefold(), str(th.get("label") or "").casefold()):
            terms = {k: [x for x in v if str(x) != q] for k, v in dict(out.get("terms") or {}).items()}
            out.update(theme=name, theme_quoted=None, terms={k: v for k, v in terms.items() if v})
            break
    return out


def parse_test_text(quote: str, *, network: Optional[str], markets: Optional[Iterable[str]],
                    themes: Optional[Iterable[Mapping]] = None) -> dict:
    """Tham số yêu cầu test từ câu TỰ NHIÊN (đã trích nguyên văn) — Python tách, không LLM (§D.2 Kênh 2).
    Thị trường: khớp tập đóng của control (mã viết HOA). %: số + "%". Ngày: số + ngày/day (tuần × 7). Tách: "ad group" /
    "camp riêng". Chủ đề: chuỗi trong ngoặc kép, hoặc chuỗi con khớp name / label / thuật ngữ của content theme.
    Trả dict cùng dạng commands (khoá `errors` rỗng = đủ); `negated` = câu phủ định ("đừng test")."""
    q = _nfc(quote)
    out: dict[str, Any] = {"network": NET.normalize_network(network) if network else None, "market": None,
                           "theme": None, "theme_quoted": None, "terms": {}, "seed_keywords": [], "share_pct": None,
                           "days": None, "split_pref": None, "network_scope": "all", "media": [], "errors": [],
                           "negated": test_negated(q)}
    errs: list[str] = out["errors"]
    nets = {NET.normalize_network(m.group(1)) for m in _NET_WORD_RE.finditer(q)}
    if out["network"] is None:
        if len(nets) == 1:
            out["network"] = nets.pop()
        else:
            errs.append("thiếu network (Google Ads hay Apple Search Ads)")
    elif nets and nets != {out["network"]}:
        errs.append("thư nhắc network khác với luồng thư — trả lời lại bằng cú pháp TEST")
    mk = {str(m).upper() for m in (markets or []) if str(m).strip()}
    found = []
    for m in re.finditer(r"(?<![\w-])([A-Z][A-Z0-9]{1,5})(?![\w-])", q):
        if m.group(1) in mk and m.group(1) not in found:
            found.append(m.group(1))
    if not mk:
        errs.append("không đối chiếu được thị trường (thiếu tập ô của control)")
    elif len(found) == 1:
        out["market"] = found[0]
    elif not found:
        errs.append("thiếu thị trường (một mã trong " + ", ".join(sorted(mk)) + ")")
    else:
        errs.append("nhắc nhiều thị trường (" + ", ".join(found) + ") — mỗi test một thị trường")
    pcts = {float(m.group(1).replace(",", ".")) for m in _PCT_RE.finditer(q)}
    if len(pcts) == 1:
        out["share_pct"] = pcts.pop()
    elif len(pcts) > 1:
        errs.append("nhiều mức phần trăm khác nhau")
    days = {int(m.group(1)) for m in _DAYS_RE.finditer(q)} | {int(m.group(1)) * 7 for m in _WEEKS_RE.finditer(q)}
    if len(days) == 1:
        out["days"] = days.pop()
    elif len(days) > 1:
        errs.append("nhiều thời hạn khác nhau")
    ag, cp = bool(_ADGROUP_RE.search(q)), bool(_CAMP_RE.search(q))
    if ag and cp:
        errs.append("vừa nói ad group vừa nói camp riêng")
    elif ag or cp:
        out["split_pref"] = "ADGROUP" if ag else "CAMP"
    if _SEARCH_ONLY_RE.search(q):
        out["network_scope"] = "search_play"
    quoted = [x.strip() for x in _QUOTED_RE.findall(q) if x.strip()]
    declared = {str(t.get("name")): t for t in (themes or []) if isinstance(t, Mapping) and t.get("name")}
    if quoted:
        out["theme_quoted"] = quoted[0]
        out["terms"] = {"*": list(dict.fromkeys(quoted))}
        for name, th in declared.items():
            if any(x.casefold() in (name.casefold(), str(th.get("label") or "").casefold()) for x in quoted):
                out["theme"], out["theme_quoted"], out["terms"] = name, None, {}
                break
    else:
        hits = _theme_matches(q, declared.values())
        if len(hits) == 1:
            out["theme"] = hits[0]
        elif not hits:
            errs.append("thiếu chủ đề (tên chủ đề đã khai, hoặc thuật ngữ trong ngoặc kép)")
        else:
            errs.append("nhắc nhiều chủ đề (" + ", ".join(hits) + ") — mỗi test một chủ đề")
    if out["network"] == "ASA" and out["theme"] is None and not out["seed_keywords"]:
        errs.append("ASA: chủ đề chưa khai cần keyword nguyên văn — dùng cú pháp TEST … kw: \"…\"")
    return out


def request_from_params(params: Mapping, *, product: str, requester: str, source: str, raw_quote: str = "",
                        test_id: str = "", cell: Optional[str] = None) -> TestRequest:
    """Tham số đã tách (commands TEST / parse_test_text) → TestRequest. Không bổ sung gì ngoài chữ người đưa."""
    if params.get("errors"):
        raise ValueError("yêu cầu test còn thiếu: " + "; ".join(params["errors"]))
    if source not in SOURCES:
        raise ValueError(f"nguồn lạ: {source!r}")
    net = NET.check_network(params.get("network"))
    return TestRequest(product=str(product).upper(), network=net, market=str(params.get("market") or "").upper(),
                       cell=cell, theme=params.get("theme"),
                       terms={str(k): [str(x) for x in v] for k, v in (params.get("terms") or {}).items()},
                       seed_keywords=[str(x) for x in params.get("seed_keywords") or []],
                       share_pct=params.get("share_pct"), days=params.get("days"),
                       split_pref=params.get("split_pref"), media=[str(x) for x in params.get("media") or []],
                       requester=requester, source=source, raw_quote=raw_quote,
                       network_scope=params.get("network_scope") or "all", test_id=test_id)


# ================================================================================================ thiết kế (§D.3)
def _pos(v: Any) -> Optional[float]:
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) and x > 0 else None


def _blocked(kw: str, blocked: Iterable[str]) -> bool:
    return any(b and term_hit(str(b), kw, False) for b in blocked or [])


def design(req: TestRequest, ctx: DesignContext, cfg: Optional[Mapping] = None) -> Union[TestPlan, Refusal]:
    """Phiếu test tất định (§D.3). Không đủ điều kiện mở → Refusal kèm lý do + phương án có số."""
    net = NET.check_network(req.network or ctx.network)
    c = config_for(net, cfg)
    if c.get("enabled") is not True:
        return Refusal("TESTING_DISABLED", "Thử nghiệm nội dung đang tắt trong policy.")
    kpi, monthly = _pos(ctx.kpi), _pos(ctx.monthly_budget)
    if kpi is None or monthly is None or not ctx.days_in_month or int(ctx.days_in_month) <= 0:
        return Refusal("BAD_INPUT", "Thiếu KPI hoặc ngân sách tháng của ô — máy không lập phiếu (đọc lỗi = từ chối).")
    if net == "GG" and req.network_scope not in NETWORK_SCOPES:
        return Refusal("BAD_INPUT", f"Phạm vi network lạ: {req.network_scope!r}.")
    burn = int(c["burn_in_days"])
    warnings: list[str] = []
    numbers: dict[str, Any] = {}
    # 1. φ
    phi = max(float(ctx.phi_cell or 0.0), float(ctx.phi_floor or 0.0), 1.0)
    # 2. n trên ngày được chấm
    delta = float(c["delta_target"])
    n_target = n_required(phi, delta)
    # 3. thời hạn
    want_days = int(req.days) if req.days else int(c["default_days"])
    days = max(int(c["min_days"]), min(int(c["max_days"]), want_days))
    days = min(int(c["max_days"]), max(days, burn + 14))
    scored = max(1, days - burn)
    if req.days and int(req.days) != days:
        warnings.append(f"Thời hạn xin {req.days} ngày → máy đặt {days} ngày (khung {c['min_days']}–{c['max_days']}).")
    # 4. tiền
    cap_share = float(c["max_share_month"])
    needs_tier = None
    share = cap_share
    if req.share_pct is not None:
        x = float(req.share_pct) / 100.0
        if x > cap_share + 1e-12:
            needs_tier = NEEDS_TIER[net]
            warnings.append(f"Xin {_pct(x)} ngân sách tháng — vượt trần {_pct(cap_share)}: máy KHÔNG mở, gửi đề xuất "
                            f"bậc {needs_tier}; phiếu dưới tính ở mức {_pct(cap_share)}.")
        elif x > 0:
            share = x
    factor = days / scored
    need = n_target * kpi * factor
    cap_money = share * monthly
    env = float(ctx.envelope_remaining) if ctx.envelope_remaining is not None else 0.0
    budget_total = min(need, cap_money, env)
    numbers.update(budget_need=need, budget_cap=cap_money, envelope_remaining=env, share=share,
                   months_needed=need / cap_money if cap_money > 0 else math.inf)
    if budget_total <= 0:
        return Refusal("NO_BUDGET", "Phong bì ô không còn tiền cho test trong tháng này.", numbers=numbers,
                       options=["kéo sang tháng sau"])
    if budget_total < need:
        warnings.append(f"Ngân sách test bị trần cắt ({_fmt(budget_total)} < cần {_fmt(need)}).")
    n_budget = budget_total / (kpi * factor)
    cell_daily = monthly / int(ctx.days_in_month)
    camp_daily_cap = TEST_DAILY_MAX_X_CELL_DAILY * cell_daily
    if _pos(ctx.parent_camp_daily_budget) is not None:
        camp_daily_cap = min(camp_daily_cap, float(ctx.parent_camp_daily_budget))
    numbers.update(n_budget=n_budget, cell_daily=cell_daily, camp_daily_cap=camp_daily_cap)
    split: str
    budget_daily: Optional[float] = None
    days_planned = days
    needs_reconfirm = False
    n_end: float
    content: dict[str, Any] = {}
    score_vs = "kpi"
    if net == "ASA":
        # ASA luôn CAMP: ad group của Apple không có ngân sách riêng
        split = "CAMP"
        if req.split_pref == "ADGROUP":
            warnings.append("ASA luôn tách bằng camp test riêng (ad group của Apple không có ngân sách riêng).")
        budget_daily = budget_total / days
        if budget_daily > camp_daily_cap:
            budget_daily = camp_daily_cap
            budget_total = budget_daily * days
            n_budget = budget_total / (kpi * factor)
        n_end = min(n_target, n_budget)
        min_daily = float(c.get("min_daily_x_kpi_cell", 10)) * kpi
        if budget_daily < min_daily:
            needs_reconfirm = True
            warnings.append(f"Ngân sách ngày test {_fmt(budget_daily)} < {c.get('min_daily_x_kpi_cell', 10)} × KPI ô "
                            f"({_fmt(min_daily)}) — camp quá nhỏ để Apple phân phối ổn định.")
        lang = ctx.market_lang
        terms = list(req.terms.get(lang, [])) if lang else []
        terms += [t for t in req.terms.get("*", []) if t not in terms]
        cand = list(dict.fromkeys([*req.seed_keywords, *terms, *(ctx.theme_seeds if req.theme else [])]))
        kept = [k for k in cand if str(k).strip() and not _blocked(k, ctx.blocked_terms)]
        dropped = [k for k in cand if k not in kept]
        if dropped:
            warnings.append("Bỏ keyword trúng brand anh em / đối thủ / chữ cấm: " + ", ".join(dropped))
        if not kept:
            return Refusal("NO_KEYWORDS", "Không còn keyword nào sau khi lọc brand anh em, đối thủ, chữ cấm — "
                                          "máy không mở test ASA.", numbers=numbers)
        exact_only = c.get("asa_exact_only", True) is not False
        content = {"keywords_exact": kept, "keywords_broad": [] if exact_only else list(kept), "cpp": ctx.cpp}
        if not ctx.cpp:
            warnings.append("Không có CPP / metadata nhắc chủ đề — Apple có thể không hiển thị vì độ liên quan thấp.")
    else:
        rate = (float(ctx.parent_conv_per_day or 0.0)
                * float(ctx.adgroup_share_hist if _pos(ctx.adgroup_share_hist) else c["adgroup_share_prior"]))
        days_to_n = n_target / rate if rate > 0 else math.inf
        scored_max = int(c["max_days"]) - burn
        tcpa = _pos(ctx.tcpa)
        camp_min = float(c["camp_min_budget_x_tcpa"]) * tcpa if tcpa is not None else math.inf
        camp_daily = min(budget_total / days, camp_daily_cap)
        numbers.update(adgroup_rate_per_day=rate, adgroup_days_to_n=days_to_n, camp_min_daily=camp_min,
                       camp_daily=camp_daily)

        def adgroup_fallback() -> tuple[int, float]:
            n_rate = rate * scored_max
            return int(c["max_days"]), min(n_budget, n_rate)

        pref = req.split_pref if req.split_pref in SPLITS else None
        if pref == "CAMP" or (pref is None and days_to_n > scored_max and camp_daily >= camp_min):
            if camp_daily < camp_min:
                dp, n_a = adgroup_fallback()
                x = mde_for_n(phi, n_a)
                need_month = camp_min * days / share if share > 0 else math.inf
                return Refusal(
                    "CAMP_BELOW_MIN",
                    f"Camp test riêng cần ngân sách ngày ≥ {c['camp_min_budget_x_tcpa']:g} × tCPA = {_fmt(camp_min)}, "
                    f"trong khi trần test chỉ cho {_fmt(camp_daily)}/ngày — Google khuyên mức này cho App campaign "
                    "tối ưu cài đặt, dưới mức đó camp không học được.",
                    options=[f"thử bằng ad group trong camp chính: trong {dp} ngày ({dp - burn} ngày được chấm) chỉ "
                             f"phân biệt được chênh ±{_pct(x)}",
                             f"chờ tháng có ngân sách ô ≥ {_fmt(need_month)}"],
                    numbers={**numbers, "mde_adgroup": x})
            split = "CAMP"
            budget_daily = camp_daily
            budget_total = budget_daily * days
            n_budget = budget_total / (kpi * factor)
            n_end = min(n_target, n_budget)
        elif pref == "ADGROUP" or days_to_n <= scored_max:
            split = "ADGROUP"
            if days_to_n <= scored_max:
                days_planned = min(int(c["max_days"]), max(days, burn + int(math.ceil(days_to_n))))
                n_end = min(n_budget, n_target)
            else:
                days_planned, n_end = adgroup_fallback()
        else:
            split = "ADGROUP"
            days_planned, n_end = adgroup_fallback()
            x = mde_for_n(phi, n_end)
            warnings.append(f"Ô không đủ tiền cho camp test riêng (cần ≥ {_fmt(camp_min)}/ngày, trần test cho "
                            f"{_fmt(camp_daily)}/ngày): thử bằng ad group — trong {days_planned} ngày "
                            f"({days_planned - burn} ngày được chấm) chỉ phân biệt được chênh ±{_pct(x)}.")
        if split == "ADGROUP" and days_to_n > days_planned - burn:
            x = mde_for_n(phi, n_end)
            if pref == "ADGROUP":
                warnings.append(f"Ad group theo yêu cầu: trong {days_planned} ngày ({days_planned - burn} ngày được "
                                f"chấm) chỉ phân biệt được chênh ±{_pct(x)}.")
            if x > float(c["warn_mde_max"]):
                needs_reconfirm = True
                warnings.append(f"Chênh phát hiện được ±{_pct(x)} > ±{_pct(c['warn_mde_max'])}: máy khuyên KHÔNG test "
                                "ở ô này (kết quả gần như chắc chắn chưa kết luận).")
        # nội dung UAC
        langs = [str(x) for x in (ctx.languages or []) if str(x).strip()] or ["*"]
        lim = MAX_LANG_ADGROUP if split == "ADGROUP" else MAX_AD_GROUPS_PER_CLONE
        if len(langs) > lim:
            warnings.append(f"Camp cha có {len(langs)} ngôn ngữ — chỉ dựng {lim} ad group đầu ({', '.join(langs[:lim])}).")
            langs = langs[:lim]
        req_terms = {}
        for lg in langs:
            t = list(req.terms.get(lg) or req.terms.get("*") or [])
            if not t:
                return Refusal("NO_TERMS", f"Chưa có thuật ngữ chủ đề cho ngôn ngữ {lg} — máy không viết chữ test.")
            req_terms[lg] = t
        scope = req.network_scope or "all"
        imgs = [m for m in req.media if ctx.req_media_kinds.get(m) == "image"]
        vids = [m for m in req.media if ctx.req_media_kinds.get(m) == "video"]
        bad_media = [m for m in req.media if ctx.req_media_kinds.get(m) not in ("image", "video")]
        if bad_media:
            warnings.append("Bỏ media không có trong tài khoản / không thuộc sản phẩm: " + ", ".join(bad_media))
        imgs += [m for m in (ctx.available_media or {}).get("images", []) if m not in imgs]
        vids += [m for m in (ctx.available_media or {}).get("videos", []) if m not in vids]
        if scope == "search_play":
            score_vs = "parent_search_cpi"
            warnings.append("Test chỉ trên Search / Play: chấm so với CPI network Search của camp cha 28 ngày trước test.")
        elif c["require_media"] and (not imgs or not vids):
            return Refusal("NEEDS_MEDIA", "Cần media: ≥ 1 ảnh + ≥ 1 video cho chủ đề này (máy không tự sản xuất ảnh / "
                                          "video). Việc tay: brief media rồi gửi lại TEST kèm media:, hoặc xác nhận "
                                          "'chỉ search'.", numbers={"images": len(imgs), "videos": len(vids)})
        content = {"languages": langs, "required_terms": req_terms, "media": {"images": imgs, "videos": vids},
                   "network_scope": scope}
        if split == "CAMP" and tcpa is not None:
            content["target_cpa"] = min(tcpa, 0.9 * kpi)
        if req.cell is None or "android" in str(req.cell).lower():
            warnings.append("Phương án làm tay: App asset experiment chia 50/50 có sẵn trên giao diện Google Ads; API "
                            "không có loại thử nghiệm cho App campaign nên máy không tự làm được.")
    mde_end = mde_for_n(phi, n_end)
    if net == "ASA" and mde_end > float(c["warn_mde_max"]) and not needs_reconfirm:
        needs_reconfirm = True
    if net == "ASA" and mde_end > float(c["warn_mde_max"]):
        warnings.append(f"Thị trường quá nhỏ: cần ≈ {numbers['months_needed']:.1f} tháng ngân sách test, hoặc chấp nhận "
                        f"chỉ phát hiện chênh ±{_pct(mde_end)} — máy khuyên không test.")
    numbers.update(n_end=n_end)
    criteria = {"kpi": kpi, "margin_x_kpi": float(c["win_margin_x_kpi"]), "kill_cpi_x_kpi": float(c["kill_cpi_x_kpi"]),
                "kill_min_matured_days": int(c["kill_min_matured_days"]),
                "zero_conv_spend_x_tcpa": float(c["zero_conv_spend_x_tcpa"]),
                "volume_min_ratio": float(c["volume_min_ratio"]), "volume_min_scored_days": int(c["volume_min_scored_days"]),
                "adgroup_min_share_x_equal": float(c["adgroup_min_share_x_equal"]),
                "cannibal_min_incr_ratio": float(c["cannibal_min_incr_ratio"]), "burn_in_days": burn,
                "data_lag_days": int(c["data_lag_days"]), "score_vs": score_vs, "tcpa": _pos(ctx.tcpa),
                "core_protect_cpi7_x_kpi": float(c["core_protect_cpi7_x_kpi"]), "min_days": int(c["min_days"])}
    return TestPlan(test_id=req.test_id, network=net, cell=req.cell, market=req.market, theme=req.theme,
                    terms=dict(req.terms), split=split, phi=phi, delta_target=delta, n_target=n_target,
                    budget_total=budget_total, budget_daily=budget_daily, days_planned=days_planned,
                    mde_at_end=mde_end, end_date=ctx.today + timedelta(days=days_planned), criteria=criteria,
                    warnings=warnings, needs_reconfirm=needs_reconfirm, needs_tier=needs_tier, content=content,
                    numbers=numbers, product=req.product, requester=req.requester)


# ================================================================================================ trong lúc chạy
def _kpi_ref(plan: TestPlan, obs: TestObs) -> Optional[float]:
    if plan.criteria.get("score_vs") == "parent_search_cpi":
        return _pos(obs.parent_search_cpi)
    return _pos(plan.criteria.get("kpi"))


def _phi(plan: TestPlan, obs: TestObs) -> float:
    p = float(plan.phi or 1.0)
    if _pos(obs.phi_obs) is not None and int(obs.days_scored or 0) >= 14:
        p = max(p, float(obs.phi_obs))
    return p


def _cpi(obs: TestObs) -> Optional[float]:
    if _pos(obs.cpi) is not None:
        return float(obs.cpi)
    n = _pos(obs.conversions)
    s = obs.spend_scored if obs.spend_scored is not None else None
    return float(s) / n if n and s is not None else None


def cannibal_check(obs: TestObs, plan: TestPlan, cfg: Optional[Mapping] = None) -> tuple[Optional[bool], dict]:
    """Ăn chéo (UAC cách B, §D.6): install ô (cha + test) trong cửa sổ chấm so với cùng độ dài trước test, cộng trả phần
    cha bị cắt ngân sách theo CPI cha trước test. Tăng < cannibal_min_incr_ratio × install test → True. Thiếu số → None."""
    if plan.split != "CAMP" or plan.network != "GG":
        return False, {}
    ratio = float(plan.criteria.get("cannibal_min_incr_ratio",
                                    config_for(plan.network, cfg)["cannibal_min_incr_ratio"]))
    pre, post, test_n = obs.cell_installs_pre, obs.cell_installs_post, obs.conversions
    if pre is None or post is None or not test_n or float(test_n) <= 0:
        return None, {}
    add_back = 0.0
    cut = float(obs.parent_budget_cut_daily or 0.0)
    if cut > 0:
        cpi_pre = _pos(obs.parent_cpi_pre)
        if cpi_pre is None:
            return None, {}
        add_back = cut / cpi_pre * int(obs.days_scored or 0)
    incr = float(post) + add_back - float(pre)
    nums = {"cell_installs_pre": float(pre), "cell_installs_post": float(post), "parent_cut_add_back": add_back,
            "cell_incr": incr, "cell_incr_ratio": incr / float(test_n)}
    if obs.cell_spend_pre is not None and obs.cell_spend_post is not None and incr > 0:
        nums["cell_incr_cpi"] = (float(obs.cell_spend_post) - float(obs.cell_spend_pre)) / incr
    return incr < ratio * float(test_n), nums


def interim(obs: TestObs, plan: TestPlan, cfg: Optional[Mapping] = None) -> str:
    """Phanh giữa kỳ (§D.5) — chỉ phanh hoặc tuyên thua, KHÔNG bao giờ tuyên thắng giữa kỳ."""
    cr = plan.criteria
    burn = int(cr.get("burn_in_days", 7))
    kpi = _kpi_ref(plan, obs)
    if str(obs.quality or "").upper() == "RED":
        return "PAUSE_RED"
    conv_total = obs.conversions_total if obs.conversions_total is not None else obs.conversions
    tcpa = _pos(cr.get("tcpa")) or _pos(cr.get("kpi"))
    if (conv_total or 0) <= 0 and tcpa is not None and float(obs.spend or 0) >= float(cr["zero_conv_spend_x_tcpa"]) * tcpa:
        return "PAUSE_ZERO"
    n = float(obs.conversions or 0)
    cpi = _cpi(obs)
    if (kpi is not None and cpi is not None and n > 0 and int(obs.days_run or 0) > burn
            and int(obs.matured_scored_days or 0) >= int(cr.get("kill_min_matured_days", 7))):
        lo, _hi = ci80(cpi, _phi(plan, obs), n)
        if lo > float(cr["kill_cpi_x_kpi"]) * kpi:
            return "PAUSE_EARLY_LOSE"
    lag = int(cr.get("data_lag_days", 3))
    past_due = int(obs.days_run or 0) >= int(plan.days_planned) + lag
    if plan.split == "ADGROUP" and not past_due:
        # testing F1: chi đã đo không bao giờ giảm → nếu PAUSE_BUDGET xét cả sau hạn thì test đã tạm dừng không bao giờ
        # được chấm / đóng (giữ suất test mãi). Quá hạn + trễ số → JUDGE_NOW ("tạm dừng ngay, chấm khi số chín")
        proj = obs.spend_projected if obs.spend_projected is not None else obs.spend
        if float(proj or 0) >= float(plan.budget_total):
            return "PAUSE_BUDGET"
    if plan.split == "CAMP" and plan.network == "GG":
        base_kpi = _pos(cr.get("kpi"))
        core_bad = str(obs.cell_mode or "").upper() == "REPAIR" or (
            base_kpi is not None and _pos(obs.parent_cpi7) is not None and _pos(obs.parent_cpi7_pre) is not None
            and obs.parent_cpi7 > float(cr.get("core_protect_cpi7_x_kpi", 1.15)) * base_kpi
            and obs.parent_cpi7 > obs.parent_cpi7_pre)
        if not core_bad and int(obs.days_run or 0) > burn and int(obs.days_scored or 0) >= 7:
            core_bad = cannibal_check(obs, plan, cfg)[0] is True
        if core_bad:
            return "CUT_HALF_CORE"
    if past_due:
        return "JUDGE_NOW"
    if (plan.split == "ADGROUP" and n >= plan.n_target and int(obs.days_run or 0) >= int(cr.get("min_days", 21))):
        return "JUDGE_NOW"
    return "KEEP"


# ================================================================================================ chấm (§D.6)
def judge(obs: TestObs, plan: TestPlan, cfg: Optional[Mapping] = None) -> Verdict:
    """Phán quyết lần chấm cuối. Thứ tự: LOSE > LOSE_VOLUME > WIN / WIN_UNMEASURED > INCONCLUSIVE.
    WIN đòi CPI ≤ KPI, cận trên CI80 ≤ m × KPI, chất lượng XANH, volume đạt, không ăn chéo; chất lượng MẤT DỮ LIỆU
    hoặc cờ `cannibal` → trần WIN_UNMEASURED. Thiếu số cho một vế → không THẮNG (đọc lỗi = từ chối)."""
    cr = plan.criteria
    m = float(cr.get("margin_x_kpi", 1.2))
    kpi = _kpi_ref(plan, obs)
    quality = str(obs.quality or "MISSING").upper()
    if quality not in QUALITY:
        quality = "MISSING"
    phi = _phi(plan, obs)
    n = float(obs.conversions or 0)
    cpi = _cpi(obs)
    flags: dict[str, Any] = {"quality": quality, "human_edited": bool(obs.human_edited), "cannibal": False,
                             "cannibal_unmeasured": False, "low_share": False, "budget_limited": False,
                             "volume_unmeasured": False}
    nums: dict[str, Any] = {"n": n, "n_target": plan.n_target, "kpi": kpi, "phi": phi, "score_vs": cr.get("score_vs")}
    reasons: list[str] = []

    def out(v: str) -> Verdict:
        return Verdict(verdict=v, flags=flags, numbers=nums, reasons=reasons)
    if kpi is None:
        reasons.append("thiếu mốc so (KPI / CPI Search của camp cha) — không chấm được")
        return out("INCONCLUSIVE")
    lo = hi = None
    if cpi is not None and n > 0:
        lo, hi = ci80(cpi, phi, n)
        nums.update(cpi=cpi, ci_lo=lo, ci_hi=hi, mde=mde_for_n(phi, n))
    if _pos(obs.parent_cpi) and _pos(obs.parent_conversions) and cpi is not None and n > 0:
        r, rl, rh = ratio_ci80(cpi, n, obs.parent_cpi, obs.parent_conversions, phi)
        nums.update(ratio_to_parent=r, ratio_lo=rl, ratio_hi=rh)
    cann, cnums = cannibal_check(obs, plan, cfg)
    nums.update(cnums)
    flags["cannibal"] = cann is True
    flags["cannibal_unmeasured"] = cann is None
    # --- THUA
    if quality == "RED":
        reasons.append("chất lượng nhánh test ĐỎ")
        return out("LOSE")
    if n <= 0:
        tcpa = _pos(cr.get("tcpa")) or kpi
        if float(obs.spend or 0) >= float(cr.get("zero_conv_spend_x_tcpa", 10)) * tcpa:
            reasons.append(f"0 chuyển đổi với chi ≥ {cr.get('zero_conv_spend_x_tcpa', 10):g} × tCPA")
            return out("LOSE")
        reasons.append("chưa có chuyển đổi nào được chấm")
        return out("INCONCLUSIVE")
    if lo is not None and lo > m * kpi:
        reasons.append(f"cận dưới CI80 {_fmt(lo)} > {m:g} × KPI ({_fmt(m * kpi)})")
        return out("LOSE")
    # --- VOLUME
    vmin, vdays = float(cr.get("volume_min_ratio", 0.5)), int(cr.get("volume_min_scored_days", 7))
    volume_ok = False
    if plan.split == "CAMP":
        if obs.volume_ratio is None:
            flags["volume_unmeasured"] = True
            reasons.append("thiếu số chi so kế hoạch — chưa xác nhận được volume")
        else:
            nums["volume_ratio"] = float(obs.volume_ratio)
            if int(obs.days_scored or 0) >= vdays and float(obs.volume_ratio) < vmin:
                if obs.budget_constrained:
                    flags["budget_limited"] = True
                    reasons.append(f"chi {_pct(obs.volume_ratio)} kế hoạch nhưng camp bị ngân sách giữ — thiếu mẫu vì "
                                   "ngân sách")
                else:
                    reasons.append(f"không mua được volume ở giá KPI: chi {_pct(obs.volume_ratio)} kế hoạch trên "
                                   f"{obs.days_scored} ngày được chấm, không bị ngân sách giữ")
                    return out("LOSE_VOLUME")
            else:
                volume_ok = float(obs.volume_ratio) >= vmin
                if obs.budget_constrained and n < plan.n_target:
                    flags["budget_limited"] = True
    else:
        xeq = float(cr.get("adgroup_min_share_x_equal", 0.5))
        if obs.spend_share is None or not _pos(obs.equal_share):
            flags["volume_unmeasured"] = True
            reasons.append("thiếu tỉ trọng chi của ad group test — chưa xác nhận được volume")
        else:
            nums.update(spend_share=float(obs.spend_share), equal_share=float(obs.equal_share))
            low = float(obs.spend_share) < xeq * float(obs.equal_share)
            flags["low_share"] = low
            if low and int(obs.days_scored or 0) >= vdays:
                reasons.append(f"Google không phân bổ chi cho nội dung này trong camp chính (tỉ trọng "
                               f"{_pct(obs.spend_share)} so với phần chia đều {_pct(obs.equal_share)})")
                return out("LOSE_VOLUME")
            volume_ok = not low
            if volume_ok and n < plan.n_target:
                flags["budget_limited"] = True
    # --- THẮNG
    cpi_ok = cpi is not None and hi is not None and cpi <= kpi and hi <= m * kpi
    if not cpi_ok:
        if cpi is not None and cpi > kpi:
            reasons.append(f"CPI {_fmt(cpi)} > KPI {_fmt(kpi)} nhưng cận dưới {_fmt(lo)} ≤ {m:g} × KPI — chưa kết luận")
        elif hi is not None:
            reasons.append(f"cận trên CI80 {_fmt(hi)} > {m:g} × KPI ({_fmt(m * kpi)}) — chưa đủ chắc")
        return out("INCONCLUSIVE")
    if not volume_ok:
        return out("INCONCLUSIVE")
    if quality == "AMBER":
        reasons.append("chất lượng VÀNG — chưa kết luận")
        return out("INCONCLUSIVE")
    if quality == "GREEN" and cann is False:
        return out("WIN")
    if quality == "MISSING":
        reasons.append("chưa đo được chất lượng")
    if cann is True:
        reasons.append("nghi ăn chéo: install của cả ô không tăng tương xứng — không gộp, không mở đường scale")
    elif cann is None:
        reasons.append("chưa đo được ăn chéo (thiếu install ô trước / sau test)")
    return out("WIN_UNMEASURED")


# ================================================================================================ phiếu (chữ)
def _fmt(v: Any) -> str:
    """Số kiểu Việt (cùng cách nl_intent._fmt_num): 1.234.567 · 55,5."""
    try:
        x = float(v)
    except (TypeError, ValueError):
        return str(v)
    if not math.isfinite(x):
        return "—"
    s = f"{x:,.2f}".rstrip("0").rstrip(".") if abs(x) < 1000 else f"{x:,.0f}"
    return s.replace(",", "§").replace(".", ",").replace("§", ".")


def _pct(v: Any) -> str:
    try:
        x = float(v)
    except (TypeError, ValueError):
        return str(v)
    if not math.isfinite(x):
        return "—"
    return _fmt(round(x * 100, 1)) + "%"


def ticket_vi(plan: TestPlan, *, network_label: Optional[str] = None, currency: str = "", fmt: Any = None) -> list[str]:
    """Các dòng phiếu test tiếng Việt (§D.2 "Phiếu test"). Engine ghép thêm mã xác nhận + câu hướng dẫn trả lời."""
    f = fmt or _fmt
    cur = f" {currency}" if currency else ""
    cr = plan.criteria
    burn = int(cr.get("burn_in_days", 7))
    label = network_label or NET.NETWORKS.get(plan.network, {}).get("label", plan.network)
    theme = plan.theme or ", ".join(x for v in plan.terms.values() for x in v) or "?"
    how = ("bằng camp test riêng nhân bản camp chính" if plan.split == "CAMP" and plan.network == "GG"
           else "bằng camp test riêng" if plan.split == "CAMP" else "bằng ad group mới trong camp chính")
    money = (f"{f(plan.budget_daily)}{cur}/ngày × {plan.days_planned} ngày = {f(plan.budget_total)}{cur}"
             if plan.budget_daily else f"giữ chỗ {f(plan.budget_total)}{cur} trong {plan.days_planned} ngày")
    share = plan.numbers.get("share")
    lines = [f"Máy hiểu: test chủ đề “{theme}” ở {plan.market} {label} {how}, {money}"
             + (f" ({_pct(plan.budget_total / plan.numbers['budget_cap'] * share)} ngân sách tháng của ô, lấy từ phong "
                "bì ô, không cộng thêm)" if share and plan.numbers.get("budget_cap") else "")
             + f"; nền tảng tự dừng ngày {plan.end_date:%d/%m}." if plan.split == "CAMP" else
             f"Máy hiểu: test chủ đề “{theme}” ở {plan.market} {label} {how}, {money}; máy tạm dừng ad group ngày "
             f"{plan.end_date:%d/%m}."]
    kpi = cr.get("kpi")
    vs = "CPI Search của camp cha" if cr.get("score_vs") == "parent_search_cpi" else f"KPI {f(kpi)}"
    lines.append(f"{burn} ngày đầu là giai đoạn học, không chấm; {plan.days_planned - burn} ngày còn lại cho khoảng "
                 f"{f(round(plan.numbers.get('n_end', plan.n_target)))} cài đặt, phân biệt được chênh "
                 f"±{_pct(plan.mde_at_end)} so với {vs} (mục tiêu {f(plan.n_target)} cài đặt cho ±{_pct(plan.delta_target)}).")
    m = float(cr.get("margin_x_kpi", 1.2))
    win = f"Thắng nếu CPI ≤ {vs}, cận trên ≤ {f(m * float(kpi or 0))}" if cr.get("score_vs") == "kpi" else \
        f"Thắng nếu CPI ≤ {vs}, cận trên ≤ {m:g} × mốc đó"
    win += f", tiêu đủ ≥ {_pct(cr.get('volume_min_ratio', 0.5))} kế hoạch" if plan.split == "CAMP" else \
        f", tỉ trọng chi ≥ {_fmt(cr.get('adgroup_min_share_x_equal', 0.5))} × phần chia đều"
    if plan.split == "CAMP" and plan.network == "GG":
        win += (f" và install của cả ô tăng ≥ {_pct(cr.get('cannibal_min_incr_ratio', 0.5))} số install của test")
    lines.append(win + (f". Thua nếu cận dưới > {f(m * float(kpi or 0))}, hoặc không tiêu được tiền ở giá KPI."
                        if cr.get("score_vs") == "kpi" else ". Thua nếu cận dưới > " + f"{m:g} × mốc đó."))
    lines.append(f"Ngày chấm dự kiến: {(plan.end_date + timedelta(days=int(cr.get('data_lag_days', 3)))):%d/%m} "
                 f"(số chín sau {cr.get('data_lag_days', 3)} ngày).")
    ct = plan.content or {}
    if plan.network == "GG":
        md = ct.get("media") or {}
        lines.append(f"Nội dung: chữ viết theo thuật ngữ {', '.join(f'{k}: ' + ' / '.join(v) for k, v in (ct.get('required_terms') or {}).items())}"
                     f"; ảnh / video dùng lại: {len(md.get('images') or [])} ảnh, {len(md.get('videos') or [])} video.")
    else:
        lines.append(f"Keyword (Exact): {', '.join(ct.get('keywords_exact') or [])}"
                     + (f"; CPP: {ct.get('cpp')}" if ct.get("cpp") else "; không có CPP nhắc chủ đề") + ".")
    lines += [f"Cảnh báo: {w}" for w in plan.warnings]
    return lines


# ================================================================================================ selftest
def selftest() -> int:  # noqa: C901 — bảng phép kiểm dài, cố ý phẳng
    ok = bad = 0

    def chk(label: str, cond: Any, detail: Any = "") -> None:
        nonlocal ok, bad
        if cond:
            ok += 1
        else:
            bad += 1
            print(f"  FAIL {label}" + (f" — {detail}" if detail != "" else ""))

    def near(a: Any, b: float, tol: float) -> bool:
        try:
            return abs(float(a) - b) <= tol
        except (TypeError, ValueError):
            return False

    from autopilot_core import commands as C

    print("1) Thống kê")
    for phi, want in ((6.2, 838), (3.0, 406), (1.3, 176), (5.4, 730), (2.4, 324)):
        chk(f"n_required φ {phi} δ 20% → {want}", n_required(phi, 0.20) == want, n_required(phi, 0.20))
    chk("n_required ≈ 135,2·φ", near(n_required(10, 0.2), 1352, 1))
    chk("mde_for_n ngược của n_required (φ 6,2, n 838 → ±20%)", near(mde_for_n(6.2, 838), 0.20, 0.002))
    chk("mde_for_n: n 0 → vô cùng; φ < 1 coi là 1", mde_for_n(3, 0) == math.inf and mde_for_n(0.5, 100) == mde_for_n(1, 100))
    # CI80 bảng D.9 (chi ÷ chuyển đổi của fixture, φ của plan)
    for name, spend, n, phi, lo, hi in (("M1", 891_281, 575, 3.0, 1413, 1700), ("M2a", 2_836_943, 371, 6.2, 6481, 9023),
                                        ("M2b", 767_494, 87, 6.2, 6268, 12415), ("M3", 3_546_025, 4116, 5.4, 822, 902),
                                        ("M4", 2_013_194, 255, 1.3, 7205, 8650), ("M5", 706_483, 53, 2.4, 10152, 17503)):
        a, b = ci80(spend / n, phi, n)
        chk(f"ci80 {name} khớp bảng D.9 [{lo}; {hi}]", near(a, lo, 1.0) and near(b, hi, 1.0), (round(a, 1), round(b, 1)))
    r, rl, rh = ratio_ci80(7647, 371, 9278, 5000, 6.2)
    chk("ratio_ci80: tỉ số + CI bao tỉ số", near(r, 0.8242, 0.001) and rl < r < rh)
    chk("ratio_ci80 thiếu số → nan", math.isnan(ratio_ci80(None, 1, 1, 1, 1)[0]))

    print("2) Mã test")
    tid = make_test_id("GA", "ZZ", date(2026, 11, 11), 9001)
    chk("make_test_id → GA-ZZ-20261111-9001", tid == "GA-ZZ-20261111-9001", tid)
    chk("mã test khớp commands._ID_RE (bộ đọc lõi, ASA dùng)", bool(C._ID_RE.match(tid)))
    try:
        src = (_SCRIPTS / "uac_autopilot" / "types.py").read_text(encoding="utf-8")
        mm = re.search(r'^ACTION_ID_RE\s*=\s*re\.compile\(r"([^"]+)"\)', src, re.M)
        chk("mã test khớp types.ACTION_ID_RE của UAC (đọc nguồn, lõi không import engine)",
            bool(mm) and re.compile(mm.group(1)).match(tid) is not None, mm.group(1) if mm else "không thấy")
    except OSError as e:
        chk("đọc được uac_autopilot/types.py để đối chiếu", False, e)
    for s in (8999, 10000, 1, -9001, "9001", True):
        try:
            make_test_id("GA", "ZZ", date(2026, 11, 11), s)  # type: ignore[arg-type]
            chk(f"seq ngoài dải {s!r} → lỗi", False)
        except ValueError:
            chk(f"seq ngoài dải {s!r} → lỗi", True)
    try:
        make_test_id("XX", "ZZ", date(2026, 11, 11), 9001)
        chk("tiền tố network lạ → lỗi", False)
    except ValueError:
        chk("tiền tố network lạ → lỗi", True)
    chk("networks.action_network(mã test) == GG", NET.action_network(tid) == "GG")
    chk("networks.action_network(AS-…-9001) == ASA",
        NET.action_network(make_test_id("AS", "ZZ", date(2026, 11, 11), 9001)) == "ASA")
    chk("is_test_id: 9001 có, 0001 / 08999 / 10000 không",
        is_test_id(tid) and not is_test_id("GA-ZZ-20261111-01") and not is_test_id("GA-ZZ-20261111-8999")
        and not is_test_id("GA-ZZ-20261111-10000"))
    chk("next_test_seq: rỗng → 9001; có 9001, 9003 → 9004",
        next_test_seq([], date(2026, 11, 11), "ZZ", "GA") == 9001
        and next_test_seq([tid, "GA-ZZ-20261111-9003", "GA-YY-20261111-9007"], date(2026, 11, 11), "ZZ", "GA") == 9004)
    chk("lõi commands nhận cùng dải mã test (HOAN <test_id>)", C._TEST_ID_RE.pattern.count("9") >= 1
        and C._TEST_ID_RE.match(tid) and not C._TEST_ID_RE.match("GA-ZZ-20261111-01"))

    print("3) Trạng thái + sổ")
    chk("can_transition: đi tới", can_transition("REQUESTED", "PLANNED") and can_transition("RUNNING", "EXTENDED")
        and can_transition("EXTENDED", "JUDGED") and can_transition("JUDGED", "CLOSING"))
    chk("can_transition: cấm đi lùi / ra khỏi trạng thái cuối",
        not can_transition("RUNNING", "CONFIRMED") and not can_transition("JUDGED", "RUNNING")
        and not can_transition("CLOSED", "RUNNING") and not can_transition("ABORTED", "PLANNED")
        and not can_transition("EXTENDED", "RUNNING") and not can_transition("CONFIRMED", "PLANNED"))
    chk("can_transition: HOAN → ABORTED từ mọi trạng thái chưa đóng",
        all(can_transition(s, "ABORTED") for s in STATES if s not in TERMINAL))
    chk("EXPIRED chỉ trước khi xác nhận", can_transition("PLANNED", "EXPIRED") and not can_transition("RUNNING", "EXPIRED"))
    chk("validate_record: thiếu trường → lỗi", validate_record("TEST_OPEN", {"test_id": tid}) != [])
    chk("validate_record: sự kiện lạ → lỗi", validate_record("TEST_FOO", {}) != [])
    chk("validate_record: test_id sai dải → lỗi",
        any("test_id" in e for e in validate_record("TEST_ABORT", {"test_id": "GA-ZZ-20261111-01", "reason": "x",
                                                                   "by": "h"})))
    chk("validate_record: phán quyết lạ → lỗi",
        validate_record("TEST_RESULT", {"test_id": tid, "verdict": "MAYBE", "flags": {"a": 1}, "numbers": {"n": 1}}) != [])
    chk("validate_record: TEST_OPEN đủ → hợp lệ",
        validate_record("TEST_OPEN", {"test_id": tid, "action_ids": ["GA-ZZ-20261111-03"], "split": "CAMP",
                                      "end_date": "2026-12-03"}) == [])

    print("4) Thiết kế — bảng D.9 (UAC)")
    today = date(2026, 11, 12)
    # (thị trường, φ, KPI, tCPA, ngân sách tháng ô, chuyển đổi/ngày camp cha) — số ở disc_testing §3.2, thị trường giả
    FX = {"M2": (6.2, 10_000, 8_800, 52_300_000, 147), "M1": (3.0, 1_900, 1_400, 6_200_000, 123),
          "M4": (1.3, 11_500, 8_850, 15_100_000, 49), "M3": (5.4, 940, 900, 18_700_000, 674),
          "M5": (2.4, 11_747, 12_060, 6_400_000, 16)}

    def ctx_for(mk: str, **kw: Any) -> DesignContext:
        phi, kpi, tcpa, month, cpd = FX[mk]
        base = dict(kpi=kpi, tcpa=tcpa, monthly_budget=month, days_in_month=30, envelope_remaining=10 ** 12,
                    parent_conv_per_day=cpd, adgroup_share_hist=None, phi_cell=phi, phi_floor=1.0, network="GG",
                    today=today, parent_camp_daily_budget=None, languages=["en"],
                    req_media_kinds={"img1": "image", "vid1": "video", "lạ": None})
        base.update(kw)
        return DesignContext(**base)

    def req_for(mk: str, **kw: Any) -> TestRequest:
        base = dict(product="ZZ", network="GG", market=mk, cell=f"{mk}|android|install", theme="ai",
                    terms={"*": ["AI"]}, media=["img1", "vid1"], requester="h1", source="email",
                    test_id=make_test_id("GA", "ZZ", today, 9001))
        base.update(kw)
        return TestRequest(**base)

    p2 = design(req_for("M2"), ctx_for("M2"))
    chk("M2: CAMP, 498 nghìn/ngày × 21, tổng 10,46 tr (kẹp 20%), n đạt ≈ 697, ±22%",
        isinstance(p2, TestPlan) and p2.split == "CAMP" and p2.days_planned == 21 and near(p2.budget_daily, 498_095, 300)
        and near(p2.budget_total, 10_460_000, 1000) and near(p2.numbers["n_end"], 697, 1) and near(p2.mde_at_end, 0.22, 0.005)
        and p2.n_target == 838 and 86.5 <= p2.numbers["adgroup_days_to_n"] <= 114.5, p2)
    chk("M2: end_date = ngày mở + 21; tCPA camp test = min(tCPA cha, 0,9 × KPI)",
        isinstance(p2, TestPlan) and p2.end_date == today + timedelta(days=21) and p2.content.get("target_cpa") == 8_800)
    p1 = design(req_for("M1"), ctx_for("M1"))
    chk("M1: ADGROUP + cảnh báo ±38% (tổng 1,16 tr, trần 1,24 tr; B 55 nghìn < 70 nghìn)",
        isinstance(p1, TestPlan) and p1.split == "ADGROUP" and near(p1.budget_total, 1_157_100, 100)
        and near(p1.mde_at_end, 0.38, 0.005) and not p1.needs_reconfirm and p1.days_planned == 28
        and near(p1.numbers["budget_cap"], 1_240_000, 1) and p1.numbers["camp_daily"] < p1.numbers["camp_min_daily"]
        and near(p1.numbers["adgroup_days_to_n"], 66, 0.5) and any("±38" in w for w in p1.warnings), p1)
    p4 = design(req_for("M4"), ctx_for("M4"))
    chk("M4: ADGROUP + cảnh báo ±40% (3,04 tr → kẹp 3,02 tr; B 144 nghìn < 442,5 nghìn)",
        isinstance(p4, TestPlan) and p4.split == "ADGROUP" and near(p4.budget_total, 3_020_000, 1)
        and near(p4.mde_at_end, 0.40, 0.005) and not p4.needs_reconfirm and near(p4.numbers["camp_daily"], 143_810, 10), p4)
    p3 = design(req_for("M3"), ctx_for("M3"))
    chk("M3: CAMP (A cần 21,7 ngày chấm > 21; B 49 nghìn ≥ 45 nghìn), ±20%",
        isinstance(p3, TestPlan) and p3.split == "CAMP" and near(p3.budget_total, 1_029_300, 100)
        and near(p3.budget_daily, 49_014, 5) and near(p3.mde_at_end, 0.20, 0.003)
        and near(p3.numbers["adgroup_days_to_n"], 21.66, 0.01), p3)
    p5 = design(req_for("M5"), ctx_for("M5"))
    chk("M5: ADGROUP + needs_reconfirm (5,71 tr → kẹp 1,28 tr; ≈ 17 chuyển đổi chấm, ±123%)",
        isinstance(p5, TestPlan) and p5.split == "ADGROUP" and p5.needs_reconfirm and near(p5.budget_total, 1_280_000, 1)
        and near(p5.numbers["budget_need"], 5_709_042, 10) and near(p5.mde_at_end, 1.23, 0.01), p5)
    p25 = design(req_for("M2", share_pct=25), ctx_for("M2"))
    chk("xin 25% → needs_tier T3 (máy không mở), phiếu tính ở 20%",
        isinstance(p25, TestPlan) and p25.needs_tier == "T3" and near(p25.budget_total, 10_460_000, 1000))
    p15 = design(req_for("M2", share_pct=15), ctx_for("M2"))
    chk("xin 15% → trần 15%, không needs_tier", isinstance(p15, TestPlan) and p15.needs_tier is None
        and near(p15.budget_total, 7_845_000, 1000))
    nm = design(req_for("M2", media=["img1"]), ctx_for("M2"))
    chk("không đủ media (chỉ 1 ảnh) → Refusal cần media", isinstance(nm, Refusal) and nm.code == "NEEDS_MEDIA"
        and "≥ 1 ảnh + ≥ 1 video" in nm.reason_vi, nm)
    nm2 = design(req_for("M2", media=["lạ", "img1"]), ctx_for("M2", available_media={"videos": ["v-cu"]}))
    chk("media có sẵn cùng chủ đề bù đủ → mở; media lạ bị bỏ kèm cảnh báo",
        isinstance(nm2, TestPlan) and nm2.content["media"] == {"images": ["img1"], "videos": ["v-cu"]}
        and any("lạ" in w for w in nm2.warnings))
    ss = design(req_for("M2", media=[], network_scope="search_play"), ctx_for("M2"))
    chk("'chỉ search' không media → mở, chấm so CPI Search camp cha",
        isinstance(ss, TestPlan) and ss.criteria["score_vs"] == "parent_search_cpi"
        and ss.content["network_scope"] == "search_play")
    rc = design(req_for("M1", split_pref="CAMP"), ctx_for("M1"))
    chk("người chỉ định CAMP dưới 50 × tCPA → Refusal kèm phương án ADGROUP ±X% + tháng sau",
        isinstance(rc, Refusal) and rc.code == "CAMP_BELOW_MIN" and len(rc.options) == 2 and "±38" in rc.options[0], rc)
    pa = design(req_for("M2", split_pref="ADGROUP"), ctx_for("M2"))
    chk("người chỉ định ADGROUP → theo người", isinstance(pa, TestPlan) and pa.split == "ADGROUP")
    ng = design(req_for("M2", terms={}), ctx_for("M2"))
    chk("không có thuật ngữ → Refusal NO_TERMS", isinstance(ng, Refusal) and ng.code == "NO_TERMS")
    nb = design(req_for("M2"), ctx_for("M2", envelope_remaining=0))
    chk("phong bì hết → Refusal NO_BUDGET", isinstance(nb, Refusal) and nb.code == "NO_BUDGET")
    cap = design(req_for("M2"), ctx_for("M2", parent_camp_daily_budget=460_000))
    chk("ngân sách ngày camp test ≤ ngân sách camp nguồn (writer từ chối clone lớn hơn nguồn)",
        isinstance(cap, TestPlan) and cap.split == "CAMP" and cap.budget_daily == 460_000
        and near(cap.budget_total, 460_000 * 21, 1), cap)
    cap2 = design(req_for("M2"), ctx_for("M2", parent_camp_daily_budget=300_000))
    chk("camp nguồn nhỏ hơn 50 × tCPA → không CAMP (ad group)", isinstance(cap2, TestPlan) and cap2.split == "ADGROUP")
    tk = ticket_vi(p2, currency="VND")
    chk("phiếu tiếng Việt: câu đầu nói cách tách, tiền, ngày tự dừng; có tiêu chí + App asset experiment",
        tk[0].startswith("Máy hiểu: test chủ đề") and "498.095" in tk[0] and "03/12" in tk[0]
        and any("Thắng nếu" in x for x in tk) and any("App asset experiment" in x for x in tk), tk[:2])
    d = plan_to_dict(p2)
    chk("plan_to_dict ↔ plan_from_dict giữ băm", plan_sha256(plan_from_dict(d)) == plan_sha256(p2)
        and len(plan_sha256(p2)) == 64)
    chk("TEST_PLAN: băm khớp nội dung", validate_record("TEST_PLAN", {"test_id": tid, "plan": d, "plan_sha256":
                                                                      plan_sha256(p2), "confirm_expires_at": "x"}) == []
        and validate_record("TEST_PLAN", {"test_id": tid, "plan": d, "plan_sha256": "0" * 64,
                                          "confirm_expires_at": "x"}) != [])

    print("5) Thiết kế ASA")
    actx = dict(kpi=0.54, tcpa=None, monthly_budget=1425.0, days_in_month=30, envelope_remaining=10 ** 9,
                parent_conv_per_day=50.0, adgroup_share_hist=None, phi_cell=3.65, phi_floor=1.0, network="ASA",
                today=today, market_lang="ja", blocked_terms=["rivalapp", "siblingapp"], cpp=None)
    areq = dict(product="ZZ", network="ASA", market="M1", theme=None, terms={"*": ["ai kaiwa"]},
                seed_keywords=["ai kaiwa app", "rivalapp ai"], requester="h1", source="email",
                test_id=make_test_id("AS", "ZZ", today, 9001))
    pa1 = design(TestRequest(**areq), DesignContext(**actx))
    chk("ASA M1 (φ 3,65, CPI 0,54 → n 494): CAMP, chỉ Exact, lọc đối thủ, không needs_reconfirm, cảnh báo thiếu CPP",
        isinstance(pa1, TestPlan) and pa1.split == "CAMP" and pa1.n_target == 494 and not pa1.needs_reconfirm
        and pa1.content["keywords_exact"] == ["ai kaiwa app", "ai kaiwa"] and pa1.content["keywords_broad"] == []
        and any("CPP" in w for w in pa1.warnings), pa1)
    pa5 = design(TestRequest(**{**areq, "market": "M5"}),
                 DesignContext(**{**actx, "phi_cell": 7.36, "kpi": 0.38, "monthly_budget": 205.0}))
    chk("ASA M5 (φ 7,36) → needs_reconfirm, ≈ 9 tháng", isinstance(pa5, TestPlan) and pa5.needs_reconfirm
        and pa5.numbers["months_needed"] > 8, pa5.numbers if isinstance(pa5, TestPlan) else pa5)
    pa0 = design(TestRequest(**{**areq, "terms": {}, "seed_keywords": ["rivalapp ai"]}), DesignContext(**actx))
    chk("ASA: lọc hết keyword → Refusal NO_KEYWORDS", isinstance(pa0, Refusal) and pa0.code == "NO_KEYWORDS")
    pa25 = design(TestRequest(**{**areq, "share_pct": 30}), DesignContext(**actx))
    chk("ASA xin 30% → needs_tier OWNER", isinstance(pa25, TestPlan) and pa25.needs_tier == "OWNER")
    chk("config ASA: không camp_min_budget_x_tcpa, có min_daily_x_kpi_cell + asa_exact_only",
        "camp_min_budget_x_tcpa" not in config_for("ASA") and config_for("ASA")["min_daily_x_kpi_cell"] == 10
        and config_for("ASA")["asa_exact_only"] is True)
    chk("config: không nới trần (max_share 0,3 → 0,2; 50 × tCPA không xuống 25; require_media luôn true)",
        config_for("GG", {"max_share_month": 0.3, "camp_min_budget_x_tcpa": 25, "require_media": False})
        == {**DEFAULTS, "max_share_month": 0.20, "camp_min_budget_x_tcpa": 50, "require_media": True})
    chk("mọi khoá testing có chiều siết", set(DEFAULTS) | set(ASA_DEFAULTS) <= set(TIGHTEN), set(DEFAULTS) - set(TIGHTEN))

    print("6) Chấm — bảng D.9 (KPI theo ô, m 1,20, không có chất lượng)")
    tid_b = make_test_id("GA", "ZZ", today, 9002)

    def plan_ag(kpi: float, phi: float, n_target: int = 300, split: str = "ADGROUP") -> TestPlan:
        base = design(req_for("M2", test_id=tid_b), ctx_for("M2"))
        assert isinstance(base, TestPlan)
        base.criteria = {**base.criteria, "kpi": kpi}
        base.phi, base.n_target, base.split = phi, n_target, split
        return base

    rows = (("M1", 891_281, 575, 1_900, 3.0, "WIN_UNMEASURED"), ("M2a", 2_836_943, 371, 10_000, 6.2, "WIN_UNMEASURED"),
            ("M2b", 767_494, 87, 10_000, 6.2, "INCONCLUSIVE"), ("M3", 3_546_025, 4116, 940, 5.4, "WIN_UNMEASURED"),
            ("M4", 2_013_194, 255, 11_500, 1.3, "WIN_UNMEASURED"), ("M5", 706_483, 53, 11_747, 2.4, "INCONCLUSIVE"))
    for name, spend, n, kpi, phi, want in rows:
        pl = plan_ag(kpi, phi, n_target=min(n, 300))
        ob = TestObs(days_run=24, days_scored=14, matured_scored_days=14, spend=spend, conversions=n, cpi=spend / n,
                     quality="MISSING", spend_share=0.10, equal_share=0.125)
        v = judge(ob, pl)
        chk(f"judge {name} → {want}", v.verdict == want, (v.verdict, v.reasons))
    v3 = judge(TestObs(days_run=24, days_scored=14, conversions=4116, cpi=862, quality="MISSING", spend_share=0.1,
                       equal_share=0.125, human_edited=True), plan_ag(940, 5.4))
    chk("M3 người đã tạm dừng: vẫn chấm, cờ human_edited", v3.verdict == "WIN_UNMEASURED" and v3.flags["human_edited"])
    vg = judge(TestObs(days_run=24, days_scored=14, conversions=575, cpi=1550, quality="GREEN", spend_share=0.1,
                       equal_share=0.125), plan_ag(1900, 3.0))
    chk("chất lượng XANH + volume + ADGROUP (không đo ăn chéo) → WIN", vg.verdict == "WIN", vg.reasons)
    va = judge(TestObs(days_run=24, days_scored=14, conversions=575, cpi=1550, quality="AMBER", spend_share=0.1,
                       equal_share=0.125), plan_ag(1900, 3.0))
    chk("chất lượng VÀNG → chưa kết luận", va.verdict == "INCONCLUSIVE")
    vr = judge(TestObs(days_run=24, days_scored=14, conversions=575, cpi=1550, quality="RED", spend_share=0.1,
                       equal_share=0.125), plan_ag(1900, 3.0))
    chk("chất lượng ĐỎ → LOSE", vr.verdict == "LOSE")
    vl = judge(TestObs(days_run=24, days_scored=14, conversions=400, cpi=3000, quality="MISSING", spend_share=0.1,
                       equal_share=0.125), plan_ag(1900, 3.0))
    chk("cận dưới > 1,2 × KPI → LOSE", vl.verdict == "LOSE", vl.reasons)
    pc = plan_ag(10_000, 6.2, n_target=697, split="CAMP")
    lv = judge(TestObs(days_run=24, days_scored=7, conversions=200, cpi=8000, quality="MISSING", volume_ratio=0.40,
                       budget_constrained=False, cell_installs_pre=1000, cell_installs_post=1200), pc)
    chk("LOSE_VOLUME (CAMP): M2 chi 40% kế hoạch 7 ngày chấm, không D01", lv.verdict == "LOSE_VOLUME", lv.reasons)
    lvb = judge(TestObs(days_run=24, days_scored=7, conversions=200, cpi=8000, quality="MISSING", volume_ratio=0.40,
                        budget_constrained=True, cell_installs_pre=1000, cell_installs_post=1200), pc)
    chk("biến thể D01 → INCONCLUSIVE + budget_limited (kéo dài một lần do engine)",
        lvb.verdict == "INCONCLUSIVE" and lvb.flags["budget_limited"], (lvb.verdict, lvb.flags))
    lva = judge(TestObs(days_run=24, days_scored=14, conversions=575, cpi=1550, quality="MISSING", spend_share=0.023,
                        equal_share=0.10), plan_ag(1900, 3.0))
    chk("LOSE_VOLUME (ADGROUP): M1 tỉ trọng 2,3% < 0,5 × 10%", lva.verdict == "LOSE_VOLUME" and lva.flags["low_share"],
        lva.reasons)
    cn = judge(TestObs(days_run=24, days_scored=14, conversions=300, cpi=800, quality="GREEN", volume_ratio=0.9,
                       cell_installs_pre=10_000, cell_installs_post=9_950, parent_budget_cut_daily=7_000,
                       parent_cpi_pre=700, spend_scored=240_000), plan_ag(940, 5.4, n_target=300, split="CAMP"))
    chk("CANNIBAL: M3 test 300 install, ô tăng 90 (sau cộng trả 140) < 150 → cờ cannibal, trần WIN_UNMEASURED",
        cn.verdict == "WIN_UNMEASURED" and cn.flags["cannibal"] and near(cn.numbers["cell_incr"], 90, 0.01), cn)
    nc = judge(TestObs(days_run=24, days_scored=14, conversions=300, cpi=800, quality="GREEN", volume_ratio=0.9,
                       cell_installs_pre=10_000, cell_installs_post=10_200, parent_budget_cut_daily=0,
                       spend_scored=240_000), plan_ag(940, 5.4, n_target=300, split="CAMP"))
    chk("CAMP không ăn chéo + XANH → WIN", nc.verdict == "WIN" and not nc.flags["cannibal"], (nc.verdict, nc.reasons))
    nu = judge(TestObs(days_run=24, days_scored=14, conversions=300, cpi=800, quality="GREEN", volume_ratio=0.9),
               plan_ag(940, 5.4, n_target=300, split="CAMP"))
    chk("CAMP thiếu số ăn chéo → trần WIN_UNMEASURED (không thắng khi thiếu số)",
        nu.verdict == "WIN_UNMEASURED" and nu.flags["cannibal_unmeasured"])
    vu = judge(TestObs(days_run=24, days_scored=14, conversions=300, cpi=800, quality="GREEN"),
               plan_ag(940, 5.4, n_target=300, split="CAMP"))
    chk("CAMP thiếu tỉ lệ chi kế hoạch → không thắng", vu.verdict == "INCONCLUSIVE" and vu.flags["volume_unmeasured"])
    ps = plan_ag(1900, 3.0)
    ps.criteria = {**ps.criteria, "score_vs": "parent_search_cpi"}
    vs1 = judge(TestObs(days_run=24, days_scored=14, conversions=575, cpi=1550, quality="MISSING", spend_share=0.1,
                        equal_share=0.125, parent_search_cpi=1200), ps)
    vs2 = judge(TestObs(days_run=24, days_scored=14, conversions=575, cpi=1550, quality="MISSING", spend_share=0.1,
                        equal_share=0.125), ps)
    chk("'chỉ search': chấm so CPI Search camp cha; thiếu mốc → chưa kết luận",
        vs1.verdict in ("LOSE", "INCONCLUSIVE") and vs1.numbers["kpi"] == 1200 and vs2.verdict == "INCONCLUSIVE")
    z0 = judge(TestObs(days_run=24, days_scored=14, conversions=0, spend=88_000, quality="MISSING"), plan_ag(1900, 3.0))
    z1 = judge(TestObs(days_run=24, days_scored=14, conversions=0, spend=87_000, quality="MISSING"), plan_ag(1900, 3.0))
    chk("0 chuyển đổi + chi ≥ 10 × tCPA → LOSE; dưới mức đó → chưa kết luận",
        z0.verdict == "LOSE" and z1.verdict == "INCONCLUSIVE", (z0.reasons, z1.reasons))

    print("7) Phanh giữa kỳ")
    pi = plan_ag(1900, 3.0)
    chk("PAUSE_ZERO chỉ khi chi ≥ 10 × tCPA (tCPA 8.800 của fixture M2)",
        interim(TestObs(days_run=3, spend=88_000, conversions=0), pi) == "PAUSE_ZERO"
        and interim(TestObs(days_run=3, spend=87_999, conversions=0), pi) == "KEEP")
    bad_obs = dict(spend=100_000, conversions=60, cpi=6_000, quality="MISSING")
    chk("thua sớm không bắn trước ngày 8", interim(TestObs(days_run=7, matured_scored_days=7, **bad_obs), pi) == "KEEP")
    chk("thua sớm không bắn khi < 7 ngày chín", interim(TestObs(days_run=15, matured_scored_days=6, **bad_obs), pi) == "KEEP")
    chk("thua sớm: ngày 15, 7 ngày chín, cận dưới > 1,5 × KPI → PAUSE_EARLY_LOSE",
        interim(TestObs(days_run=15, matured_scored_days=7, **bad_obs), pi) == "PAUSE_EARLY_LOSE")
    chk("chất lượng ĐỎ → PAUSE_RED", interim(TestObs(days_run=10, quality="RED", conversions=5, spend=1), pi) == "PAUSE_RED")
    pib = plan_ag(1900, 3.0)
    pib.budget_total = 1_000_000
    chk("ADGROUP: chi dự phóng chạm ngân sách test → PAUSE_BUDGET",
        interim(TestObs(days_run=10, spend=900_000, spend_projected=1_010_000, conversions=500, cpi=1800), pib)
        == "PAUSE_BUDGET")
    lag = int(pib.criteria.get("data_lag_days", 3))
    chk("testing F1: ADGROUP đã tạm dừng vì ngân sách (chi đã đo ≥ ngân sách, không bao giờ giảm) — quá hạn + trễ số → "
        "JUDGE_NOW (được chấm / đóng, không giữ suất test mãi)",
        interim(TestObs(days_run=int(pib.days_planned) + lag, spend=1_020_000, conversions=500, cpi=1800), pib)
        == "JUDGE_NOW"
        and interim(TestObs(days_run=200, spend=1_020_000, conversions=500, cpi=1800), pib) == "JUDGE_NOW"
        and interim(TestObs(days_run=int(pib.days_planned) + lag - 1, spend=1_020_000, conversions=500, cpi=1800), pib)
        == "PAUSE_BUDGET")
    pcb = design(req_for("M2"), ctx_for("M2"))
    assert isinstance(pcb, TestPlan)
    chk("CAMP: ô cha REPAIR → CUT_HALF_CORE",
        interim(TestObs(days_run=10, conversions=50, cpi=9000, spend=400_000, cell_mode="REPAIR"), pcb) == "CUT_HALF_CORE")
    chk("CAMP: CPI7 cha > 1,15 × KPI và tăng → CUT_HALF_CORE",
        interim(TestObs(days_run=10, conversions=50, cpi=9000, spend=400_000, parent_cpi7=12_000,
                        parent_cpi7_pre=10_500), pcb) == "CUT_HALF_CORE")
    chk("CAMP: cờ ăn chéo giữa kỳ (sau học, ≥ 7 ngày chấm) → CUT_HALF_CORE",
        interim(TestObs(days_run=15, days_scored=8, conversions=300, cpi=9000, spend=400_000, cell_installs_pre=5000,
                        cell_installs_post=5050), pcb) == "CUT_HALF_CORE")
    chk("hết hạn + trễ số → JUDGE_NOW", interim(TestObs(days_run=24, conversions=600, cpi=9000, spend=1), pcb) == "JUDGE_NOW"
        and interim(TestObs(days_run=23, conversions=600, cpi=9000, spend=1), pcb) == "KEEP")
    chk("năm loại phanh khai đủ", set(BRAKES) == {"PAUSE_ZERO", "PAUSE_EARLY_LOSE", "PAUSE_RED", "PAUSE_BUDGET",
                                                 "CUT_HALF_CORE"})

    print("8) test_state từ sổ")
    L = [{"event": "TEST_REQUEST", "detail": {"test_id": tid}}, {"event": "TEST_PLAN", "detail": {"test_id": tid}},
         {"event": "TEST_CONFIRM", "detail": {"test_id": tid}}, {"event": "TEST_OPEN", "detail": {"test_id": tid}},
         {"event": "TEST_CHECK", "detail": {"test_id": tid}}, {"event": "TEST_CHECK", "detail": {"test_id": tid}},
         {"event": "TEST_CONFIRM", "detail": {"test_id": tid}},                    # đi lùi → bỏ qua
         {"event": "TEST_CHECK", "detail": {"test_id": "GA-ZZ-20261111-9002"}}]
    chk("dựng trạng thái: RUNNING (dòng đi lùi bị bỏ, test khác không lẫn)", test_state(L, tid) == "RUNNING",
        test_state(L, tid))
    chk("ASA (trường phẳng) + TEST_ABORT → ABORTED",
        test_state([{"event": "TEST_REQUEST", "test_id": tid}, {"event": "TEST_ABORT", "test_id": tid}], tid) == "ABORTED")
    exp = (datetime(2026, 11, 12, tzinfo=timezone.utc) + timedelta(hours=72)).isoformat()
    L2 = [{"event": "TEST_REQUEST", "detail": {"test_id": tid}},
          {"event": "TEST_PLAN", "detail": {"test_id": tid, "confirm_expires_at": exp}}]
    chk("phiếu quá hạn xác nhận → EXPIRED", test_state(L2, tid, now=datetime(2026, 11, 16, tzinfo=timezone.utc))
        == "EXPIRED" and test_state(L2, tid, now=datetime(2026, 11, 13, tzinfo=timezone.utc)) == "PLANNED")
    chk("không có dòng → ''", test_state([], tid) == "")

    print("9) Tham số từ câu tự nhiên + commands TEST (cú pháp cứng)")
    TH = [{"name": "ai", "label": "Hội thoại AI", "terms": {"*": ["AI"]}, "case_sensitive": True},
          {"name": "quiz", "label": "Đố vui", "terms": {"*": ["quiz"]}}]
    pt = parse_test_text("test thử nội dung AI ở M2 15% 3 tuần", network="GG", markets=["M1", "M2"], themes=TH)
    chk("câu tự nhiên → M2, chủ đề ai, 15%, 21 ngày", not pt["errors"] and pt["market"] == "M2" and pt["theme"] == "ai"
        and pt["share_pct"] == 15.0 and pt["days"] == 21 and not pt["negated"], pt)
    chk("'Ai cũng học' không là chủ đề AI", parse_test_text("test Ai cũng học ở M2", network="GG", markets=["M2"],
                                                            themes=TH)["theme"] is None)
    pq = parse_test_text("test “AI Kaiwa” ở M1 camp riêng 28 ngày chỉ search", network="GG", markets=["M1"], themes=TH)
    chk("ngoặc cong giữ nguyên văn + camp riêng + chỉ search", pq["terms"] == {"*": ["AI Kaiwa"]}
        and pq["split_pref"] == "CAMP" and pq["days"] == 28 and pq["network_scope"] == "search_play" and not pq["errors"], pq)
    chk("thiếu thị trường → lỗi hỏi lại", parse_test_text("test nội dung AI", network="GG", markets=["M1"],
                                                          themes=TH)["errors"] != [])
    chk("hai thị trường → lỗi", parse_test_text("test AI ở M1 và M2", network="GG", markets=["M1", "M2"],
                                                themes=TH)["errors"] != [])
    chk("'đừng test' → phủ định", parse_test_text("đừng test AI ở M1 nhé", network="GG", markets=["M1"],
                                                  themes=TH)["negated"])
    chk("ASA + chủ đề chưa khai → lỗi cần kw", parse_test_text('test "kaiwa" ở M1', network="ASA", markets=["M1"],
                                                               themes=TH)["errors"] != [])
    rq = request_from_params(pt, product="ZZ", requester="h1", source="nl", raw_quote="x", test_id=tid)
    chk("request_from_params → TestRequest", rq.market == "M2" and rq.theme == "ai" and rq.network == "GG")
    K = {"ZZ", "YY"}

    def one(line: str) -> Any:
        r = C.parse_commands(line, known_codes=K)
        return r[0] if len(r) == 1 else (None if not r else r)
    c1 = one('TEST ZZ GG M1 "AI" 15% 21 ngày ADGROUP chữ: "AI Kaiwa", “Ai cũng học” media: 123, 456')
    chk("TEST đủ tham số", c1 is not None and c1.verb == "TEST" and c1.network == "GG" and c1.params["market"] == "M1"
        and c1.params["theme_quoted"] == "AI" and c1.params["share_pct"] == 15.0 and c1.params["days"] == 21
        and c1.params["split_pref"] == "ADGROUP" and c1.params["terms"] == {"*": ["AI", "AI Kaiwa", "Ai cũng học"]}
        and c1.params["media"] == ["123", "456"] and c1.params["errors"] == [], getattr(c1, "params", c1))
    r1 = resolve_quoted_theme(c1.params, TH) if c1 is not None else {}
    chk("testing F7: \"AI\" (cú pháp cứng) trùng nhãn chủ đề đã khai → theme = ai, giữ `chữ:` người đưa, bỏ chuỗi ngoặc",
        r1.get("theme") == "ai" and r1.get("theme_quoted") is None
        and r1.get("terms") == {"*": ["AI Kaiwa", "Ai cũng học"]}, r1)
    r1b = resolve_quoted_theme(one('TEST ZZ GG M1 "Quiz Pro" 21 ngày').params, TH)
    chk("testing F7: chuỗi ngoặc chưa khai → giữ nguyên (thuật ngữ nguyên văn)",
        r1b.get("theme") is None and r1b.get("theme_quoted") == "Quiz Pro" and r1b.get("terms") == {"*": ["Quiz Pro"]},
        r1b)
    c2 = one('TEST ZZ M1 "AI"')
    chk("TEST thiếu network → lỗi hỏi lại", c2 is not None and c2.verb == "TEST" and c2.params["errors"]
        and "network" in c2.params["errors"][0], getattr(c2, "params", c2))
    c3 = one('Test zz asa M3 ai kw: "ai kaiwa", "ai 会話" chỉ search')
    chk("TEST ASA tên chủ đề + kw (ngoặc thẳng) + chỉ search", c3 is not None and c3.params["theme"] == "ai"
        and c3.params["seed_keywords"] == ["ai kaiwa", "ai 会話"] and c3.params["network"] == "ASA"
        and c3.params["network_scope"] == "search_play" and not c3.params["errors"], getattr(c3, "params", c3))
    # testing F7 (vòng chốt, đổi kỳ vọng): lõi không xét luật "ASA cần kw:" lúc đọc dòng (không biết chủ đề đã khai) —
    # engine ASA xét sau resolve_quoted_theme
    a1 = one('TEST ZZ ASA M1 "AI" 15%')
    ra1 = resolve_quoted_theme(a1.params, TH) if a1 is not None else {}
    chk("testing F7: TEST ASA \"<nhãn chủ đề đã khai>\" → đọc dòng không lỗi; resolve_quoted_theme → theme = ai",
        a1 is not None and a1.params["errors"] == [] and ra1.get("theme") == "ai" and not ra1.get("theme_quoted"),
        getattr(a1, "params", a1))
    a2 = resolve_quoted_theme(one('TEST ZZ ASA M1 "kaiwa"').params, TH)
    chk("TEST ASA chủ đề trong ngoặc CHƯA khai, thiếu kw → sau resolve vẫn không có theme / kw (engine ASA từ chối)",
        a2.get("theme") is None and not a2.get("seed_keywords"), a2)
    chk("mã sản phẩm lạ → bỏ", one('TEST QQ GG M1 "AI"') is None and one("test thử nội dung AI ở M2") is None)
    chk("chữ lạ cuối dòng → lỗi hỏi lại (không đoán)", one('TEST ZZ GG M1 "AI" nhé').params["errors"] != [])
    chk("ngoặc không đóng → lỗi", one('TEST ZZ GG M1 "AI').params["errors"] != [])
    chk("DUYET <mã test> <mã> đọc được", (one("DUYET GA-ZZ-20261111-9001 ABCDEFGHJK") or C.Command("", [], "")).args
        == ["GA-ZZ-20261111-9001", "ABCDEFGHJK"])
    h1 = one("HOAN GA-ZZ-20261111-9001 ABCDEFGHJK")
    chk("HOAN <mã test> <mã> đọc được; HOAN mã thường vẫn không phải lệnh lõi",
        h1 is not None and h1.verb == "HOAN" and one("HOAN GA-ZZ-20261111-01 ABCDEFGHJK") is None)
    pp = C.parse_commands('TEST ZZ GG M1 "AI"', known_codes=K)[0].params
    rq2 = request_from_params(pp, product="ZZ", requester="h1", source="email", test_id=tid)
    chk("commands TEST → TestRequest (thuật ngữ nguyên văn)", rq2.terms == {"*": ["AI"]} and rq2.theme is None)
    try:
        from autopilot_core import nl_intent as NLI
        chk("định dạng số trùng nl_intent._fmt_num", all(_fmt(x) == NLI._fmt_num(x) for x in (1234567.0, 55.5, 0.25)))
    except Exception as e:  # noqa: BLE001
        chk("nạp nl_intent để đối chiếu định dạng số", False, e)

    print(f"testing selftest: {ok}/{ok + bad} ĐẠT" if not bad else f"testing selftest: {ok}/{ok + bad} — ĐỎ")
    return 0 if not bad else 1


def main(argv: Optional[list[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Lõi test key content (UAC + ASA Autopilot)")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
