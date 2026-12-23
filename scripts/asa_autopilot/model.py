"""model — HỢP ĐỒNG DỮ LIỆU của ASA Autopilot (mọi module đọc theo file này; sửa = sửa hợp đồng).

Bộ máy tự vận hành Apple Search Ads, TOÀN QUYỀN trong trần cứng (chủ sở hữu chốt 06/11/2026 — docs/asa-autopilot.md):
máy tự đọc số → quyết → ghi → theo dõi → tự hoàn; người chỉ theo dõi CPI / Install / Spend.
Plan: docs/asa-autopilot.md. Luật cho người sửa code: .claude/rules/asa-autopilot.md.

BẤT BIẾN (mọi module):
1. Product-agnostic: không mã sản phẩm, adamId, orgId, thị trường, KPI, tên người trong code. Định danh qua
   `registry` (scripts/registry.py), đường dẫn qua `product` (scripts/product.py), số riêng sản phẩm từ control file.
   Thiếu khai báo → raise ConfigError, KHÔNG lùi về sản phẩm khác.
2. Số và lệnh ghi do Python tất định sinh; chữ LLM không bao giờ thành tham số ghi.
3. Đọc lỗi = từ chối (guard thiếu dữ liệu → BLOCK). Tiền: USD, float làm tròn 0,01 về phía an toàn.
4. Không import gì từ scripts/uac_autopilot. Thư mục core/ không import gì riêng ASA (sẽ dời sang
   scripts/autopilot_core/).
5. Thời gian: `datetime` luôn có tzinfo UTC trong mã; ngày dữ liệu (`date`) theo múi giờ org khai trong policy.
6. SPEC v3 (chủ sở hữu chốt 11/11/2026): máy được TẠO và TẠM DỪNG / BẬT LẠI camp, ad group, ad, keyword, negative; KHÔNG BAO
   GIỜ xoá (muốn "gỡ" thì tạm dừng, giữ lịch sử). Không có Op / Field / trạng thái nào cho việc xoá trong hợp đồng này.

Thuật ngữ: CPI = spend ÷ installs; yield = installs ÷ impressions; CPT = spend ÷ taps. Không dùng tap→install
làm căn cứ quyết định (view-through làm nó > 100%).
"""
from __future__ import annotations

import enum
import re
from dataclasses import dataclass, field, asdict
from datetime import date, datetime
from typing import Any, Optional

# ----------------------------------------------------------------------------------------------- hằng số tên
NETWORK = "asa"
POLICY_FILE = "asa_autopilot.json"                     # config/<POLICY_FILE>
CONTROL_FILE = "asa_autopilot_control.json"            # products/<MÃ>/product-info/ua-campaign-specs/
CONTROL_SUBDIR = "ua-campaign-specs"
AUDIT_SUBDIR = "asa-autopilot"                         # products/<MÃ>/Audited/asa-autopilot/ · Portfolio/Audited/asa-autopilot/
LEDGER_SUBDIR = "ledger"                               # .../asa-autopilot/ledger/<YYYY-MM>.jsonl (gitignore)
WRITER_LOG_SUBDIR = "writer_log"                       # .../asa-autopilot/writer_log/<YYYY-MM>.jsonl (gitignore)
EVIDENCE_SUBDIR = "evidence"                           # header thư thô, payload (gitignore, đi cùng ledger)
SECRETS_SUBDIR = (".secrets", "asa-autopilot")          # khoá HMAC của MÁY (tự sinh khi install); Claude KHÔNG đọc
SECRET_KEY_NAMES = ("ledger", "approval", "permit", "account")   # <name>-hmac.key (hex)
WRITE_CREDENTIALS_FILE = "asa-write-credentials.json"  # trong SECRETS_SUBDIR — chìa API Read & Write của bot (mặc định)
WRITE_CREDENTIALS_ORG_FILE = "asa-write-credentials-{org}.json"  # trong SECRETS_SUBDIR — chìa ghi RIÊNG một org Apple
                                                       # Ads (orgId từ registry); có thì THẮNG file mặc định
APPROVERS_FILE = "approvers.json"                      # trong SECRETS_SUBDIR — handle → email (không lên git)
ACTION_PREFIX = "AS"                                   # mã hành động AS-<MÃ>-<YYYYMMDD>-<nn>
SUBJECT_TAG = "ASA"                                    # [ASA-DUYET] · [ASA-CANH-BAO] · [ASA-KICH-HOAT]
HOLD_TOKEN = "claude-hold"                             # trong TÊN camp/ad group → máy không đụng
RELEASE_TOKEN = "claude-release"
SNAPSHOT_PREFIX = "asa_settings_"                      # Raw Data/UA/Paid Ads/ASA/asa_settings_<MÃ>_<YYYY-MM-DD>.csv
PRODUCT_PAGES_PREFIX = "asa_product_pages_"                # Raw Data/UA/Paid Ads/ASA/asa_product_pages_<MÃ>_<YYYY-MM-DD>.csv

# ----------------------------------------------------------------------------------------------- enum


class Mode(str, enum.Enum):
    OFF = "OFF"          # DUNG / kill: không làm gì ngoài báo cáo
    SHADOW = "SHADOW"    # chưa kích hoạt (hoặc 4 mã băm đổi): lập kế hoạch + báo cáo, KHÔNG ghi
    LIVE = "LIVE"        # đã KICHHOAT: ghi thật trong trần


class Slot(str, enum.Enum):
    MAIN = "MAIN"            # 10:05 — trọn vòng (giờ thật: autopilot_core/schedule.py)
    POLL = "POLL"            # 10:40–17:40, 30 phút/lần — đọc thư (DUYET/DUNG/…) rồi chạy việc đã duyệt
    AFTERNOON = "AFTERNOON"  # 14:55 — nhịp chi + phanh (KHÔNG kéo/chấm chất lượng)
    EVENING = "EVENING"      # 18:05 — nhịp chi + phanh
    QUALITY_WEEKLY = "QUALITY_WEEKLY"  # job tuần (policy.quality.schedule, hiện T5 13:35) — kéo productPerf +
                                       # chấm chất lượng tuần cohort; không lập kế hoạch, không ghi Apple


DAILY_SLOTS = (Slot.MAIN, Slot.POLL, Slot.AFTERNOON, Slot.EVENING)


class EntityKind(str, enum.Enum):
    CAMPAIGN = "CAMPAIGN"
    ADGROUP = "ADGROUP"
    KEYWORD = "KEYWORD"
    NEGATIVE = "NEGATIVE"    # negative exact (cấp ad group hoặc camp)
    AD = "AD"                # ad variation gắn Custom Product Page có sẵn


class Field(str, enum.Enum):
    BID = "bid"                      # KEYWORD.bidAmount (USD)
    DEFAULT_BID = "default_bid"      # ADGROUP.defaultBidAmount (USD)
    CPA_GOAL = "cpa_goal"            # ADGROUP.cpaGoal (USD) — None = không dùng
    DAILY_BUDGET = "daily_budget"    # CAMPAIGN.dailyBudgetAmount (USD)
    STATUS = "status"                # CAMPAIGN/ADGROUP/KEYWORD/AD: "ENABLED"|"PAUSED" (keyword: "ACTIVE"|"PAUSED" ở API → chuẩn hoá ENABLED/PAUSED)
    SEARCH_MATCH = "search_match"    # ADGROUP.automatedKeywordsOptIn (bool)
    EXISTENCE = "existence"          # chỉ dùng với Op.CREATE: before=None, after=payload tóm tắt
    END_TIME = "end_time"            # CAMPAIGN.endTime (ISO) — hạn phía nền tảng của camp test / chuyên đề (SPEC v3 I18):
                                     # gia hạn = chiều TĂNG (writer kiểm trần test), rút ngắn = chiều GIẢM


MONEY_FIELDS = frozenset({Field.BID, Field.DEFAULT_BID, Field.CPA_GOAL, Field.DAILY_BUDGET})


class Op(str, enum.Enum):
    SET = "SET"          # đổi đúng một trường của một thực thể có sẵn
    CREATE = "CREATE"    # tạo thực thể mới (camp/ad group luôn PAUSED; keyword/negative/ad theo payload)


class Direction(str, enum.Enum):
    """Chiều CHI TIÊU của hành động (không phải chiều con số)."""
    UP = "UP"        # có thể làm tăng chi (tăng bid/ngân sách/CPA goal, enable, tạo keyword/camp, tắt negative…)
    DOWN = "DOWN"    # chỉ làm giảm chi (hạ bid, pause, negative, giảm ngân sách…)
    NONE = "NONE"    # trung tính (gắn CPP có sẵn, đổi Search Match khi không đổi chi…) — guard xử như UP nếu nghi ngờ


class CampaignType(str, enum.Enum):
    BRAND = "BRAND"
    GENERIC = "GENERIC"          # Category / Search / chủ đề (kỳ thi…) — mọi nhãn không phải các loại kia. Giữ tên enum
                                 # GENERIC để không vỡ ô đã ghi trong sổ; nhãn hiển thị = "Category" (CTYPE_LABEL)
    COMPETITOR = "COMPETITOR"
    ADVANTAGE = "ADVANTAGE"      # SPEC v3 §C.3: keyword lợi thế (product_core.protected_keywords + seeds) — kế thừa mọi
                                 # bảo vệ keyword cốt lõi (không tạm dừng, không negative, có sàn bid)
    DISCOVERY = "DISCOVERY"
    UNKNOWN = "UNKNOWN"          # chưa khai và không suy được (tên / cấu trúc) → máy không đụng: không tăng, không giảm,
                                 # không dừng, không đổi khung (policy._Planner.unclassified + G07); chỉ luật hoàn lệnh cũ
                                 # của máy và lệnh người được qua (chủ sở hữu chốt 11/11/2026)


# Nhãn hiển thị cho người đọc (báo cáo / thư). GENERIC hiển thị là "Category" (SPEC v3 §C.3).
CTYPE_LABEL = {"BRAND": "Brand", "GENERIC": "Category", "COMPETITOR": "Competitor", "ADVANTAGE": "Advantage",
               "DISCOVERY": "Discovery", "UNKNOWN": "Chưa phân loại"}
# Tập loại người KHAI trong control v2 (`campaigns[].type`, `ad_groups[].type_override`, khuôn `template_*`) → enum.
# CATEGORY ánh xạ vào GENERIC; UNKNOWN không khai được (nghĩa của nó là "chưa khai").
DECLARED_CTYPE = {"BRAND": CampaignType.BRAND, "COMPETITOR": CampaignType.COMPETITOR,
                  "CATEGORY": CampaignType.GENERIC, "ADVANTAGE": CampaignType.ADVANTAGE,
                  "DISCOVERY": CampaignType.DISCOVERY}
# Tên khai ngược lại theo enum (GENERIC → CATEGORY) — token loại trong tên camp máy tạo (MACHINE_CAMPAIGN_NAME_RE)
CTYPE_DECLARED_NAME = {v.value: k for k, v in DECLARED_CTYPE.items()}


class CtypeSource(str, enum.Enum):
    """Nguồn của loại camp (facts.resolve_ctype + facts._classify_camps) — thứ tự ưu tiên: khai báo → người sửa theo id
    → máy tạo → tên → cấu trúc → không (SPEC v3 §C.3 + bản vá 11/11/2026)."""
    DECLARED = "declared"    # control `campaigns[].type`
    CONTROL = "control"      # control `campaign_types` {campaign_id: loại} — người sửa loại theo id (cũng là khai báo)
    CREATED = "created"      # camp máy tạo: loại lấy từ dòng STRUCT_CREATED trên sổ (ô `<MKT>|<TYPE>`)
    NAME = "name"            # nhãn loai_campaign / cụm trong tên (config/paid_ads_engines.json) / cột ctype snapshot —
                             # báo cáo đánh dấu
    STRUCTURE = "structure"  # suy từ CẤU TRÚC snapshot có ngày (facts.infer_ctype_structural; policy
                             # classification.structural) — preflight in căn cứ để người soát
    NONE = "none"            # không suy được → UNKNOWN (máy không đụng)


class ActionClass(str, enum.Enum):
    AUTO = "AUTO"                      # máy tự chạy ngay (trong trần + trong mức tự vượt)
    NEEDS_APPROVAL = "NEEDS_APPROVAL"  # chỉ một loại: đẩy spend tháng dự phóng lên (auto_ceiling; hard_ceiling]
    FORBIDDEN = "FORBIDDEN"            # CẤM — chỉ ghi vào báo cáo


class ApprovalTier(str, enum.Enum):
    NONE = "NONE"
    LEADER = "LEADER"    # tới policy.budget.leader_ceiling_pct (mặc định 135%)
    OWNER = "OWNER"      # tới hard ceiling 150% — handle khai ở control.approvers.owner


class ActionState(str, enum.Enum):
    PROPOSED = "PROPOSED"
    SHADOW_ONLY = "SHADOW_ONLY"             # Mode SHADOW: chỉ báo cáo
    FORBIDDEN = "FORBIDDEN"
    BLOCKED = "BLOCKED"                     # guard chặn lúc lập kế hoạch (vào mục "cân nhắc nhưng không làm")
    DEFERRED = "DEFERRED"                   # guard DEFER (ngoài khung giờ…) — lượt sau xét lại
    PENDING_APPROVAL = "PENDING_APPROVAL"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    EXPIRED = "EXPIRED"
    STALE = "STALE"                         # kế hoạch hôm nay không còn sinh đúng việc đã duyệt
    INTENT = "INTENT"                       # đã ghi dòng ý định (WAL)
    EXECUTED = "EXECUTED"                   # writer APPLIED + đọc lại khớp
    ALREADY_APPLIED = "ALREADY_APPLIED"
    ABORTED = "ABORTED"                     # guard live trượt / so-và-đặt lệch
    REFUSED = "REFUSED"                     # writer từ chối (trần cứng / CẤM)
    FAILED = "FAILED"                       # Apple từ chối chắc chắn chưa áp
    UNKNOWN = "UNKNOWN"                     # không biết đã áp chưa → KILL sản phẩm tới khi đối soát
    READBACK_MISMATCH = "READBACK_MISMATCH" # đã gửi, đọc lại lệch → KILL sản phẩm
    VERIFIED = "VERIFIED"                   # watch phán GIỮ
    ROLLED_BACK = "ROLLED_BACK"
    REVERTED_BY_HUMAN = "REVERTED_BY_HUMAN"


APPLIED_STATES = frozenset({ActionState.EXECUTED, ActionState.ALREADY_APPLIED, ActionState.VERIFIED})
TERMINAL_STATES = frozenset({
    ActionState.SHADOW_ONLY, ActionState.FORBIDDEN, ActionState.BLOCKED, ActionState.REJECTED, ActionState.EXPIRED,
    ActionState.STALE, ActionState.ABORTED, ActionState.REFUSED, ActionState.FAILED, ActionState.VERIFIED,
    ActionState.ROLLED_BACK, ActionState.REVERTED_BY_HUMAN,
})


class LedgerEvent(str, enum.Enum):
    RUN_START = "RUN_START"
    RUN_DONE = "RUN_DONE"
    PROPOSED = "PROPOSED"           # mọi hành động lập ra (kể cả BLOCKED/FORBIDDEN/SHADOW_ONLY — state ghi trong dòng)
    NOTIFIED = "NOTIFIED"           # đã gửi email đề xuất scale (msg-id băm)
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    EXPIRED = "EXPIRED"
    STALE = "STALE"
    INTENT = "INTENT"
    EXECUTED = "EXECUTED"
    ALREADY_APPLIED = "ALREADY_APPLIED"
    ABORTED = "ABORTED"
    REFUSED = "REFUSED"
    FAILED = "FAILED"
    UNKNOWN = "UNKNOWN"
    READBACK_MISMATCH = "READBACK_MISMATCH"
    WATCH_RESULT = "WATCH_RESULT"   # phán quyết watch của một action (KEEP/MARGINAL/REVERT)
    ROLLED_BACK = "ROLLED_BACK"     # action cha đã được hoàn bởi action con
    HUMAN_EDIT = "HUMAN_EDIT"       # change history thấy người sửa thực thể (đóng băng)
    MEMORY_UPDATE = "MEMORY_UPDATE" # bộ nhớ học (tham số tự chỉnh trong dải)
    KILL = "KILL"                   # dừng sản phẩm (lý do + nguồn)
    RESUME = "RESUME"
    ACTIVATE = "ACTIVATE"           # KICHHOAT hợp lệ: ghi 4 mã băm
    COMMAND = "COMMAND"             # thư lệnh đã xử lý (verb, handle, kết quả) — không lưu email
    ALERT = "ALERT"
    RECONCILE = "RECONCILE"
    SELFCHECK = "SELFCHECK"         # tự kiểm writer lượt ghi đầu (A6)
    QUALITY_WEEK = "QUALITY_WEEK"   # kết quả chấm chất lượng tuần cohort (trạng thái theo thị trường + số căn cứ)
    # KPI không khả thi (feasible.py, rep_39 §6 P3): người duyệt phương án của thư xem lại KPI (DUYET + mã HMAC)
    KPI_OVERRIDE = "KPI_OVERRIDE"   # phương án (a)/(siết): KPI thị trường mới cho THÁNG đó (≤ 1,3 × KPI control)
    KPI_DECISION = "KPI_DECISION"   # phương án (b) chấp nhận volume / (c) giảm ngân sách tháng (chỉ được giảm)
    # LTV/CAC cấp thị trường (valueguard.py, SPEC v2 §C): một dòng / tuần — tỉ số 28 ngày, mục tiêu, hệ số trần chi k
    VALUE_WEEK = "VALUE_WEEK"
    # Trả lời bằng ngôn ngữ tự nhiên (nlmail.py + autopilot_core.nl_intent, SPEC v2 §D) — chỉ băm + ý đã chuẩn hoá,
    # không lưu chữ thư
    NL_INTENT = "NL_INTENT"                     # một thư đã qua tầng ngôn ngữ tự nhiên (đường, ý, kết quả)
    NL_CONFIRM_PENDING = "NL_CONFIRM_PENDING"   # máy chưa làm, đã xin xác nhận (ý chờ 'đúng' + băm Message-ID thư xin)
    # SPEC v3 — đổi khung + test key content. Trường của các dòng này kiểm bằng lõi chung:
    # STRUCT_CREATED → autopilot_core.structops.validate_struct_record (đủ STRUCT_CREATED_FIELDS, `network` = "ASA",
    # `cell` = CellKey "<MKT>|<TYPE>"); TEST_* → autopilot_core.testing.validate_record (RECORDS). Sổ ASA để trường PHẲNG
    # (không lồng `detail`) — hai hàm lõi đọc được cả hai dạng.
    STRUCT_CREATED = "STRUCT_CREATED"   # một nhóm lệnh tạo đã EXECUTED + đọc lại khớp (executor ghi, gói A3)
    TEST_REQUEST = "TEST_REQUEST"
    TEST_PLAN = "TEST_PLAN"             # phiếu (plan_to_dict) + plan_sha256 + hạn xác nhận
    TEST_CONFIRM = "TEST_CONFIRM"       # người viết thư gốc xác nhận (DUYET <test_id> <mã> | "đúng")
    TEST_OPEN = "TEST_OPEN"             # action id của nhóm lệnh tạo
    TEST_CHECK = "TEST_CHECK"           # mỗi lượt: phanh giữa kỳ / kéo dài (state=EXTENDED)
    TEST_RESULT = "TEST_RESULT"         # phán quyết CUỐI
    TEST_CLOSE = "TEST_CLOSE"
    TEST_ABORT = "TEST_ABORT"           # HOAN <test_id> / người dừng thực thể test / TUCHOI


STRUCT_EVENT = LedgerEvent.STRUCT_CREATED
TEST_EVENTS = frozenset({LedgerEvent.TEST_REQUEST, LedgerEvent.TEST_PLAN, LedgerEvent.TEST_CONFIRM,
                         LedgerEvent.TEST_OPEN, LedgerEvent.TEST_CHECK, LedgerEvent.TEST_RESULT, LedgerEvent.TEST_CLOSE,
                         LedgerEvent.TEST_ABORT})


class GuardId(str, enum.Enum):
    G01_KILL = "G01_KILL"                         # kill switch: policy.global.kill_switch, mode OFF, sổ KILL, file kill
    G02_MODE = "G02_MODE"                         # Mode LIVE mới được ghi; SHADOW → SHADOW_ONLY
    G03_RUNNER = "G03_RUNNER"                     # máy GIỮ khoá (ASA, MÃ) còn hạn + khoá lượt chạy (pha EXECUTE)
    G04_ACTIVATION = "G04_ACTIVATION"             # 4 mã băm đang khớp dòng ACTIVATE
    G05_WORKTREE = "G05_WORKTREE"                 # file đường ghi không sửa dở (bẩn → chỉ giảm/phanh/DUNG)
    G06_PRODUCT = "G06_PRODUCT"                   # thực thể thuộc org + adamId của sản phẩm (live ở EXECUTE)
    G07_ALLOWLIST = "G07_ALLOWLIST"               # camp trong phạm vi quản (control.scope), không thuộc app khác, đã
                                                  # phân loại (UNKNOWN → BLOCK mọi lệnh trừ hoàn lệnh cũ của máy và
                                                  # lệnh người)
    G08_CURRENCY = "G08_CURRENCY"                 # tiền tệ live = control.currency
    G09_ENTITY_STATE = "G09_ENTITY_STATE"         # thực thể còn tồn tại, không bị xoá, camp không ở trạng thái lạ
    G10_INTEGRITY = "G10_INTEGRITY"               # cổng toàn vẹn dữ liệu hôm nay (trượt → chỉ DOWN)
    G11_HOLD = "G11_HOLD"                         # claude-hold trong tên / control.hold
    G12_HUMAN = "G12_HUMAN"                       # người vừa sửa: đòn bẩy đó 14 ngày, đòn khác 3 ngày; không sửa ngược
    G13_COOLDOWN = "G13_COOLDOWN"                 # cooldown theo trường (policy.cooldown_days)
    G14_STEP_CAP = "G14_STEP_CAP"                 # bước ≤ trần policy (≤ trần cứng writer)
    G15_ABS_CAP = "G15_ABS_CAP"                   # bid ≤ 1,0×KPI; CPA goal ≤ 1,2×KPI; sàn bid policy
    G16_RATE = "G16_RATE"                         # ≤1/thực thể/ngày; ≤N lệnh số + hạn mức đổi khung /sản phẩm/ngày; ≤M/org/ngày
    G17_QUALITY = "G17_QUALITY"                   # chất lượng ô cho phép chiều UP
    G18_CAS = "G18_CAS"                           # so-và-đặt: live == before (pha EXECUTE)
    G19_TIME = "G19_TIME"                         # khung giờ cho lệnh UP (policy.schedule) — DEFER, không BLOCK
    G20_MAGNITUDE = "G20_MAGNITUDE"               # bid 0,3–3,0 × CPT28; ngân sách 0,2–5 × chi TB; bắt lỗi đơn vị
    G21_BUDGET_CEILING = "G21_BUDGET_CEILING"     # spend tháng dự phóng sau hành động ≤ trần đang được phép (100/120/duyệt/150)
    G22_APPROVAL = "G22_APPROVAL"                 # NEEDS_APPROVAL: có duyệt hợp lệ, đúng bậc, còn hạn, kế hoạch vẫn sinh đúng việc
    G23_PAYLOAD = "G23_PAYLOAD"                   # payload hợp schema (thay validateOnly); GET trước ≤ 5 phút
    G24_IDEMPOTENT = "G24_IDEMPOTENT"             # action_id chưa chạy; có dòng INTENT; quota dành cho phanh/hoàn/dừng
    G25_OSCILLATION = "G25_OSCILLATION"           # không ngược chiều 7 ngày; ≤2 lần đổi bid/14 ngày; không đặt lại mức từng bị hoàn 28 ngày
    G26_ROUNDING = "G26_ROUNDING"                 # làm tròn 0,01 USD về phía an toàn rồi kiểm lại G14/G15/G20
    G27_SIBLING_OVERLAP = "G27_SIBLING_OVERLAP"   # app khác cùng org bid cùng từ khoá × thị trường (UP cần CPI biên thấp hơn ≥20%)
    G28_BRAND = "G28_BRAND"                       # negative khớp brand chính mình/anh em; bid/harvest brand anh em → BLOCK
    G29_EXPERIMENT_BUDGET = "G29_EXPERIMENT_BUDGET"  # thứ mới (camp/ad group/keyword/thị trường) dùng ≤ 10% ngân sách tháng
    G30_CREATE_PAUSED = "G30_CREATE_PAUSED"       # camp/ad group mới luôn tạo PAUSED; không xoá thực thể
    G31_PRODUCT_CORE = "G31_PRODUCT_CORE"         # đặc tính cốt lõi sản phẩm (product_core.json): không gỡ keyword/chủ đề
                                                  # cốt lõi dưới mức tối thiểu, không hạ bid dưới sàn cốt lõi; thiếu core →
                                                  # BLOCK mọi lệnh gỡ/giảm từ khoá (fail-closed)


class GuardIdV3(str, enum.Enum):
    """Guard mới của SPEC v3 — enum RIÊNG để guards.GUARDS (assert đủ đúng GuardId theo thứ tự) không vỡ trước khi gói
    A3 dựng hai hàm guard: A3 thêm hai mục này vào GUARDS (và đổi assert thành GuardId + GuardIdV3). GuardResult.gid
    nhận cả hai enum (cùng `.value`)."""
    G32_STRUCT = "G32_STRUCT"     # lệnh đổi khung (dựng khuôn, S10–S12): structure.enabled + opt-in thị trường
                                  # (control.structure), trần đếm policy, generation_allowed, tên đích chưa có
    G33_TEST = "G33_TEST"         # SPEC v3 §D.10: lệnh test (T_*, bật camp có test_id) — testing_asa.fund_check (trạng
                                  # thái test, cam kết ≤ 20% phần chia thị trường, quỹ chung, phiếu còn khớp)


class GuardOutcome(str, enum.Enum):
    PASS = "PASS"
    BLOCK = "BLOCK"
    DEFER = "DEFER"


class Phase(str, enum.Enum):
    PLAN = "PLAN"         # lúc lập kế hoạch (từ facts + sổ, không đọc live)
    EXECUTE = "EXECUTE"   # ngay trước khi ghi (có `live` từ client)


class QualityState(str, enum.Enum):
    GREEN = "GREEN"
    AMBER = "AMBER"
    RED = "RED"
    INSUFFICIENT = "INSUFFICIENT"     # n nhỏ → chỉ DOWN
    DATA_MISSING = "DATA_MISSING"     # thiếu productPerf / chưa có kết quả tuần → chỉ DOWN


class Verdict(str, enum.Enum):
    PENDING = "PENDING"        # chưa đủ cửa sổ
    KEEP = "KEEP"              # GIỮ
    MARGINAL = "MARGINAL"      # BIÊN → hoàn nửa (với lệnh UP) / giữ nhưng nhớ sàn (với lệnh DOWN)
    REVERT = "REVERT"          # HOÀN → tự trả giá trị cũ
    NO_CONTROL = "NO_CONTROL"  # không có đối chứng → không học, không hoàn
    INSUFFICIENT = "INSUFFICIENT"


class Regime(str, enum.Enum):
    """Chế độ tháng của sản phẩm (allocate.py)."""
    SCALE = "SCALE"   # CPI tốt, còn dư trần → R5 được phép
    HOLD = "HOLD"     # trong nhịp
    CUT = "CUT"       # CPI bình quân > KPI hoặc dự phóng vượt trần đang được phép → chỉ DOWN, R7 cắt


class RuleId(str, enum.Enum):
    R0_FREEZE = "R0_FREEZE"
    R1_BRAKE = "R1_BRAKE"
    R2_QUALITY = "R2_QUALITY"
    R3_REPAIR = "R3_REPAIR"
    R4_HEADROOM = "R4_HEADROOM"
    R5_SCALE = "R5_SCALE"
    R6_SQUEEZE = "R6_SQUEEZE"
    R7_PACING = "R7_PACING"
    S1_HARVEST = "S1_HARVEST"              # search term → keyword Exact (+ negative Exact ở Discovery, cặp nguyên tử)
    S2_NEGATIVE = "S2_NEGATIVE"            # search term phí → negative Exact
    S3_MATCH_TYPE = "S3_MATCH_TYPE"        # Broad → Exact (tạo Exact, pause Broad)
    S4_SEARCH_MATCH = "S4_SEARCH_MATCH"    # tắt/bật Search Match
    S5_NEW_CAMPAIGN = "S5_NEW_CAMPAIGN"    # camp mới (tạo PAUSED → đọc lại → bật ở action con)
    S6_PAUSE_LOSER = "S6_PAUSE_LOSER"      # tạm dừng camp/ad group thua
    S7_CPP = "S7_CPP"                      # gắn CPP có sẵn
    S8_AUDIENCE = "S8_AUDIENCE"            # tách khách cũ (bản sao ad group bid thấp)
    S9_REENABLE = "S9_REENABLE"            # bật lại từ khoá máy đã pause (14 ngày, một lần)
    # SPEC v3 §C.4.2 — khuôn 5 nhóm × thị trường (S5 nay là bộ dựng khuôn, giữ RuleId S5_NEW_CAMPAIGN)
    S10_SPLIT = "S10_SPLIT"                # tách camp khai mixed sang camp đúng loại (camp UNKNOWN: máy không đụng)
    S11_CROSS_NEG = "S11_CROSS_NEG"        # negative chéo (N1 Discovery, N3) + đồng bộ hai chiều (tạm dừng / bật lại)
    S12_DEDUPE = "S12_DEDUPE"              # cùng chữ Exact ENABLED ở ≥ 2 camp cùng thị trường → tạm dừng bản thừa
    # SPEC v3 §D — test key content theo yêu cầu (testing_asa.py)
    T_OPEN = "T_OPEN"                      # nhóm lệnh tạo camp test (PAUSED → bật)
    T_BRAKE = "T_BRAKE"                    # phanh / thua sớm trong lúc test
    T_EXTEND = "T_EXTEND"                  # gia hạn endTime (kéo dài một lần / giữ camp test thắng chờ quyết định)
    T_MERGE = "T_MERGE"                    # gộp keyword thắng sang camp CATEGORY / ADVANTAGE rồi tạm dừng camp test
    T_CLOSE = "T_CLOSE"                    # tạm dừng khi thua / hết hạn / kết thúc gộp
    R5_BUDGET_DOWN = "R5_BUDGET_DOWN"      # SPEC v3 §B.4: giảm ngân sách đối xứng (so min(CPA goal hiệu lực, KPI ô))
    W_REVERT = "W_REVERT"                  # watch phán HOÀN
    W_HALF_REVERT = "W_HALF_REVERT"
    Q_REVERT = "Q_REVERT"                  # chất lượng ĐỎ → hoàn các lần tăng 7 ngày
    CMD_REVERT = "CMD_REVERT"              # DUNG HOAN
    SELFCHECK = "SELFCHECK"                # A6
    MANUAL_ORDER = "MANUAL_ORDER"          # lệnh tay người ra ở chính lượt đó (asa_update.py --manual-order)


TEST_RULES = frozenset({RuleId.T_OPEN, RuleId.T_BRAKE, RuleId.T_EXTEND, RuleId.T_MERGE, RuleId.T_CLOSE})
STRUCTURE_RULES = frozenset({RuleId.S1_HARVEST, RuleId.S2_NEGATIVE, RuleId.S3_MATCH_TYPE, RuleId.S4_SEARCH_MATCH,
                             RuleId.S5_NEW_CAMPAIGN, RuleId.S6_PAUSE_LOSER, RuleId.S7_CPP, RuleId.S8_AUDIENCE,
                             RuleId.S9_REENABLE, RuleId.S10_SPLIT, RuleId.S11_CROSS_NEG, RuleId.S12_DEDUPE}) | TEST_RULES
ROLLBACK_RULES = frozenset({RuleId.W_REVERT, RuleId.W_HALF_REVERT, RuleId.Q_REVERT, RuleId.CMD_REVERT})


class WriteStatus(str, enum.Enum):
    """Kết quả writer (scripts/asa_update.py)."""
    DRY_RUN = "DRY_RUN"                     # không --apply: đã kiểm trần + payload, không gửi
    APPLIED = "APPLIED"
    ALREADY_APPLIED = "ALREADY_APPLIED"
    REFUSED = "REFUSED"                     # trần cứng / CẤM / cờ thiếu / so-và-đặt lệch
    FAILED = "FAILED"
    READBACK_MISMATCH = "READBACK_MISMATCH"
    UNKNOWN = "UNKNOWN"                     # timeout sau khi gửi, không xác định → đối soát


class ApprovalVerb(str, enum.Enum):
    DUYET = "DUYET"
    TUCHOI = "TUCHOI"
    DUNG = "DUNG"
    DUNG_HOAN = "DUNG HOAN"
    TIEPTUC = "TIEPTUC"
    KICHHOAT = "KICHHOAT"
    TEST = "TEST"        # SPEC v3 §D.2: TEST <MÃ> ASA <THỊ_TRƯỜNG> <chủ đề> … — mở PHIẾU (không ghi gì), xác nhận sau
    HOAN = "HOAN"        # HOAN <test_id> <mã> — dừng giữa chừng một test (chỉ mã test, đuôi TEST_SEQ_MIN–9999)


VERB_NEEDS_TOKEN = {ApprovalVerb.DUYET: True, ApprovalVerb.TUCHOI: False, ApprovalVerb.DUNG: False,
                    ApprovalVerb.DUNG_HOAN: False, ApprovalVerb.TIEPTUC: True, ApprovalVerb.KICHHOAT: True,
                    ApprovalVerb.TEST: False, ApprovalVerb.HOAN: True}

# Mã test = action id có đuôi số trong dải dành riêng TEST_SEQ_MIN–9999 (autopilot_core.testing.make_test_id,
# vd AS-ZZ-20261111-9001). Bộ cấp action id THƯỜNG của engine phải từ chối số ≥ TEST_SEQ_MIN (regular_action_seq_ok).
TEST_SEQ_MIN = 9000


def regular_action_seq_ok(action_id: str) -> bool:
    """True khi `action_id` là action id THƯỜNG hợp lệ (AS-<MÃ>-<YYYYMMDD>-<nn>, đuôi < TEST_SEQ_MIN). Đuôi trong dải mã
    test hoặc sai dạng → False (bộ cấp action id gọi hàm này trước khi phát mã, SPEC v3 §D.1)."""
    m = re.fullmatch(r"[A-Z]{2}-[A-Z0-9]{2,8}-\d{8}-(\d{2,4})", str(action_id or ""))
    return bool(m) and int(m.group(1)) < TEST_SEQ_MIN


class ConfigError(RuntimeError):
    """Thiếu/ sai khai báo (projects.json, policy, control) — không bao giờ lùi về sản phẩm khác."""


# ----------------------------------------------------------------------------------------------- thực thể


@dataclass(frozen=True)
class CellKey:
    """Ô = sản phẩm × thị trường × loại camp. `market` là mã thị trường của registry (vd từ cột market)."""
    market: str
    ctype: CampaignType

    def key(self) -> str:
        return f"{self.market}|{self.ctype.value}"

    @staticmethod
    def parse(s: str) -> "CellKey":
        m, t = s.split("|", 1)
        return CellKey(m, CampaignType(t))


@dataclass(frozen=True)
class EntityRef:
    kind: EntityKind
    campaign_id: str
    adgroup_id: Optional[str] = None
    keyword_id: Optional[str] = None      # KEYWORD / NEGATIVE / AD id (None khi CREATE chưa có id)
    text: Optional[str] = None            # chữ keyword/negative (chuẩn hoá lower + strip)
    match_type: Optional[str] = None      # "EXACT" | "BROAD"

    def key(self) -> str:
        """Khoá ổn định: C:<cid>/A:<agid>/K:<kid|t=text|m>. Dùng làm khoá sổ, cooldown, bộ nhớ."""
        parts = [f"C:{self.campaign_id}"]
        if self.adgroup_id:
            parts.append(f"A:{self.adgroup_id}")
        if self.kind in (EntityKind.KEYWORD, EntityKind.NEGATIVE, EntityKind.AD):
            tag = {EntityKind.KEYWORD: "K", EntityKind.NEGATIVE: "N", EntityKind.AD: "D"}[self.kind]
            ident = self.keyword_id or f"t={self.text}|{self.match_type}"
            parts.append(f"{tag}:{ident}")
        return "/".join(parts)


@dataclass
class EntityState:
    """Trạng thái cài đặt hiện biết của một thực thể (từ snapshot hôm nay; live ở pha EXECUTE)."""
    ref: EntityRef
    name: str = ""
    status: Optional[str] = None            # ENABLED | PAUSED (chuẩn hoá)
    serving_status: Optional[str] = None
    bid: Optional[float] = None             # KEYWORD
    default_bid: Optional[float] = None     # ADGROUP
    cpa_goal: Optional[float] = None        # ADGROUP
    daily_budget: Optional[float] = None    # CAMPAIGN
    search_match: Optional[bool] = None     # ADGROUP
    currency: Optional[str] = None
    adam_id: Optional[str] = None           # CAMPAIGN
    countries: tuple[str, ...] = ()         # CAMPAIGN storefronts
    market: Optional[str] = None
    ctype: CampaignType = CampaignType.UNKNOWN
    modified_at: Optional[str] = None
    deleted: bool = False
    # SPEC v3 (§C.3, §A.10) — mọi trường có mặc định: snapshot / writer / client giả cũ không phải đổi
    ctype_source: str = CtypeSource.NONE.value      # CtypeSource của loại camp (con kế thừa camp)
    type_override: Optional[CampaignType] = None    # ADGROUP: control `ad_groups[].type_override` (KPI keyword, định
                                                    # tuyến khi tách); loại ô vẫn là loại camp (ngân sách ở cấp camp)
    key_content: Optional[str] = None               # CAMPAIGN / ADGROUP: key content khai (control) hoặc của camp máy tạo
    mixed: bool = False                             # CAMPAIGN: control `mixed: true` (chỉ giảm + nguồn S10)
    purpose: Optional[str] = None                   # thực thể máy tạo: structops.PURPOSES (test → khoá đòn bẩy tăng)
    test_id: Optional[str] = None
    intent_key: Optional[str] = None                # thực thể máy tạo: khoá ý định (structops.intent_key)
    end_time: Optional[str] = None                  # CAMPAIGN.endTime (ISO, theo Apple) — hạn phía nền tảng

    def value(self, f: Field) -> Any:
        return {Field.BID: self.bid, Field.DEFAULT_BID: self.default_bid, Field.CPA_GOAL: self.cpa_goal,
                Field.DAILY_BUDGET: self.daily_budget, Field.STATUS: self.status,
                Field.SEARCH_MATCH: self.search_match, Field.END_TIME: self.end_time}.get(f)


# ----------------------------------------------------------------------------------------------- dữ kiện


@dataclass
class Facts:
    """Đầu ra facts.load_facts(). Mọi bảng đã lọc chặt adamId + org của sản phẩm (không 1 dòng app khác).

    DataFrame (pandas) — cột bắt buộc:
      daily:        date(date), level("campaign"|"adgroup"|"keyword"), entity_key, campaign_id, adgroup_id,
                    keyword_id, keyword, match_type, market, ctype(CampaignType.value), impressions, taps,
                    installs, spend (USD)
      searchterms:  date|period_start, campaign_id, adgroup_id, keyword_id, keyword, match_type, search_term,
                    source("TARGETED"|"AUTO"), market, ctype, impressions, taps, installs, spend
      sov:          date, market, search_term, popularity, share_low, share_high, share_mid
      changes:      ts(datetime UTC), date, entity_type, entity_key (best effort), campaign_id, adgroup_id,
                    entity_id, field, old_value, new_value, user_type, modified_by, is_bot(bool)
      perf:         date, market, r1, new_user (productPerf iOS) — RỖNG ở lượt hằng ngày; chỉ job chất lượng tuần
                    đọc qua facts.load_perf
      user_ads:     date, market, user_ads (BusMetrics iOS `User Ads`) — có thể rỗng
      sibling_kw:   market, keyword(norm), app_code, campaign_id, bid — từ khoá app KHÁC cùng org (account_state)
    """
    product: str
    as_of: date                        # ngày dữ liệu cuối được dùng (D-2 theo múi giờ org mặc định)
    org_id: str
    adam_id: str
    currency: str
    entities: dict[str, EntityState]   # entity_key → state (snapshot settings hôm nay)
    daily: Any
    searchterms: Any
    sov: Any
    changes: Any
    perf: Any
    user_ads: Any
    sibling_kw: Any
    snapshot_date: Optional[date] = None
    coverage: dict[str, Any] = field(default_factory=dict)     # nguồn → {ok, last_date, detail}
    integrity: dict[str, Any] = field(default_factory=dict)    # cổng → {ok: bool, detail: str}; "_ok" tổng
    cpp: Any = None          # A6: cpp_id, name, state, market, locales, source — CPP CÓ SẴN dùng được theo thị trường
    audience: Any = None     # A6: campaign_id, adgroup_id, market, ctype, app_downloader_include/exclude, device, split
    # SPEC v3 §C.3: loại camp đã phân giải (facts._classify_camps) — campaign_id → CampaignType.value (cả camp chỉ có
    # trong bảng daily, không có trong snapshot)
    campaign_ctype: dict[str, str] = field(default_factory=dict)
    # Nguồn loại camp: campaign_id → {name, ctype, source, detail, …}. source = CtypeSource.value: "declared"
    # (control.campaigns[]) | "control" (control.campaign_types) | "created" (STRUCT_CREATED trên sổ) | "name" (nhãn
    # loai_campaign / taxonomy tên / cột ctype snapshot) | "structure" (suy từ cấu trúc snapshot có ngày —
    # facts.infer_ctype_structural; kèm snapshot, keywords, basis, shares) | "none" (UNKNOWN). Đọc nguồn trần bằng
    # facts.ctype_source_value(v).
    ctype_source: dict[str, Any] = field(default_factory=dict)
    # Thực thể máy tạo của sản phẩm (dòng STRUCT_CREATED hợp lệ, network ASA, đúng adamId + org): id thực thể →
    # bản ghi (structops.registry). Rỗng khi lượt không truyền sổ vào facts.load_facts.
    created: dict[str, dict] = field(default_factory=dict)
    # budget BUD-1: chuỗi DÀI cho cổng tiền lệ CPI biên (facts.PRECEDENT_LOOKBACK_DAYS ngày) — precedent_daily: date,
    # entity_key, spend, installs (cấp camp); precedent_changes: như `changes`, chỉ dòng cấp camp. None = không dựng
    # (fixture cũ) → policy lùi về `daily` / `changes` 60 ngày.
    precedent_daily: Any = None
    precedent_changes: Any = None

    @property
    def integrity_ok(self) -> bool:
        return bool(self.integrity.get("_ok"))


# ----------------------------------------------------------------------------------------------- phân bổ + chẩn đoán


@dataclass
class Allocation:
    """allocate.allocate() — chế độ tháng + KPI nội bộ theo ô. Tiền USD."""
    month: str                        # "YYYY-MM"
    budget_month: float               # kế hoạch (control)
    kpi_cpi: float                    # KPI sản phẩm (control)
    spend_mtd: float
    installs_mtd: float
    cpi_mtd: Optional[float]
    projection_month: float           # spend tháng dự phóng theo nhịp hiện tại + ngân sách đang đặt
    projection_pct: float             # projection_month / budget_month
    auto_ceiling_pct: float           # policy.budget.auto_ceiling_pct (1,20) — hoặc 1,00 khi điều kiện tự vượt không đạt
    approved_ceiling_pct: float       # mức đã duyệt còn hạn (≥ auto_ceiling_pct) hoặc = auto_ceiling_pct
    hard_ceiling_pct: float           # 1,50 (hằng số writer, chép vào đây để báo cáo)
    regime: Regime
    cell_kpi: dict[str, float]        # CellKey.key() → KPI CPI nội bộ của ô
    cell_marginal_cpi: dict[str, Optional[float]]
    cell_daily_cap: dict[str, float]  # trần Σ ngân sách ngày theo ô
    experiment_spend_mtd: float       # chi của thứ mới (A8) từ đầu tháng
    experiment_cap: float             # policy.structure.experiment_budget_pct × budget_month
    notes: list[str] = field(default_factory=list)
    pending_up_month: float = 0.0     # phần lệnh TĂNG đã áp mà dữ liệu chi chưa phản ánh (đã cộng trong projection_month)
    # KPI hiệu lực theo thị trường (control + kpi_override người đã duyệt trên sổ) — CHỈ cho phân bổ / chế độ tháng /
    # luật siết; trần cứng (bid ≤ 1,0 × KPI, CPA goal ≤ 1,2 × KPI) vẫn đo trên KPI control (diagnose.kpi_market).
    kpi_by_market: dict[str, float] = field(default_factory=dict)
    kpi_regime: Optional[float] = None    # KPI sản phẩm hiệu lực khi có kpi_override (None = kpi_cpi)
    # Hệ số giá trị LTV/CAC (valueguard.py): K = Σ tỉ trọng chi 28 ngày × k_m; đã nhân vào auto_ceiling_pct (kẹp ≤ trần
    # LEADER/cứng) và chia lại cell_daily_cap. None = không áp (chưa khai / enabled=false).
    value_factor: Optional[float] = None
    value_k: dict[str, float] = field(default_factory=dict)          # thị trường → k_m đã áp
    value_block: list[str] = field(default_factory=list)             # thị trường có chi mà hệ số chặn nới

    @property
    def allowed_ceiling_pct(self) -> float:
        return max(self.auto_ceiling_pct, self.approved_ceiling_pct)

    @property
    def kpi_target(self) -> float:
        """KPI sản phẩm máy đang nhắm (chế độ tháng, R7, ngưỡng sửa): kpi_regime khi có kpi_override, không thì
        kpi_cpi của control."""
        return float(self.kpi_regime) if self.kpi_regime else float(self.kpi_cpi)


@dataclass
class Diag:
    code: str                         # "A01".."A16"
    entity_key: Optional[str]
    cell: Optional[str]
    priority: str                     # "P1"|"P2"|"P3"
    detail: dict[str, Any]            # số làm căn cứ (đã làm tròn để in)


# ----------------------------------------------------------------------------------------------- hành động


@dataclass
class GuardResult:
    gid: GuardId                      # hoặc GuardIdV3 (G32 / G33 của SPEC v3)
    outcome: GuardOutcome
    detail: str = ""


@dataclass
class Action:
    """Một lệnh ghi đúng một trường của một thực thể (hoặc một lệnh CREATE). Số do policy/structure sinh."""
    action_id: str                         # AS-<MÃ>-<YYYYMMDD>-<nn> (ledger.next_action_id)
    product: str
    rule_id: RuleId
    entity: EntityRef
    field: Field
    op: Op
    before: Any                            # giá trị đang có (SET) | None (CREATE)
    after: Any                             # giá trị đích (SET) | payload tóm tắt (CREATE)
    direction: Direction
    cell: Optional[str]                    # CellKey.key()
    step_pct: Optional[float] = None       # (after-before)/before cho trường tiền
    reason_vi: str = ""                    # câu lý do TẤT ĐỊNH (template + số), in vào báo cáo §8b
    evidence: dict[str, Any] = field(default_factory=dict)     # số làm căn cứ: cpi14, installs14, spend14, kpi_cell…
    expectation: dict[str, Any] = field(default_factory=dict)  # kỳ vọng: {"metric": "cpi", "target": ..., "range": [...]}
    eval_after_days: int = 14              # ngày chấm watch
    rollback_rule: dict[str, Any] = field(default_factory=dict)  # điều kiện tự hoàn (máy đọc được)
    month_spend_delta: float = 0.0         # Δ spend tháng dự phóng (USD) nếu chạy hành động (allocate ước tính)
    is_experiment: bool = False            # thứ mới (A8) → tính vào quỹ thử nghiệm
    experiment_cost_cap: float = 0.0       # trần tiêu của thứ mới này trước khi tự chấm
    win_condition: dict[str, Any] = field(default_factory=dict)
    create_payload: dict[str, Any] = field(default_factory=dict)  # CREATE: body đầy đủ (writer kiểm lại)
    group_id: Optional[str] = None         # nhóm nguyên tử (harvest: keyword → negative; camp mới: tạo → bật)
    group_seq: int = 0                     # thứ tự trong nhóm; seq>0 chỉ chạy khi seq-1 EXECUTED
    parent_action_id: Optional[str] = None # action con của hoàn / bật sau tạo
    # SPEC v3 — lệnh đổi khung / test (mặc định None: lệnh số cũ không đổi)
    purpose: Optional[str] = None          # structops.PURPOSES: thematic | key_content | template | split | test | merge
    test_id: Optional[str] = None          # mã test (đuôi TEST_SEQ_MIN–9999) của lệnh thuộc một test
    intent_key: Optional[str] = None       # structops.intent_key của ý định tạo (chống tạo trùng, I4)
    placeholder: Optional[str] = None      # nhãn giữ chỗ của lệnh TẠO trong nhóm (vd "NEW:camp", "NEW:ag_exact"); lệnh
                                           # con trỏ id bằng đúng nhãn này trong EntityRef (I17, executor theo nhãn)
    cls: ActionClass = ActionClass.AUTO
    tier: ApprovalTier = ApprovalTier.NONE
    state: ActionState = ActionState.PROPOSED
    guards: list[GuardResult] = field(default_factory=list)

    def blocked_by(self) -> list[GuardResult]:
        return [g for g in self.guards if g.outcome != GuardOutcome.PASS]

    def to_json(self) -> dict[str, Any]:
        d = asdict(self)
        d["entity"]["kind"] = self.entity.kind.value
        for k in ("rule_id", "field", "op", "direction", "cls", "tier", "state"):
            d[k] = getattr(self, k).value
        d["entity_key"] = self.entity.key()
        d["guards"] = [{"gid": g.gid.value, "outcome": g.outcome.value, "detail": g.detail} for g in self.guards]
        return d


# ----------------------------------------------------------------------------------------------- writer / client


@dataclass
class WriteRequest:
    """Đầu vào writer (scripts/asa_update.py — thư viện + CLI). Một trường / một lệnh."""
    product: str
    entity: EntityRef
    field: Field
    op: Op
    value: Any                             # SET: giá trị đích; CREATE: None (dùng create_payload)
    expect_before: Any = None              # so-và-đặt (SET); bắt buộc khi apply
    create_payload: dict[str, Any] = field(default_factory=dict)
    kpi_cpi: Optional[float] = None        # cho trần tuyệt đối (bid ≤ 1,0×KPI; CPA goal ≤ 1,2×KPI)
    month_budget: Optional[float] = None   # cho trần 150%
    month_projection_after: Optional[float] = None  # spend tháng dự phóng SAU lệnh (executor tính)
    apply: bool = False
    action_id: Optional[str] = None        # máy giữ khoá
    permit: Optional[str] = None           # giấy phép HMAC của máy giữ khoá cho action_id (core.ledger.issue_permit)
    manual_order: Optional[str] = None     # handle người ra lệnh ở chính lượt đó
    reason: str = ""
    actor: str = "asa_autopilot"
    # Thao tác ghi CHƯA chứng minh trên profile (client.unproven(...) ≠ None, vd mọi lệnh ghi v1): ghi thật đòi xác
    # nhận tường minh. Executor chỉ bật cho lệnh không tăng chi, hoặc lệnh tăng chi mà (profile, thao tác) đã có
    # SELFCHECK ok; lệnh tay bật bằng cờ --allow-unproven.
    allow_unproven: bool = False


@dataclass
class WriteResult:
    status: WriteStatus
    before_live: Any = None
    after_live: Any = None                 # đọc lại
    created_id: Optional[str] = None
    request_ids: list[str] = field(default_factory=list)
    refused_reason: str = ""
    detail: str = ""
    sends: int = 0                         # số lần thật sự gửi lệnh ghi


@dataclass
class ExecResult:
    action_id: str
    state: ActionState
    write: Optional[WriteResult] = None
    detail: str = ""


# ----------------------------------------------------------------------------------------------- watch / bộ nhớ


@dataclass
class WatchResult:
    action_id: str
    verdict: Verdict
    metrics: dict[str, Any] = field(default_factory=dict)   # cpi_before/after, installs_before/after, control_delta, d_cpt…
    rollback: Optional[Action] = None                       # action hoàn (W_REVERT / W_HALF_REVERT) nếu có
    note_vi: str = ""


@dataclass
class Memory:
    """Bộ nhớ học — SUY RA từ sổ (memory.derive), tái lập được. Chỉ chỉnh tham số trong dải policy.tuning."""
    elasticity: dict[str, float] = field(default_factory=dict)      # cell → %Δinstall / %Δbid (trung vị)
    bid_floor: dict[str, float] = field(default_factory=dict)       # entity_key → sàn bid nhớ (sau BIÊN/HOÀN)
    budget_saturation: dict[str, float] = field(default_factory=dict)  # campaign_id → ngân sách ngày bão hoà
    rule_stats: dict[str, dict[str, int]] = field(default_factory=dict)  # rule → {n, keep, marginal, revert}
    disabled_rules: dict[str, str] = field(default_factory=dict)    # rule → đến ngày (ISO) (tỉ lệ HOÀN > 30% / ≥ 8)
    tuned: dict[str, float] = field(default_factory=dict)           # "policy.dotted.path" → giá trị trong [min,max]
    reverted_levels: dict[str, list[float]] = field(default_factory=dict)  # entity|field → mức từng bị hoàn (28 ngày)


# ----------------------------------------------------------------------------------------------- ngữ cảnh lượt chạy


@dataclass
class RunContext:
    product: str
    now: datetime                    # UTC
    as_of: date                      # ngày dữ liệu (facts)
    slot: Slot
    mode: Mode
    is_runner: bool                  # tên cũ: máy GIỮ khoá (ASA, MÃ) còn hạn (claims); False → không sổ/thư/ghi
    fake_client: bool = False        # execute --fake: client giả (chạy khô)
    commit: str = ""
    host: str = ""
    dry_run: bool = False            # plan/report thôi


@dataclass
class Bundle:
    """config.load_bundle(): policy đã gộp (+ tham số tự chỉnh của memory nằm TRONG dải) + control + kích hoạt."""
    product: str
    policy: dict[str, Any]
    control: dict[str, Any]
    hashes: dict[str, str]           # {"control","policy","engine","approvers"} sha256
    activated: bool                  # 4 mã băm khớp dòng ACTIVATE gần nhất
    mode: Mode
    org_id: str
    adam_id: str
    currency: str
    timezone: str                    # múi giờ org (policy.global.org_timezone hoặc control)
    kpi_cpi: float
    budget_month: float
    timezone_verified: bool = False  # A3: control.org_timezone_evidence khớp org_timezone (đọc /acls) — thiếu = không LIVE
    # Đặc tính cốt lõi sản phẩm (autopilot_core.product_core.ProductCore, products/<MÃ>/…/product_core.json). None =
    # thiếu/sai file → engine chỉ SHADOW (core_reason nêu lý do) và G31 chặn mọi lệnh gỡ/giảm từ khoá (fail-closed).
    core: Any = None
    core_reason: str = ""            # lý do không dùng được (rỗng khi core có)
    core_status: Optional[str] = None  # DRAFT | FINAL (nhãn cho người đọc)

    def p(self, dotted: str, default: Any = None) -> Any:
        cur: Any = self.policy
        for part in dotted.split("."):
            if not isinstance(cur, dict) or part not in cur:
                return default
            cur = cur[part]
        return cur


# ----------------------------------------------------------------------------------------------- control file
CONTROL_SCHEMA = """
products/<MÃ>/product-info/ua-campaign-specs/asa_autopilot_control.json — 2 con số người chốt + phạm vi:
{
  "product": "<MÃ>",                       # phải khớp mã thư mục (assert)
  "network": "asa",
  "status": "DRAFT" | "FINAL",             # DRAFT vẫn kích hoạt được, chỉ là nhãn cho người đọc
  "currency": "USD",
  "org_timezone": "<IANA tz của org Apple Ads>",
  "org_timezone_evidence": {"timezone": "<bằng org_timezone>", "source": "<lệnh đọc: GET /api/v5/acls timeZone ·
                            GET /v1/ad-accounts/{id} timezone>", "checked_at": "YYYY-MM-DD"},   # thiếu/lệch → không LIVE
  "kpi_cpi": <float USD>,                  # KPI CPI sản phẩm (bình quân tháng)
  "kpi_cpi_by_market": {"<MKT>": <float>}, # tuỳ chọn
  "install_metric": "installs",            # BẮT BUỘC người chốt (facts.SUPPORTED_INSTALL_METRICS); thiếu → chỉ phanh/giảm
  "bot_user_ids": ["<userId Apple Ads của user API ghi>"],   # đối soát tách máy ↔ người; preflight đòi khác rỗng
  "budget_month": <float USD> | {"YYYY-MM": <float>, "default": <float>},
  "scope": {"campaign_ids": [],            # rỗng = mọi camp của adamId sản phẩm trong org
            "exclude_campaign_ids": [],
            "markets": []},                # rỗng = registry markets của sản phẩm
  "new_campaign_markets": [],              # thị trường máy được mở camp mới (rỗng = scope.markets)
  "hold": ["<entity_key>", ...],
  "campaign_types": {"<campaign_id>": "BRAND" | "GENERIC" | "COMPETITOR" | "DISCOVERY"},   # tuỳ chọn — người sửa loại
                                           # camp: thắng máy tạo, tên lẫn suy cấu trúc (chỉ thua campaigns[]; khai cả hai
                                           # nơi mà lệch loại → ConfigError); ADVANTAGE chỉ khai ở campaigns[] (cần market);
                                           # sai → ConfigError; băm cùng control
  "approvers": {"leader": ["<handle>"], "owner": ["<handle>"]},   # handle roster; email ở .secrets/asa-autopilot/approvers.json
  "report_recipients": ["<handle>", ...],
  "notes": "...",
  "value_guard": {                         # tuỳ chọn — LTV/CAC cấp thị trường (valueguard.py; autopilot_core.value)
    "enabled": false,                      # false = chỉ tính + ghi sổ + báo cáo, KHÔNG áp hệ số vào trần chi
    "metric": "ltv_cac", "scope": "market",
    "revenue_basis": "re" | "re_no_admob",
    "cost_basis": "ads_only" | "ads_plus_market_overhead",
    "platforms": ["iOS", "Adr", "Web"],
    "targets": {"<MKT>": {"YYYY-MM"|"YYYY": <LTV/CAC>}},                 # ưu tiên 1
    "derive_from_me_re": {"me_re_kpi": {"<MKT>": {"YYYY-MM"|"YYYY": <Me/Re>}},   # ưu tiên 2
                          "kpi_me_basis": "total_me" | "ads_only" | "ads_plus_market_overhead",
                          "kpi_re_basis": "re" | "re_no_admob",
                          "ads_share": {"<MKT>": <0..1>},  # BẮT BUỘC khi kpi_me_basis ≠ cost_basis
                          "source": "<file + mục>"}
  },                                       # sai → ConfigError (validate_cfg); không âm thầm dùng 1/Me/Re
  "approval_nl": {"enabled": false},       # tuỳ chọn — hiểu câu trả lời NGÔN NGỮ TỰ NHIÊN trên thư của máy (cần CẢ
                                           # policy approval.nl.enabled); sai kiểu → ConfigError; bật = đổi mã băm control
  # ---- v2 (SPEC v3 §C.3) — mọi khối tuỳ chọn; thiếu = hành vi như v1 (loại suy từ tên, không dựng khuôn, không test)
  "campaigns": [                           # loại camp KHAI TƯỜNG MINH (thắng tên). Khoá khác (name_hint, _why…) = chú thích
    {"campaign_id": "<id số>",             # bắt buộc, duy nhất
     "type": "BRAND|COMPETITOR|CATEGORY|ADVANTAGE|DISCOVERY",   # bắt buộc; CATEGORY = enum GENERIC
     "market": "<MKT>",                    # tuỳ chọn: khai thì thắng thị trường suy từ tên / dữ liệu
     "mixed": false,                       # tuỳ chọn: true = camp trộn → lệnh số chỉ được giảm, là nguồn S10 (tách)
     "key_content": "<tên content theme>" | null,               # tuỳ chọn, dạng ^[a-z][a-z_]{1,15}$
     "note": "<ai khai, vì sao>",
     "ad_groups": [{"ad_group_id": "<id số>",                   # duy nhất trong cả file
                    "type_override": "<một trong 5 loại>" | null,   # KPI keyword + định tuyến khi tách (S10)
                    "key_content": "<tên>" | null, "mixed": false}]}],
                                           # type ADVANTAGE ở thị trường product_core không có rule bảo vệ → ConfigError
                                           # (kiểm ở load_bundle khi product_core nạp được)
  "type_inference": "declared_then_name",  # | "declared_only" (không suy theo tên / cấu trúc: chưa khai ở campaigns[] /
                                           # campaign_types và không do máy tạo → UNKNOWN)
  "structure": {                           # dựng khuôn 5 nhóm × thị trường (§C.4.2) — opt-in theo thị trường
    "markets": {"<MKT>": {"allow_create": true, "allow_split": false, "allow_cross_negative": false}},
                                           # MKT ∈ scope.markets (rỗng = markets của sản phẩm trong registry); thiếu khối
                                           # markets → mặc định = new_campaign_markets với allow_create true (tương thích)
    "template_default": {"BRAND": "required|optional|off", "COMPETITOR": "…", "CATEGORY": "…", "ADVANTAGE": "…",
                         "DISCOVERY": "…"},
    "template_by_market": {"<MKT>": {"<TYPE>": "required|optional|off"}},
    "competitor_markets": "auto" | ["<MKT>", …],   # auto = term đối thủ ≥ 5 install / 28 ngày
    "allow_test": false,                   # true = nhận yêu cầu TEST (test theo yêu cầu, §D); thiếu = false
    "rebuild_after_human_pause": false}    # true = dựng lại loại camp người đã tạm dừng
}
Test KHÔNG nằm trong control (sửa control = đổi mã băm = về SHADOW): test là thực thể trên sổ máy (TEST_*).
Org/adamId/chìa đọc: registry.project_field("asa_org_id"|"asa_adam_id", code), project_field_or_none("asa_credentials", code).
Bật năng lực: config/projects.json → "<MÃ>": {"asa_autopilot": true}.
"""

# ----------------------------------------------------------------------------------------------- hợp đồng module
MODULE_CONTRACTS = """
core/ledger.py      append(dir, entries, key, now) · read(dir) · verify(lines,key) · derive_state(lines, now) → LedgerState
                    LedgerState: actions{id→Action-dict + state}, kills, activations, human_edits, quality_week (QUALITY_WEEK
                    tuần cohort mới nhất), last_change(entity,field),
                    changes_on_day(day), memory_lines · next_action_id(code, day, state) · issue_permit/verify_permit
                    (HMAC action_id+entity+field+after) · export_sanitized(code, month)
core/commands.py    strip_quoted(text, html) · parse_commands(text) → [(verb, args)] · verify_sender(mail, approvers, need_tier)
                    · issue_token(scope,key)/verify_token · build_*_email (đề xuất scale, cảnh báo, kích hoạt) — dùng
                    scripts/send_email.py build_autopilot_message (không tự gửi khi máy không giữ khoá)
core/activation.py  compute_hashes(code) → 4 sha256 (KHOÁ = control + approvers; engine/policy = kiểm toán) ·
                    is_lock_activated(state, hashes) · lock_diff(old, new) (chữ đọc được)
core/kill.py        is_killed(code, state, policy) · kill(code, reason) (ghi sổ, không cần khoá) · kill_file path
core/clock.py       local(now, tz) · in_up_window(now, policy) · month_days · data_as_of(now, tz, lag_days)
core/claims.py      holds("ASA", code) (máy giữ khoá) · claim / heartbeat / release · download_mirror (bàn giao sổ)
core/runner.py      runner_identity() (chỉ secrets_root) · run_lock(code) — không còn runner cố định
config.py           load_bundle(code, *, now) → Bundle · product_ctx(code) · policy_bounds() (dải tự chỉnh)
facts.py            load_facts(bundle, *, as_of, ledger_lines=None) → Facts (CSV-first; KHÔNG gọi API). ledger_lines =
                    dòng sổ ĐÃ kiểm chuỗi băm → loại camp máy tạo (STRUCT_CREATED) · resolve_ctype(...) → (loại, nguồn)
testing_asa.py      (SPEC v3 §D, khung A2 → A4) plan · watch · handle_command · frozen_entities · fund_check · stop_all
stats.py            cpi_ci(spend, installs, phi, z) · marginal_cpi(...) · pooled(...) · mde(...)
allocate.py         allocate(facts, bundle, memory, ledger_state, *, now) → Allocation
quality.py          assess_week(facts, bundle, monday, perf) → dict[market, {state, detail, week}] (job tuần)
                    · for_run(facts, ledger_state, bundle, today) → trạng thái tuần mới nhất từ sổ + cổng quality_week
diagnose.py         diagnose(facts, alloc, quality, bundle) → list[Diag]
policy.py           plan_numeric(facts, alloc, quality, diags, ledger_state, memory, bundle, ctx) → list[Action]
structure.py        plan_structure(facts, alloc, quality, diags, ledger_state, memory, bundle, ctx) → list[Action]
classify.py*        classify(actions, alloc, bundle) → gán cls/tier  (*nằm trong policy.py nếu gọn hơn)
guards.py           check(action, gctx: GuardContext, phase, live: EntityState|None) → list[GuardResult] (đủ G01–G31;
                    SPEC v3: + GuardIdV3 G32_STRUCT / G33_TEST — gói A3)
account_state.py    sibling_keywords(org_id, exclude_code) → DataFrame · org_changes_today(org_id, day)
executor.py         execute(actions, bundle, ctx, client, ledger, *, gctx) → list[ExecResult] (WAL → kill → live GET →
                    CAS → guard EXECUTE → writer → đọc lại → sổ; nhóm nguyên tử; A6 tự kiểm lượt đầu)
fakes.py            FakeAsaClient (cùng giao diện AsaClient của asa_update) · build_fake_root(...) · scenario CSV
watch.py            evaluate(facts, ledger_state, bundle, *, today) → list[WatchResult]
memory.py           derive(ledger_state, bundle) → Memory · tuned_policy(policy, memory) (kẹp trong dải)
reconcile.py        reconcile(facts.changes, ledger_state, bundle) → {ok, mismatches, human_edits}
report.py           build_daily(run_json) → (md_text, email_subject, email_text) theo §8b docs/asa-autopilot.md
run.py              CLI --product X {preflight,pull,plan,execute,quality-weekly,watch,reconcile,poll,rollback,kill,
                    resume,status,report,replay,install,selftest}
"""
