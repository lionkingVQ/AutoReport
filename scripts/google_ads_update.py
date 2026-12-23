#!/usr/bin/env python3
"""Google Ads — ĐỔI cấu hình campaign: tCPA / ngân sách ngày / trạng thái / MỘT dòng chữ của ad; ĐỔI KHUNG (nhân bản
camp, tạo ad group + ad, tạm dừng / bật ad group, ad, hạn camp).

Đường GHI duy nhất được phép lên Google Ads (Leader MKT mở chính sách 20/10/2026, cấp quyền
ghi cho dự án UAC Autopilot 05/11/2026). LuongTD cấp quyền 11/11/2026 (SPEC v3): máy được TẠO camp (chỉ nhân bản camp
có sẵn của chính sản phẩm), ad group, ad và được TẠM DỪNG / BẬT LẠI mọi thứ; KHÔNG BAO GIỜ xoá — mọi payload được quét
bằng hằng số của writer ngay trước MỌI lần gửi (kể cả validateOnly), xoá tay trên giao diện Google Ads nếu cần. Lệnh
đổi khung chỉ GHI THẬT qua executor (`--action-id` + `--permit`); lệnh tay chỉ chạy thử (xem mục "Đổi khung" bên
dưới). Ngoại lệ cũ `--create-test-campaign` (LuongTD 06/11/2026) giữ nguyên: MỘT campaign App thử, luôn PAUSED, chỉ
lệnh tay (`--manual-order`). Mọi đường ghi khác vẫn bị `google_ads_write_guard.py` chặn. Vừa là CLI vừa là thư viện
(executor của `scripts/uac_autopilot/` gọi `read_campaign` · `check_guards` · `build_op` · `mutate_one` · `readback`
· `permit_message` · `execute`).

An toàn (không chỉnh được qua config — muốn đổi phải sửa mã, đổi mã băm engine):
- Mặc định CHẠY THỬ: gửi lên Google với `validateOnly` (Google kiểm hợp lệ, KHÔNG áp dụng).
  `--apply` mới ghi thật, và đòi `--product` + `--reason` + `--expect-before` + đúng MỘT đường uỷ quyền:
  · `--action-id GA-…` + `--account` + `--permit <hex>`: giấy phép = HMAC-SHA256 (khoá `permit` của máy) trên
    `permit_message()` của CHÍNH lệnh này; sổ máy của sản phẩm phải qua kiểm chuỗi HMAC, action phải có dòng
    trạng thái APPROVED, sau đó một dòng INTENT, chưa có dòng kết thúc nào; sản phẩm/tài khoản/camp/trường/
    trước/sau trên sổ khớp lệnh; giấy phép chỉ dùng MỘT lần (sổ writer đã có dòng INTENT của action → từ chối).
  · `--manual-order <handle>` + `--confirm-code <6 số>`: mã do máy giữ khoá gửi tới email của chính người đó
    (`run.py manual-confirm`), gắn với đúng MỘT dòng phát mã MANUAL_ORDER trên sổ máy đã qua kiểm HMAC (phút phát
    + nonce, đúng sản phẩm/tài khoản/camp/trường/trước/sau/người), hạn 30 phút kể từ phút phát, dùng một lần;
    sai mã ≥ 5 lần trong 30 phút của cùng người trên cùng sản phẩm → khoá (CONFIRM_LOCKED).
  · Cả hai đường: chỉ trên máy GIỮ KHOÁ (GG, sản phẩm) trong sổ khoá chung `autopilot-claims` (đọc ref đã fetch,
    không mạng — `uac_autopilot.config.holds_claim`; không còn runner cố định), sản phẩm không đang DỪNG (KILL chưa
    RESUME, phạm vi sản phẩm hoặc ALL, hoặc action ở trạng thái UNKNOWN / READBACK_MISMATCH chưa RESUME); camp
    phải có trong danh sách camp được quản của control file, đòn bẩy được phép; tCPA ≤ 1,2 × KPI tháng của ô
    đọc từ control file (không phụ thuộc `--kpi`).
  · Gốc repo phải là gốc của chính file này: `CLAUDE_PROJECT_DIR` trỏ chỗ khác mà gửi Google thật → từ chối
    (khoá, sổ, projects.json, sổ writer đều phân giải theo gốc đó).
  Mã từ chối: ROOT_REDIRECTED · NOT_CLAIM_HOLDER · MISSING_EXPECT_BEFORE · MISSING_ACCOUNT · MISSING_PERMIT ·
  NO_PERMIT_KEY · BAD_PERMIT · PERMIT_USED · LEDGER_UNVERIFIED · NOT_APPROVED_IN_LEDGER · LEDGER_MISMATCH ·
  KILLED · MISSING_CONFIRM_CODE · NO_APPROVAL_KEY · BAD_CONFIRM_CODE · CONFIRM_USED · CONFIRM_LOCKED ·
  CONTROL_UNREADABLE · NOT_IN_CONTROL · TCPA_OVER_KPI_CAP. Không cờ, biến môi trường hay tham số dòng lệnh nào
  bỏ qua bước này. Ghi thật vẫn chạy validateOnly trước; bước uỷ quyền chạy SAU validateOnly, TRƯỚC mọi lệnh ghi.
- `--product` bắt buộc: tài khoản phải thuộc sản phẩm (`google_ads_customer_id` /
  `google_ads_accounts`), app_id của campaign phải là app của sản phẩm (`play_package` /
  `asc_app_id` / `asa_adam_id` — cùng bộ trường với `google_ads_pull.load_app_map`). Tài khoản
  khai `google_ads_direct_access` thì KHÔNG gửi `login-customer-id` của MCC (gửi là 403).
- Đọc live `customer.currency_code` (in ra; `--currency` có thì phải khớp).
- Mỗi lần chạy đổi ĐÚNG MỘT trường. Trần cứng: bước ngân sách ≤ 50%, bước tCPA ≤ 20% so với
  giá trị live; giá trị ≤ 0 hoặc gấp > 50× / < 0,02× giá trị live bị từ chối (bắt lỗi đơn vị).
- Từ chối khi: campaign đã xoá · tCPA mà campaign không dùng TARGET_CPA riêng (portfolio cũng từ
  chối) hoặc mục tiêu không phải install · tCPA > 1,2 × `--kpi` (khi truyền; ghi thật còn kiểm KPI của control)
  · ngân sách dùng chung
  (khai chung HOẶC nhiều campaign cùng trỏ vào, hoặc không đọc được số campaign trỏ vào) ·
  `--expect-before` lệch giá trị live (so-và-đặt).
- Gặp 429 / RESOURCE_EXHAUSTED / 5xx / mất kết nối → chờ 5 / 30 / 120 giây rồi thử lại; khi ghi
  thật, trước mỗi lần gửi lại đọc live trước — đã bằng giá trị đích thì ghi ALREADY_APPLIED,
  không gửi lần hai; đọc lỗi hoặc live khác cả giá trị trước lẫn đích → dừng,
  UNKNOWN_NEEDS_RECONCILE. Ghi thật lỗi/hết lượt → đọc live lần cuối để biết đã áp hay chưa.
- Ghi thật xong đọc lại (ngay, rồi sau 10 giây, 60 giây); vẫn lệch → READBACK_MISMATCH, KHÔNG
  ghi sửa.
- Mọi lượt chạy (thử lẫn thật, kể cả bị từ chối) ghi thêm một dòng JSONL vào
  `products/<MÃ>/Audited/uac-autopilot/writer_log/<YYYY-MM>.jsonl` (chỉ ghi thêm, gitignore);
  không phân giải được sản phẩm → `Portfolio/Audited/uac-autopilot/writer_log/`. Không có cờ
  nào đổi chỗ ghi sổ.
- Google tự ghi lịch sử thay đổi — kéo lại bằng `google_ads_pull.py --preset change_history`.

Tạo campaign thử (`--create-test-campaign`, mở 06/11/2026 — hằng số trong mã, không chỉnh qua config):
- Mặc định CHẠY THỬ (validateOnly: Google kiểm hợp lệ, KHÔNG tạo). `--apply` mới tạo thật và đòi
  `--product` + `--reason` + `--manual-order <handle>`; `--action-id` bị từ chối (máy không bao giờ tạo camp).
- Trạng thái LUÔN PAUSED (không có cờ đổi). Tên tự gắn tiền tố "[TEST] ". Mỗi lượt chỉ tạo MỘT campaign
  + ngân sách riêng, một lời gọi nguyên tử. Trùng tên → Google từ chối, nên chạy lại không sinh bản sao.
- app_id phải là app của sản phẩm; tài khoản phải thuộc sản phẩm; ngân sách ngày ≤ trần theo tiền tệ
  (TEST_BUDGET_CAP; tiền tệ không có trong bảng → từ chối). `--youtube-only` gửi cài đặt mạng chỉ YouTube
  để Google tự trả lời campaign App có nhận hay không; `--network-set youtube=true,display=false` đặt riêng
  từng mạng (khoá youtube, display, search, partners) để dò Google nhận trường nào.

Thay chữ quảng cáo (`--text-swap`, LuongTD mở ngoại lệ 10/11/2026 — hằng số trong mã, không chỉnh qua config):
- Đổi ĐÚNG MỘT dòng headline/description (MAX_TEXT_LINES_CHANGED) của MỘT ad App đang chạy, sửa tại chỗ qua
  AdService (`ads:mutate`, updateMask appAd.headlines|appAd.descriptions — gửi trọn danh sách TEXT_LIST_LEN = 5
  dòng). Không tạo/xoá ad, không đụng ảnh/video (vẫn CẤM — chỉ gợi ý cho người).
- Chữ đi qua `--text-file` {before, after} (không qua dòng lệnh). So-và-đặt: TẬP dòng live phải = `before`; `after`
  đúng 5 dòng, không trùng, khác đúng 1 dòng; độ rộng ≤ TEXT_MAX_WIDTH (chữ Đông Á tính 2); ad ENABLED, không đang
  duyệt. Bộ kiểm chữ tất định (uac_autopilot.copy_gate) chạy LẠI ngay trong writer (trừ lệnh hoàn `--text-restore`).
- Ghi thật CHỈ qua executor: `--action-id` + `--permit` (giấy phép băm danh sách chữ), sổ máy APPROVED → INTENT khớp
  ad/loại/băm danh sách, control cho phép đòn `text_assets` + có `text_languages`. Lệnh tay chỉ được chạy thử.
  `--text-restore` (hoàn) chỉ nhận khi sổ chứng minh danh sách đích = danh sách TRƯỚC của lệnh cha.
- Mã từ chối thêm: BAD_TEXT_FILE · BAD_AD_ID · BAD_FIELD_TYPE · AD_NOT_FOUND · AD_CAMPAIGN_MISMATCH · AD_NOT_ENABLED ·
  AD_IN_REVIEW · TEXT_CAS_MISMATCH · TEXT_LIST_LEN · TEXT_DUPLICATE · TEXT_LINES_CHANGED · TEXT_TOO_WIDE ·
  TEXT_BAD_CHAR · COPY_GATE · COPY_GATE_UNAVAILABLE · TEXT_SWAP_EXECUTOR_ONLY.

Đổi khung (LuongTD cấp quyền 11/11/2026, SPEC v3 §A.5.1 — mọi trần là HẰNG SỐ đầu file, không đọc config):
- `--clone-campaign --campaign-id <nguồn> --spec-file F`: MỘT lời gọi GoogleAdsService.Mutate nguyên tử (partialFailure
  luôn false), cha trước con, id tạm âm: ngân sách → camp (luôn PAUSED; cấu hình chép từ nguồn LIVE: app, sub type,
  chiến lược giá, goal, conversion action; hạn `end_date_time` khi spec có end_date) → criterion vị trí / ngôn ngữ (tập
  nguồn hoặc tập con, không loại trừ) → 1–5 ad group (ENABLED trong camp mới đang dừng) → mỗi ad group đúng MỘT App ad.
  `--create-ad-group --campaign-id <camp chứa> --spec-file F`: ad group (PAUSED nếu camp chứa đang chạy) + MỘT App ad.
  `--campaign-id C --ad-group-id G --ad-group-status S` / `--ad-id A --ad-status S` (+ `--expect-before`): tạm dừng /
  bật MỘT ad group / ad thuộc đúng C (đọc live). `--campaign-id C --end-date YYYY-MM-DD --expect-before <hạn | NONE>`:
  hạn phía nền tảng của camp máy tạo purpose test / thematic (`end_date` = ngày đầu tiên KHÔNG phục vụ; Google nhận
  23:59:59 của ngày trước đó). Các cờ này loại trừ lẫn nhau và với --status / --target-cpa / --daily-budget / --text-swap.
- Spec chỉ là DỮ LIỆU (khoá lạ → SPEC_KEY_UNKNOWN); payload ghi dựng trong writer. Quét payload trước mọi lần gửi:
  khoá xoá / trạng thái xoá → REMOVE_FORBIDDEN; loại operation ngoài STRUCT_OP_WHITELIST, cha không phải id tạm của cùng
  request, criterion loại trừ → OP_SCOPE; partialFailure → PARTIAL_FAILURE_FORBIDDEN; service ngoài SERVICE_ALLOWLIST →
  SERVICE_FORBIDDEN. Tên máy dựng (MACHINE_*_NAME_RE, đuôi ap<intent8>); tìm theo tên trước mọi lần gửi / gửi lại (đã có
  và khớp → ALREADY_APPLIED; lệch → NAME_EXISTS; gửi mơ hồ mà không thấy tên → UNKNOWN, không gửi lần hai); đọc lại toàn
  cây sau khi tạo (lệch → READBACK_MISMATCH).
- Ghi thật: giấy phép = HMAC trên structops.struct_permit_message (lệnh tạo) / khuôn camp với giá trị trên sổ (lệnh
  trạng thái, hạn); sổ máy APPROVED → INTENT khớp hợp đồng I5; control_terms trên bản control HIỆU LỰC (camp máy tạo
  đăng ký qua STRUCT_CREATED, kiểm thêm tên / app live — I20); ô writer tự suy (CELL_MISMATCH); ngân sách camp nhân bản ≤
  nguồn và ≤ 1,1 × ngày bình quân ô; tCPA ≤ min(nguồn, 1,2 × KPI); camp test: hạn bắt buộc, ≤ 42 ngày, ngày ≤ 0,5 × ngày
  bình quân ô, cam kết test của ô ≤ 20% ngân sách tháng (cả khi bật / gia hạn), không tăng / không bật lại sau khi đóng
  (TEST_FROZEN); chữ qua copy_gate lần 3 (thuật ngữ test lấy từ TEST_PLAN trên sổ); media chỉ dùng lại asset của chính
  sản phẩm; trần số thực thể tạo 1 / 7 / 30 ngày = max(sổ writer, STRUCT_CREATED, change_event CREATE của bot).
- Mọi lệnh TĂNG ngân sách / BẬT camp (cả camp người khai): ≤ 2,0 × ngân sách thấp nhất 28 ngày (BUDGET_CUM_CAP) và Σ
  ngân sách ngày các camp đang chạy của ô ≤ 1,5 × ngân sách ngày bình quân ô (CELL_CEILING). Giảm / tạm dừng không bị chặn.
- Mã từ chối thêm: REMOVE_FORBIDDEN · PARTIAL_FAILURE_FORBIDDEN · OP_SCOPE · SERVICE_FORBIDDEN · FLAG_CONFLICT ·
  STRUCT_EXECUTOR_ONLY · BAD_SPEC_FILE · SPEC_KEY_UNKNOWN · SPEC_SCHEMA · NAME_FORMAT · NAME_EXISTS · CELL_MISMATCH ·
  CLONE_MISMATCH · ADGROUP_HAS_CRITERIA · ASSET_NOT_IN_PRODUCT · AD_TEXT_COUNT · ONE_AD_PER_AD_GROUP · STRUCT_CAP_DAY ·
  STRUCT_CAP_WEEK · STRUCT_CAP_MONTH · STRUCT_CAP_READ · AD_GROUPS_PER_CAMPAIGN_CAP · NEW_BUDGET_CAP · TEST_SHARE_CAP ·
  TEST_END_REQUIRED · TEST_FROZEN · TEST_LABEL_MISMATCH · BUDGET_CUM_CAP · CELL_CEILING · BUDGET_CHANGED_SINCE_CREATE ·
  BAD_AD_GROUP_ID · AD_GROUP_NOT_FOUND · AD_GROUP_CAMPAIGN_MISMATCH · ENTITY_REMOVED · BAD_END_DATE ·
  CLONE_SOURCE_NOT_MANAGED.

Tiền tệ: số nhập là đơn vị TIỀN CỦA TÀI KHOẢN (đọc live) → script nhân 1.000.000 thành micros.

Mã thoát: 0 xong · 2 bị từ chối (guard) · 3 đọc lại lệch/không đọc lại được · 4 Google/API lỗi
hoặc trạng thái chưa rõ (UNKNOWN_NEEDS_RECONCILE / CRASH).

Ví dụ:
  python scripts/google_ads_update.py --product <MÃ> --account <CUSTOMER_ID> --campaign-id <CAMPAIGN_ID> --target-cpa <SỐ_TIỀN>
  python scripts/google_ads_update.py --product <MÃ> --account <CUSTOMER_ID> --campaign-id <CAMPAIGN_ID> \\
      --status PAUSED --expect-before ENABLED --apply --reason "<lý do>" --manual-order <handle> --confirm-code <6 SỐ>
  (lệnh có --action-id + --permit chỉ do executor của máy giữ khoá dựng — người không tự gõ)
  python scripts/google_ads_update.py --selftest
"""
import argparse
import getpass
import hashlib
import hmac
import io
import json
import math
import os
import platform
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from registry import product_code_shape  # noqa: E402

CRED = ROOT / "config" / "google-ads-credentials.json"
MICROS = 1_000_000

# ---- Trần cứng (Q6) — HẰNG SỐ, cố ý không đọc từ config.
MAX_BUDGET_STEP = 0.50          # |mới/cũ − 1| ≤ 50%
MAX_TCPA_STEP = 0.20            # |mới/cũ − 1| ≤ 20%
MAGNITUDE_MAX_RATIO = 50.0      # mới > 50× cũ → gần như chắc lỗi đơn vị (micros)
MAGNITUDE_MIN_RATIO = 0.02      # mới < 0,02× cũ
MAX_TCPA_KPI_RATIO = 1.2        # tCPA ≤ 1,2 × KPI (--kpi khi truyền; ghi thật: KPI tháng của ô từ control file)
INSTALL_GOAL = "OPTIMIZE_INSTALLS_TARGET_INSTALL_COST"  # tCPA chỉ đổi ở camp mục tiêu install (G09)
BACKOFF_SECONDS = (5, 30, 120)
READBACK_WAITS = (10, 60)
MONEY_TOLERANCE_MICROS = 10_000  # đọc lại khớp khi lệch < 0,01 đơn vị tiền

# Cùng bộ trường với google_ads_pull.load_app_map (app_id của campaign App ↔ sản phẩm).
APP_ID_FIELDS = ("play_package", "asc_app_id", "asa_adam_id")
# Chữ số ASCII + \Z: không nhận chữ số Unicode ('١٢٣…') hay xuống dòng cuối chuỗi.
ACTION_ID_RE = re.compile(r"^GA-([A-Z0-9]{2,8})-([0-9]{8})-([0-9]{2,4})\Z")
HANDLE_RE = re.compile(r"^[A-Za-z][A-Za-z0-9._-]{1,39}\Z")
STATUSES = ("ENABLED", "PAUSED")
FIELD_LABEL = {"target_cpa": "tCPA", "daily_budget": "Ngân sách/ngày", "status": "Trạng thái"}

# ---- Tạo campaign thử (06/11/2026) — HẰNG SỐ, cố ý không đọc từ config.
TEST_STATUS = "PAUSED"                                  # trạng thái khi tạo: cố định, không có cờ đổi
TEST_NAME_PREFIX = "[TEST] "
TEST_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 _.\-]{0,59}$")
TEST_BUDGET_CAP = {"VND": 100_000, "USD": 5}            # ngân sách ngày tối đa (đơn vị tiền tài khoản)
TEST_APP_STORES = (("play_package", "GOOGLE_APP_STORE"), ("asc_app_id", "APPLE_APP_STORE"))
TEST_NETWORK_KEYS = {"youtube": "targetYoutube", "display": "targetContentNetwork",
                     "search": "targetGoogleSearch", "partners": "targetSearchNetwork"}
# Thay chữ (LuongTD mở ngoại lệ 10/11/2026, SPEC v2 §E — hằng số trong mã, không chỉnh qua config)
TEXT_FIELD = "text_assets"
TEXT_FIELD_TYPES = ("HEADLINE", "DESCRIPTION")
TEXT_MAX_WIDTH = {"HEADLINE": 30, "DESCRIPTION": 90}   # độ rộng: chữ Đông Á (W/F) tính 2
TEXT_LIST_LEN = 5                                       # App ad: đúng 5 headline / 5 description
MAX_TEXT_LINES_CHANGED = 1                              # mỗi lần ghi đổi ĐÚNG một dòng
TEXT_REVIEW_BUSY = ("REVIEW_IN_PROGRESS", "UNDER_REVIEW")
TEST_GOAL_TCPA = "OPTIMIZE_INSTALLS_TARGET_INSTALL_COST"
TEST_GOAL_MAX = "OPTIMIZE_INSTALLS_WITHOUT_TARGET_INSTALL_COST"

# ---- Đổi khung (SPEC v3 §A.5.1 — LuongTD cấp quyền 11/11/2026: máy được TẠO camp / ad group / ad và TẠM DỪNG / BẬT
# LẠI; KHÔNG BAO GIỜ xoá). HẰNG SỐ, cố ý không đọc từ config — policy / control chỉ được siết thấp hơn.
# Không bao giờ xoá (LuongTD 11/11/2026): quét TOÀN payload ngay trước MỌI lần gửi, kể cả validateOnly (scan_payload).
FORBIDDEN_OP_KEYS = ("remove",)
FORBIDDEN_STATUS = ("REMOVED",)
PARTIAL_FAILURE = False
STRUCT_OP_WHITELIST = {            # loại operation trong mutateOperations → khoá con được phép
    "campaignBudgetOperation": ("create",),
    "campaignOperation": ("create",),             # update status/budget/tCPA/end_date vẫn đi đường lệnh đơn
    "campaignCriterionOperation": ("create",),    # chỉ LOCATION / LANGUAGE, negative luôn false
    "adGroupOperation": ("create",),
    "adGroupAdOperation": ("create",),
}
# OP_SCOPE: mỗi operation con phải trỏ cha là id tạm (-1, -2, …) dựng TRƯỚC nó trong CÙNG request (criterion → camp
# tạm; ad group → camp tạm, hoặc camp chứa = --campaign-id với lệnh tạo ad group; ad → ad group tạm). Lệch → OP_SCOPE.
# Tập ĐÓNG service writer được gọi (đường REST → tên RPC). Ngoài tập → SERVICE_FORBIDDEN, không gửi gì.
REST_SERVICES = {
    "googleAds:searchStream": "GoogleAdsService.SearchStream",
    "googleAds:search": "GoogleAdsService.Search",
    "googleAds:mutate": "GoogleAdsService.Mutate",
    "campaigns:mutate": "CampaignService.MutateCampaigns",
    "campaignBudgets:mutate": "CampaignBudgetService.MutateCampaignBudgets",
    "adGroups:mutate": "AdGroupService.MutateAdGroups",
    "adGroupAds:mutate": "AdGroupAdService.MutateAdGroupAds",
    "ads:mutate": "AdService.MutateAds",          # đường --text-swap có sẵn (sửa chữ tại chỗ)
}
SERVICE_ALLOWLIST = ("GoogleAdsService.SearchStream", "GoogleAdsService.Search", "GoogleAdsService.Mutate",
                     "CampaignService.MutateCampaigns", "CampaignBudgetService.MutateCampaignBudgets",
                     "AdGroupService.MutateAdGroups", "AdGroupAdService.MutateAdGroupAds", "AdService.MutateAds")
TEST_END_REQUIRED = True           # camp test / camp chuyên đề có end_after: bắt buộc end_date_time
MAX_BUDGET_CUM28_X = 2.0           # ngân sách mới ≤ 2,0 × ngân sách thấp nhất 28 ngày (sổ writer + live) — §B
HARD_CELL_DAILY_CEILING_X = 1.5    # Σ ngân sách ngày live của các camp ENABLED trong ô sau lệnh (bật / tăng)
                                   # ≤ 1,5 × ngân sách tháng ô ÷ số ngày tháng (khuôn HARD_MONTH_CEILING của ASA)
TEST_LOG_LOOKBACK_MONTHS = 3       # đọc sổ writer 3 tháng để thấy mọi test còn mở (≤ 42 ngày)
CREATE_CAMPAIGN_STATUS = "PAUSED"
CREATE_AD_GROUP_STATUS_IN_NEW_CAMPAIGN = "ENABLED"
CREATE_AD_GROUP_STATUS_IN_LIVE = "PAUSED"
CREATE_AD_STATUS = "ENABLED"
NEW_AD_HEADLINES = (2, 5)          # min, max (Ad Strength: thiếu 2 headline + 1 description → Incomplete)
NEW_AD_DESCRIPTIONS = (1, 5)
MAX_AD_GROUPS_PER_CLONE = 5
MAX_AD_GROUPS_PER_CAMPAIGN = 50    # status ≠ REMOVED, kể cả PAUSED (Google: 100/App campaign)
MAX_CRITERIA_PER_CLONE = 200
MAX_NEW_CAMPAIGNS = {"1d": 1, "7d": 3, "30d": 8}      # theo sản phẩm
MAX_NEW_AD_GROUPS = {"1d": 3, "7d": 10, "30d": 30}    # gồm ad group trong camp nhân bản
MAX_STRUCT_STATUS_WRITES_1D = 20                        # tạm dừng / bật ad group, ad trong một ngày / sản phẩm
NEW_CAMPAIGN_BUDGET_MAX_X_CELL_DAILY = 1.1              # ≤ 1,1 × ngân sách tháng ô ÷ số ngày tháng
TEST_SHARE_MAX = 0.20                                   # tổng cam kết test của ô ≤ 20% ngân sách tháng ô
TEST_DAILY_MAX_X_CELL_DAILY = 0.5                       # ngân sách ngày camp test ≤ 0,5 × ngân sách ngày bình quân ô
TEST_MAX_PLANNED_DAYS = 42                              # 28 + một lần kéo dài 14
MACHINE_CAMPAIGN_NAME_RE = r"^(\[TEST\] |\[AP\] )[A-Za-z0-9][A-Za-z0-9 _.\-]{0,80}_ap[0-9a-f]{8}$"
MACHINE_AD_GROUP_NAME_RE = r"^[a-z][a-z_]{0,15}_[A-Za-z-]{2,10}_ap[0-9a-f]{8}$"   # <chủ đề>_<mã ngôn ngữ>_ap<intent8>
STRUCT_API_OPS_PER_WRITE = 15      # 5 truy vấn đọc cây + tìm tên + validate + ghi + đọc lại (quota của engine)
# Cờ đổi khung → field trên sổ (hợp đồng I5, uac_autopilot.types)
STRUCT_FIELDS = {"clone": "campaign_clone", "ad_group": "ad_group_create", "ad_group_status": "ad_group_status",
                 "ad_status": "ad_status", "end_date": "end_date"}
CREATE_MODES = ("clone", "ad_group")
# Luật được ghi lệnh đổi khung (6 STRUCT_* + 5 T_* + lệnh hoàn); lệnh TẠO chỉ từ luật tạo
STRUCT_CREATE_RULES = frozenset({"STRUCT_THEMATIC_CAMP", "STRUCT_KEY_CONTENT", "T_OPEN", "T_MERGE"})
STRUCT_WRITE_RULES = STRUCT_CREATE_RULES | frozenset({
    "STRUCT_ENABLE", "STRUCT_PAUSE_LOSER", "STRUCT_DISAPPROVED_PAUSE", "STRUCT_OVERLAP_PAUSE", "T_BRAKE", "T_EXTEND",
    "T_CLOSE", "WATCH_ROLLBACK", "WATCH_HALF_ROLLBACK", "EMAIL_ROLLBACK", "STOP_ROLLBACK"})
STRUCT_PURPOSES = ("thematic", "key_content", "template", "split", "test", "merge")   # = structops.PURPOSES
STRUCT_CAP_WINDOWS = (("1d", 1, "STRUCT_CAP_DAY"), ("7d", 7, "STRUCT_CAP_WEEK"), ("30d", 30, "STRUCT_CAP_MONTH"))
# Kết cục RESULT của lệnh tạo coi như ĐÃ (hoặc có thể đã) tạo — đếm test / nhận camp của máy
CREATED_OUTCOMES = frozenset({"APPLIED", "ALREADY_APPLIED", "UNKNOWN_NEEDS_RECONCILE", "READBACK_MISMATCH",
                              "READBACK_UNKNOWN"})
DONE_OUTCOMES = frozenset({"APPLIED", "ALREADY_APPLIED"})
TEST_ID_RE = re.compile(r"^GA-([A-Z0-9]{2,8})-([0-9]{8})-(9[0-9]{3})\Z")   # mã test: đuôi 9000–9999 (§D.1)
END_DATE_NONE = "NONE"             # --expect-before của --end-date khi camp chưa có hạn
END_DATE_FAR_YEAR = 2037           # Google trả end_date_time mặc định ~2037-12-30 cho camp không có hạn

EXIT_OK, EXIT_REFUSED, EXIT_READBACK, EXIT_API = 0, 2, 3, 4
ALREADY_APPLIED = "ALREADY_APPLIED"
UNKNOWN = "UNKNOWN_NEEDS_RECONCILE"

# ---- Uỷ quyền ghi thật (P0b) — đối chiếu sổ máy của UAC Autopilot.
PERMIT_RE = re.compile(r"^[0-9a-f]{64}\Z")
CONFIRM_CODE_RE = re.compile(r"^[0-9]{6}\Z")
MAX_CONFIRM_FAILURES = 5        # mã sai của cùng người trên cùng sản phẩm trong cửa sổ hạn mã → khoá
CONFIRM_WINDOW_MINUTES = 30     # = approvals.MANUAL_CONFIRM_MINUTES (selftest 63 kiểm hai số bằng nhau)
# Sự kiện sổ mà sau nó action không bao giờ được ghi (lần) nữa.
LEDGER_TERMINAL_EVENTS = frozenset({
    "EXECUTED", "ALREADY_APPLIED", "ABORTED", "REFUSED", "FAILED", "UNKNOWN", "READBACK_MISMATCH", "BLOCKED",
    "EXPIRED", "STALE", "REJECTED", "VETOED", "SUPERSEDED", "ROLLED_BACK"})


class Refused(Exception):
    """Guard từ chối — không gửi lệnh ghi nào."""

    def __init__(self, code, msg):
        super().__init__(msg)
        self.code = code


class ApiError(Exception):
    def __init__(self, msg, status=None):
        super().__init__(msg)
        self.status = status


class TransportTimeout(Exception):
    """Mất kết nối / quá giờ — không biết Google đã nhận lệnh hay chưa."""


class RecheckAbort(Exception):
    """Đọc lại trước khi gửi lại thất bại hoặc live đã bị đổi chỗ khác — dừng, không gửi nữa."""


# ------------------------------------------------------------------ HTTP
def root_redirected():
    """True khi gốc repo mà registry/product phân giải (đi theo CLAUDE_PROJECT_DIR) KHÁC gốc của chính file này.
    Khi đó khoá HMAC của máy, sổ máy, projects.json, control file, sổ writer đều có thể là của cây khác trong khi chìa
    Google Ads (CRED) vẫn là chìa thật — writer không ghi thật trong trạng thái này."""
    try:
        import registry
        here = Path(registry.repo_root()).resolve()
    except Exception:  # noqa: BLE001 — không biết gốc = coi như bị đổi
        return True
    return os.path.normcase(str(here)) != os.path.normcase(str(ROOT))


def _is_real_google(transport):
    """Transport đi tới Google thật: requests_transport, hoặc phương thức của client đánh dấu REAL_GOOGLE
    (client thật của executor). Client giả của selftest không có dấu này."""
    if transport is requests_transport:
        return True
    owner = getattr(transport, "__self__", None)
    return bool(getattr(owner, "REAL_GOOGLE", False) or getattr(transport, "REAL_GOOGLE", False))


def requests_transport(url, *, headers=None, json_body=None, data=None, timeout=60):
    """Tầng HTTP thật → (status, text, headers). Selftest thay bằng bản giả.

    Chốt cuối: lệnh ghi THẬT (mutate validateOnly=false) không bao giờ rời máy khi gốc repo bị đổi."""
    if isinstance(json_body, dict) and (json_body.get("operations") is not None
                                        or json_body.get("mutateOperations") is not None) \
            and json_body.get("validateOnly") is not True and root_redirected():
        raise Refused("ROOT_REDIRECTED", "Gốc repo đang trỏ khác gốc của writer (CLAUDE_PROJECT_DIR) — không gửi lệnh "
                                         "ghi thật.")
    import requests
    try:
        r = requests.post(url, headers=headers, json=json_body, data=data, timeout=timeout)
    except requests.RequestException as exc:  # quá giờ, đứt kết nối, đứt giữa phản hồi…
        raise TransportTimeout(f"{type(exc).__name__}: {exc}") from exc
    return r.status_code, r.text, dict(r.headers)


def _retryable(status, text):
    return status == 429 or status >= 500 or "RESOURCE_EXHAUSTED" in (text or "")


def _so():
    """Lõi cấu trúc dùng chung (autopilot_core.structops — hàm thuần, không import engine). Nạp trễ: lõi hỏng thì mọi
    lệnh ghi bị từ chối (đọc lỗi = từ chối) mà không làm hỏng việc nạp writer."""
    from autopilot_core import structops
    return structops


def scan_payload(body, *, struct=False, real_parents=None):
    """I1 — quét TOÀN payload ngay trước MỌI lần gửi (kể cả validateOnly) bằng hằng số CỦA writer. Vi phạm → Refused,
    không gửi gì: khoá thao tác xoá / trạng thái xoá → REMOVE_FORBIDDEN; partialFailure khác false →
    PARTIAL_FAILURE_FORBIDDEN; (struct = lời gọi nhiều operation) loại operation ngoài STRUCT_OP_WHITELIST, operation
    không gắn đúng cha là id tạm dựng trước trong cùng request, criterion negative ≠ false → OP_SCOPE. `real_parents` =
    cha thật được phép theo loại operation (camp chứa = --campaign-id của lệnh tạo ad group)."""
    try:
        so = _so()
        found = so.scan_forbidden(body, op_keys=FORBIDDEN_OP_KEYS, status_values=FORBIDDEN_STATUS,
                                  op_whitelist=STRUCT_OP_WHITELIST if struct else None, temp_parent_only=bool(struct),
                                  real_parents=real_parents)
        codes = so.violation_codes(found)
    except Exception as exc:  # noqa: BLE001 — không quét được = không gửi
        raise Refused("REMOVE_FORBIDDEN", f"Không quét được payload trước khi gửi ({type(exc).__name__}) — không gửi "
                                          "gì.") from exc
    if not found:
        return
    detail = "; ".join(str(x) for x in found)[:600]
    if codes & {"REMOVE_KEY", "REMOVED_STATUS", "BODY_KEY"}:
        raise Refused("REMOVE_FORBIDDEN", f"Payload có thao tác / trạng thái xoá — máy KHÔNG BAO GIỜ xoá: {detail}")
    if "PARTIAL_FAILURE" in codes:
        raise Refused("PARTIAL_FAILURE_FORBIDDEN", f"partialFailure phải luôn false (lời gọi nguyên tử): {detail}")
    raise Refused("OP_SCOPE", f"Operation ngoài danh sách trắng hoặc không gắn đúng cha tạm trong cùng request: "
                              f"{detail}")


# --------------------------------------------------------------- sản phẩm
def load_projects():
    from registry import _load
    cfg = _load("projects.json")
    return cfg.get("projects") or {}


def _acct(x):
    return str(x).replace("-", "").strip()


def product_spec(code, projects):
    """Định danh sản phẩm đọc từ khai báo — không có giá trị gõ cứng nào."""
    norm = product_code_shape(code) if code else None
    if not norm or not isinstance(projects.get(norm), dict):
        raise Refused("PRODUCT_UNKNOWN",
                      f"Mã sản phẩm '{code}' sai dạng hoặc chưa khai trong config/projects.json.")
    meta = projects[norm]
    accounts = []
    for a in [meta.get("google_ads_customer_id")] + list(meta.get("google_ads_accounts") or []):
        if a and _acct(a) not in accounts:
            accounts.append(_acct(a))
    if not accounts:
        raise Refused("PRODUCT_NO_ACCOUNT",
                      f"Sản phẩm {norm} chưa khai `google_ads_customer_id` / `google_ads_accounts`.")
    app_ids = {str(meta.get(k)).strip() for k in APP_ID_FIELDS if str(meta.get(k) or "").strip()}
    if not app_ids:
        raise Refused("PRODUCT_NO_APP_ID",
                      f"Sản phẩm {norm} chưa khai {' / '.join(APP_ID_FIELDS)} — không kiểm được app_id.")
    return {"code": norm, "name": meta.get("name") or norm, "accounts": accounts, "app_ids": app_ids}


def direct_access_accounts(projects):
    """Tài khoản đăng nhập TRỰC TIẾP (không qua MCC) — chép từ google_ads_pull.direct_access_accounts.

    Quyết định theo TÀI KHOẢN: sản phẩm nào khai `google_ads_direct_access: true` thì mọi tài khoản
    của nó bỏ header MCC; gửi `login-customer-id` cho tài khoản này là 403 USER_PERMISSION_DENIED.
    """
    out = set()
    for meta in projects.values():
        if isinstance(meta, dict) and meta.get("google_ads_direct_access"):
            out.update(_acct(a) for a in (meta.get("google_ads_accounts") or []))
            if meta.get("google_ads_customer_id"):
                out.add(_acct(meta["google_ads_customer_id"]))
    return out


def build_headers(creds, token, account, direct_accounts):
    h = {"Authorization": f"Bearer {token}", "developer-token": creds["developer_token"]}
    if creds.get("login_customer_id") and _acct(account) not in direct_accounts:
        h["login-customer-id"] = _acct(creds["login_customer_id"])
    return h


CRED_SHARED = ROOT / "config" / "google_ads_oauth_client.json"
CRED_REQUIRED = ("client_id", "client_secret", "refresh_token", "developer_token")
# Khoá writer được lấy từ lớp ghép (lớp commit / biến GOOGLE_ADS_DEVELOPER_TOKEN) khi file local thiếu — CHỈ danh tính
# OAuth + developer token; khoá khác của lớp commit (api_version…) không đổi hành vi writer (file đó ngoài engine_sha).
CRED_FROM_LAYERS = ("client_id", "client_secret", "developer_token")


def load_creds():
    """Chìa Google Ads = HAI lớp ghép lúc chạy (scripts/google_ads_creds.py, cùng đường với google_ads_pull): lớp commit
    config/google_ads_oauth_client.json (client_id/secret) + lớp local config/google-ads-credentials.json (developer_token
    + refresh_token của máy này; local thắng). File local kiểu cũ còn đủ khoá vẫn chạy y như trước. Thiếu file local, đọc
    lỗi hoặc thiếu khoá cần cho auth → từ chối TRƯỚC khi mở kết nối (không KeyError giữa chừng — phanh cũng không ghi
    được nên báo rõ để người sửa chìa)."""
    if not CRED.exists():
        raise Refused("NO_CREDENTIALS",
                      "Thiếu config/google-ads-credentials.json — chìa Google Ads chưa có trên máy này.")
    from google_ads_creds import load as _load_two_layers, missing as _missing, read_local as _read_local  # noqa: PLC0415
    try:
        creds = dict(_read_local(CRED))
        merged = _load_two_layers(local=CRED, shared=CRED_SHARED)
    except (OSError, ValueError, TypeError) as exc:
        raise Refused("NO_CREDENTIALS", f"Không đọc được chìa Google Ads ({type(exc).__name__}) — kiểm "
                                        "config/google-ads-credentials.json + config/google_ads_oauth_client.json.")
    for k in CRED_FROM_LAYERS:
        if _missing(creds, (k,)) and not _missing(merged, (k,)):
            creds[k] = merged[k]
    miss = _missing(creds, CRED_REQUIRED)
    if miss:
        raise Refused("NO_CREDENTIALS", f"Chìa Google Ads thiếu {', '.join(miss)} (sau khi ghép lớp commit "
                                        "google_ads_oauth_client.json + lớp local google-ads-credentials.json) — chạy "
                                        "scripts/google_ads_oauth.py trên máy này.")
    return creds


# ------------------------------------------------------------------- API
class Api:
    """Một tài khoản Google Ads. HTTP và `sleep` tiêm vào được để kiểm offline."""

    def __init__(self, creds, account, direct_accounts, transport=requests_transport, sleep=time.sleep):
        self.creds, self.account = creds, _acct(account)
        self.direct = self.account in direct_accounts
        self.direct_accounts = direct_accounts
        self.transport, self.sleep = transport, sleep
        self.base = (f"https://googleads.googleapis.com/{creds.get('api_version', 'v24')}"
                     f"/customers/{self.account}")
        self.token = None
        self.slept, self.request_ids, self.retries = [], [], 0
        self.unsure_real_sends = 0  # lượt ghi thật mà Google có thể đã nhận (quá giờ / 5xx / 200 hỏng)

    def auth(self):
        c = self.creds
        try:
            status, text, _ = self.transport("https://oauth2.googleapis.com/token", data={
                "client_id": c["client_id"], "client_secret": c["client_secret"],
                "refresh_token": c["refresh_token"], "grant_type": "refresh_token"})
        except TransportTimeout as exc:
            raise ApiError(f"Không lấy được access token: {exc}") from exc
        if status != 200:
            raise ApiError(f"Không lấy được access token: HTTP {status} {(text or '')[:300]}", status)
        try:
            self.token = json.loads(text)["access_token"]
        except (ValueError, KeyError, TypeError) as exc:
            raise ApiError(f"Phản hồi token không hợp lệ: {(text or '')[:200]}") from exc

    def headers(self):
        if self.token is None:
            self.auth()
        return build_headers(self.creds, self.token, self.account, self.direct_accounts)

    def _post(self, url, body, recheck=None, real=False):
        """`recheck` (chỉ ghi thật) chạy trước mỗi lần gửi lại: True → ALREADY_APPLIED; ném
        RecheckAbort → dừng hẳn. `real` = lượt gửi có thể làm Google đổi giá trị.

        Chỉ gọi service trong SERVICE_ALLOWLIST (tập đóng, SPEC v3 I1) — ngoài tập → SERVICE_FORBIDDEN, không gửi gì."""
        svc = REST_SERVICES.get(str(url).rsplit("/", 1)[-1]) if str(url).startswith(self.base + "/") else None
        if svc not in SERVICE_ALLOWLIST:
            raise Refused("SERVICE_FORBIDDEN", f"Lời gọi {str(url).rsplit('/', 1)[-1]} nằm ngoài tập service writer "
                                               "được gọi — không gửi gì.")
        last = None
        last_status = None
        for i in range(len(BACKOFF_SECONDS) + 1):
            if i and recheck is not None and recheck():
                return ALREADY_APPLIED
            try:
                status, text, hdrs = self.transport(url, headers=self.headers(), json_body=body)
            except TransportTimeout as exc:
                last = f"mất kết nối/quá giờ: {exc}"
                last_status = None
                self.unsure_real_sends += int(real)
            else:
                rid = (hdrs or {}).get("request-id") or (hdrs or {}).get("Request-Id")
                if rid:
                    self.request_ids.append(rid)
                if status == 200:
                    if not (text or "").strip():
                        return {}
                    try:
                        return json.loads(text)
                    except ValueError as exc:
                        self.unsure_real_sends += int(real)
                        raise ApiError(f"HTTP 200 nhưng phản hồi không phải JSON: {text[:200]}", 200) from exc
                if not _retryable(status, text):
                    raise ApiError(f"HTTP {status} {(text or '')[:4000]}", status)
                if status >= 500:
                    self.unsure_real_sends += int(real)
                last = f"HTTP {status} {(text or '')[:300]}"
                last_status = status
            if i < len(BACKOFF_SECONDS):
                self.retries += 1
                self.slept.append(BACKOFF_SECONDS[i])
                self.sleep(BACKOFF_SECONDS[i])
        # mang mã HTTP cuối (vd 429): người gọi chỉ coi là "Google đã từ chối" khi KHÔNG có lượt gửi mơ hồ nào
        # (unsure_real_sends == 0) VÀ đọc live thấy vẫn bằng giá trị trước
        raise ApiError(f"Hết {len(BACKOFF_SECONDS)} lượt thử lại — lỗi cuối: {last}", last_status)

    def search(self, query):
        data = self._post(f"{self.base}/googleAds:searchStream", {"query": query})
        return [x for ch in (data or []) for x in ch.get("results", [])]

    def mutate(self, service, op, validate_only, recheck=None):
        body = {"operations": [op], "validateOnly": bool(validate_only)}
        scan_payload(body)                    # I1: quét trước MỌI lần gửi, kể cả validateOnly
        return self._post(f"{self.base}/{service}:mutate", body, recheck=recheck, real=not validate_only)

    def mutate_batch(self, ops, validate_only, recheck=None, real_parents=None):
        """Một lời gọi nguyên tử nhiều operation (GoogleAdsService.Mutate, id tạm âm, cha trước con). partialFailure
        luôn false (hằng số); payload qua scan_payload (danh sách trắng + OP_SCOPE) trước mọi lần gửi."""
        body = {"mutateOperations": ops, "partialFailure": PARTIAL_FAILURE, "validateOnly": bool(validate_only)}
        scan_payload(body, struct=True, real_parents=real_parents)
        return self._post(f"{self.base}/googleAds:mutate", body, recheck=recheck, real=not validate_only)


# --------------------------------------------------- đọc / kiểm / ghi / đọc lại
def read_campaign(api, campaign_id):
    q = ("SELECT customer.currency_code, campaign.id, campaign.name, campaign.status, "
         "campaign.bidding_strategy_type, campaign.bidding_strategy, "
         "campaign.target_cpa.target_cpa_micros, campaign.app_campaign_setting.app_id, "
         "campaign.app_campaign_setting.bidding_strategy_goal_type, "
         "campaign.campaign_budget, campaign_budget.amount_micros, campaign_budget.explicitly_shared, "
         "campaign_budget.reference_count, campaign.end_date_time "
         f"FROM campaign WHERE campaign.id = {int(campaign_id)}")
    rows = api.search(q)
    if not rows:
        raise Refused("CAMPAIGN_NOT_FOUND", f"Không thấy campaign {campaign_id} trong tài khoản {api.account}.")
    row = rows[0]
    camp, bud, cust = row.get("campaign", {}), row.get("campaignBudget", {}), row.get("customer", {})
    refs = bud.get("referenceCount")
    return {
        "end_date": _end_date_of(camp.get("endDateTime")),    # hạn phía nền tảng (None = không có hạn)
        "id": str(camp.get("id") or campaign_id),
        "name": camp.get("name"),
        "status": camp.get("status"),
        "bidding": camp.get("biddingStrategyType"),
        "portfolio": camp.get("biddingStrategy") or "",
        "app_id": str((camp.get("appCampaignSetting") or {}).get("appId") or ""),
        "goal": (camp.get("appCampaignSetting") or {}).get("biddingStrategyGoalType") or "",
        "currency": cust.get("currencyCode") or "",
        "tcpa_micros": int((camp.get("targetCpa") or {}).get("targetCpaMicros", 0) or 0),
        "budget_resource": camp.get("campaignBudget") or bud.get("resourceName") or "",
        "budget_micros": int(bud.get("amountMicros", 0) or 0),
        "budget_explicitly_shared": bool(bud.get("explicitlyShared")),
        "budget_reference_count": int(refs) if refs not in (None, "") else None,  # thiếu = không biết
    }


def live_value(cur, field):
    return {"target_cpa": cur["tcpa_micros"], "daily_budget": cur["budget_micros"],
            "status": cur["status"]}[field]


def to_target(field, value):
    """Giá trị đích ở dạng so sánh được với live: micros (int) cho tiền, chuỗi cho trạng thái."""
    if field == "status":
        return str(value).upper()
    return int(round(float(value) * MICROS))


def same_value(field, a, b):
    if field == "status":
        return str(a) == str(b)
    return abs(int(a) - int(b)) < MONEY_TOLERANCE_MICROS


def check_guards(cur, product, field, target, *, currency=None, expect_before=None, kpi_micros=None):
    """Mọi guard cấp writer trên giá trị LIVE. Trả % bước (None với trạng thái); sai → Refused.

    `kpi_micros` (tuỳ chọn ở P0a, executor P0b truyền bắt buộc): tCPA đích ≤ MAX_TCPA_KPI_RATIO × KPI."""
    if not cur["currency"]:
        raise Refused("CURRENCY_UNKNOWN", "Không đọc được customer.currency_code — từ chối.")
    if currency and currency.strip().upper() != cur["currency"].upper():
        raise Refused("CURRENCY_MISMATCH",
                      f"Tiền tệ tài khoản là {cur['currency']}, không phải {currency.upper()} như đã khai.")
    if not cur["app_id"]:
        raise Refused("APP_ID_MISSING", "Campaign không có app_id (không phải campaign App) — từ chối.")
    if cur["app_id"] not in product["app_ids"]:
        raise Refused("APP_NOT_IN_PRODUCT",
                      f"Campaign chạy app {cur['app_id']} — không thuộc sản phẩm {product['code']} "
                      f"({', '.join(sorted(product['app_ids']))}).")
    if cur["status"] == "REMOVED":
        raise Refused("CAMPAIGN_REMOVED", "Campaign đã bị xoá — không đổi được.")
    if field == "target_cpa":
        if cur["bidding"] != "TARGET_CPA":
            raise Refused("BIDDING_NOT_TCPA",
                          f"Campaign đang dùng chiến lược {cur['bidding']}, không phải TARGET_CPA — không đặt tCPA được.")
        if cur["portfolio"]:
            raise Refused("PORTFOLIO_BIDDING",
                          f"Campaign dùng chiến lược giá thầu danh mục ({cur['portfolio']}) — đổi sẽ lan sang campaign khác.")
        if cur.get("goal") != INSTALL_GOAL:
            raise Refused("GOAL_NOT_INSTALL",
                          f"Mục tiêu campaign là {cur.get('goal') or '?'}, không phải install ({INSTALL_GOAL}) — "
                          "tCPA khác thang, writer không đổi.")
        if kpi_micros is not None and target > MAX_TCPA_KPI_RATIO * kpi_micros + MONEY_TOLERANCE_MICROS:
            raise Refused("TCPA_OVER_KPI_CAP",
                          f"tCPA {fmt_value(field, target)} vượt trần cứng {MAX_TCPA_KPI_RATIO:g} × KPI "
                          f"({fmt_value(field, MAX_TCPA_KPI_RATIO * kpi_micros)}).")
    if field == "daily_budget":
        if not cur["budget_resource"]:
            raise Refused("BUDGET_MISSING", "Campaign không có ngân sách riêng để đổi.")
        if cur["budget_reference_count"] is None:
            raise Refused("BUDGET_REFCOUNT_UNKNOWN",
                          "Không đọc được số campaign đang dùng ngân sách này — không chắc ngân sách riêng, từ chối.")
        if cur["budget_explicitly_shared"] or cur["budget_reference_count"] > 1:
            raise Refused("BUDGET_SHARED",
                          f"Ngân sách đang dùng CHUNG ({cur['budget_reference_count']} campaign) — đổi sẽ lan "
                          "sang campaign khác, script từ chối.")
    live = live_value(cur, field)
    if expect_before is not None:
        exp = to_target(field, expect_before)
        if not same_value(field, exp, live):
            raise Refused("CAS_MISMATCH",
                          f"Giá trị live ({fmt_value(field, live)}) khác giá trị trước đã lên kế hoạch "
                          f"({fmt_value(field, exp)}) — huỷ, lập lại kế hoạch.")
    if field == "status":
        if target not in STATUSES:
            raise Refused("BAD_STATUS", f"Trạng thái chỉ nhận {' / '.join(STATUSES)}.")
        return None
    if target <= 0:
        raise Refused("VALUE_NONPOSITIVE", "Giá trị tiền phải > 0.")
    if live <= 0:
        raise Refused("CURRENT_UNKNOWN",
                      f"{FIELD_LABEL[field]} hiện tại = 0 — không tính được bước, từ chối.")
    ratio = target / live
    if ratio > MAGNITUDE_MAX_RATIO or ratio < MAGNITUDE_MIN_RATIO:
        raise Refused("MAGNITUDE",
                      f"Giá trị mới gấp {ratio:.4g}× giá trị hiện tại — gần như chắc lỗi đơn vị, từ chối.")
    cap = MAX_TCPA_STEP if field == "target_cpa" else MAX_BUDGET_STEP
    step = ratio - 1
    if abs(step) > cap + 1e-9:
        raise Refused("STEP_CAP",
                      f"Bước {step * 100:+.1f}% vượt trần cứng ±{cap * 100:.0f}% cho {FIELD_LABEL[field]}.")
    return round(step * 100, 2)


def build_op(account, cur, field, target):
    """(service, operation) cho đúng MỘT trường."""
    if field == "daily_budget":
        return "campaignBudgets", {"updateMask": "amountMicros",
                                   "update": {"resourceName": cur["budget_resource"],
                                              "amountMicros": str(int(target))}}
    res = f"customers/{_acct(account)}/campaigns/{cur['id']}"
    if field == "target_cpa":
        return "campaigns", {"updateMask": "targetCpa.targetCpaMicros",
                             "update": {"resourceName": res, "targetCpa": {"targetCpaMicros": str(int(target))}}}
    return "campaigns", {"updateMask": "status", "update": {"resourceName": res, "status": target}}


def mutate_one(api, service, op, validate_only, recheck=None):
    """Gửi một operation. Trả "OK" hoặc ALREADY_APPLIED (khi đọc lại trước lần gửi lại thấy đã đạt)."""
    out = api.mutate(service, op, validate_only, recheck=None if validate_only else recheck)
    return ALREADY_APPLIED if out is ALREADY_APPLIED else "OK"


def readback(api, campaign_id, field, target, waits=READBACK_WAITS):
    """Đọc lại ngay, rồi sau từng mốc chờ. Trả (khớp?, giá trị live cuối)."""
    live = None
    for i in range(len(waits) + 1):
        if i:
            api.sleep(waits[i - 1])
            api.slept.append(waits[i - 1])
        live = live_value(read_campaign(api, campaign_id), field)
        if same_value(field, live, target):
            return True, live
    return False, live


# ------------------------------------------------------------- định dạng / sổ
def fmt_value(field, v):
    if v is None:
        return "—"
    if field == "status":
        return str(v)
    v = int(v)
    return f"{v / MICROS:,.0f}" if v % MICROS == 0 else f"{v / MICROS:,.2f}"


def _units(field, v):
    if v is None or field == "status":
        return v
    return int(v) / MICROS


def writer_sha256():
    try:
        return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    except Exception:
        return ""


def log_file(code, ts, log_dir=None):
    """Sổ của sản phẩm; `code=None` (không phân giải được sản phẩm) → sổ chung ở Portfolio.

    `log_dir` chỉ nhận qua tham số hàm (selftest) — CLI không có cờ đổi chỗ ghi sổ."""
    name = f"{ts[:7]}.jsonl"
    if log_dir:
        d = Path(log_dir) if code else Path(log_dir) / "_unscoped"
        d.mkdir(parents=True, exist_ok=True)
        return d / name
    if code:
        from product import audited_dir
        return audited_dir("uac-autopilot", "writer_log", code=code, ensure=True) / name
    from product import portfolio_dir
    return portfolio_dir("Audited", "uac-autopilot", "writer_log", ensure=True) / name


def _writer_root_log(ts):
    """Sổ chung (Portfolio) của writer dưới ROOT của CHÍNH file này — dùng khi gốc repo bị đổi (ROOT_REDIRECTED)."""
    import registry
    from product import portfolio_dir
    rel = portfolio_dir("Audited", "uac-autopilot", "writer_log").resolve().relative_to(
        Path(registry.repo_root()).resolve())
    d = ROOT / rel
    d.mkdir(parents=True, exist_ok=True)
    return d / f"{ts[:7]}.jsonl"


def append_log(path, record):
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
        f.flush()
        os.fsync(f.fileno())


# ------------------------------------------------------------------- CLI
def build_parser():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", "-P", help="Mã sản phẩm (bắt buộc; lượt chạy thử nhận cả PROJECT_CODE)")
    ap.add_argument("--account", help="Customer ID 10 số, không gạch (bỏ trống khi sản phẩm chỉ có 1 tài khoản)")
    ap.add_argument("--campaign-id")
    ap.add_argument("--target-cpa", type=float, help="tCPA mới, đơn vị tiền tài khoản")
    ap.add_argument("--daily-budget", type=float, help="Ngân sách ngày mới, đơn vị tiền tài khoản")
    ap.add_argument("--status", choices=list(STATUSES))
    ap.add_argument("--currency", help="Tiền tệ kỳ vọng (vd mã ISO) — lệch với tài khoản live thì từ chối")
    ap.add_argument("--expect-before",
                    help="So-và-đặt: giá trị live phải bằng số này, lệch thì từ chối (bắt buộc với --apply)")
    ap.add_argument("--kpi", type=float,
                    help=f"KPI CPI của ô (đơn vị tiền tài khoản) — tCPA > {MAX_TCPA_KPI_RATIO:g} × KPI bị từ chối")
    ap.add_argument("--create-test-campaign", action="store_true",
                    help="TẠO MỘT campaign App thử, luôn PAUSED (chỉ lệnh tay). Đi cùng --app-id --name --daily-budget")
    ap.add_argument("--app-id", help="Tạo campaign thử: app_id (phải là app của sản phẩm; bỏ trống khi sản phẩm chỉ có 1 app)")
    ap.add_argument("--name", help=f"Tạo campaign thử: tên campaign (tự gắn tiền tố \"{TEST_NAME_PREFIX}\")")
    ap.add_argument("--youtube-only", action="store_true",
                    help="Tạo campaign thử: gửi cài đặt mạng chỉ YouTube (Google tự trả lời campaign App có nhận không)")
    ap.add_argument("--network-set",
                    help="Tạo campaign thử: đặt riêng từng mạng, vd youtube=true,display=false "
                         f"(khoá: {', '.join(TEST_NETWORK_KEYS)}; không dùng chung với --youtube-only)")
    ap.add_argument("--text-swap", action="store_true",
                    help="THAY MỘT dòng chữ (headline/description) của MỘT ad App (LuongTD mở 10/11/2026) — đi cùng "
                         "--ad-id --field-type --text-file; ghi thật chỉ qua executor (--action-id + --permit)")
    ap.add_argument("--ad-id", help="Thay chữ: mã ad (ad_group_ad.ad.id) thuộc --campaign-id")
    ap.add_argument("--field-type", choices=list(TEXT_FIELD_TYPES), help="Thay chữ: HEADLINE hoặc DESCRIPTION")
    ap.add_argument("--text-file", help="Thay chữ: tệp JSON {\"before\": [5 dòng], \"after\": [5 dòng]} (chữ không đi "
                                        "qua dòng lệnh)")
    ap.add_argument("--text-restore", action="store_true",
                    help="Thay chữ: lệnh HOÀN về danh sách cũ (ghi thật: sổ phải chứng minh danh sách đích = danh "
                         "sách trước của lệnh cha)")
    ap.add_argument("--clone-campaign", action="store_true",
                    help="ĐỔI KHUNG (LuongTD 11/11/2026): NHÂN BẢN camp --campaign-id (nguồn) theo --spec-file — camp "
                         "mới luôn PAUSED; ghi thật chỉ qua executor (--action-id + --permit)")
    ap.add_argument("--create-ad-group", action="store_true",
                    help="ĐỔI KHUNG: tạo MỘT ad group + MỘT App ad trong camp --campaign-id theo --spec-file (PAUSED "
                         "khi camp đang chạy); ghi thật chỉ qua executor")
    ap.add_argument("--spec-file", help="Đổi khung: tệp JSON spec của lệnh tạo (chỉ dữ liệu; khoá lạ bị từ chối)")
    ap.add_argument("--ad-group-id", help="Đổi khung: ad group (thuộc --campaign-id) của --ad-group-status / --ad-status")
    ap.add_argument("--ad-group-status", choices=list(STATUSES),
                    help="Đổi khung: tạm dừng / bật MỘT ad group (kèm --campaign-id --ad-group-id --expect-before)")
    ap.add_argument("--ad-status", choices=list(STATUSES),
                    help="Đổi khung: tạm dừng / bật MỘT ad (kèm --campaign-id --ad-group-id --ad-id --expect-before)")
    ap.add_argument("--end-date",
                    help="Đổi khung: ngày kết thúc phía nền tảng YYYY-MM-DD của camp máy tạo purpose test / thematic "
                         f"(kèm --expect-before <hạn hiện tại | {END_DATE_NONE}>)")
    ap.add_argument("--apply", action="store_true", help="GHI THẬT. Không có cờ này = chỉ chạy thử (validateOnly)")
    ap.add_argument("--reason", help="Lý do thay đổi (bắt buộc với --apply)")
    ap.add_argument("--action-id", help="Mã hành động GA-<MÃ>-<YYYYMMDD>-<nn> — phải là action đã DUYỆT trong sổ "
                                        "máy (chỉ executor của máy giữ khoá dùng, kèm --permit)")
    ap.add_argument("--permit", help="Giấy phép HMAC của executor cho đúng lệnh này (bắt buộc với --apply --action-id)")
    ap.add_argument("--manual-order", help="Handle người ra lệnh tay (thay cho --action-id; kèm --confirm-code)")
    ap.add_argument("--confirm-code", help="Mã 6 số nhận qua email (`run.py manual-confirm`), hạn 30 phút — "
                                           "bắt buộc với --apply --manual-order")
    ap.add_argument("--actor", help="Danh tính ghi sổ (mặc định: user@máy)")
    ap.add_argument("--json", action="store_true", help="In kết quả một object JSON ra stdout")
    ap.add_argument("--selftest", action="store_true", help="Kiểm offline bằng Google giả (không mạng)")
    return ap


def _fields_requested(a):
    out = []
    if a.target_cpa is not None:
        out.append(("target_cpa", a.target_cpa))
    if a.daily_budget is not None:
        out.append(("daily_budget", a.daily_budget))
    if a.status is not None:
        out.append(("status", a.status))
    return out


def resolve_product(a, projects, env=None):
    """Bước đầu tiên (trước cả khi mở sổ): phân giải sản phẩm từ --product, lượt thử nhận PROJECT_CODE."""
    env = os.environ if env is None else env
    code = a.product or env.get("PROJECT_CODE")
    if not code:
        raise Refused("MISSING_PRODUCT", "Thiếu --product <MÃ> — writer không đoán sản phẩm.")
    return product_spec(code, projects)


def _finite(x):
    try:
        return x is not None and math.isfinite(float(x))
    except (TypeError, ValueError, OverflowError):
        return False


def preflight(a, product):
    """Guard không cần mạng (sản phẩm đã phân giải). Trả (account, field, value, expect_before, kpi)."""
    fields = _fields_requested(a)
    if len(fields) != 1:
        raise Refused("ONE_FIELD",
                      "Mỗi lần chạy đổi ĐÚNG MỘT trường: --target-cpa HOẶC --daily-budget HOẶC --status.")
    field, value = fields[0]
    if field != "status":
        if not _finite(value):
            raise Refused("BAD_VALUE", "Giá trị tiền phải là số hữu hạn.")
        if value <= 0:
            raise Refused("VALUE_NONPOSITIVE", "Giá trị tiền phải > 0.")
    if not re.fullmatch(r"[0-9]{1,20}", str(a.campaign_id or "").strip()):
        raise Refused("BAD_CAMPAIGN_ID", "--campaign-id phải là dãy chữ số 0-9.")
    expect = _norm_expect(field, a.expect_before) if a.expect_before is not None else None
    kpi = None
    if a.kpi is not None:
        if field != "target_cpa":
            raise Refused("KPI_NOT_APPLICABLE", "--kpi chỉ dùng cùng --target-cpa.")
        if not _finite(a.kpi) or a.kpi <= 0:
            raise Refused("BAD_KPI", "--kpi phải là số hữu hạn > 0.")
        kpi = a.kpi
    if a.apply:
        if not a.product:
            raise Refused("MISSING_PRODUCT", "--apply đòi --product <MÃ> tường minh trên dòng lệnh.")
        if not (a.reason or "").strip():
            raise Refused("MISSING_REASON", "--apply đòi --reason \"<lý do>\".")
        if bool(a.action_id) == bool(a.manual_order):
            raise Refused("MISSING_AUTHORIZATION",
                          "--apply đòi đúng MỘT trong hai: --action-id GA-<MÃ>-<YYYYMMDD>-<nn> hoặc --manual-order <handle>.")
    if a.action_id:
        m = ACTION_ID_RE.match(a.action_id.strip())
        if not m or m.group(1) != product["code"]:
            raise Refused("BAD_ACTION_ID",
                          f"--action-id phải dạng GA-{product['code']}-<YYYYMMDD>-<nn> (đúng mã sản phẩm).")
    if a.manual_order and not HANDLE_RE.match(a.manual_order.strip()):
        raise Refused("BAD_MANUAL_ORDER", "--manual-order phải là handle (chữ, số, . _ -).")
    if a.apply and expect is None:
        raise Refused("MISSING_EXPECT_BEFORE",
                      "--apply đòi --expect-before <giá trị hiện tại> (so-và-đặt) — ghi thật không có giá trị trước "
                      "đã đối chiếu thì từ chối.")
    if a.account:
        account = _acct(a.account)
        if account not in product["accounts"]:
            raise Refused("ACCOUNT_NOT_IN_PRODUCT",
                          f"Tài khoản {account} không thuộc sản phẩm {product['code']} "
                          f"({', '.join(product['accounts'])}).")
    elif len(product["accounts"]) == 1:
        account = product["accounts"][0]
    else:
        raise Refused("ACCOUNT_AMBIGUOUS",
                      f"Sản phẩm {product['code']} có nhiều tài khoản ({', '.join(product['accounts'])}) — truyền --account.")
    return account, field, value, expect, kpi


def _norm_expect(field, raw):
    """--expect-before → giá trị đơn vị tài khoản (float) hoặc tên trạng thái HOA. Dùng chung cho preflight và
    permit_message — một cách chuẩn hoá duy nhất."""
    raw = str(raw).strip()
    if field == "status":
        expect = raw.upper()
        if not re.fullmatch(r"[A-Z_]{3,20}", expect):
            raise Refused("BAD_EXPECT_BEFORE", "--expect-before của trạng thái phải là tên trạng thái.")
        return expect
    if not _finite(raw.replace(",", "")) or float(raw.replace(",", "")) < 0:
        raise Refused("BAD_EXPECT_BEFORE", "--expect-before phải là số hữu hạn ≥ 0.")
    return float(raw.replace(",", ""))


# ------------------------------------------------------------ uỷ quyền ghi thật (P0b)
def permit_message(a):
    """Chuỗi chuẩn tắc mà giấy phép (--permit) ký: JSON khoá sắp xếp, không khoảng trắng, giữ Unicode, gồm
    {product, customer_id, campaign_id, field, after, expect_before, action_id}; tiền = micros (int), trạng thái
    = chữ HOA. Executor (ký) và writer (kiểm) cùng gọi hàm này — không có cách chuẩn hoá thứ hai.
    Thay chữ (--text-swap): field = text_assets, thêm ad_id + field_type + restore; after = băm danh sách sau (theo
    thứ tự), expect_before = băm TẬP danh sách trước (đọc từ --text-file).
    Đổi khung (SPEC v3 I5): lệnh TẠO băm {product, customer_id, campaign_id, field, spec_sha256, intent_key, action_id}
    qua MỘT hàm lõi structops.struct_permit_message (executor ký cùng thông điệp); lệnh trạng thái ad group / ad và
    --end-date băm khuôn camp với after / expect_before = giá trị trên sổ ({ad_group_id[, ad_id], status} / ngày)."""
    mode = _struct_mode(a)
    if mode in CREATE_MODES:
        return _struct_create_permit_message(a, mode)
    if mode is not None:
        return _struct_entity_permit_message(a, mode)
    if getattr(a, "text_swap", False):
        return _text_permit_message(a)
    fields = _fields_requested(a)
    if len(fields) != 1:
        raise Refused("ONE_FIELD",
                      "Mỗi lần chạy đổi ĐÚNG MỘT trường: --target-cpa HOẶC --daily-budget HOẶC --status.")
    field, value = fields[0]
    if not str(a.account or "").strip():
        raise Refused("MISSING_ACCOUNT", "Giấy phép ghi thật đòi --account <CUSTOMER_ID> tường minh.")
    expect = _norm_expect(field, a.expect_before) if a.expect_before is not None else None
    msg = {"product": str(a.product or "").strip().upper(), "customer_id": _acct(a.account),
           "campaign_id": str(a.campaign_id or "").strip(), "field": field,
           "after": to_target(field, value),
           "expect_before": to_target(field, expect) if expect is not None else None,
           "action_id": (str(a.action_id).strip() if a.action_id else None)}
    return json.dumps(msg, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


class _RunnerAuthz:
    """Nguồn khoá + sổ + control THẬT của máy (mặc định của CLI): uac_autopilot.config / uac_autopilot.ledger.
    Mọi thứ phân giải theo registry.repo_root() — execute() đã từ chối ghi thật khi gốc đó khác ROOT. Quyền ghi =
    máy đang GIỮ KHOÁ (GG, sản phẩm) trong sổ khoá chung (holds_claim — D3; tên lớp giữ nguyên cho người gọi cũ)."""

    @staticmethod
    def load_key(name):
        from uac_autopilot import config as _cfg
        return _cfg.load_secret_key(name)

    @staticmethod
    def read_ledger(code):
        from uac_autopilot import ledger as _ledger
        return _ledger.read_consistent(code)

    @staticmethod
    def verify_chain(lines, key):
        from uac_autopilot import ledger as _ledger
        return _ledger.verify_chain(lines, key)

    @staticmethod
    def holds_claim(code):
        """Máy này GIỮ khoá (GG, `code`) còn hạn — đọc ref đã fetch (fetch=False: nhanh, không mạng; lượt chạy theo
        lịch của engine đã fetch + gia hạn). SAFETY-4: lần fetch được cuối cũ hơn HOLD_MAX_AGE_S → fetch lại một lần
        (máy khác có thể đã takeover khi khoá máy này quá hạn); lỗi mạng → bản đã lưu. Lỗi đọc sổ khoá → False."""
        from uac_autopilot import config as _cfg
        return _cfg.holds_claim(code, fetch=False, max_age_s=HOLD_MAX_AGE_S) is True

    @staticmethod
    def is_runner(code):
        """TÊN CŨ — bằng holds_claim (không còn runner.host/user cố định)."""
        return _RunnerAuthz.holds_claim(code)

    @staticmethod
    def _effective(code):
        """(control file, bản control HIỆU LỰC) — SPEC v3 I19: camp máy tạo nhận qua dòng STRUCT_CREATED của sổ máy ĐÃ
        kiểm chuỗi HMAC (config.effective_control), không đọc sổ nào chưa kiểm."""
        from uac_autopilot import config as _cfg
        control = _cfg.load_control(code)
        lines = _verified_ledger(code, None)
        return control, _cfg.effective_control(control, lines), lines

    @staticmethod
    def control_terms(code, account, campaign_id, field, now):
        from uac_autopilot import config as _cfg
        control, _eff, lines = _RunnerAuthz._effective(code)
        return _cfg.control_write_terms(control, customer_id=account, campaign_id=campaign_id, field=field,
                                        month=_cfg.control_month(control, now), ledger_lines=lines)

    @staticmethod
    def cell_terms(code, account, campaign_id, now):
        """Ô của camp theo bản control hiệu lực — xem cell_terms_from_control."""
        _control, eff, _lines = _RunnerAuthz._effective(code)
        return cell_terms_from_control(eff, account, campaign_id, now)

    @staticmethod
    def ad_group_copy(code, account, campaign_id, k, lang, headlines, descriptions, terms):
        """Cổng chữ trọn bộ cho ad group MỚI (copy_gate lần 3, trong writer) — xem ad_group_copy_from_control."""
        _control, eff, _lines = _RunnerAuthz._effective(code)
        return ad_group_copy_from_control(eff, account, campaign_id, k=k, lang=lang, headlines=headlines,
                                          descriptions=descriptions, terms=terms)

    @staticmethod
    def copy_gate_v3(code, account, campaign_id, field_type, before, after, ad_group_id, ad_group_scope_before):
        """Như copy_gate, kèm ad group của ad (SPEC v3 §C.4.1 mục 6 — chữ theo key content của ad group)."""
        from uac_autopilot import config as _cfg
        from uac_autopilot import copy_gate as _cg
        _control, eff, _lines = _RunnerAuthz._effective(code)
        camp = (eff.campaigns or {}).get(str(campaign_id))
        if camp is None or str(camp.customer_id) != str(account):
            return [f"camp {campaign_id} không thuộc tài khoản {account} trong control"]
        return _cg.writer_check(eff, campaign_id=str(campaign_id), field_type=field_type, before=before, after=after,
                                policy=_cfg.load_policy(code), ad_group_id=ad_group_id,
                                ad_group_scope_before=ad_group_scope_before)

    @staticmethod
    def copy_gate(code, account, campaign_id, field_type, before, after):
        """Bộ kiểm chữ tất định (uac_autopilot.copy_gate) trên control + product_core + bộ từ brand safety THẬT của
        sản phẩm — lượt kiểm thứ hai ngay trong writer (rep_35 §2). Trả danh sách lý do từ chối (rỗng = qua)."""
        from uac_autopilot import config as _cfg
        from uac_autopilot import copy_gate as _cg
        control = _cfg.load_control(code)
        camp = (control.campaigns or {}).get(str(campaign_id))
        if camp is None or str(camp.customer_id) != str(account):
            return [f"camp {campaign_id} không thuộc tài khoản {account} trong control"]
        return _cg.writer_check(control, campaign_id=str(campaign_id), field_type=field_type, before=before,
                                after=after, policy=_cfg.load_policy(code))


def _authz_call(authz, name, *args):
    """authz=None → nguồn thật của máy; authz tiêm (chỉ người gọi trong tiến trình / selftest) phải tự có đủ hàm —
    thiếu hàm là lỗi (người gọi biến thành từ chối), không lùi về nguồn thật."""
    if authz is None:
        fn = getattr(_RunnerAuthz, name)
    elif isinstance(authz, dict):
        fn = authz.get(name)
    else:
        fn = getattr(authz, name, None)
    if not callable(fn):
        raise LookupError(f"nguồn uỷ quyền thiếu hàm {name}")
    return fn(*args)


def _authz_fn(authz, name):
    if authz is None:
        return getattr(_RunnerAuthz, name, None)
    return authz.get(name) if isinstance(authz, dict) else getattr(authz, name, None)


def _authz_has(authz, name):
    """Nguồn uỷ quyền có hàm `name` không (dùng cho hàm TUỲ CHỌN có bản cũ để lùi về — không cho hàm bắt buộc)."""
    return callable(_authz_fn(authz, name))


NOT_CLAIM_HOLDER = "NOT_CLAIM_HOLDER"
HOLD_MAX_AGE_S = 900        # SAFETY-4: ref sổ khoá cục bộ cũ hơn 15 phút → fetch lại trước lệnh ghi


def _claim_holder(authz, code):
    """Máy có đang GIỮ KHOÁ (GG, sản phẩm) không — hỏi `holds_claim(code)` của nguồn uỷ quyền (nguồn cũ chỉ có
    `is_runner(code)` thì hỏi hàm đó). Thiếu cả hai / lỗi / không phải đúng True → False (từ chối)."""
    try:
        name = "holds_claim" if _authz_has(authz, "holds_claim") else "is_runner"
        return _authz_call(authz, name, code) is True
    except Exception:  # noqa: BLE001
        return False


def _refuse_not_holder(code, what):
    raise Refused(NOT_CLAIM_HOLDER, f"Máy này không giữ khoá (GG, {code}) trong sổ khoá chung autopilot-claims — "
                                    f"không {what}; có khoá HMAC trên máy cũng không đủ. Máy muốn chạy sản phẩm: "
                                    f"`python scripts/uac_autopilot/run.py --product {code} install --yes`.")


def _authz_kw(authz, name, kw):
    """Hàm `name` của nguồn uỷ quyền có nhận tham số khoá `kw` (hoặc **kwargs) không."""
    import inspect
    fn = _authz_fn(authz, name)
    if not callable(fn):
        return False
    try:
        params = inspect.signature(fn).parameters.values()
    except (TypeError, ValueError):
        return False
    return any(p.kind is inspect.Parameter.VAR_KEYWORD or p.name == kw for p in params)


def _ledger_line_diffs(ln, code, account, cid, field, target, expect_before):
    """Các trường của dòng sổ lệch lệnh (rỗng = khớp). Tiền so theo micros với MONEY_TOLERANCE_MICROS."""
    diffs = []
    if str(ln.get("product") or "").strip().upper() != code:
        diffs.append("product")
    if _acct(ln.get("customer_id") or "") != account:
        diffs.append("customer_id")
    if str(ln.get("campaign_id") or "").strip() != cid:
        diffs.append("campaign_id")
    if str(ln.get("field") or "") != field:
        diffs.append("field")
        return diffs
    for key, want in (("after", target), ("before", to_target(field, expect_before))):
        try:
            ok = same_value(field, to_target(field, ln.get(key)), want)
        except (TypeError, ValueError, OverflowError):
            ok = False
        if not ok:
            diffs.append(key)
    return diffs


def _active_kill(lines, code):
    """Lệnh dừng còn hiệu lực theo sổ → lý do; không có → None. Cùng luật với ledger.derive_state: KILL (phạm vi /
    sản phẩm = mã này hoặc ALL) HOẶC dòng action đưa action vào UNKNOWN / READBACK_MISMATCH (T.KILL_ON_STATES) —
    cả hai giữ tới khi có RESUME sau đó. Không phụ thuộc dòng KILL tự động mà executor ghi sau (có thể ghi hỏng)."""
    from uac_autopilot import ledger as _ledger
    active = None
    for ln in lines:
        ev = str(ln.get("event") or "")
        scope = str((ln.get("detail") or {}).get("scope") or "").strip().upper()
        prod = str(ln.get("product") or "").strip().upper()
        if ev not in ("KILL", "RESUME"):
            st = _ledger.kill_on_state(ln) if prod in (code, "") else None
            if st:
                active = f"{ln.get('action_id')} ở trạng thái {st}, chưa có RESUME"
            continue
        if not ({scope, prod} & {code, "ALL"}):
            continue
        active = (str(ln.get("note") or "") or "KILL") if ev == "KILL" else None
    return active


def _verified_ledger(code, authz):
    """Dòng sổ máy của sản phẩm đã qua kiểm chuỗi HMAC (khoá `ledger`). Đọc lỗi / chuỗi hỏng → LEDGER_UNVERIFIED."""
    try:
        lkey = _authz_call(authz, "load_key", "ledger")
        if not lkey:
            raise ValueError("khoá sổ rỗng")
        lines = [dict(x) for x in _authz_call(authz, "read_ledger", code)]
        res = _authz_call(authz, "verify_chain", lines, lkey)
        ok = bool(res[0]) if isinstance(res, tuple) else bool(res)
        why = (res[2] if isinstance(res, tuple) and len(res) > 2 else "") or ""
    except Exception as exc:  # noqa: BLE001 — đọc lỗi = từ chối
        raise Refused("LEDGER_UNVERIFIED", f"Không đọc/kiểm được sổ máy của {code} ({type(exc).__name__}) — "
                                           "từ chối.") from exc
    if not ok:
        raise Refused("LEDGER_UNVERIFIED", f"Sổ máy của {code} không qua kiểm chuỗi HMAC ({why}) — từ chối.")
    return lines


def _log_history(log_path, now):
    """Dòng sổ writer của tháng này + tháng trước (cùng thư mục với `log_path`) — đếm mã sai, phát hiện giấy
    phép / mã đã dùng. Không có sổ hoặc đọc lỗi → OSError (người gọi biến thành từ chối)."""
    if log_path is None:
        raise OSError("không có sổ writer")
    p = Path(log_path)
    first = now.astimezone(timezone.utc).replace(day=1)
    prev = (first - timedelta(days=1)).strftime("%Y-%m")
    out = []
    for name in dict.fromkeys((f"{prev}.jsonl", p.name)):
        f = p.parent / name
        if not f.exists():
            continue
        for raw in f.read_text(encoding="utf-8").splitlines():
            try:
                obj = json.loads(raw)
            except ValueError:
                continue
            if isinstance(obj, dict):
                out.append(obj)
    return out


def _ts_of(rec):
    try:
        t = datetime.fromisoformat(str(rec.get("ts") or ""))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)


def _authorize_action(a, code, account, cid, field, target, expect_before, authz, history):
    permit = str(a.permit or "").strip().lower()
    if not permit:
        raise Refused("MISSING_PERMIT", "--apply --action-id đòi --permit (giấy phép của executor trên máy giữ khoá).")
    try:
        pkey = _authz_call(authz, "load_key", "permit")
    except Exception as exc:  # noqa: BLE001 — không nạp được khoá = không có quyền
        raise Refused("NO_PERMIT_KEY", f"Không nạp được khoá giấy phép của máy ({type(exc).__name__}) — "
                                       "máy này không ghi thật theo action-id.") from exc
    if not pkey:
        raise Refused("NO_PERMIT_KEY", "Khoá giấy phép của máy rỗng — không ghi thật theo action-id.")
    want = hmac.new(pkey, permit_message(a).encode("utf-8"), hashlib.sha256).hexdigest()
    if not PERMIT_RE.match(permit) or not hmac.compare_digest(permit, want):
        raise Refused("BAD_PERMIT", "Giấy phép không khớp lệnh này (sản phẩm/tài khoản/camp/trường/giá trị/"
                                    "action-id) — từ chối.")
    aid = str(a.action_id).strip()
    if any(str(r.get("event") or "") == "INTENT" and str(r.get("action_id") or "") == aid
           and str(r.get("product") or "") == code for r in history):
        raise Refused("PERMIT_USED", f"Giấy phép của {aid} đã dùng (sổ writer có dòng INTENT) — không ghi lần hai.")
    lines = _verified_ledger(code, authz)
    mine = [ln for ln in lines if str(ln.get("action_id") or "") == aid]
    done = sorted({str(ln.get(k) or "") for ln in mine for k in ("event", "state")} & LEDGER_TERMINAL_EVENTS)
    if done:
        raise Refused("NOT_APPROVED_IN_LEDGER", f"{aid} đã có dòng kết thúc trên sổ ({', '.join(done)}) — "
                                                "không ghi lại.")
    approved = [i for i, ln in enumerate(mine) if str(ln.get("state") or "") == "APPROVED"]
    if not approved:
        raise Refused("NOT_APPROVED_IN_LEDGER", f"{aid} chưa có dòng DUYỆT (trạng thái APPROVED) trên sổ máy.")
    intents = [ln for ln in mine[approved[-1] + 1:] if str(ln.get("event") or "") == "INTENT"]
    if not intents:
        raise Refused("NOT_APPROVED_IN_LEDGER", f"{aid} chưa có dòng INTENT sau dòng duyệt — executor chưa ghi ý "
                                                "định, không ghi thật.")
    for ln in [mine[approved[-1]]] + intents:
        diffs = _ledger_line_diffs(ln, code, account, cid, field, target, expect_before)
        if diffs:
            raise Refused("LEDGER_MISMATCH", f"Dòng sổ {ln.get('event')} của {aid} lệch lệnh ở: {', '.join(diffs)}"
                                             " — từ chối.")
    kill = _active_kill(lines, code)
    if kill:
        raise Refused("KILLED", f"Sản phẩm {code} đang DỪNG theo sổ máy ({kill}) — không ghi.")


def _authorize_manual(a, code, account, cid, field, target, expect_before, now, authz, history):
    """Mã 6 số phải khớp ĐÚNG MỘT dòng phát mã (MANUAL_ORDER, stage confirm_issued) trên sổ máy đã qua kiểm HMAC:
    cùng người + sản phẩm/tài khoản/camp/trường/trước/sau, trong 30 phút kể từ phút phát, chưa dùng. Trả mã tham
    chiếu của dòng phát (để ghi vào dòng INTENT của sổ writer — đánh dấu đã dùng)."""
    code6 = str(a.confirm_code or "").strip()
    handle = a.manual_order.strip()
    if not code6:
        raise Refused("MISSING_CONFIRM_CODE", "--apply --manual-order đòi --confirm-code <6 số> nhận qua email "
                                              "(máy giữ khoá gửi bằng `run.py manual-confirm`).")
    since = now - timedelta(minutes=CONFIRM_WINDOW_MINUTES)
    fails = [r for r in history if r.get("refusal") == "BAD_CONFIRM_CODE" and str(r.get("product") or "") == code
             and str(r.get("manual_order") or "").strip() == handle and (_ts_of(r) or since) > since]
    if len(fails) >= MAX_CONFIRM_FAILURES:
        raise Refused("CONFIRM_LOCKED", f"{handle} đã nhập sai mã {len(fails)} lần trong {CONFIRM_WINDOW_MINUTES} phút "
                                        f"trên {code} — tạm khoá lệnh tay, báo người phụ trách kiểm.")
    if not CONFIRM_CODE_RE.match(code6):
        raise Refused("BAD_CONFIRM_CODE", "Mã xác nhận phải đúng 6 chữ số (0-9).")
    try:
        akey = _authz_call(authz, "load_key", "approval")
    except Exception as exc:  # noqa: BLE001
        raise Refused("NO_APPROVAL_KEY", f"Không nạp được khoá xác nhận của máy ({type(exc).__name__}) — lệnh "
                                         "tay chỉ ghi thật trên máy giữ khoá sản phẩm.") from exc
    if not akey:
        raise Refused("NO_APPROVAL_KEY", "Khoá xác nhận của máy rỗng — không ghi thật.")
    lines = _verified_ledger(code, authz)
    kill = _active_kill(lines, code)
    if kill:
        raise Refused("KILLED", f"Sản phẩm {code} đang DỪNG theo sổ máy ({kill}) — lệnh tay cũng không ghi; "
                                "TIEPTUC trước hoặc sửa trên giao diện Google Ads.")
    from uac_autopilot import approvals as _appr
    req = _appr.manual_write_request(product=code, customer_id=account, campaign_id=cid, field=field,
                                     after=_units(field, target), expect_before=expect_before, handle=handle)
    used = {str(r.get("confirm_ref")) for r in history
            if str(r.get("event") or "") == "INTENT" and r.get("confirm_ref") and str(r.get("product") or "") == code}
    for ln in reversed(lines):
        d = ln.get("detail") or {}
        if (str(ln.get("event") or "") != "MANUAL_ORDER" or not isinstance(d, dict)
                or d.get("stage") != "confirm_issued" or str(d.get("handle") or "") != handle
                or _ledger_line_diffs(ln, code, account, cid, field, target, expect_before)):
            continue
        if not _appr.verify_manual_confirm(code6, handle, req, akey, now=now, issued_minute=d.get("issued_minute"),
                                           nonce=d.get("nonce")):
            continue
        ref = str(ln.get("hash") or f"seq:{ln.get('seq')}")
        if ref in used:
            raise Refused("CONFIRM_USED", "Mã xác nhận này đã dùng cho một lệnh ghi — xin mã mới bằng "
                                          "`run.py manual-confirm`.")
        return ref
    raise Refused("BAD_CONFIRM_CODE", "Mã xác nhận sai, hết hạn (30 phút), chưa được máy giữ khoá phát cho đúng "
                                      "lệnh này hoặc không khớp đúng lệnh/người — xin mã mới bằng "
                                      "`run.py manual-confirm`.")


def _authorize_control(code, account, cid, field, target, now, authz):
    """Điều kiện control file (cả hai đường): camp được quản + đòn bẩy được phép; tCPA ≤ 1,2 × KPI tháng của ô.
    Trả dict điều kiện (SPEC v3: `registered` / `purpose` / `struct_record` của camp máy tạo để kiểm I20 / I21)."""
    try:
        terms = _authz_call(authz, "control_terms", code, account, cid, field, now)
        ok, why, kpi = bool(terms["ok"]), str(terms.get("why") or ""), terms.get("kpi")
    except Exception as exc:  # noqa: BLE001 — đọc lỗi = từ chối
        raise Refused("CONTROL_UNREADABLE", f"Không đọc được control file của {code} ({type(exc).__name__}) — "
                                            "không ghi thật.") from exc
    if not ok:
        raise Refused("NOT_IN_CONTROL", f"Control file của {code} không cho phép lệnh này: {why} — từ chối.")
    if field == "target_cpa":
        if not _finite(kpi) or float(kpi) <= 0:
            raise Refused("NOT_IN_CONTROL", f"Control file của {code} thiếu KPI tháng cho camp {cid} — không ghi tCPA.")
        kpi_micros = to_target(field, kpi)
        if target > MAX_TCPA_KPI_RATIO * kpi_micros + MONEY_TOLERANCE_MICROS:
            raise Refused("TCPA_OVER_KPI_CAP",
                          f"tCPA {fmt_value(field, target)} vượt trần cứng {MAX_TCPA_KPI_RATIO:g} × KPI của control "
                          f"({fmt_value(field, MAX_TCPA_KPI_RATIO * kpi_micros)}).")
    return dict(terms) if isinstance(terms, dict) else {"ok": ok, "why": why, "kpi": kpi}


def authorize_real_write(a, product, account, field, target, expect_before, *, now, authz=None, log_path=None,
                         info=None):
    """Chốt uỷ quyền GHI THẬT (gọi sau validateOnly, trước mọi lệnh ghi). Sai → Refused, không trả gì.

    `authz` (tuỳ chọn, chỉ người gọi trong tiến trình/selftest): object/dict có load_key(name) → bytes,
    read_ledger(code) → dòng sổ, verify_chain(lines, key), holds_claim(code) → bool (tên cũ is_runner),
    control_terms(code, account, campaign_id, field, now) → {ok, why, kpi}. Thiếu hàm = từ chối. CLI không bao giờ
    truyền → khoá + sổ + control thật của máy (quyền ghi = máy giữ khoá sản phẩm, không thì NOT_CLAIM_HOLDER).
    `log_path` = sổ writer của lượt này (đếm mã sai, giấy phép/mã đã dùng); `info` (dict) nhận `confirm_ref` của lệnh
    tay."""
    code = product["code"]
    cid = str(a.campaign_id or "").strip()
    if expect_before is None:
        raise Refused("MISSING_EXPECT_BEFORE", "--apply đòi --expect-before.")
    if not _claim_holder(authz, code):
        _refuse_not_holder(code, "ghi thật")
    if not (a.action_id or a.manual_order):
        raise Refused("MISSING_AUTHORIZATION", "--apply đòi --action-id hoặc --manual-order.")
    try:
        history = _log_history(log_path, now)
    except Exception as exc:  # noqa: BLE001
        raise Refused("LOG_UNWRITABLE", f"Không đọc được sổ writer ({type(exc).__name__}) — không ghi thật.") from exc
    if a.action_id:
        _authorize_action(a, code, account, cid, field, target, expect_before, authz, history)
        kind = "permit"
    else:
        ref = _authorize_manual(a, code, account, cid, field, target, expect_before, now, authz, history)
        if info is not None:
            info["confirm_ref"] = ref
        kind = "manual_confirm"
    terms = _authorize_control(code, account, cid, field, target, now, authz)
    if info is not None:
        info["terms"] = terms
    return kind


def authorize_create(a, product, *, authz=None):
    """Chốt uỷ quyền TẠO campaign thử thật (gọi sau validateOnly, trước mọi lệnh ghi). Sai → Refused.

    Lượt tạo đi qua CÙNG các lớp của `authorize_real_write` mà không phụ thuộc camp/trường có sẵn: máy phải giữ
    khoá sản phẩm (NOT_CLAIM_HOLDER), có người ra lệnh (--manual-order), sổ máy qua kiểm chuỗi HMAC
    (LEDGER_UNVERIFIED), sản phẩm không đang DỪNG (KILLED). Hai lớp KHÔNG áp được: mã 6 số qua email (gắn với camp + trường đã có, chưa có loại
    cho lệnh tạo) và control file (tra theo camp sẵn có) — thiếu hai lớp này là chủ ý của ngoại lệ hẹp 06/11/2026,
    không phải sơ suất; muốn có thì phải mở rộng approvals + run.py manual-confirm."""
    code = product["code"]
    if not _claim_holder(authz, code):
        _refuse_not_holder(code, "tạo campaign thật")
    if not a.manual_order:
        raise Refused("MISSING_AUTHORIZATION", "--apply tạo campaign đòi --manual-order <handle người ra lệnh>.")
    kill = _active_kill(_verified_ledger(code, authz), code)
    if kill:
        raise Refused("KILLED", f"Sản phẩm {code} đang DỪNG theo sổ máy ({kill}) — không tạo campaign.")
    return "manual_runner"


def execute(a, *, transport=requests_transport, sleep=time.sleep, projects=None, creds=None,
            out=None, err=None, env=None, now=None, log_dir=None, authz=None):
    """Một lượt chạy trọn vòng. Trả (mã thoát, bản ghi).

    `authz`: chỉ cho người gọi trong tiến trình (executor, selftest) — xem authorize_real_write.
    Lệnh đổi khung (SPEC v3: nhân bản / tạo ad group / trạng thái ad group, ad / hạn camp) điều phối TRƯỚC mọi nhánh khác
    — kể cả khi trộn cờ (FLAG_CONFLICT), để lệnh "dừng ad group" không bao giờ rơi vào nhánh camp."""
    if _struct_requested(a):
        return execute_struct(a, transport=transport, sleep=sleep, projects=projects, creds=creds,
                              out=out, err=err, env=env, now=now, log_dir=log_dir, authz=authz)
    if getattr(a, "text_swap", False):
        return execute_text_swap(a, transport=transport, sleep=sleep, projects=projects, creds=creds,
                                 out=out, err=err, env=env, now=now, log_dir=log_dir, authz=authz)
    if a.create_test_campaign:
        return execute_create(a, transport=transport, sleep=sleep, projects=projects, creds=creds,
                              out=out, err=err, env=env, now=now, log_dir=log_dir, authz=authz)
    out = out or sys.stdout
    err = err or sys.stderr
    human = err if a.json else out

    def say(msg=""):
        print(msg, file=human)

    now = now or datetime.now(timezone.utc)
    ts = now.isoformat(timespec="seconds")
    rec = {
        "ts": ts, "event": "RESULT", "mode": "apply" if a.apply else "dry_run",
        "product": None, "account": None, "campaign_id": a.campaign_id, "campaign_name": None,
        "app_id": None, "currency": None, "field": None, "before": None, "after": None,
        "before_micros": None, "after_micros": None, "step_pct": None, "validate": None,
        "applied": False, "readback": None, "outcome": None, "refusal": None, "error": None,
        "reason": a.reason, "action_id": a.action_id, "manual_order": a.manual_order,
        "actor": a.actor or _default_actor(), "host": platform.node(),
        "attempt_retries": 0, "request_ids": [], "writer_sha256": writer_sha256(),
    }
    if a.kpi is not None:
        rec["kpi"] = a.kpi
    env = os.environ if env is None else env
    api, product, field, target = None, None, None, None
    log_path = None
    intent_written = False

    def finish(outcome, exit_code):
        rec["outcome"] = outcome
        if api is not None:
            rec["attempt_retries"] = api.retries
            rec["request_ids"] = list(api.request_ids)
        if log_path is not None:
            try:
                append_log(log_path, rec)
            except Exception as exc:  # noqa: BLE001
                say(f"CẢNH BÁO: không ghi được sổ writer ({log_path}): {exc}")
                rec["log_error"] = str(exc)
        if a.json:
            print(json.dumps(rec, ensure_ascii=False), file=out)
        return exit_code, rec

    try:
        # 0) ghi thật tới Google thật mà gốc repo bị đổi (CLAUDE_PROJECT_DIR) → từ chối trước khi đọc bất cứ thứ gì
        #    của gốc đó (projects.json, khoá, sổ máy); dòng sổ writer ghi vào cây của CHÍNH writer.
        if a.apply and _is_real_google(transport) and root_redirected():
            rec["product_requested"] = a.product or env.get("PROJECT_CODE")
            try:
                log_path = log_file(None, ts, log_dir) if log_dir else _writer_root_log(ts)
            except Exception as exc:  # noqa: BLE001
                say(f"CẢNH BÁO: không mở được sổ writer: {exc}")
            raise Refused("ROOT_REDIRECTED",
                          "Gốc repo đang trỏ khác gốc của writer (CLAUDE_PROJECT_DIR) — khoá, sổ máy và cấu hình sẽ "
                          "đọc từ cây khác trong khi chìa Google Ads là chìa thật. Không ghi thật.")
        # 1) sản phẩm → 2) mở sổ → 3) mọi guard còn lại: lượt bị từ chối nào cũng để lại dấu trong sổ.
        pending = None
        try:
            projects = load_projects() if projects is None else projects
            product = resolve_product(a, projects, env)
            rec["product"] = product["code"]
        except Refused as exc:
            pending = exc
        except Exception as exc:  # noqa: BLE001
            pending = Refused("PROJECTS_UNREADABLE", f"Không đọc được config/projects.json: {exc}")
        if product is None:
            rec["product_requested"] = a.product or env.get("PROJECT_CODE")
        try:
            log_path = log_file(product["code"] if product else None, ts, log_dir)
        except Exception as exc:  # noqa: BLE001
            if a.apply and pending is None:
                pending = Refused("LOG_UNWRITABLE",
                                  f"Không mở được sổ writer: {exc} — không ghi thật khi không có sổ.")
            say(f"CẢNH BÁO: không mở được sổ writer: {exc}")
        if pending is not None:
            raise pending
        account, field, value, expect_before, kpi = preflight(a, product)
        rec.update(account=account, field=field, campaign_id=str(a.campaign_id).strip())
        target = to_target(field, value)
        kpi_micros = to_target(field, kpi) if kpi is not None else None
        creds = load_creds() if creds is None else creds
        api = Api(creds, account, direct_access_accounts(projects), transport=transport, sleep=sleep)
        cid = rec["campaign_id"]
        cur = read_campaign(api, cid)
        before_live = live_value(cur, field)
        rec.update(campaign_name=cur["name"], app_id=cur["app_id"], currency=cur["currency"], goal=cur["goal"],
                   before_micros=live_value(cur, field) if field != "status" else None,
                   before=_units(field, live_value(cur, field)),
                   after=_units(field, target), after_micros=target if field != "status" else None)
        say(f"Campaign {cur['id']} — {cur['name']} (app {cur['app_id']}) | {cur['status']} | {cur['bidding']}")
        say(f"Sản phẩm {product['code']} · tài khoản {account}"
            f"{' (đăng nhập trực tiếp, không qua MCC)' if api.direct else ''} · tiền tệ {cur['currency'] or '?'}")
        step = check_guards(cur, product, field, target, currency=a.currency, expect_before=expect_before,
                            kpi_micros=kpi_micros)
        rec["step_pct"] = step
        say(f"  {FIELD_LABEL[field]}: {fmt_value(field, live_value(cur, field))} → {fmt_value(field, target)}"
            + (f"  ({step:+.2f}%)" if step is not None else ""))

        service, op = build_op(account, cur, field, target)
        try:
            mutate_one(api, service, op, validate_only=True)
            rec["validate"] = "OK"
        except ApiError as exc:
            rec["validate"] = f"FAIL: {exc}"
            rec["error"] = str(exc)
            say(f"Google từ chối khi kiểm hợp lệ ({service}): {exc}")
            return finish("VALIDATE_FAILED", EXIT_API)

        if not a.apply:
            say("CHẠY THỬ: Google chấp nhận yêu cầu, CHƯA áp dụng. Thêm --apply để ghi thật.")
            return finish("DRY_RUN_OK", EXIT_OK)

        auth_info = {}
        rec["authorization"] = authorize_real_write(a, product, account, field, target, expect_before, now=now,
                                                    authz=authz, log_path=log_path, info=auth_info)
        if auth_info.get("confirm_ref"):
            rec["confirm_ref"] = auth_info["confirm_ref"]   # dòng phát mã đã dùng (không phải mã)
        say("Uỷ quyền ghi thật: " + ("giấy phép khớp + action đã DUYỆT trên sổ máy."
                                     if rec["authorization"] == "permit" else "mã xác nhận lệnh tay hợp lệ."))
        if same_value(field, before_live, target):
            say("Giá trị live đã bằng giá trị đích — không gửi lệnh ghi.")
            rec["readback"] = _units(field, before_live)
            return finish("NO_CHANGE", EXIT_OK)
        # SPEC v3 (mọi camp UAC): I20 / I21 với camp máy tạo, trần luỹ kế 28 ngày + trần Σ ngân sách ngày của ô cho
        # lệnh TĂNG / BẬT — sau uỷ quyền, trước dòng INTENT; lỗi đọc = từ chối
        rec["v3_checks"] = campaign_v3_checks(api, product, account, cur, field, target, before_live, now=now,
                                              authz=authz, terms=auth_info.get("terms") or {}, log_path=log_path,
                                              action_id=getattr(a, "action_id", None))
        if log_path is None:
            raise Refused("LOG_UNWRITABLE", "Không có sổ writer — không ghi thật.")
        append_log(log_path, dict(rec, event="INTENT", outcome="INTENT"))
        intent_written = True

        def recheck():
            """Trước khi gửi lại: đã đạt → True; còn nguyên giá trị trước → False; khác → dừng."""
            try:
                live_now = live_value(read_campaign(api, cid), field)
            except Exception as exc:  # noqa: BLE001
                raise RecheckAbort(f"không đọc lại được trước khi gửi lại ({exc})") from exc
            if same_value(field, live_now, target):
                return True
            if same_value(field, live_now, before_live):
                return False
            raise RecheckAbort(f"live = {fmt_value(field, live_now)}, khác cả giá trị trước "
                               f"({fmt_value(field, before_live)}) lẫn đích — có thay đổi từ chỗ khác")

        try:
            res = mutate_one(api, service, op, validate_only=False, recheck=recheck)
        except RecheckAbort as exc:
            rec.update(applied=None, error=str(exc))
            say(f"DỪNG, không gửi lại: {exc}. Trạng thái chưa rõ — cần đối soát.")
            return finish(UNKNOWN, EXIT_API)
        except ApiError as exc:
            return finish(*_settle_after_write_error(api, cid, field, target, before_live, exc, rec, say))
        rec["applied"] = True
        if res == ALREADY_APPLIED:
            rec["readback"] = _units(field, target)
            say("Sau lỗi mạng, đọc lại thấy giá trị đã đạt — KHÔNG gửi lần hai (ALREADY_APPLIED).")
            return finish(ALREADY_APPLIED, EXIT_OK)
        try:
            ok, live = readback(api, cid, field, target)
        except Exception as exc:  # noqa: BLE001
            rec["error"] = f"đọc lại sau khi ghi lỗi: {type(exc).__name__}: {exc}"
            say(f"ĐÃ GỬI nhưng KHÔNG đọc lại được ({exc}). Không ghi sửa — báo người kiểm.")
            return finish("READBACK_UNKNOWN", EXIT_READBACK)
        rec["readback"] = _units(field, live)
        if not ok:
            say(f"ĐÃ GỬI nhưng đọc lại KHÔNG khớp: {FIELD_LABEL[field]} live = {fmt_value(field, live)}. "
                "Không ghi sửa — báo người kiểm.")
            return finish("READBACK_MISMATCH", EXIT_READBACK)
        say(f"ĐÃ ĐỔI và đọc lại khớp: {FIELD_LABEL[field]} = {fmt_value(field, live)}.")
        return finish("APPLIED", EXIT_OK)
    except Refused as exc:
        rec["refusal"] = exc.code
        rec["error"] = str(exc)
        say(f"TỪ CHỐI [{exc.code}]: {exc}")
        return finish("REFUSED", EXIT_REFUSED)
    except ApiError as exc:
        rec["error"] = str(exc)
        say(f"Lỗi Google Ads: {exc}")
        return finish("API_ERROR", EXIT_API)
    except Exception as exc:  # noqa: BLE001 — lỗi ngoài dự kiến vẫn phải có dòng sổ + mã thoát rõ
        rec["error"] = f"{type(exc).__name__}: {exc}"
        if intent_written:
            rec["applied"] = None
            say(f"LỖI ngoài dự kiến SAU khi đã ghi ý định gửi: {rec['error']} — trạng thái chưa rõ, cần đối soát.")
            return finish(UNKNOWN, EXIT_API)
        say(f"LỖI ngoài dự kiến, chưa gửi lệnh ghi nào: {rec['error']}")
        return finish("CRASH", EXIT_API)


# ------------------------------------------------- Tạo campaign thử (06/11/2026)
def read_currency(api):
    rows = api.search("SELECT customer.currency_code FROM customer")
    return ((rows[0].get("customer") or {}).get("currencyCode") if rows else "") or ""


def find_campaign_by_name(api, full_name):
    """Campaign cùng tên (tên đã qua TEST_NAME_RE nên không chứa nháy). None nếu không có."""
    q = ("SELECT campaign.id, campaign.name, campaign.status, campaign.advertising_channel_type, "
         "campaign.advertising_channel_sub_type, campaign.app_campaign_setting.app_id, "
         "campaign.network_settings.target_youtube, campaign.network_settings.target_google_search, "
         "campaign.network_settings.target_search_network, campaign.network_settings.target_content_network, "
         f"campaign_budget.amount_micros FROM campaign WHERE campaign.name = '{full_name}'")
    rows = api.search(q)
    if not rows:
        return None
    camp, bud = rows[0].get("campaign", {}), rows[0].get("campaignBudget", {})
    net = camp.get("networkSettings") or {}
    return {"id": str(camp.get("id") or ""), "name": camp.get("name"), "status": camp.get("status"),
            "channel": camp.get("advertisingChannelType"), "sub_type": camp.get("advertisingChannelSubType"),
            "app_id": str((camp.get("appCampaignSetting") or {}).get("appId") or ""),
            "network": {k: bool(net.get(k)) for k in
                        ("targetYoutube", "targetGoogleSearch", "targetSearchNetwork", "targetContentNetwork")},
            "budget_micros": int(bud.get("amountMicros", 0) or 0)}


def build_create_ops(account, full_name, app_id, app_store, budget_micros, tcpa_micros, network):
    """Hai operation nguyên tử: ngân sách riêng (id tạm -1) + campaign App (id tạm -2), status cố định PAUSED."""
    acct = _acct(account)
    bud_res = f"customers/{acct}/campaignBudgets/-1"
    camp = {
        "resourceName": f"customers/{acct}/campaigns/-2",
        "name": full_name,
        "status": TEST_STATUS,
        "advertisingChannelType": "MULTI_CHANNEL",
        "advertisingChannelSubType": "APP_CAMPAIGN",
        "campaignBudget": bud_res,
        "containsEuPoliticalAdvertising": "DOES_NOT_CONTAIN_EU_POLITICAL_ADVERTISING",
        "appCampaignSetting": {"appId": app_id, "appStore": app_store,
                               "biddingStrategyGoalType": TEST_GOAL_TCPA if tcpa_micros else TEST_GOAL_MAX},
    }
    if tcpa_micros:
        camp["targetCpa"] = {"targetCpaMicros": str(int(tcpa_micros))}
    else:
        camp["maximizeConversions"] = {}
    if network:
        camp["networkSettings"] = dict(network)
    return [
        {"campaignBudgetOperation": {"create": {
            "resourceName": bud_res, "name": f"{full_name} budget", "amountMicros": str(int(budget_micros)),
            "deliveryMethod": "STANDARD", "explicitlyShared": False}}},
        {"campaignOperation": {"create": camp}},
    ]


def preflight_create(a, product, meta):
    """Guard không cần mạng cho lượt tạo campaign thử. Trả dict tham số đã chuẩn hoá; sai → Refused."""
    if a.action_id:
        raise Refused("CREATE_MANUAL_ONLY",
                      "Tạo campaign thử chỉ nhận lệnh tay (--manual-order) — --action-id/executor không bao giờ tạo camp.")
    stray = [n for n, v in (("--campaign-id", a.campaign_id), ("--status", a.status),
                            ("--expect-before", a.expect_before), ("--kpi", a.kpi)) if v is not None]
    if stray:
        raise Refused("CREATE_FLAGS", f"Tạo campaign thử không dùng {', '.join(stray)}.")
    if not a.name or not TEST_NAME_RE.match(a.name.strip()):
        raise Refused("BAD_NAME", "--name bắt buộc: 1–60 ký tự chữ/số/khoảng trắng/_ . - (bắt đầu bằng chữ hoặc số).")
    full_name = TEST_NAME_PREFIX + a.name.strip()
    if a.daily_budget is None or not _finite(a.daily_budget) or a.daily_budget <= 0:
        raise Refused("BAD_BUDGET", "--daily-budget bắt buộc, là số hữu hạn > 0 (đơn vị tiền tài khoản).")
    tcpa = None
    if a.target_cpa is not None:
        if not _finite(a.target_cpa) or a.target_cpa <= 0:
            raise Refused("BAD_VALUE", "--target-cpa phải là số hữu hạn > 0.")
        tcpa = a.target_cpa
    network = None
    if a.youtube_only and a.network_set:
        raise Refused("CREATE_FLAGS", "--youtube-only và --network-set không dùng chung.")
    if a.youtube_only:
        network = {"targetGoogleSearch": False, "targetSearchNetwork": False,
                   "targetContentNetwork": False, "targetYoutube": True}
    elif a.network_set:
        network = {}
        for part in a.network_set.split(","):
            key, _, val = part.partition("=")
            key, val = key.strip().lower(), val.strip().lower()
            if key not in TEST_NETWORK_KEYS or val not in ("true", "false"):
                raise Refused("BAD_NETWORK", f"--network-set dạng khoá=true|false, khoá thuộc: {', '.join(TEST_NETWORK_KEYS)}.")
            network[TEST_NETWORK_KEYS[key]] = (val == "true")
    if a.app_id:
        app_id = a.app_id.strip()
    elif len(product["app_ids"]) == 1:
        app_id = next(iter(product["app_ids"]))
    else:
        raise Refused("APP_AMBIGUOUS",
                      f"Sản phẩm {product['code']} có nhiều app ({', '.join(sorted(product['app_ids']))}) — truyền --app-id.")
    if app_id not in product["app_ids"]:
        raise Refused("APP_NOT_IN_PRODUCT",
                      f"App {app_id} không thuộc sản phẩm {product['code']} ({', '.join(sorted(product['app_ids']))}).")
    app_store = next((store for field, store in TEST_APP_STORES if str(meta.get(field) or "").strip() == app_id), None)
    if not app_store:
        raise Refused("APP_STORE_UNKNOWN", f"App {app_id} không khớp play_package / asc_app_id nào của sản phẩm.")
    if a.apply:
        if not a.product:
            raise Refused("MISSING_PRODUCT", "--apply đòi --product <MÃ> tường minh trên dòng lệnh.")
        if not (a.reason or "").strip():
            raise Refused("MISSING_REASON", "--apply đòi --reason \"<lý do>\".")
        if not a.manual_order:
            raise Refused("MISSING_AUTHORIZATION", "--apply tạo campaign đòi --manual-order <handle người ra lệnh>.")
    if a.manual_order and not HANDLE_RE.match(a.manual_order.strip()):
        raise Refused("BAD_MANUAL_ORDER", "--manual-order phải là handle (chữ, số, . _ -).")
    if a.account:
        account = _acct(a.account)
        if account not in product["accounts"]:
            raise Refused("ACCOUNT_NOT_IN_PRODUCT",
                          f"Tài khoản {account} không thuộc sản phẩm {product['code']} ({', '.join(product['accounts'])}).")
    elif len(product["accounts"]) == 1:
        account = product["accounts"][0]
    else:
        raise Refused("ACCOUNT_AMBIGUOUS",
                      f"Sản phẩm {product['code']} có nhiều tài khoản ({', '.join(product['accounts'])}) — truyền --account.")
    return {"account": account, "full_name": full_name, "app_id": app_id, "app_store": app_store,
            "budget": a.daily_budget, "tcpa": tcpa, "network": network}


def execute_create(a, *, transport=requests_transport, sleep=time.sleep, projects=None, creds=None,
                   out=None, err=None, env=None, now=None, log_dir=None, authz=None):
    """Tạo MỘT campaign App thử, luôn PAUSED. Trả (mã thoát, bản ghi). Mặc định chạy thử (validateOnly).

    `authz`: như `execute` — chỉ cho người gọi trong tiến trình (selftest); xem authorize_create."""
    out = out or sys.stdout
    err = err or sys.stderr
    human = err if a.json else out

    def say(msg=""):
        print(msg, file=human)

    now = now or datetime.now(timezone.utc)
    ts = now.isoformat(timespec="seconds")
    rec = {
        "ts": ts, "event": "RESULT", "mode": "create_apply" if a.apply else "create_dry_run",
        "product": None, "account": None, "campaign_id": None, "campaign_name": None, "app_id": None,
        "app_store": None, "currency": None, "budget_micros": None, "target_cpa_micros": None,
        "youtube_only": bool(a.youtube_only), "network_set": a.network_set, "status_sent": TEST_STATUS, "validate": None, "applied": False,
        "readback": None, "outcome": None, "refusal": None, "error": None, "reason": a.reason,
        "manual_order": a.manual_order, "action_id": a.action_id,
        "actor": a.actor or _default_actor(), "host": platform.node(),
        "attempt_retries": 0, "request_ids": [], "writer_sha256": writer_sha256(),
    }
    env = os.environ if env is None else env
    api, product, log_path = None, None, None
    intent_written = False

    def finish(outcome, exit_code):
        rec["outcome"] = outcome
        if api is not None:
            rec["attempt_retries"] = api.retries
            rec["request_ids"] = list(api.request_ids)
        if log_path is not None:
            try:
                append_log(log_path, rec)
            except Exception as exc:  # noqa: BLE001
                say(f"CẢNH BÁO: không ghi được sổ writer ({log_path}): {exc}")
                rec["log_error"] = str(exc)
        if a.json:
            print(json.dumps(rec, ensure_ascii=False), file=out)
        return exit_code, rec

    try:
        # 0) như execute(): tạo thật tới Google thật mà gốc repo bị đổi (CLAUDE_PROJECT_DIR) → từ chối trước khi đọc
        #    bất cứ thứ gì của gốc đó; dòng sổ writer ghi vào cây của CHÍNH writer.
        if a.apply and _is_real_google(transport) and root_redirected():
            rec["product_requested"] = a.product or env.get("PROJECT_CODE")
            try:
                log_path = log_file(None, ts, log_dir) if log_dir else _writer_root_log(ts)
            except Exception as exc:  # noqa: BLE001
                say(f"CẢNH BÁO: không mở được sổ writer: {exc}")
            raise Refused("ROOT_REDIRECTED",
                          "Gốc repo đang trỏ khác gốc của writer (CLAUDE_PROJECT_DIR) — khoá, sổ máy và cấu hình sẽ "
                          "đọc từ cây khác trong khi chìa Google Ads là chìa thật. Không tạo thật.")
        pending = None
        try:
            projects = load_projects() if projects is None else projects
            product = resolve_product(a, projects, env)
            rec["product"] = product["code"]
        except Refused as exc:
            pending = exc
        except Exception as exc:  # noqa: BLE001
            pending = Refused("PROJECTS_UNREADABLE", f"Không đọc được config/projects.json: {exc}")
        if product is None:
            rec["product_requested"] = a.product or env.get("PROJECT_CODE")
        try:
            log_path = log_file(product["code"] if product else None, ts, log_dir)
        except Exception as exc:  # noqa: BLE001
            if a.apply and pending is None:
                pending = Refused("LOG_UNWRITABLE", f"Không mở được sổ writer: {exc} — không ghi thật khi không có sổ.")
            say(f"CẢNH BÁO: không mở được sổ writer: {exc}")
        if pending is not None:
            raise pending
        p = preflight_create(a, product, projects[product["code"]])
        account, full_name = p["account"], p["full_name"]
        budget_micros = to_target("daily_budget", p["budget"])
        tcpa_micros = to_target("target_cpa", p["tcpa"]) if p["tcpa"] is not None else None
        rec.update(account=account, campaign_name=full_name, app_id=p["app_id"], app_store=p["app_store"],
                   budget_micros=budget_micros, target_cpa_micros=tcpa_micros)
        creds = load_creds() if creds is None else creds
        api = Api(creds, account, direct_access_accounts(projects), transport=transport, sleep=sleep)
        currency = read_currency(api)
        rec["currency"] = currency
        if not currency:
            raise Refused("CURRENCY_UNKNOWN", "Không đọc được customer.currency_code — từ chối.")
        if a.currency and a.currency.strip().upper() != currency.upper():
            raise Refused("CURRENCY_MISMATCH", f"Tiền tệ tài khoản là {currency}, không phải {a.currency.upper()} như đã khai.")
        cap = TEST_BUDGET_CAP.get(currency.upper())
        if cap is None:
            raise Refused("CURRENCY_NOT_ALLOWED",
                          f"Tiền tệ {currency} chưa có trần ngân sách campaign thử ({', '.join(TEST_BUDGET_CAP)}) — từ chối.")
        if p["budget"] > cap + 1e-9:
            raise Refused("TEST_BUDGET_CAP",
                          f"Ngân sách ngày {p['budget']:,.0f} {currency} vượt trần cứng {cap:,} {currency} cho campaign thử.")
        say(f"Sản phẩm {product['code']} · tài khoản {account}"
            f"{' (đăng nhập trực tiếp, không qua MCC)' if api.direct else ''} · tiền tệ {currency}")
        say(f"Tạo campaign thử \"{full_name}\" (app {p['app_id']}) · ngân sách {fmt_value('daily_budget', budget_micros)}/ngày"
            f" · trạng thái {TEST_STATUS}" + (f" · mạng: {json.dumps(p['network'])}" if p["network"] else ""))
        if find_campaign_by_name(api, full_name) is not None:
            raise Refused("CAMPAIGN_EXISTS", f"Đã có campaign tên \"{full_name}\" trong tài khoản {account} — không tạo thêm.")
        ops = build_create_ops(account, full_name, p["app_id"], p["app_store"], budget_micros, tcpa_micros,
                               p["network"])
        try:
            api.mutate_batch(ops, validate_only=True)
            rec["validate"] = "OK"
        except ApiError as exc:
            rec["validate"] = f"FAIL: {exc}"
            rec["error"] = str(exc)
            say(f"Google từ chối khi kiểm hợp lệ: {exc}")
            return finish("VALIDATE_FAILED", EXIT_API)
        if not a.apply:
            say("CHẠY THỬ: Google chấp nhận yêu cầu tạo, CHƯA tạo gì. Thêm --apply để tạo thật.")
            return finish("DRY_RUN_OK", EXIT_OK)

        rec["authorization"] = authorize_create(a, product, authz=authz)
        say("Uỷ quyền tạo thật: máy giữ khoá sản phẩm, sổ máy qua kiểm chuỗi, sản phẩm không bị dừng. Lưu ý: lệnh tạo camp "
            "CHƯA có mã xác nhận 6 số qua email và CHƯA tra control file (hai lớp đó gắn với camp + trường có sẵn).")
        if log_path is None:
            raise Refused("LOG_UNWRITABLE", "Không có sổ writer — không ghi thật.")
        append_log(log_path, dict(rec, event="INTENT", outcome="INTENT"))
        intent_written = True

        def recheck():
            """Trước khi gửi lại: đã có campaign cùng tên → True (không gửi lần hai)."""
            try:
                return find_campaign_by_name(api, full_name) is not None
            except Exception as exc:  # noqa: BLE001
                raise RecheckAbort(f"không đọc lại được trước khi gửi lại ({exc})") from exc

        try:
            res = api.mutate_batch(ops, validate_only=False, recheck=recheck)
        except RecheckAbort as exc:
            rec.update(applied=None, error=str(exc))
            say(f"DỪNG, không gửi lại: {exc}. Trạng thái chưa rõ — cần đối soát.")
            return finish(UNKNOWN, EXIT_API)
        except ApiError as exc:
            rec["error"] = str(exc)
            try:
                got = find_campaign_by_name(api, full_name)
            except Exception as exc2:  # noqa: BLE001
                got = None
                rec["error"] += f" | đọc lại cuối lỗi: {exc2}"
                rec.update(applied=None)
                say(f"Lỗi khi tạo ({exc}) và không đọc lại được — cần đối soát.")
                return finish(UNKNOWN, EXIT_API)
            if got is None:
                definitive = exc.status is not None and 400 <= exc.status < 500 and exc.status != 429 \
                    and api.unsure_real_sends == 0
                if definitive:
                    rec.update(applied=False)
                    say(f"Google từ chối lệnh tạo: {exc}. Không có campaign nào được tạo.")
                    return finish("API_ERROR", EXIT_API)
                rec.update(applied=None)
                say(f"Lỗi khi tạo ({exc}) và không xác định được Google đã tạo hay chưa — cần đối soát.")
                return finish(UNKNOWN, EXIT_API)
            res = ALREADY_APPLIED
        rec["applied"] = True
        got = None
        try:
            for i in range(len(READBACK_WAITS) + 1):
                if i:
                    api.sleep(READBACK_WAITS[i - 1])
                    api.slept.append(READBACK_WAITS[i - 1])
                got = find_campaign_by_name(api, full_name)
                if got is not None:
                    break
        except Exception as exc:  # noqa: BLE001
            rec["error"] = f"đọc lại sau khi tạo lỗi: {type(exc).__name__}: {exc}"
            say(f"ĐÃ GỬI nhưng KHÔNG đọc lại được ({exc}). Không ghi sửa — báo người kiểm.")
            return finish("READBACK_UNKNOWN", EXIT_READBACK)
        if got is None:
            say("ĐÃ GỬI nhưng đọc lại KHÔNG thấy campaign. Không ghi sửa — báo người kiểm.")
            return finish("READBACK_UNKNOWN", EXIT_READBACK)
        rec.update(campaign_id=got["id"], readback={"status": got["status"], "app_id": got["app_id"],
                                                    "channel": got["channel"], "sub_type": got["sub_type"],
                                                    "network": got["network"], "budget_micros": got["budget_micros"]})
        if got["status"] != TEST_STATUS or got["app_id"] != p["app_id"]:
            say(f"ĐÃ TẠO nhưng đọc lại KHÔNG khớp: trạng thái {got['status']}, app {got['app_id']}. "
                "Không ghi sửa — báo người kiểm.")
            return finish("READBACK_MISMATCH", EXIT_READBACK)
        say(f"ĐÃ TẠO campaign {got['id']} — {got['name']} · {got['status']} · đọc lại khớp."
            + (" (đã tồn tại sau lỗi mạng — không gửi lần hai)" if res == ALREADY_APPLIED else ""))
        return finish("ALREADY_APPLIED" if res == ALREADY_APPLIED else "APPLIED", EXIT_OK)
    except Refused as exc:
        rec["refusal"] = exc.code
        rec["error"] = str(exc)
        say(f"TỪ CHỐI [{exc.code}]: {exc}")
        return finish("REFUSED", EXIT_REFUSED)
    except ApiError as exc:
        rec["error"] = str(exc)
        say(f"Lỗi Google Ads: {exc}")
        return finish("API_ERROR", EXIT_API)
    except Exception as exc:  # noqa: BLE001
        rec["error"] = f"{type(exc).__name__}: {exc}"
        if intent_written:
            rec["applied"] = None
            say(f"LỖI ngoài dự kiến SAU khi đã ghi ý định gửi: {rec['error']} — trạng thái chưa rõ, cần đối soát.")
            return finish(UNKNOWN, EXIT_API)
        say(f"LỖI ngoài dự kiến, chưa gửi lệnh ghi nào: {rec['error']}")
        return finish("CRASH", EXIT_API)


def _default_actor():
    try:
        user = getpass.getuser()
    except Exception:  # noqa: BLE001 — runner không có biến môi trường người dùng
        user = "unknown"
    return f"{user}@{platform.node() or 'unknown-host'}"


def _settle_after_write_error(api, cid, field, target, before_live, exc, rec, say):
    """Ghi thật lỗi / hết lượt: đọc live lần cuối để biết Google đã áp chưa. Trả (outcome, exit)."""
    rec["error"] = str(exc)
    try:
        live = live_value(read_campaign(api, cid), field)
    except Exception as exc2:  # noqa: BLE001
        live = None
        rec["error"] += f" | đọc lại cuối lỗi: {exc2}"
    if live is not None and same_value(field, live, target):
        rec.update(applied=True, readback=_units(field, live))
        say(f"Lỗi khi ghi ({exc}) nhưng đọc lại thấy giá trị ĐÃ đạt đích — coi như đã áp.")
        return "APPLIED", EXIT_OK
    # 4xx (kể cả 429 RESOURCE_EXHAUSTED: Google từ chối cả lệnh, không xử lý) + không lượt gửi mơ hồ nào + live vẫn bằng
    # giá trị trước = CHẮC CHẮN chưa áp → lỗi thường, không phải UNKNOWN (UNKNOWN dừng cả sản phẩm chờ đối soát — một
    # đợt 429 ở tài khoản dùng chung từng làm sản phẩm đứng tới khi Leader TIEPTUC; stress test 10/11/2026)
    definitive = (exc.status is not None and 400 <= exc.status < 500 and api.unsure_real_sends == 0)
    if live is not None and same_value(field, live, before_live) and definitive:
        rec.update(applied=False, readback=_units(field, live))
        say(f"Google từ chối lệnh ghi: {exc}. Giá trị live không đổi.")
        return "API_ERROR", EXIT_API
    rec.update(applied=None, readback=_units(field, live) if live is not None else None)
    say(f"Lỗi khi ghi ({exc}) và không xác định được Google đã áp hay chưa — cần đối soát.")
    return UNKNOWN, EXIT_API


# ------------------------------------------------- Thay chữ quảng cáo (10/11/2026)
def text_norm(s):
    """NFKC + gộp khoảng trắng + bỏ đầu/cuối (chữ gửi Google)."""
    import unicodedata
    return re.sub(r"[ \t]+", " ", unicodedata.normalize("NFKC", str(s or ""))).strip()


def text_key(s):
    """Khoá so trùng: NFKC + casefold + gộp khoảng trắng (cùng luật uac_autopilot.copy_gate.key)."""
    import unicodedata
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", str(s or "")).casefold()).strip()


def text_width(s):
    """Độ rộng theo luật Google: ký tự Đông Á rộng (W/F) = 2."""
    import unicodedata
    return sum(2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1 for ch in str(s or ""))


def text_list_sha(texts, *, multiset=False):
    """Băm danh sách chữ: theo THỨ TỰ và giữ hoa/thường (danh sách sau — đúng chữ sẽ gửi Google) hoặc theo TẬP khoá so
    trùng (danh sách trước — Google có thể đổi thứ tự khi trả về)."""
    if multiset:
        keys = sorted(text_key(x) for x in texts)
    else:
        keys = [text_norm(x) for x in texts]
    return hashlib.sha256(json.dumps(keys, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()


def load_text_file(path, raw=False):
    """(before, after) từ --text-file (đã text_norm — dùng để SO và băm; `raw=True` → nguyên văn trong file). Sai dạng →
    BAD_TEXT_FILE. Chữ GỬI Google không lấy thẳng từ đây: xem text_send_list."""
    try:
        data = json.loads(Path(str(path)).read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        raise Refused("BAD_TEXT_FILE", f"Không đọc được --text-file ({type(exc).__name__}).") from exc
    if not isinstance(data, dict):
        raise Refused("BAD_TEXT_FILE", "--text-file phải là object {before, after}.")
    out = []
    for k in ("before", "after"):
        v = data.get(k)
        if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
            raise Refused("BAD_TEXT_FILE", f"--text-file: `{k}` phải là danh sách chuỗi.")
        out.append(list(v) if raw else [text_norm(x) for x in v])
    return out[0], out[1]


def text_send_list(live, after, added, raw_after=None, restore=False):
    """Danh sách GỬI Google: dòng KHÔNG đổi = đúng chữ LIVE đọc từ read_ad (không NFKC/gộp khoảng trắng — chuẩn hoá
    dòng không đổi là sửa chữ của nó, phá MAX_TEXT_LINES_CHANGED và mất lịch sử asset); chỉ DÒNG MỚI được chuẩn hoá
    (lệnh hoàn: đúng chữ gốc trong --text-file). Dòng không đổi không có trong live → Refused (CAS đã kiểm)."""
    by_key = {}
    for x in live:
        by_key.setdefault(text_key(x), x)
    ka = text_key(added)
    out = []
    for i, x in enumerate(after):
        k = text_key(x)
        if k == ka:
            out.append(str(raw_after[i]).strip() if restore and raw_after is not None else text_norm(x))
        elif k in by_key:
            out.append(by_key[k])
        else:
            raise Refused("TEXT_CAS_MISMATCH", "Dòng chữ không đổi không còn trên ad live — huỷ, lập lại kế hoạch.")
    return out


def text_swap_shape(before, after):
    """(dòng gỡ, dòng thêm). Đúng TEXT_LIST_LEN dòng mỗi bên, không trùng, khác ĐÚNG MAX_TEXT_LINES_CHANGED dòng."""
    if len(before) != TEXT_LIST_LEN or len(after) != TEXT_LIST_LEN:
        raise Refused("TEXT_LIST_LEN", f"Danh sách chữ phải đúng {TEXT_LIST_LEN} dòng (trước {len(before)}, sau "
                                       f"{len(after)}).")
    ka = [text_key(x) for x in after]
    if len(set(ka)) != len(ka) or len({text_key(x) for x in before}) != len(before):
        raise Refused("TEXT_DUPLICATE", "Danh sách chữ có dòng trùng nhau.")
    rem = [text_key(x) for x in before]
    add = []
    for x in ka:
        if x in rem:
            rem.remove(x)
        else:
            add.append(x)
    if len(add) != MAX_TEXT_LINES_CHANGED or len(rem) != MAX_TEXT_LINES_CHANGED:
        raise Refused("TEXT_LINES_CHANGED", f"Mỗi lần ghi đổi đúng {MAX_TEXT_LINES_CHANGED} dòng chữ "
                                            f"(lệnh này đổi {max(len(add), len(rem))}).")
    return before[[text_key(x) for x in before].index(rem[0])], after[ka.index(add[0])]


def _check_text_line(line, field_type):
    if not line or "\n" in line or "\r" in line or re.search(r"[\x00-\x1f\x7f-\x9f​-‏‪-‮"
                                                             r"⁠-⁩﻿]", line):
        raise Refused("TEXT_BAD_CHAR", "Dòng chữ mới rỗng hoặc có ký tự điều khiển / vô hình / đổi chiều.")
    w = text_width(line)
    if w > TEXT_MAX_WIDTH[field_type]:
        raise Refused("TEXT_TOO_WIDE", f"Dòng chữ mới rộng {w} > {TEXT_MAX_WIDTH[field_type]} (chữ Đông Á tính 2).")


def read_ad(api, ad_id):
    """Chữ + trạng thái LIVE của một ad App (headlines/descriptions theo thứ tự Google trả)."""
    q = ("SELECT customer.currency_code, campaign.id, campaign.app_campaign_setting.app_id, ad_group.id, "
         "ad_group_ad.status, ad_group_ad.ad.id, ad_group_ad.ad.app_ad.headlines, ad_group_ad.ad.app_ad.descriptions, "
         "ad_group_ad.policy_summary.approval_status, ad_group_ad.policy_summary.review_status "
         f"FROM ad_group_ad WHERE ad_group_ad.ad.id = {int(ad_id)}")
    rows = api.search(q)
    if not rows:
        raise Refused("AD_NOT_FOUND", f"Không thấy ad {ad_id} trong tài khoản {api.account}.")
    row = rows[0]
    aga, camp, cust = row.get("adGroupAd") or {}, row.get("campaign") or {}, row.get("customer") or {}
    app_ad = (aga.get("ad") or {}).get("appAd") or {}
    pol = aga.get("policySummary") or {}
    return {"ad_id": str((aga.get("ad") or {}).get("id") or ad_id), "campaign_id": str(camp.get("id") or ""),
            "ad_group_id": str((row.get("adGroup") or {}).get("id") or ""), "status": str(aga.get("status") or ""),
            "app_id": str((camp.get("appCampaignSetting") or {}).get("appId") or ""),
            "currency": cust.get("currencyCode") or "",
            "approval_status": str(pol.get("approvalStatus") or ""), "review_status": str(pol.get("reviewStatus") or ""),
            "headlines": [str((x or {}).get("text") or "") for x in app_ad.get("headlines") or []],
            "descriptions": [str((x or {}).get("text") or "") for x in app_ad.get("descriptions") or []]}


def _ad_texts(ad, field_type):
    return list(ad["headlines"] if field_type == "HEADLINE" else ad["descriptions"])


def check_text_guards(ad, product, campaign_id, field_type, before, after, *, currency=None):
    """Guard cấp writer của lệnh thay chữ trên ad LIVE. Trả (dòng gỡ, dòng thêm); sai → Refused."""
    if not ad["currency"]:
        raise Refused("CURRENCY_UNKNOWN", "Không đọc được customer.currency_code — từ chối.")
    if currency and currency.strip().upper() != ad["currency"].upper():
        raise Refused("CURRENCY_MISMATCH", f"Tiền tệ tài khoản là {ad['currency']}, không phải {currency.upper()}.")
    if str(ad["campaign_id"]) != str(campaign_id):
        raise Refused("AD_CAMPAIGN_MISMATCH", f"Ad {ad['ad_id']} thuộc camp {ad['campaign_id'] or '?'}, không phải "
                                              f"{campaign_id}.")
    if not ad["app_id"] or ad["app_id"] not in product["app_ids"]:
        raise Refused("APP_NOT_IN_PRODUCT", f"Camp của ad chạy app {ad['app_id'] or '?'} — không thuộc sản phẩm "
                                            f"{product['code']}.")
    if ad["status"].upper() != "ENABLED":
        raise Refused("AD_NOT_ENABLED", f"Ad {ad['ad_id']} đang {ad['status'] or '?'} — chỉ thay chữ ad đang chạy.")
    if ad["review_status"].upper() in TEXT_REVIEW_BUSY:
        raise Refused("AD_IN_REVIEW", f"Ad {ad['ad_id']} đang được Google duyệt — chờ duyệt xong.")
    live = _ad_texts(ad, field_type)
    if sorted(text_key(x) for x in live) != sorted(text_key(x) for x in before):
        raise Refused("TEXT_CAS_MISMATCH", "Danh sách chữ live khác danh sách trước đã lên kế hoạch — huỷ, lập lại "
                                           "kế hoạch.")
    removed, added = text_swap_shape(before, after)
    _check_text_line(added, field_type)
    # dòng không đổi gửi đúng chữ live (text_send_list) — Google đã nhận chúng; chỉ đo độ rộng dòng mới
    return removed, added


def build_text_op(account, ad_id, field_type, after):
    """(service, operation) thay TRỌN danh sách một loại dòng của AppAd (AdService, sửa tại chỗ — không xoá ad)."""
    key = "headlines" if field_type == "HEADLINE" else "descriptions"
    return "ads", {"updateMask": f"appAd.{key}",
                   "update": {"resourceName": f"customers/{_acct(account)}/ads/{int(ad_id)}",
                              "appAd": {key: [{"text": t} for t in after]}}}


def readback_text(api, ad_id, field_type, after, waits=READBACK_WAITS):
    """Đọc lại tới khi TẬP dòng live = danh sách sau. Trả (khớp?, danh sách live cuối)."""
    live = None
    want = sorted(text_key(x) for x in after)
    for i in range(len(waits) + 1):
        if i:
            api.sleep(waits[i - 1])
            api.slept.append(waits[i - 1])
        live = _ad_texts(read_ad(api, ad_id), field_type)
        if sorted(text_key(x) for x in live) == want:
            return True, live
    return False, live


def _text_permit_message(a):
    before, after = load_text_file(a.text_file)
    if not str(a.account or "").strip():
        raise Refused("MISSING_ACCOUNT", "Giấy phép ghi thật đòi --account <CUSTOMER_ID> tường minh.")
    msg = {"product": str(a.product or "").strip().upper(), "customer_id": _acct(a.account),
           "campaign_id": str(a.campaign_id or "").strip(), "field": TEXT_FIELD,
           "ad_id": str(a.ad_id or "").strip(), "field_type": str(a.field_type or ""),
           "after": text_list_sha(after), "expect_before": text_list_sha(before, multiset=True),
           "restore": bool(a.text_restore), "action_id": (str(a.action_id).strip() if a.action_id else None)}
    return json.dumps(msg, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _text_ledger_diffs(ln, code, account, cid, ad_id, field_type, before, after):
    """Trường của dòng sổ (APPROVED/INTENT) lệch lệnh thay chữ — before/after trên sổ = {ad_id, field_type, texts}."""
    diffs = []
    if str(ln.get("product") or "").strip().upper() != code:
        diffs.append("product")
    if _acct(ln.get("customer_id") or "") != account:
        diffs.append("customer_id")
    if str(ln.get("campaign_id") or "").strip() != cid:
        diffs.append("campaign_id")
    if str(ln.get("field") or "") != TEXT_FIELD:
        diffs.append("field")
        return diffs
    lb, la = ln.get("before") if isinstance(ln.get("before"), dict) else {}, \
        ln.get("after") if isinstance(ln.get("after"), dict) else {}
    if str(lb.get("ad_id") or "") != ad_id or str(la.get("ad_id") or "") != ad_id:
        diffs.append("ad_id")
    if str(lb.get("field_type") or "") != field_type or str(la.get("field_type") or "") != field_type:
        diffs.append("field_type")
    tb, ta = lb.get("texts"), la.get("texts")
    if not isinstance(tb, list) or text_list_sha(tb, multiset=True) != text_list_sha(before, multiset=True):
        diffs.append("before")
    if not isinstance(ta, list) or text_list_sha(ta) != text_list_sha(after):
        diffs.append("after")
    return diffs


def _authorize_text(a, code, account, cid, before, after, authz, history, now):
    """Uỷ quyền GHI THẬT lệnh thay chữ: máy giữ khoá sản phẩm + giấy phép HMAC (băm danh sách chữ) + sổ máy (APPROVED → INTENT, khớp
    ad/loại/băm danh sách, chưa kết thúc, không DỪNG) + control (đòn text_assets + text_languages). Lệnh HOÀN chữ
    (--text-restore): dòng duyệt phải là luật hoàn có lệnh cha, và danh sách đích = danh sách TRƯỚC của lệnh cha."""
    if not _claim_holder(authz, code):
        _refuse_not_holder(code, "ghi chữ thật")
    if not a.action_id or a.manual_order:
        raise Refused("TEXT_SWAP_EXECUTOR_ONLY", "Ghi chữ thật chỉ đi qua executor (--action-id + --permit); lệnh tay "
                                                 "chỉ được chạy thử (không --apply).")
    permit = str(a.permit or "").strip().lower()
    if not permit:
        raise Refused("MISSING_PERMIT", "--apply --action-id đòi --permit (giấy phép của executor trên máy giữ khoá).")
    try:
        pkey = _authz_call(authz, "load_key", "permit")
    except Exception as exc:  # noqa: BLE001
        raise Refused("NO_PERMIT_KEY", f"Không nạp được khoá giấy phép ({type(exc).__name__}).") from exc
    if not pkey:
        raise Refused("NO_PERMIT_KEY", "Khoá giấy phép của máy rỗng.")
    want = hmac.new(pkey, permit_message(a).encode("utf-8"), hashlib.sha256).hexdigest()
    if not PERMIT_RE.match(permit) or not hmac.compare_digest(permit, want):
        raise Refused("BAD_PERMIT", "Giấy phép không khớp lệnh thay chữ này (ad/loại/danh sách chữ/action-id).")
    aid = str(a.action_id).strip()
    if any(str(r.get("event") or "") == "INTENT" and str(r.get("action_id") or "") == aid
           and str(r.get("product") or "") == code for r in history):
        raise Refused("PERMIT_USED", f"Giấy phép của {aid} đã dùng — không ghi lần hai.")
    lines = _verified_ledger(code, authz)
    mine = [ln for ln in lines if str(ln.get("action_id") or "") == aid]
    done = sorted({str(ln.get(k) or "") for ln in mine for k in ("event", "state")} & LEDGER_TERMINAL_EVENTS)
    if done:
        raise Refused("NOT_APPROVED_IN_LEDGER", f"{aid} đã có dòng kết thúc trên sổ ({', '.join(done)}).")
    approved = [i for i, ln in enumerate(mine) if str(ln.get("state") or "") == "APPROVED"]
    if not approved:
        raise Refused("NOT_APPROVED_IN_LEDGER", f"{aid} chưa có dòng DUYỆT (APPROVED) trên sổ máy.")
    intents = [ln for ln in mine[approved[-1] + 1:] if str(ln.get("event") or "") == "INTENT"]
    if not intents:
        raise Refused("NOT_APPROVED_IN_LEDGER", f"{aid} chưa có dòng INTENT sau dòng duyệt.")
    ad_id, ft = str(a.ad_id).strip(), str(a.field_type)
    for ln in [mine[approved[-1]]] + intents:
        diffs = _text_ledger_diffs(ln, code, account, cid, ad_id, ft, before, after)
        if diffs:
            raise Refused("LEDGER_MISMATCH", f"Dòng sổ {ln.get('event')} của {aid} lệch lệnh ở: {', '.join(diffs)}.")
    rule = str(mine[approved[-1]].get("rule_id") or "")
    if a.text_restore:
        parent = str(mine[approved[-1]].get("parent_id") or "")
        if rule not in ("WATCH_ROLLBACK", "EMAIL_ROLLBACK", "STOP_ROLLBACK") or not parent:
            raise Refused("LEDGER_MISMATCH", f"--text-restore nhưng {aid} không phải lệnh hoàn có lệnh cha.")
        pl = [ln for ln in lines if str(ln.get("action_id") or "") == parent and str(ln.get("field") or "") == TEXT_FIELD]
        pb = (pl[0].get("before") or {}) if pl else {}
        if not pl or text_list_sha(pb.get("texts") or [], multiset=True) != text_list_sha(after, multiset=True):
            raise Refused("LEDGER_MISMATCH", f"--text-restore: danh sách đích không phải danh sách trước của {parent}.")
    elif rule != "TEXT_SWAP":
        raise Refused("LEDGER_MISMATCH", f"{aid} không phải lệnh TEXT_SWAP (luật {rule or '?'}).")
    kill = _active_kill(lines, code)
    if kill:
        raise Refused("KILLED", f"Sản phẩm {code} đang DỪNG theo sổ máy ({kill}) — không ghi.")
    try:
        terms = _authz_call(authz, "control_terms", code, account, cid, TEXT_FIELD, now)
        ok, why = bool(terms["ok"]), str(terms.get("why") or "")
    except Exception as exc:  # noqa: BLE001
        raise Refused("CONTROL_UNREADABLE", f"Không đọc được control file của {code} ({type(exc).__name__}).") from exc
    if not ok:
        raise Refused("NOT_IN_CONTROL", f"Control file của {code} không cho phép ghi chữ: {why}.")
    return "permit"


def execute_text_swap(a, *, transport=requests_transport, sleep=time.sleep, projects=None, creds=None,
                      out=None, err=None, env=None, now=None, log_dir=None, authz=None):
    """Thay MỘT dòng chữ của MỘT ad App: đọc ad live → guard (so-và-đặt cả danh sách, 5 dòng, đổi đúng 1, độ rộng,
    ad đang chạy + không đang duyệt) → bộ kiểm chữ tất định (copy_gate, trừ lệnh hoàn) → validateOnly → [--apply]
    uỷ quyền → INTENT → ghi → đọc lại (tập dòng). Trả (mã thoát, bản ghi)."""
    out = out or sys.stdout
    err = err or sys.stderr
    human = err if a.json else out

    def say(msg=""):
        print(msg, file=human)

    now = now or datetime.now(timezone.utc)
    ts = now.isoformat(timespec="seconds")
    rec = {"ts": ts, "event": "RESULT", "mode": "apply" if a.apply else "dry_run", "product": None, "account": None,
           "campaign_id": a.campaign_id, "ad_id": a.ad_id, "field": TEXT_FIELD, "field_type": a.field_type,
           "before": None, "after": None, "before_sha": None, "after_sha": None, "validate": None, "applied": False,
           "readback": None, "outcome": None, "refusal": None, "error": None, "reason": a.reason,
           "action_id": a.action_id, "manual_order": a.manual_order, "restore": bool(a.text_restore),
           "actor": a.actor or _default_actor(), "host": platform.node(), "attempt_retries": 0, "request_ids": [],
           "writer_sha256": writer_sha256()}
    env = os.environ if env is None else env
    api = None
    log_path = None
    intent_written = False

    def finish(outcome, exit_code):
        rec["outcome"] = outcome
        if api is not None:
            rec["attempt_retries"] = api.retries
            rec["request_ids"] = list(api.request_ids)
        if log_path is not None:
            try:
                append_log(log_path, rec)
            except Exception as exc:  # noqa: BLE001
                say(f"CẢNH BÁO: không ghi được sổ writer ({log_path}): {exc}")
                rec["log_error"] = str(exc)
        if a.json:
            print(json.dumps(rec, ensure_ascii=False), file=out)
        return exit_code, rec

    try:
        if a.apply and _is_real_google(transport) and root_redirected():
            try:
                log_path = log_file(None, ts, log_dir) if log_dir else _writer_root_log(ts)
            except Exception as exc:  # noqa: BLE001
                say(f"CẢNH BÁO: không mở được sổ writer: {exc}")
            raise Refused("ROOT_REDIRECTED", "Gốc repo đang trỏ khác gốc của writer — không ghi thật.")
        pending, product = None, None
        try:
            projects = load_projects() if projects is None else projects
            product = resolve_product(a, projects, env)
            rec["product"] = product["code"]
        except Refused as exc:
            pending = exc
        except Exception as exc:  # noqa: BLE001
            pending = Refused("PROJECTS_UNREADABLE", f"Không đọc được config/projects.json: {exc}")
        try:
            log_path = log_file(product["code"] if product else None, ts, log_dir)
        except Exception as exc:  # noqa: BLE001
            if a.apply and pending is None:
                pending = Refused("LOG_UNWRITABLE", f"Không mở được sổ writer: {exc} — không ghi thật.")
            say(f"CẢNH BÁO: không mở được sổ writer: {exc}")
        if pending is not None:
            raise pending
        if _fields_requested(a) or a.create_test_campaign or a.kpi is not None or a.expect_before is not None:
            raise Refused("ONE_FIELD", "--text-swap không đi cùng --target-cpa/--daily-budget/--status/"
                                       "--create-test-campaign/--kpi/--expect-before (so-và-đặt nằm trong --text-file).")
        if not re.fullmatch(r"[0-9]{1,20}", str(a.campaign_id or "").strip()):
            raise Refused("BAD_CAMPAIGN_ID", "--campaign-id phải là dãy chữ số 0-9.")
        if not re.fullmatch(r"[0-9]{1,20}", str(a.ad_id or "").strip()):
            raise Refused("BAD_AD_ID", "--ad-id phải là dãy chữ số 0-9.")
        if a.field_type not in TEXT_FIELD_TYPES:
            raise Refused("BAD_FIELD_TYPE", "--field-type phải là HEADLINE hoặc DESCRIPTION.")
        if not a.text_file:
            raise Refused("BAD_TEXT_FILE", "--text-swap đòi --text-file.")
        before, after = load_text_file(a.text_file)
        rec.update(before=before, after=after, before_sha=text_list_sha(before, multiset=True),
                   after_sha=text_list_sha(after))
        if a.apply:
            if not a.product:
                raise Refused("MISSING_PRODUCT", "--apply đòi --product <MÃ> tường minh trên dòng lệnh.")
            if not (a.reason or "").strip():
                raise Refused("MISSING_REASON", "--apply đòi --reason \"<lý do>\".")
            if a.manual_order or not a.action_id:
                raise Refused("TEXT_SWAP_EXECUTOR_ONLY", "Ghi chữ thật chỉ đi qua executor (--action-id + --permit).")
        if a.action_id:
            m = ACTION_ID_RE.match(a.action_id.strip())
            if not m or m.group(1) != product["code"]:
                raise Refused("BAD_ACTION_ID", f"--action-id phải dạng GA-{product['code']}-<YYYYMMDD>-<nn>.")
        if a.account:
            account = _acct(a.account)
            if account not in product["accounts"]:
                raise Refused("ACCOUNT_NOT_IN_PRODUCT", f"Tài khoản {account} không thuộc sản phẩm {product['code']}.")
        elif len(product["accounts"]) == 1:
            account = product["accounts"][0]
        else:
            raise Refused("ACCOUNT_AMBIGUOUS", f"Sản phẩm {product['code']} có nhiều tài khoản — truyền --account.")
        cid, ad_id, ft = str(a.campaign_id).strip(), str(a.ad_id).strip(), a.field_type
        rec.update(account=account, campaign_id=cid)
        creds = load_creds() if creds is None else creds
        api = Api(creds, account, direct_access_accounts(projects), transport=transport, sleep=sleep)
        ad = read_ad(api, ad_id)
        rec.update(app_id=ad["app_id"], currency=ad["currency"], ad_group_id=ad["ad_group_id"])
        say(f"Ad {ad_id} — camp {ad['campaign_id']} (app {ad['app_id']}) | {ad['status']} | duyệt {ad['review_status']}")
        removed, added = check_text_guards(ad, product, cid, ft, before, after, currency=a.currency)
        rec.update(removed_line=removed, added_line=added)
        if not a.text_restore:
            # lượt kiểm THỨ HAI của bộ kiểm chữ tất định (lượt một ở lập kế hoạch) — đọc lỗi = từ chối. SPEC v3: kèm ad
            # group của ad + toàn bộ chữ đang chạy của nó (mỗi ad group đúng một App ad) để kiểm theo key content.
            try:
                scope = [("HEADLINE", x) for x in ad["headlines"]] + [("DESCRIPTION", x) for x in ad["descriptions"]]
                if _authz_has(authz, "copy_gate_v3"):
                    why = _authz_call(authz, "copy_gate_v3", product["code"], account, cid, ft, before, after,
                                      ad["ad_group_id"] or None, scope)
                elif _authz_kw(authz, "copy_gate", "ad_group_id"):
                    # executor (uac_autopilot.executor._copy_gate_fn) nhận ad group của ad qua tham số khoá
                    why = _authz_fn(authz, "copy_gate")(product["code"], account, cid, ft, before, after,
                                                        ad_group_id=ad["ad_group_id"] or None,
                                                        ad_group_scope_before=scope)
                else:
                    why = _authz_call(authz, "copy_gate", product["code"], account, cid, ft, before, after)
            except Exception as exc:  # noqa: BLE001
                raise Refused("COPY_GATE_UNAVAILABLE", f"Không chạy được bộ kiểm chữ ({type(exc).__name__}: {exc}) — "
                                                       "không ghi chữ.") from exc
            if not isinstance(why, list) or why:
                raise Refused("COPY_GATE", "Bộ kiểm chữ từ chối: " + "; ".join(str(x) for x in (why or ["?"]))[:600])
        raw_after = load_text_file(a.text_file, raw=True)[1] if a.text_restore else None
        send = text_send_list(_ad_texts(ad, ft), after, added, raw_after=raw_after, restore=bool(a.text_restore))
        new_line = send[[text_key(x) for x in send].index(text_key(added))]
        _check_text_line(new_line, ft)
        rec["sent"] = send
        service, op = build_text_op(account, ad_id, ft, send)
        say(f"  {ft}: thay 1 dòng (đổi '{removed}' → '{added}')")
        try:
            mutate_one(api, service, op, validate_only=True)
            rec["validate"] = "OK"
        except ApiError as exc:
            rec["validate"] = f"FAIL: {exc}"
            rec["error"] = str(exc)
            say(f"Google từ chối khi kiểm hợp lệ ({service}): {exc}")
            return finish("VALIDATE_FAILED", EXIT_API)
        if not a.apply:
            say("CHẠY THỬ: Google chấp nhận yêu cầu, CHƯA áp dụng.")
            return finish("DRY_RUN_OK", EXIT_OK)
        try:
            history = _log_history(log_path, now)
        except Exception as exc:  # noqa: BLE001
            raise Refused("LOG_UNWRITABLE", f"Không đọc được sổ writer ({type(exc).__name__}) — không ghi thật.") from exc
        rec["authorization"] = _authorize_text(a, product["code"], account, cid, before, after, authz, history, now)
        say("Uỷ quyền ghi thật: giấy phép khớp + action đã DUYỆT trên sổ máy.")
        if log_path is None:
            raise Refused("LOG_UNWRITABLE", "Không có sổ writer — không ghi thật.")
        append_log(log_path, dict(rec, event="INTENT", outcome="INTENT"))
        intent_written = True
        want_after = sorted(text_key(x) for x in after)
        want_before = sorted(text_key(x) for x in before)

        def recheck():
            try:
                live_now = sorted(text_key(x) for x in _ad_texts(read_ad(api, ad_id), ft))
            except Exception as exc:  # noqa: BLE001
                raise RecheckAbort(f"không đọc lại được trước khi gửi lại ({exc})") from exc
            if live_now == want_after:
                return True
            if live_now == want_before:
                return False
            raise RecheckAbort("chữ live khác cả danh sách trước lẫn danh sách đích — có thay đổi từ chỗ khác")

        try:
            res = mutate_one(api, service, op, validate_only=False, recheck=recheck)
        except RecheckAbort as exc:
            rec.update(applied=None, error=str(exc))
            say(f"DỪNG, không gửi lại: {exc}. Trạng thái chưa rõ — cần đối soát.")
            return finish(UNKNOWN, EXIT_API)
        except ApiError as exc:
            rec["error"] = str(exc)
            try:
                live_now = sorted(text_key(x) for x in _ad_texts(read_ad(api, ad_id), ft))
            except Exception:  # noqa: BLE001
                rec["applied"] = None
                return finish(UNKNOWN, EXIT_API)
            if live_now == want_before and api.unsure_real_sends == 0:
                say(f"Google từ chối lệnh ghi ({exc}); chữ live không đổi.")
                return finish("API_ERROR", EXIT_API)
            if live_now == want_after:
                rec.update(applied=True, readback=after)
                return finish(ALREADY_APPLIED, EXIT_OK)
            rec["applied"] = None
            return finish(UNKNOWN, EXIT_API)
        rec["applied"] = True
        if res == ALREADY_APPLIED:
            rec["readback"] = after
            return finish(ALREADY_APPLIED, EXIT_OK)
        try:
            ok, live = readback_text(api, ad_id, ft, after)
        except Exception as exc:  # noqa: BLE001
            rec["error"] = f"đọc lại sau khi ghi lỗi: {type(exc).__name__}: {exc}"
            return finish("READBACK_UNKNOWN", EXIT_READBACK)
        rec["readback"] = live
        if not ok:
            say("ĐÃ GỬI nhưng đọc lại chữ KHÔNG khớp — không ghi sửa, báo người kiểm.")
            return finish("READBACK_MISMATCH", EXIT_READBACK)
        say("ĐÃ THAY chữ và đọc lại khớp.")
        return finish("APPLIED", EXIT_OK)
    except Refused as exc:
        rec["refusal"] = exc.code
        rec["error"] = str(exc)
        say(f"TỪ CHỐI [{exc.code}]: {exc}")
        return finish("REFUSED", EXIT_REFUSED)
    except ApiError as exc:
        rec["error"] = str(exc)
        say(f"Lỗi Google Ads: {exc}")
        return finish("API_ERROR", EXIT_API)
    except Exception as exc:  # noqa: BLE001
        rec["error"] = f"{type(exc).__name__}: {exc}"
        if intent_written:
            rec["applied"] = None
            return finish(UNKNOWN, EXIT_API)
        return finish("CRASH", EXIT_API)


# ------------------------------------------------- Đổi khung (SPEC v3 — LuongTD cấp quyền 11/11/2026)
# Máy được TẠO camp (chỉ NHÂN BẢN camp có sẵn của chính sản phẩm) / ad group / ad và TẠM DỪNG / BẬT LẠI ad group, ad;
# KHÔNG BAO GIỜ xoá. Ghi thật CHỈ qua executor (--action-id + --permit); lệnh tay chỉ chạy thử. Spec chỉ là DỮ LIỆU —
# payload ghi dựng ở đây (I2). Mọi trần là hằng số đầu file.
SPEC_KEYS = {
    "clone": frozenset({"kind", "product", "customer_id", "source_campaign_id", "name", "cell", "purpose", "test_id",
                        "intent_key", "expect_source", "daily_budget", "target_cpa", "criteria", "planned_days",
                        "end_date", "test_budget_total", "ad_groups"}),
    "ad_group": frozenset({"kind", "product", "customer_id", "campaign_id", "cell", "purpose", "test_id", "intent_key",
                           "expect_source", "planned_days", "test_budget_total", "ad_groups"}),
}
SPEC_AD_GROUP_KEYS = frozenset({"name", "key_content", "language", "ad"})
SPEC_AD_KEYS = frozenset({"headlines", "descriptions", "images", "youtube_videos"})
SPEC_EXPECT_KEYS = {"app_id": "app_id", "app_store": "app_store", "advertising_channel_sub_type": "sub_type",
                    "bidding_strategy_type": "bidding", "goal": "goal", "conversion_actions": "conversion_actions"}
SPEC_CRITERIA_KEYS = frozenset({"locations", "languages"})
ENTITY_MODES = ("ad_group_status", "ad_status")
CLONE_BIDDINGS = ("TARGET_CPA", "MAXIMIZE_CONVERSIONS")     # chiến lược nhân bản được (đặt lúc tạo, không danh mục)
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}\Z")
_HEX10_RE = re.compile(r"^[0-9a-f]{10}\Z")
_DIGITS_RE = re.compile(r"^[0-9]{1,20}\Z")


def _date_of(v):
    s = str(v or "")[:10]
    if not _DATE_RE.match(s):
        return None
    try:
        return datetime.strptime(s, "%Y-%m-%d").date()
    except ValueError:
        return None


def _end_date_of(edt):
    """end_date_time live → `end_date` của writer = ngày ĐẦU TIÊN camp KHÔNG phục vụ (YYYY-MM-DD). None = không có hạn
    (Google trả mốc xa ~2037 cho camp không đặt hạn)."""
    d = _date_of(edt)
    if d is None or d.year >= END_DATE_FAR_YEAR:
        return None
    return (d + timedelta(days=1)).isoformat()


def _end_date_time(end_date):
    """`end_date` (ngày đầu tiên không phục vụ) → end_date_time gửi Google = 23:59:59 của ngày TRƯỚC đó. Camp phục vụ
    đúng [ngày mở, end_date) — cùng cách structops.test_commitment đếm ngày, để cam kết test không tính thiếu."""
    return f"{(_date_of(end_date) - timedelta(days=1)).isoformat()} 23:59:59"


def _today(now):
    return now.astimezone(timezone.utc).date()


def _struct_flags(a):
    return (("clone", bool(getattr(a, "clone_campaign", False))),
            ("ad_group", bool(getattr(a, "create_ad_group", False))),
            ("ad_group_status", getattr(a, "ad_group_status", None) is not None),
            ("ad_status", getattr(a, "ad_status", None) is not None),
            ("end_date", getattr(a, "end_date", None) is not None))


def _struct_mode(a):
    """Lệnh đổi khung của argv: "clone" | "ad_group" | "ad_group_status" | "ad_status" | "end_date" | None. Hai cờ cùng
    lúc → FLAG_CONFLICT (mỗi lệnh MỘT việc)."""
    on = [m for m, v in _struct_flags(a) if v]
    if len(on) > 1:
        raise Refused("FLAG_CONFLICT", f"Các cờ đổi khung loại trừ lẫn nhau ({', '.join(on)}) — mỗi lệnh MỘT việc.")
    return on[0] if on else None


def _struct_requested(a):
    """argv thuộc đường đổi khung (kể cả khi chỉ có --ad-group-id / --spec-file: để lệnh trộn cờ bị từ chối ở đây chứ
    không rơi vào nhánh camp)."""
    return any(v for _m, v in _struct_flags(a)) or bool(getattr(a, "ad_group_id", None)) \
        or bool(getattr(a, "spec_file", None))


def _norm_date_arg(raw, code, flag):
    d = _date_of(raw)
    if d is None or str(raw).strip() != d.isoformat():
        raise Refused(code, f"{flag} phải là ngày YYYY-MM-DD.")
    return d.isoformat()


def _entity_value(mode, ad_group_id, status, ad_id=None):
    """Giá trị before / after trên sổ của lệnh trạng thái ad group / ad (hợp đồng I5: thực thể đích nằm trong giá trị)."""
    v = {"ad_group_id": str(ad_group_id or "").strip()}
    if mode == "ad_status":
        v["ad_id"] = str(ad_id or "").strip()
    v["status"] = str(status or "").strip().upper()
    return v


def _struct_entity_values(a, mode):
    """(field, after, expect_before) chuẩn tắc của lệnh trạng thái ad group / ad hoặc lệnh hạn camp — đúng giá trị
    executor ghi trên sổ (uac_autopilot.types: ENTITY_STATUS_KEYS; end_date = "YYYY-MM-DD" | None)."""
    if mode == "end_date":
        after = _norm_date_arg(a.end_date, "BAD_END_DATE", "--end-date")
        raw = a.expect_before
        if raw is None or str(raw).strip().upper() == END_DATE_NONE:
            return STRUCT_FIELDS[mode], after, None
        return STRUCT_FIELDS[mode], after, _norm_date_arg(str(raw).strip(), "BAD_EXPECT_BEFORE", "--expect-before")
    target = str((a.ad_group_status if mode == "ad_group_status" else a.ad_status) or "").strip().upper()
    if target not in STATUSES:
        raise Refused("BAD_STATUS", f"Trạng thái chỉ nhận {' / '.join(STATUSES)} (không bao giờ xoá).")
    after = _entity_value(mode, a.ad_group_id, target, getattr(a, "ad_id", None))
    exp = None
    if a.expect_before is not None:
        e = str(a.expect_before).strip().upper()
        if e not in STATUSES:
            raise Refused("BAD_EXPECT_BEFORE", f"--expect-before của trạng thái ad group / ad chỉ nhận {' / '.join(STATUSES)}.")
        exp = _entity_value(mode, a.ad_group_id, e, getattr(a, "ad_id", None))
    return STRUCT_FIELDS[mode], after, exp


def load_spec_file(path):
    """Tệp spec JSON (chỉ dữ liệu) → dict. Đọc lỗi / không phải object / có NaN → BAD_SPEC_FILE."""
    if not path:
        raise Refused("BAD_SPEC_FILE", "Lệnh tạo đòi --spec-file <tệp JSON>.")

    def no_const(x):
        raise ValueError(f"giá trị {x} không hợp lệ")
    try:
        spec = json.loads(Path(path).read_text(encoding="utf-8"), parse_constant=no_const)
    except (OSError, ValueError) as exc:
        raise Refused("BAD_SPEC_FILE", f"Không đọc được --spec-file ({type(exc).__name__}: {exc}).") from exc
    if not isinstance(spec, dict):
        raise Refused("BAD_SPEC_FILE", "--spec-file phải là một object JSON.")
    return spec


def _spec_sha(spec):
    try:
        return _so().spec_sha256(spec)
    except (TypeError, ValueError) as exc:
        raise Refused("BAD_SPEC_FILE", f"Không băm được spec ({exc}).") from exc


def _struct_create_permit_message(a, mode):
    """Lệnh TẠO (I5): thông điệp = structops.struct_permit_message({product, customer_id, campaign_id, field,
    spec_sha256, intent_key, action_id}) — CHÍNH hàm lõi executor dùng để ký; spec_sha256 băm lại từ --spec-file."""
    spec = load_spec_file(a.spec_file)
    if not str(a.account or "").strip():
        raise Refused("MISSING_ACCOUNT", "Giấy phép ghi thật đòi --account <CUSTOMER_ID> tường minh.")
    try:
        msg = _so().struct_permit_message(product=a.product, customer_id=_acct(a.account),
                                          campaign_id=str(a.campaign_id or "").strip(), field=STRUCT_FIELDS[mode],
                                          spec_sha256=_spec_sha(spec), intent_key=spec.get("intent_key"),
                                          action_id=a.action_id)
    except ValueError as exc:
        raise Refused("BAD_SPEC_FILE", f"Không dựng được thông điệp giấy phép lệnh tạo: {exc}.") from exc
    return msg.decode("utf-8")


def _struct_entity_permit_message(a, mode):
    """Lệnh trạng thái ad group / ad và lệnh hạn camp: khuôn giấy phép của camp với after / expect_before = giá trị
    trên sổ ({ad_group_id[, ad_id], status} / ngày) — giấy phép dừng ad group G không dùng lại được cho G2."""
    if not str(a.account or "").strip():
        raise Refused("MISSING_ACCOUNT", "Giấy phép ghi thật đòi --account <CUSTOMER_ID> tường minh.")
    field, after, exp = _struct_entity_values(a, mode)
    msg = {"product": str(a.product or "").strip().upper(), "customer_id": _acct(a.account),
           "campaign_id": str(a.campaign_id or "").strip(), "field": field, "after": after, "expect_before": exp,
           "action_id": (str(a.action_id).strip() if a.action_id else None)}
    return json.dumps(msg, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def preflight_struct(a, product):
    """Guard không cần mạng của lệnh đổi khung. Trả dict {mode, field, account, cid, after, expect}; sai → Refused."""
    mode = _struct_mode(a)
    if mode is None:
        if getattr(a, "ad_group_id", None) and a.status is not None:
            raise Refused("FLAG_CONFLICT", "--status là cờ của CAMP — dừng / bật ad group dùng --ad-group-status (lệnh "
                                           "'dừng ad group' không bao giờ đi nhánh camp).")
        raise Refused("FLAG_CONFLICT", "--ad-group-id / --spec-file chỉ đi cùng một lệnh đổi khung (--clone-campaign, "
                                       "--create-ad-group, --ad-group-status, --ad-status).")
    stray = [n for n, v in (("--status", a.status), ("--target-cpa", a.target_cpa), ("--daily-budget", a.daily_budget),
                            ("--text-swap", a.text_swap), ("--create-test-campaign", a.create_test_campaign),
                            ("--text-file", a.text_file), ("--field-type", a.field_type),
                            ("--text-restore", a.text_restore), ("--kpi", a.kpi), ("--name", a.name),
                            ("--app-id", a.app_id), ("--youtube-only", a.youtube_only),
                            ("--network-set", a.network_set)) if v not in (None, False)]
    if stray:
        raise Refused("FLAG_CONFLICT", f"Lệnh đổi khung ({mode}) không đi cùng {', '.join(stray)} — mỗi lệnh MỘT việc.")
    cid = str(a.campaign_id or "").strip()
    if not _DIGITS_RE.match(cid):
        raise Refused("BAD_CAMPAIGN_ID", "Lệnh đổi khung bắt buộc --campaign-id (dãy chữ số): giấy phép băm camp, control "
                                         "tra theo camp.")
    after = expect = None
    if mode in CREATE_MODES:
        if not a.spec_file:
            raise Refused("BAD_SPEC_FILE", "Lệnh tạo đòi --spec-file <tệp JSON>.")
        bad = [n for n, v in (("--ad-group-id", a.ad_group_id), ("--ad-id", a.ad_id),
                              ("--expect-before", a.expect_before)) if v is not None]
        if bad:
            raise Refused("FLAG_CONFLICT", f"Lệnh tạo không dùng {', '.join(bad)} (so-và-đặt nằm trong spec).")
    else:
        if a.spec_file:
            raise Refused("FLAG_CONFLICT", "--spec-file chỉ dùng cho lệnh tạo.")
        if mode in ENTITY_MODES:
            if not _DIGITS_RE.match(str(a.ad_group_id or "").strip()):
                raise Refused("BAD_AD_GROUP_ID", "--ad-group-id phải là dãy chữ số 0-9.")
            if mode == "ad_status" and not _DIGITS_RE.match(str(a.ad_id or "").strip()):
                raise Refused("BAD_AD_ID", "--ad-status đòi --ad-id (dãy chữ số 0-9).")
            if mode == "ad_group_status" and a.ad_id is not None:
                raise Refused("FLAG_CONFLICT", "--ad-group-status không dùng --ad-id (dừng / bật ad dùng --ad-status).")
        elif a.ad_group_id or a.ad_id:
            raise Refused("FLAG_CONFLICT", "--end-date là lệnh cấp camp — không dùng --ad-group-id / --ad-id.")
        _f, after, expect = _struct_entity_values(a, mode)
    if a.apply:
        if a.manual_order or not a.action_id:
            raise Refused("STRUCT_EXECUTOR_ONLY", "Lệnh đổi khung chỉ GHI THẬT qua executor (--action-id + --permit); "
                                                  "lệnh tay chỉ được chạy thử (không --apply).")
        if not a.product:
            raise Refused("MISSING_PRODUCT", "--apply đòi --product <MÃ> tường minh trên dòng lệnh.")
        if not (a.reason or "").strip():
            raise Refused("MISSING_REASON", "--apply đòi --reason \"<lý do>\".")
        if mode not in CREATE_MODES and a.expect_before is None:
            raise Refused("MISSING_EXPECT_BEFORE", "--apply đòi --expect-before <giá trị hiện tại> (so-và-đặt).")
    if a.action_id:
        m = ACTION_ID_RE.match(a.action_id.strip())
        if not m or m.group(1) != product["code"]:
            raise Refused("BAD_ACTION_ID", f"--action-id phải dạng GA-{product['code']}-<YYYYMMDD>-<nn>.")
    if a.manual_order and not HANDLE_RE.match(a.manual_order.strip()):
        raise Refused("BAD_MANUAL_ORDER", "--manual-order phải là handle (chữ, số, . _ -).")
    if a.account:
        account = _acct(a.account)
        if account not in product["accounts"]:
            raise Refused("ACCOUNT_NOT_IN_PRODUCT", f"Tài khoản {account} không thuộc sản phẩm {product['code']}.")
    elif len(product["accounts"]) == 1:
        account = product["accounts"][0]
    else:
        raise Refused("ACCOUNT_AMBIGUOUS", f"Sản phẩm {product['code']} có nhiều tài khoản — truyền --account.")
    return {"mode": mode, "field": STRUCT_FIELDS[mode], "account": account, "cid": cid, "after": after,
            "expect": expect}


# ---- spec
def _pos_num(v):
    return not isinstance(v, bool) and isinstance(v, (int, float)) and math.isfinite(float(v)) and float(v) > 0


def _str_list(v, *, nonempty=False):
    return isinstance(v, list) and all(isinstance(x, str) and x.strip() for x in v) and (bool(v) or not nonempty)


def check_spec(spec, mode, *, product, account, cid):
    """Lược đồ spec (§A.5.1 "Tệp spec"): khoá lạ → SPEC_KEY_UNKNOWN; sai kiểu / thiếu → SPEC_SCHEMA. Không tin `cell`
    (writer tự suy ô ở bước ghi thật)."""
    def unknown(where, keys, allowed):
        extra = sorted(str(k) for k in keys if k not in allowed)
        if extra:
            raise Refused("SPEC_KEY_UNKNOWN", f"Spec có khoá lạ ở {where}: {', '.join(extra)} — writer chỉ nhận dữ liệu "
                                              "đã khai.")

    def bad(msg):
        raise Refused("SPEC_SCHEMA", f"Spec sai lược đồ: {msg}.")

    unknown("gốc", spec, SPEC_KEYS[mode])
    if spec.get("kind") != STRUCT_FIELDS[mode]:
        bad(f"kind phải là {STRUCT_FIELDS[mode]}")
    if str(spec.get("product") or "").strip().upper() != product["code"]:
        bad("product khác --product")
    if _acct(spec.get("customer_id") or "") != account:
        bad("customer_id khác --account")
    parent = "source_campaign_id" if mode == "clone" else "campaign_id"
    if str(spec.get(parent) or "").strip() != cid:
        bad(f"{parent} khác --campaign-id")
    if not isinstance(spec.get("intent_key"), str) or not _HEX10_RE.match(spec["intent_key"]):
        bad("intent_key phải là 10 ký tự hex thường")
    if spec.get("purpose") not in STRUCT_PURPOSES:
        bad(f"purpose phải là một trong {', '.join(STRUCT_PURPOSES)}")
    if not isinstance(spec.get("cell"), str) or not spec["cell"].strip():
        bad("thiếu cell")
    exp = spec.get("expect_source")
    if not isinstance(exp, dict):
        bad("thiếu expect_source")
    unknown("expect_source", exp, SPEC_EXPECT_KEYS)
    if not isinstance(exp.get("app_id"), str) or not exp["app_id"].strip():
        bad("expect_source.app_id bắt buộc")
    for k, v in exp.items():
        if k == "conversion_actions":
            if not _str_list(v):
                bad("expect_source.conversion_actions phải là danh sách chuỗi")
        elif not isinstance(v, str) or not v.strip():
            bad(f"expect_source.{k} phải là chuỗi")
    if spec.get("test_id") is not None:
        m = TEST_ID_RE.match(str(spec["test_id"]))
        if not m or m.group(1) != product["code"]:
            bad(f"test_id phải dạng GA-{product['code']}-<YYYYMMDD>-<9000–9999>")
    if spec.get("planned_days") is not None:
        pd = spec["planned_days"]
        if isinstance(pd, bool) or not isinstance(pd, int) or pd < 1:
            bad("planned_days phải là số nguyên ≥ 1")
    if spec.get("end_date") is not None and _date_of(spec["end_date"]) is None:
        bad("end_date phải là YYYY-MM-DD")
    if spec.get("test_budget_total") is not None and not _pos_num(spec["test_budget_total"]):
        bad("test_budget_total phải là số > 0")
    if mode == "clone":
        if not isinstance(spec.get("name"), str):
            bad("thiếu name")
        if not _pos_num(spec.get("daily_budget")):
            bad("daily_budget phải là số > 0")
        if spec.get("target_cpa") is not None and not _pos_num(spec["target_cpa"]):
            bad("target_cpa phải là số > 0")
        crit = spec.get("criteria")
        if isinstance(crit, dict):
            unknown("criteria", crit, SPEC_CRITERIA_KEYS)
            if not all(_str_list(crit.get(k, [])) for k in SPEC_CRITERIA_KEYS):
                bad("criteria.locations / languages phải là danh sách chuỗi")
        elif crit != "same_as_source":
            bad("criteria phải là \"same_as_source\" hoặc {locations, languages}")
    ags = spec.get("ad_groups")
    lim = MAX_AD_GROUPS_PER_CLONE if mode == "clone" else 1
    if not isinstance(ags, list) or not 1 <= len(ags) <= lim:
        bad(f"ad_groups phải có 1–{lim} mục")
    for i, ag in enumerate(ags):
        if not isinstance(ag, dict):
            bad(f"ad_groups[{i}] phải là object")
        unknown(f"ad_groups[{i}]", ag, SPEC_AD_GROUP_KEYS)
        if not isinstance(ag.get("name"), str) or not _str_list(ag.get("key_content"), nonempty=True) \
                or not isinstance(ag.get("language"), str) or not ag["language"].strip():
            bad(f"ad_groups[{i}] cần name, key_content (danh sách chuỗi), language")
        ad = ag.get("ad")
        if not isinstance(ad, dict):
            bad(f"ad_groups[{i}].ad phải là object")
        unknown(f"ad_groups[{i}].ad", ad, SPEC_AD_KEYS)
        for k in SPEC_AD_KEYS:
            if not _str_list(ad.get(k, [])):
                bad(f"ad_groups[{i}].ad.{k} phải là danh sách chuỗi")
    if len({ag["name"] for ag in ags}) != len(ags):
        bad("tên ad group trùng nhau")
    if spec.get("purpose") == "test":
        if spec.get("planned_days") is None:
            bad("test phải có planned_days")
        if mode == "ad_group" and spec.get("test_budget_total") is None:
            bad("test dạng ad group phải có test_budget_total (giữ chỗ tiền trong cam kết)")
    return spec


def check_struct_names(spec, mode):
    """I16 + I21: tên khớp MACHINE_*_NAME_RE và chứa ap<intent_key[:8]> (NAME_FORMAT); tiền tố '[TEST] ' ↔ purpose =
    test, purpose = test ↔ có test_id (TEST_LABEL_MISMATCH)."""
    suffix = "_ap" + spec["intent_key"][:8]
    purpose = spec["purpose"]
    if mode == "clone":
        nm = spec["name"]
        if not re.match(MACHINE_CAMPAIGN_NAME_RE, nm) or not nm.endswith(suffix):
            raise Refused("NAME_FORMAT", f"Tên camp '{nm}' sai mẫu máy dựng hoặc thiếu đuôi {suffix}.")
        if nm.startswith(TEST_NAME_PREFIX) != (purpose == "test"):
            raise Refused("TEST_LABEL_MISMATCH", f"Tiền tố '{TEST_NAME_PREFIX.strip()}' của tên camp phải khớp "
                                                 f"purpose = test (purpose {purpose}).")
    for ag in spec["ad_groups"]:
        if not re.match(MACHINE_AD_GROUP_NAME_RE, ag["name"]) or not ag["name"].endswith(suffix):
            raise Refused("NAME_FORMAT", f"Tên ad group '{ag['name']}' sai mẫu máy dựng hoặc thiếu đuôi {suffix}.")
    if (purpose == "test") != bool(spec.get("test_id")) and not (purpose == "merge" and spec.get("test_id")):
        raise Refused("TEST_LABEL_MISMATCH", f"purpose = {purpose} và test_id phải khớp hai chiều (test ↔ có test_id).")


def check_struct_dates(spec, mode, *, today):
    """I18: camp test bắt buộc end_date sau hôm nay, không quá ngày mở + planned_days (+1 ngày lệch múi giờ); planned_days
    ≤ TEST_MAX_PLANNED_DAYS (TEST_SHARE_CAP)."""
    purpose, pd, ed = spec["purpose"], spec.get("planned_days"), _date_of(spec.get("end_date"))
    if purpose == "test" and pd is not None and pd > TEST_MAX_PLANNED_DAYS:
        raise Refused("TEST_SHARE_CAP", f"Test {pd} ngày vượt trần cứng {TEST_MAX_PLANNED_DAYS} ngày.")
    if mode != "clone":
        return
    if TEST_END_REQUIRED and purpose == "test":
        if ed is None:
            raise Refused("TEST_END_REQUIRED", "Camp test phải có end_date (hạn phía nền tảng, I18).")
        gap = (ed - today).days
        if gap < 1 or gap > int(pd) + 1:
            raise Refused("TEST_END_REQUIRED", f"end_date {ed.isoformat()} phải = ngày mở + planned_days ({pd}) — cách "
                                               f"hôm nay {gap} ngày.")
    if ed is not None and ed <= today:
        raise Refused("TEST_END_REQUIRED", f"end_date {ed.isoformat()} đã qua — camp không phục vụ được ngày nào.")


def check_new_ad_text(ad):
    """Chữ của App ad mới: số dòng trong NEW_AD_HEADLINES / NEW_AD_DESCRIPTIONS (AD_TEXT_COUNT), mỗi dòng sạch ký tự
    và ≤ TEXT_MAX_WIDTH (chữ Đông Á tính 2), không trùng (TEXT_DUPLICATE). Trả {headlines, descriptions} đã chuẩn hoá."""
    out = {}
    for key, ft, (lo, hi) in (("headlines", "HEADLINE", NEW_AD_HEADLINES),
                              ("descriptions", "DESCRIPTION", NEW_AD_DESCRIPTIONS)):
        lst = [text_norm(x) for x in ad.get(key) or []]
        if not lo <= len(lst) <= hi:
            raise Refused("AD_TEXT_COUNT", f"Ad mới có {len(lst)} {ft} — cần {lo}–{hi} (thiếu là Ad Strength "
                                           "Incomplete).")
        for line in lst:
            _check_text_line(line, ft)
        if len({text_key(x) for x in lst}) != len(lst):
            raise Refused("TEXT_DUPLICATE", f"Ad mới có {ft} trùng nhau.")
        out[key] = lst
    return out


# ---- đọc live
def _camp_from_row(row):
    camp, bud, cust = row.get("campaign") or {}, row.get("campaignBudget") or {}, row.get("customer") or {}
    app = camp.get("appCampaignSetting") or {}
    refs = bud.get("referenceCount")
    return {"id": str(camp.get("id") or ""), "name": camp.get("name"), "status": camp.get("status"),
            "resource_name": camp.get("resourceName") or "", "channel": camp.get("advertisingChannelType") or "",
            "sub_type": camp.get("advertisingChannelSubType") or "", "bidding": camp.get("biddingStrategyType") or "",
            "portfolio": camp.get("biddingStrategy") or "", "app_id": str(app.get("appId") or ""),
            "app_store": app.get("appStore") or "", "goal": app.get("biddingStrategyGoalType") or "",
            "conversion_actions": sorted(str(x) for x in ((camp.get("selectiveOptimization") or {})
                                                          .get("conversionActions") or [])),
            "tcpa_micros": int((camp.get("targetCpa") or {}).get("targetCpaMicros", 0) or 0),
            "end_date": _end_date_of(camp.get("endDateTime")), "currency": cust.get("currencyCode") or "",
            "budget_resource": camp.get("campaignBudget") or bud.get("resourceName") or "",
            "budget_micros": int(bud.get("amountMicros", 0) or 0),
            "budget_explicitly_shared": bool(bud.get("explicitlyShared")),
            "budget_reference_count": int(refs) if refs not in (None, "") else None}


_CAMP_FULL_FIELDS = ("customer.currency_code, campaign.id, campaign.name, campaign.status, campaign.resource_name, "
                     "campaign.advertising_channel_type, campaign.advertising_channel_sub_type, "
                     "campaign.bidding_strategy_type, campaign.bidding_strategy, campaign.target_cpa.target_cpa_micros, "
                     "campaign.app_campaign_setting.app_id, campaign.app_campaign_setting.app_store, "
                     "campaign.app_campaign_setting.bidding_strategy_goal_type, "
                     "campaign.selective_optimization.conversion_actions, campaign.end_date_time, "
                     "campaign.campaign_budget, campaign_budget.amount_micros, campaign_budget.explicitly_shared, "
                     "campaign_budget.reference_count")


def read_campaign_tree(api, campaign_id):
    """Cây LIVE của một camp — 5 truy vấn GAQL chỉ đọc (disc_uac-write §3): camp + ngân sách, criterion vị trí /
    ngôn ngữ, ad group, App ad (chữ, ảnh, video), criterion ad group (tín hiệu audience). Không thấy camp →
    CAMPAIGN_NOT_FOUND."""
    cid = int(campaign_id)
    rows = api.search(f"SELECT {_CAMP_FULL_FIELDS} FROM campaign WHERE campaign.id = {cid}")
    if not rows:
        raise Refused("CAMPAIGN_NOT_FOUND", f"Không thấy campaign {campaign_id} trong tài khoản {api.account}.")
    camp = _camp_from_row(rows[0])
    crit = []
    for r in api.search("SELECT campaign.id, campaign_criterion.resource_name, campaign_criterion.criterion_id, "
                        "campaign_criterion.type, campaign_criterion.negative, "
                        "campaign_criterion.location.geo_target_constant, "
                        "campaign_criterion.language.language_constant FROM campaign_criterion "
                        f"WHERE campaign.id = {cid} AND campaign_criterion.type IN ('LOCATION', 'LANGUAGE') "
                        "AND campaign_criterion.status != 'REMOVED'"):
        cc = r.get("campaignCriterion") or {}
        typ = str(cc.get("type") or "")
        val = (cc.get("location") or {}).get("geoTargetConstant") if typ == "LOCATION" else \
            (cc.get("language") or {}).get("languageConstant") if typ == "LANGUAGE" else None
        crit.append({"type": typ, "value": str(val or ""), "negative": bool(cc.get("negative")),
                     "resource_name": cc.get("resourceName") or ""})
    ad_groups = []
    for r in api.search("SELECT campaign.id, ad_group.id, ad_group.name, ad_group.status, ad_group.resource_name "
                        f"FROM ad_group WHERE campaign.id = {cid} AND ad_group.status != 'REMOVED'"):
        g = r.get("adGroup") or {}
        ad_groups.append({"id": str(g.get("id") or ""), "name": g.get("name") or "", "status": g.get("status") or "",
                          "resource_name": g.get("resourceName") or ""})
    ads = []
    for r in api.search("SELECT campaign.id, ad_group.id, ad_group_ad.status, ad_group_ad.resource_name, "
                        "ad_group_ad.ad.id, ad_group_ad.ad.app_ad.headlines, ad_group_ad.ad.app_ad.descriptions, "
                        "ad_group_ad.ad.app_ad.images, ad_group_ad.ad.app_ad.youtube_videos FROM ad_group_ad "
                        f"WHERE campaign.id = {cid} AND ad_group_ad.status != 'REMOVED'"):
        aga = r.get("adGroupAd") or {}
        ad = aga.get("ad") or {}
        app_ad = ad.get("appAd") or {}
        ads.append({"ad_id": str(ad.get("id") or ""), "ad_group_id": str((r.get("adGroup") or {}).get("id") or ""),
                    "status": aga.get("status") or "", "resource_name": aga.get("resourceName") or "",
                    "headlines": [str((x or {}).get("text") or "") for x in app_ad.get("headlines") or []],
                    "descriptions": [str((x or {}).get("text") or "") for x in app_ad.get("descriptions") or []],
                    "images": [str((x or {}).get("asset") or "") for x in app_ad.get("images") or []],
                    "videos": [str((x or {}).get("asset") or "") for x in app_ad.get("youtubeVideos") or []]})
    agc = []
    for r in api.search("SELECT campaign.id, ad_group.id, ad_group_criterion.criterion_id, ad_group_criterion.type, "
                        "ad_group_criterion.negative FROM ad_group_criterion "
                        f"WHERE campaign.id = {cid} AND ad_group_criterion.status != 'REMOVED'"):
        c = r.get("adGroupCriterion") or {}
        agc.append({"ad_group_id": str((r.get("adGroup") or {}).get("id") or ""), "type": str(c.get("type") or ""),
                    "negative": bool(c.get("negative"))})
    return {"campaign": camp, "criteria": crit, "ad_groups": ad_groups, "ads": ads, "ad_group_criteria": agc}


def tree_sha256(tree):
    return hashlib.sha256(_so().canonical_json(tree).encode("utf-8")).hexdigest()


def check_struct_source(tree, spec, product, mode, *, currency=None):
    """Camp nguồn / camp chứa LIVE: tiền tệ, app của sản phẩm, chưa xoá; I13 so `expect_source` (CLONE_MISMATCH);
    nhân bản: không danh mục, ngân sách riêng, chiến lược nhân bản được, không criterion loại trừ, không tín hiệu
    audience ở ad group (ADGROUP_HAS_CRITERIA)."""
    c = tree["campaign"]
    if not c["currency"]:
        raise Refused("CURRENCY_UNKNOWN", "Không đọc được customer.currency_code — từ chối.")
    if currency and currency.strip().upper() != c["currency"].upper():
        raise Refused("CURRENCY_MISMATCH", f"Tiền tệ tài khoản là {c['currency']}, không phải {currency.upper()}.")
    if c["status"] == "REMOVED":
        raise Refused("CAMPAIGN_REMOVED", f"Camp {c['id']} đã bị xoá — không dùng làm nguồn / camp chứa.")
    if not c["app_id"] or c["app_id"] not in product["app_ids"]:
        raise Refused("APP_NOT_IN_PRODUCT", f"Camp {c['id']} chạy app {c['app_id'] or '?'} — không thuộc sản phẩm "
                                            f"{product['code']} (KHÔNG MƯỢN).")
    diffs = []
    for key, live_key in SPEC_EXPECT_KEYS.items():
        if key not in spec["expect_source"]:
            continue
        want, got = spec["expect_source"][key], c[live_key]
        if key == "conversion_actions":
            if sorted(want) != list(got):
                diffs.append(f"conversion_actions {sorted(want)} ≠ live {got}")
        elif str(want) != str(got):
            diffs.append(f"{key} {want} ≠ live {got or '?'}")
    if mode == "clone":
        if c["channel"] and c["channel"] != "MULTI_CHANNEL":
            diffs.append(f"nguồn không phải camp App (kênh {c['channel']})")
        if c["portfolio"]:
            diffs.append("nguồn dùng chiến lược giá danh mục")
        if c["bidding"] not in CLONE_BIDDINGS:
            diffs.append(f"chiến lược {c['bidding'] or '?'} không nhân bản được")
        if c["bidding"] == "TARGET_CPA" and c["tcpa_micros"] <= 0:
            diffs.append("nguồn TARGET_CPA mà không đọc được tCPA")
        if c["bidding"] != "TARGET_CPA" and spec.get("target_cpa") is not None:
            diffs.append("spec đặt tCPA cho nguồn không dùng TARGET_CPA (đổi chiến lược giá)")
        if c["budget_explicitly_shared"] or c["budget_reference_count"] != 1:
            diffs.append("ngân sách nguồn dùng chung / không đọc được số camp trỏ vào")
        if not c["app_store"] or not c["sub_type"]:
            diffs.append("không đọc được app_store / sub type của nguồn")
        if any(x["negative"] for x in tree["criteria"]):
            diffs.append("nguồn có criterion loại trừ — nhân bản sẽ rộng hơn nguồn")
    if diffs:
        raise Refused("CLONE_MISMATCH", "Camp LIVE khác spec / không nhân bản được (I13): " + "; ".join(diffs)[:600])
    if mode == "clone" and tree["ad_group_criteria"]:
        raise Refused("ADGROUP_HAS_CRITERIA", f"Ad group của nguồn có {len(tree['ad_group_criteria'])} criterion "
                                              "(tín hiệu audience) — phase 1 không nhân bản; việc tay của người.")


def asset_provenance(api, product, account, images, videos):
    """I15 — ảnh / video chỉ DÙNG LẠI, cùng sản phẩm: mỗi asset phải là resource name của chính tài khoản và đang gắn
    với ≥ 1 App ad (≠ REMOVED) của camp chạy app thuộc sản phẩm (đọc live). Sai → ASSET_NOT_IN_PRODUCT."""
    images, videos = sorted(set(images)), sorted(set(videos))
    if not images and not videos:
        return {"images": 0, "videos": 0}
    pat = re.compile(rf"^customers/{re.escape(_acct(account))}/assets/[0-9]+\Z")
    bad = [x for x in images + videos if not pat.match(x)]
    if bad:
        raise Refused("ASSET_NOT_IN_PRODUCT", f"Asset không phải của tài khoản {account}: {', '.join(bad[:5])}.")
    seen = {"images": set(), "videos": set()}
    for r in api.search("SELECT campaign.id, campaign.app_campaign_setting.app_id, ad_group_ad.status, "
                        "ad_group_ad.ad.app_ad.images, ad_group_ad.ad.app_ad.youtube_videos FROM ad_group_ad "
                        "WHERE ad_group_ad.status != 'REMOVED' AND campaign.advertising_channel_type = 'MULTI_CHANNEL'"):
        app = str(((r.get("campaign") or {}).get("appCampaignSetting") or {}).get("appId") or "")
        aga = r.get("adGroupAd") or {}
        if app not in product["app_ids"] or str(aga.get("status") or "") == "REMOVED":
            continue
        app_ad = (aga.get("ad") or {}).get("appAd") or {}
        seen["images"].update(str((x or {}).get("asset") or "") for x in app_ad.get("images") or [])
        seen["videos"].update(str((x or {}).get("asset") or "") for x in app_ad.get("youtubeVideos") or [])
    miss = [x for x in images if x not in seen["images"]] + [x for x in videos if x not in seen["videos"]]
    if miss:
        raise Refused("ASSET_NOT_IN_PRODUCT", f"Asset chưa gắn với ad nào của sản phẩm {product['code']} (không mượn "
                                              f"asset sản phẩm khác, không tải mới): {', '.join(miss[:5])}.")
    return {"images": len(images), "videos": len(videos)}


# ---- payload (chỉ dựng ở đây — I2)
def build_struct_ops(account, tree, spec, mode, ad_texts):
    """(ops, planned, real_parents) — MỘT lời gọi GoogleAdsService.Mutate nguyên tử, cha trước con, id tạm âm:
    nhân bản = ngân sách -1 → camp -2 (PAUSED, cấu hình CHÉP từ nguồn live) → criterion → ad group -3… → App ad;
    tạo ad group = ad group -1 trong camp chứa (PAUSED nếu camp chứa đang chạy) → App ad. `planned` = cây mong đợi
    (so khi đọc lại / khi tên đã có)."""
    acct = _acct(account)
    src = tree["campaign"]
    ops, real_parents = [], None
    planned = {"ad_groups": {}}
    if mode == "clone":
        bud_rn, camp_rn = f"customers/{acct}/campaignBudgets/-1", f"customers/{acct}/campaigns/-2"
        budget_micros = to_target("daily_budget", spec["daily_budget"])
        tcpa = None
        if src["bidding"] == "TARGET_CPA":
            tcpa = to_target("target_cpa", spec["target_cpa"]) if spec.get("target_cpa") is not None \
                else src["tcpa_micros"]
        crit_src = {(x["type"], x["value"]) for x in tree["criteria"] if not x["negative"] and x["value"]}
        if spec["criteria"] == "same_as_source":
            crit = crit_src
        else:
            crit = {("LOCATION", x) for x in spec["criteria"].get("locations", [])} | \
                   {("LANGUAGE", x) for x in spec["criteria"].get("languages", [])}
            if not crit <= crit_src:
                raise Refused("CLONE_MISMATCH", "criteria của spec phải là tập con criterion của nguồn.")
            for typ in ("LOCATION", "LANGUAGE"):
                if any(t == typ for t, _v in crit_src) and not any(t == typ for t, _v in crit):
                    raise Refused("CLONE_MISMATCH", f"criteria bỏ hết {typ} — camp mới sẽ nhắm rộng hơn nguồn.")
        if len(crit) > MAX_CRITERIA_PER_CLONE:
            raise Refused("CLONE_MISMATCH", f"Nguồn có {len(crit)} criterion > trần {MAX_CRITERIA_PER_CLONE}.")
        camp = {"resourceName": camp_rn, "name": spec["name"], "status": CREATE_CAMPAIGN_STATUS,
                "advertisingChannelType": "MULTI_CHANNEL", "advertisingChannelSubType": src["sub_type"],
                "campaignBudget": bud_rn,
                "containsEuPoliticalAdvertising": "DOES_NOT_CONTAIN_EU_POLITICAL_ADVERTISING",
                "appCampaignSetting": {"appId": src["app_id"], "appStore": src["app_store"],
                                       "biddingStrategyGoalType": src["goal"]}}
        if tcpa is not None:
            camp["targetCpa"] = {"targetCpaMicros": str(int(tcpa))}
        else:
            camp["maximizeConversions"] = {}
        if src["conversion_actions"]:
            camp["selectiveOptimization"] = {"conversionActions": list(src["conversion_actions"])}
        if spec.get("end_date"):
            camp["endDateTime"] = _end_date_time(spec["end_date"])
        ops.append({"campaignBudgetOperation": {"create": {
            "resourceName": bud_rn, "name": f"{spec['name']} budget", "amountMicros": str(int(budget_micros)),
            "deliveryMethod": "STANDARD", "explicitlyShared": False}}})
        ops.append({"campaignOperation": {"create": camp}})
        for typ, val in sorted(crit):
            body = {"campaign": camp_rn, "negative": False}
            body["location" if typ == "LOCATION" else "language"] = \
                {"geoTargetConstant": val} if typ == "LOCATION" else {"languageConstant": val}
            ops.append({"campaignCriterionOperation": {"create": body}})
        planned.update(name=spec["name"], status=CREATE_CAMPAIGN_STATUS, app_id=src["app_id"],
                       sub_type=src["sub_type"], bidding=src["bidding"], tcpa_micros=tcpa,
                       budget_micros=budget_micros, end_date=spec.get("end_date"), criteria=sorted(crit))
        parent, ag_status, first_tmp = camp_rn, CREATE_AD_GROUP_STATUS_IN_NEW_CAMPAIGN, 3
    else:
        parent = f"customers/{acct}/campaigns/{int(src['id'])}"
        real_parents = {"adGroupOperation": [parent]}
        ag_status = CREATE_AD_GROUP_STATUS_IN_LIVE if src["status"] == "ENABLED" \
            else CREATE_AD_GROUP_STATUS_IN_NEW_CAMPAIGN
        first_tmp = 1
    ad_ops = []
    for i, ag in enumerate(spec["ad_groups"]):
        ag_rn = f"customers/{acct}/adGroups/-{first_tmp + i}"
        ops.append({"adGroupOperation": {"create": {"resourceName": ag_rn, "name": ag["name"], "campaign": parent,
                                                    "status": ag_status}}})
        tx = ad_texts[i]
        imgs, vids = list(ag["ad"].get("images") or []), list(ag["ad"].get("youtube_videos") or [])
        app_ad = {"headlines": [{"text": t} for t in tx["headlines"]],
                  "descriptions": [{"text": t} for t in tx["descriptions"]]}
        if imgs:
            app_ad["images"] = [{"asset": x} for x in imgs]
        if vids:
            app_ad["youtubeVideos"] = [{"asset": x} for x in vids]
        ad_ops.append({"adGroupAdOperation": {"create": {"adGroup": ag_rn, "status": CREATE_AD_STATUS,
                                                         "ad": {"appAd": app_ad}}}})
        planned["ad_groups"][ag["name"]] = {"status": ag_status, "headlines": tx["headlines"],
                                            "descriptions": tx["descriptions"], "images": imgs, "videos": vids}
    return ops + ad_ops, planned, real_parents


def _same_texts(a, b):
    return sorted(text_key(x) for x in a) == sorted(text_key(x) for x in b)


def planned_diffs(planned, tree, mode):
    """Cây LIVE lệch cây mong đợi ở đâu (rỗng = khớp). Nhân bản: camp PAUSED, app, sub type, bidding, tCPA, ngân sách
    riêng, hạn, tập criterion; mọi mode: tên + trạng thái ad group, đúng MỘT App ad với đủ chữ / ảnh / video."""
    diffs = []
    if mode == "clone":
        c = tree["campaign"]
        for key in ("name", "status", "app_id", "sub_type", "bidding", "end_date"):
            if (planned.get(key) or None) != (c.get(key) or None):
                diffs.append(f"{key}: {c.get(key)} ≠ {planned.get(key)}")
        if planned.get("tcpa_micros") is not None and not same_value("target_cpa", c["tcpa_micros"],
                                                                     planned["tcpa_micros"]):
            diffs.append("tCPA")
        if not same_value("daily_budget", c["budget_micros"], planned["budget_micros"]):
            diffs.append("ngân sách")
        if c["budget_explicitly_shared"] or c["budget_reference_count"] != 1:
            diffs.append("ngân sách không riêng")
        live_crit = sorted({(x["type"], x["value"]) for x in tree["criteria"] if not x["negative"]})
        if live_crit != sorted(tuple(x) for x in planned["criteria"]) or any(x["negative"] for x in tree["criteria"]):
            diffs.append("criterion")
    by_name = {g["name"]: g for g in tree["ad_groups"]}
    if mode == "clone" and set(by_name) != set(planned["ad_groups"]):
        diffs.append("tập ad group")
    for name, want in planned["ad_groups"].items():
        g = by_name.get(name)
        if g is None:
            diffs.append(f"thiếu ad group {name}")
            continue
        if g["status"] != want["status"]:
            diffs.append(f"trạng thái ad group {name}: {g['status']}")
        ads = [x for x in tree["ads"] if x["ad_group_id"] == g["id"]]
        if len(ads) != 1:
            diffs.append(f"ad group {name} có {len(ads)} ad")
            continue
        ad = ads[0]
        if ad["status"] != CREATE_AD_STATUS or not _same_texts(ad["headlines"], want["headlines"]) \
                or not _same_texts(ad["descriptions"], want["descriptions"]) \
                or sorted(ad["images"]) != sorted(want["images"]) or sorted(ad["videos"]) != sorted(want["videos"]):
            diffs.append(f"ad của {name}")
    return diffs


def created_ids(planned, tree, mode):
    """{campaign_id, ad_group_ids, ad_ids, resource_names} của thực thể đã tạo (đọc từ cây live)."""
    by_name = {g["name"]: g for g in tree["ad_groups"]}
    ags = [by_name[n] for n in planned["ad_groups"] if n in by_name]
    agids = {g["id"] for g in ags}
    ads = [x for x in tree["ads"] if x["ad_group_id"] in agids]
    rns = [g["resource_name"] for g in ags] + [x["resource_name"] for x in ads]
    if mode == "clone":
        c = tree["campaign"]
        rns = [c["budget_resource"], c["resource_name"]] + [x["resource_name"] for x in tree["criteria"]] + rns
    return {"campaign_id": tree["campaign"]["id"], "ad_group_ids": [g["id"] for g in ags],
            "ad_ids": [x["ad_id"] for x in ads], "resource_names": [x for x in rns if x]}


def find_struct_target(api, mode, planned, cid):
    """Tìm thực thể đích theo TÊN (I4): nhân bản → camp cùng tên trong cả tài khoản; tạo ad group → ad group cùng tên
    trong camp chứa. Trả cây live (nhân bản: cây camp mới; ad group: cây camp chứa) hoặc None."""
    if mode == "clone":
        rows = api.search("SELECT campaign.id, campaign.name, campaign.status FROM campaign "
                          f"WHERE campaign.name = '{planned['name']}' AND campaign.status != 'REMOVED'")
        if not rows:
            return None
        return read_campaign_tree(api, str((rows[0].get("campaign") or {}).get("id") or ""))
    name = next(iter(planned["ad_groups"]))
    rows = api.search("SELECT campaign.id, ad_group.id, ad_group.name, ad_group.status FROM ad_group "
                      f"WHERE campaign.id = {int(cid)} AND ad_group.name = '{name}' AND ad_group.status != 'REMOVED'")
    if not rows:
        return None
    return read_campaign_tree(api, cid)


def _response_names(resp):
    out = []
    for item in (resp or {}).get("mutateOperationResponses") or [] if isinstance(resp, dict) else []:
        for v in (item or {}).values():
            if isinstance(v, dict) and v.get("resourceName"):
                out.append(str(v["resourceName"]))
    return out


# ---- uỷ quyền (khuôn _authorize_text) + điều kiện control / sổ
def _struct_ledger_diffs(ln, code, account, cid, field, before, after):
    """Trường của dòng sổ (APPROVED / INTENT) lệch lệnh đổi khung (hợp đồng I5, uac_autopilot.types)."""
    diffs = []
    if str(ln.get("product") or "").strip().upper() != code:
        diffs.append("product")
    if _acct(ln.get("customer_id") or "") != account:
        diffs.append("customer_id")
    if str(ln.get("campaign_id") or "").strip() != cid:
        diffs.append("campaign_id")
    if str(ln.get("field") or "") != field:
        diffs.append("field")
        return diffs
    lb, la = ln.get("before"), ln.get("after")
    if field in (STRUCT_FIELDS["clone"], STRUCT_FIELDS["ad_group"]):
        la = la if isinstance(la, dict) else {}
        if str(la.get("spec_sha256") or "") != after["spec_sha256"]:
            diffs.append("after.spec_sha256")
        if str(la.get("intent_key") or "") != after["intent_key"]:
            diffs.append("after.intent_key")
        if isinstance(la.get("spec"), dict):
            try:
                if _so().spec_sha256(la["spec"]) != after["spec_sha256"]:
                    diffs.append("after.spec")
            except (TypeError, ValueError):
                diffs.append("after.spec")
        if not isinstance(lb, dict) or {str(k): str(v) for k, v in lb.items()} != before:
            diffs.append("before")
    elif field == STRUCT_FIELDS["end_date"]:
        if str(la or "")[:10] != after or not (isinstance(la, str) and _DATE_RE.match(la[:10])):
            diffs.append("after")
        if (str(lb)[:10] if lb else None) != before:
            diffs.append("before")
    else:
        norm = (lambda v: {str(k): (str(x).upper() if k == "status" else str(x)) for k, x in v.items()}
                if isinstance(v, dict) else None)
        if norm(la) != after:
            diffs.append("after")
        if norm(lb) != before:
            diffs.append("before")
    return diffs


def _authorize_struct(a, code, account, cid, field, before, after, *, authz, history, now):
    """Uỷ quyền GHI THẬT lệnh đổi khung: máy giữ khoá sản phẩm + giấy phép HMAC (lệnh tạo: structops.struct_permit_message trên
    spec_sha256 + intent_key) + sổ máy đã kiểm chuỗi (APPROVED → INTENT khớp field / before / after, chưa kết thúc,
    luật thuộc tập đổi khung, không DỪNG) + control_terms trên bản control HIỆU LỰC (I19). Trả (dòng sổ, điều kiện
    control, luật)."""
    if not _claim_holder(authz, code):
        _refuse_not_holder(code, "ghi đổi khung thật")
    if not a.action_id or a.manual_order:
        raise Refused("STRUCT_EXECUTOR_ONLY", "Lệnh đổi khung chỉ ghi thật qua executor (--action-id + --permit).")
    permit = str(a.permit or "").strip().lower()
    if not permit:
        raise Refused("MISSING_PERMIT", "--apply --action-id đòi --permit (giấy phép của executor trên máy giữ khoá).")
    try:
        pkey = _authz_call(authz, "load_key", "permit")
    except Exception as exc:  # noqa: BLE001
        raise Refused("NO_PERMIT_KEY", f"Không nạp được khoá giấy phép ({type(exc).__name__}).") from exc
    if not pkey:
        raise Refused("NO_PERMIT_KEY", "Khoá giấy phép của máy rỗng.")
    want = hmac.new(pkey, permit_message(a).encode("utf-8"), hashlib.sha256).hexdigest()
    if not PERMIT_RE.match(permit) or not hmac.compare_digest(permit, want):
        raise Refused("BAD_PERMIT", "Giấy phép không khớp lệnh đổi khung này (camp / trường / spec / thực thể / "
                                    "action-id).")
    aid = str(a.action_id).strip()
    if any(str(r.get("event") or "") == "INTENT" and str(r.get("action_id") or "") == aid
           and str(r.get("product") or "") == code for r in history):
        raise Refused("PERMIT_USED", f"Giấy phép của {aid} đã dùng — không ghi lần hai.")
    lines = _verified_ledger(code, authz)
    mine = [ln for ln in lines if str(ln.get("action_id") or "") == aid]
    done = sorted({str(ln.get(k) or "") for ln in mine for k in ("event", "state")} & LEDGER_TERMINAL_EVENTS)
    if done:
        raise Refused("NOT_APPROVED_IN_LEDGER", f"{aid} đã có dòng kết thúc trên sổ ({', '.join(done)}).")
    approved = [i for i, ln in enumerate(mine) if str(ln.get("state") or "") == "APPROVED"]
    if not approved:
        raise Refused("NOT_APPROVED_IN_LEDGER", f"{aid} chưa có dòng DUYỆT (APPROVED) trên sổ máy.")
    intents = [ln for ln in mine[approved[-1] + 1:] if str(ln.get("event") or "") == "INTENT"]
    if not intents:
        raise Refused("NOT_APPROVED_IN_LEDGER", f"{aid} chưa có dòng INTENT sau dòng duyệt.")
    for ln in [mine[approved[-1]]] + intents:
        diffs = _struct_ledger_diffs(ln, code, account, cid, field, before, after)
        if diffs:
            raise Refused("LEDGER_MISMATCH", f"Dòng sổ {ln.get('event')} của {aid} lệch lệnh ở: {', '.join(diffs)}.")
    rule = str(mine[approved[-1]].get("rule_id") or "")
    allowed = STRUCT_CREATE_RULES if field in (STRUCT_FIELDS["clone"], STRUCT_FIELDS["ad_group"]) \
        else STRUCT_WRITE_RULES
    if rule not in allowed:
        raise Refused("LEDGER_MISMATCH", f"{aid} không thuộc tập luật đổi khung được ghi lệnh {field} (luật "
                                         f"{rule or '?'}).")
    kill = _active_kill(lines, code)
    if kill:
        raise Refused("KILLED", f"Sản phẩm {code} đang DỪNG theo sổ máy ({kill}) — không ghi.")
    terms = _control_terms_checked(code, account, cid, field, now, authz,
                                   "CLONE_SOURCE_NOT_MANAGED" if field == STRUCT_FIELDS["clone"] else "NOT_IN_CONTROL")
    return lines, terms, rule


def _control_terms_checked(code, account, cid, field, now, authz, refusal="NOT_IN_CONTROL"):
    try:
        terms = _authz_call(authz, "control_terms", code, account, cid, field, now)
        ok, why = bool(terms["ok"]), str(terms.get("why") or "")
    except Exception as exc:  # noqa: BLE001 — đọc lỗi = từ chối
        raise Refused("CONTROL_UNREADABLE", f"Không đọc được control file của {code} ({type(exc).__name__}).") from exc
    if not ok:
        raise Refused(refusal, f"Control file của {code} không cho phép lệnh {field} trên camp {cid}: {why}.")
    return dict(terms)


def _cell_terms(authz, code, account, cid, now, refusal):
    """Ô của camp theo bản control HIỆU LỰC (cell_terms_from_control). Đọc lỗi → `refusal` (đọc lỗi = từ chối)."""
    try:
        t = _authz_call(authz, "cell_terms", code, account, cid, now)
        if not isinstance(t, dict) or not t.get("cell"):
            raise ValueError("không có ô")
        return t
    except Exception as exc:  # noqa: BLE001
        raise Refused(refusal, f"Không đọc được ô của camp {cid} trong control ({type(exc).__name__}: {exc}) — không "
                               "ghi.") from exc


def _cell_daily(ct):
    """Ngân sách ngày bình quân của ô = ngân sách tháng ÷ số ngày tháng; thiếu → None."""
    mb, days = ct.get("month_budget"), ct.get("days_in_month")
    if not _finite(mb) or float(mb) <= 0 or not isinstance(days, int) or days <= 0:
        return None
    return float(mb) / days


def cell_terms_from_control(control, account, campaign_id, now):
    """{cell, month, days_in_month, month_budget, kpi, campaigns, app_id, end_after, role, registered, purpose} của camp
    trong bản control (nên là bản HIỆU LỰC: camp máy tạo đã đăng ký). `campaigns` = mọi camp của ô (khai tay + đăng ký +
    unmanaged_assign về ô đó) — mẫu số của HARD_CELL_DAILY_CEILING_X. Thiếu camp / ô → LookupError."""
    import calendar
    from uac_autopilot import config as _cfg
    camp = (control.campaigns or {}).get(str(campaign_id))
    if camp is None or _acct(camp.customer_id) != _acct(account):
        raise LookupError(f"camp {campaign_id} không có trong control (tài khoản {account})")
    cell = (control.cells or {}).get(camp.cell or "")
    if cell is None:
        raise LookupError(f"ô {camp.cell} của camp {campaign_id} không có trong control")
    month = _cfg.control_month(control, now)
    plan = cell.month_plan(month)
    days = calendar.monthrange(int(month[:4]), int(month[5:7]))[1]
    members = {cid for cid, mc in (control.campaigns or {}).items() if mc.cell == cell.cell}
    members |= {str(k) for k, v in (getattr(control, "unmanaged_assign", None) or {}).items() if v == cell.cell}
    return {"cell": cell.cell, "month": month, "days_in_month": days,
            "month_budget": float(plan.monthly_budget) if plan is not None else None,
            "kpi": float(plan.kpi_cpi) if plan is not None and plan.kpi_cpi else None,
            "campaigns": sorted(members), "app_id": str(camp.app_id or ""),
            "end_after": getattr(cell, "end_after", None), "role": getattr(cell, "role", "core"),
            "registered": bool(getattr(camp, "registered", False)), "purpose": getattr(camp, "purpose", None)}


def ad_group_copy_from_control(control, account, campaign_id, *, k, lang, headlines, descriptions, terms):
    """Cổng chữ trọn bộ cho ad group MỚI (copy_gate lần 3, trong writer): copy_gate.new_ad_group_check trên control
    hiệu lực (copy_policy + product_core + bộ từ brand safety thật). `terms` = thuật ngữ TEST_PLAN (test) — writer
    không nhận thuật ngữ từ spec. Trả danh sách lý do (rỗng = qua)."""
    from uac_autopilot import copy_gate as _cg
    camp = (control.campaigns or {}).get(str(campaign_id))
    if camp is None or _acct(camp.customer_id) != _acct(account):
        return [f"camp {campaign_id} không thuộc tài khoản {account} trong control"]
    return _cg.new_ad_group_check(control, k=list(k), lang=str(lang).strip().lower(), headlines=list(headlines),
                                  descriptions=list(descriptions), terms=terms)


def _writer_logs(log_path, now, months):
    """Dòng sổ writer `months` tháng gần nhất (cùng thư mục với `log_path`, theo thứ tự thời gian). Không có sổ / đọc
    lỗi → OSError (người gọi biến thành từ chối). File tháng thiếu thì bỏ — trần MAX_BUDGET_CUM28_X không dựa riêng vào
    sổ này: mốc thấp nhất gộp `before` trên sổ máy, tháng thiếu sổ mà sổ máy có lệnh không đọc được `before` → từ chối
    (_missing_log_months + ledger_budget_befores, money F4)."""
    if log_path is None:
        raise OSError("không có sổ writer")
    p = Path(log_path)
    d = now.astimezone(timezone.utc).replace(day=1)
    names = []
    for _ in range(max(1, int(months))):
        names.append(d.strftime("%Y-%m"))
        d = (d - timedelta(days=1)).replace(day=1)
    out = []
    for m in reversed(names):
        f = p.parent / f"{m}.jsonl"
        if not f.exists():
            continue
        for raw in f.read_text(encoding="utf-8").splitlines():
            try:
                obj = json.loads(raw)
            except ValueError:
                continue
            if isinstance(obj, dict):
                out.append(obj)
    return out


def _logs_or_refuse(log_path, now, months, code):
    try:
        return _writer_logs(log_path, now, months)
    except Exception as exc:  # noqa: BLE001
        raise Refused(code, f"Không đọc được sổ writer ({type(exc).__name__}) — không ghi.") from exc


def _results(lines, *, field=None, outcomes=DONE_OUTCOMES):
    for r in lines:
        if str(r.get("event") or "") != "RESULT" or str(r.get("outcome") or "") not in outcomes:
            continue
        if field is not None and str(r.get("field") or "") != field:
            continue
        yield r


def _log_create_of_campaign(lines, cid):
    """RESULT nhân bản thành công tạo đúng camp `cid` (I20) — dòng mới nhất hoặc None."""
    got = None
    for r in _results(lines, field=STRUCT_FIELDS["clone"]):
        if str((r.get("created") or {}).get("campaign_id") or "") == str(cid):
            got = r
    return got


def _log_paused_after(lines, field, key, entity_id, since):
    """Có RESULT thành công tạm dừng đúng thực thể sau `since` không (I21 / "test đóng")."""
    for r in _results(lines, field=field):
        t = _ts_of(r)
        if since is not None and t is not None and t < since:
            continue
        if field == "status":
            if str(r.get("campaign_id") or "") == str(entity_id) and str(r.get("after") or "").upper() == "PAUSED":
                return r
        elif str((r.get("after") or {}).get(key) or "") == str(entity_id) \
                and str((r.get("after") or {}).get("status") or "").upper() == "PAUSED":
            return r
    return None


def _check_machine_camp(name, app_id, struct_record, *, brake=False):
    """I20 (hai kiểm đầu): camp chỉ có quyền nhờ STRUCT_CREATED phải mang tên máy dựng có ap<intent8> của bản ghi và
    chạy đúng app của bản ghi (đọc live). Lệch → NOT_IN_CONTROL.

    `brake=True` (tạm dừng / giảm ngân sách / hạ tCPA / rút hạn): chỉ kiểm app — người đổi tên camp máy tạo không được
    làm máy mất phanh (luật chung "phanh không bị tính năng mới chặn"); id camp đã đến từ STRUCT_CREATED trên sổ máy
    kiểm HMAC. Trả False khi tên lệch (để ghi vào sổ), True khi khớp."""
    rec = struct_record if isinstance(struct_record, dict) else {}
    ik = str(rec.get("intent_key") or "")
    if str(app_id or "") != str(rec.get("app_id") or ""):
        raise Refused("NOT_IN_CONTROL", f"Camp đăng ký chạy app live {app_id or '?'} khác app của bản ghi tạo (I20).")
    if not ik or not re.match(MACHINE_CAMPAIGN_NAME_RE, str(name or "")) or not str(name).endswith("_ap" + ik[:8]):
        if brake:
            return False
        raise Refused("NOT_IN_CONTROL", f"Camp đăng ký bằng STRUCT_CREATED nhưng tên live '{name}' không khớp mẫu máy "
                                        f"dựng / đuôi ap{ik[:8] or '?'} (I20).")
    return True


def _test_plan_terms(lines, test_id, lang):
    """Thuật ngữ test lấy từ dòng TEST_PLAN của đúng test_id trên sổ máy ĐÃ kiểm HMAC (plan_sha256 khớp nội dung phiếu
    VÀ khớp một dòng TEST_CONFIRM) — writer không nhận thuật ngữ từ spec (W27). Thiếu → COPY_GATE_UNAVAILABLE."""
    from autopilot_core import testing as _testing
    plans = [ln.get("detail") for ln in lines if str(ln.get("event") or "") == "TEST_PLAN"
             and isinstance(ln.get("detail"), dict) and ln["detail"].get("test_id") == test_id]
    confirmed = {str((ln.get("detail") or {}).get("plan_sha256") or "") for ln in lines
                 if str(ln.get("event") or "") == "TEST_CONFIRM" and (ln.get("detail") or {}).get("test_id") == test_id}
    for d in reversed(plans):
        try:
            ok = isinstance(d.get("plan"), dict) and _testing.plan_sha256(d["plan"]) == d.get("plan_sha256")
        except Exception:  # noqa: BLE001
            ok = False
        if not ok or d.get("plan_sha256") not in confirmed:
            continue
        plan = d["plan"]
        req = ((plan.get("content") or {}).get("required_terms") or {})
        raw = plan.get("terms") or {}
        for src in (req, raw):
            if isinstance(src, dict):
                for key in (lang, str(lang).lower(), "*"):
                    if _str_list(src.get(key), nonempty=True):
                        return list(src[key])
    raise Refused("COPY_GATE_UNAVAILABLE", f"Không có phiếu TEST_PLAN đã xác nhận (plan_sha256 khớp TEST_CONFIRM) của "
                                           f"{test_id} cho ngôn ngữ {lang} — không viết chữ test.")


def _bot_create_events(api, creds, now):
    """change_event CREATE (camp / ad group) của tài khoản bot ≤ 30 ngày (I9). Không khai bot_identity → đếm MỌI lời
    gọi API (chặt hơn). Thời điểm không đọc được → tính là hôm nay (đọc lỗi không làm trần về 0)."""
    since = (now - timedelta(days=29)).astimezone(timezone.utc).strftime("%Y-%m-%d")
    until = (now + timedelta(days=1)).astimezone(timezone.utc).strftime("%Y-%m-%d")
    rows = api.search("SELECT change_event.change_date_time, change_event.change_resource_type, "
                      "change_event.resource_change_operation, change_event.user_email, change_event.client_type "
                      f"FROM change_event WHERE change_event.change_date_time >= '{since}' "
                      f"AND change_event.change_date_time <= '{until}' "
                      "AND change_event.resource_change_operation = 'CREATE' "
                      "AND change_event.change_resource_type IN ('CAMPAIGN', 'AD_GROUP') "
                      "ORDER BY change_event.change_date_time DESC LIMIT 10000")
    bot = str((creds or {}).get("bot_identity") or (creds or {}).get("user_email") or "").strip().lower()
    out = []
    for r in rows:
        ce = r.get("changeEvent") or {}
        if str(ce.get("resourceChangeOperation") or "").upper() != "CREATE":
            continue
        if bot and str(ce.get("userEmail") or "").strip().lower() != bot:
            continue
        if not bot and str(ce.get("clientType") or "") != "GOOGLE_ADS_API":
            continue
        try:
            t = datetime.fromisoformat(str(ce.get("changeDateTime") or "")[:19])
            t = t if t.tzinfo else t.replace(tzinfo=timezone.utc)
        except ValueError:
            t = now
        out.append((t, str(ce.get("changeResourceType") or "")))
    return out


def check_struct_caps(mode, n_ad_groups, *, writer_lines, ledger_lines, bot_events, now, action_id):
    """I9 — trần số thực thể tạo theo 1 / 7 / 30 ngày (hằng số writer). Đếm = max(sổ writer, STRUCT_CREATED đã kiểm
    HMAC, change_event CREATE của bot). Sổ máy có INTENT lệnh tạo trong 30 ngày mà sổ writer không có dòng nào của
    action đó (mất sổ writer) → STRUCT_CAP_READ."""
    so = _so()
    lim30 = now - timedelta(days=30)
    seen = {str(r.get("action_id") or "") for r in writer_lines}
    create_fields = (STRUCT_FIELDS["clone"], STRUCT_FIELDS["ad_group"])
    for ln in ledger_lines:
        aid = str(ln.get("action_id") or "")
        if str(ln.get("event") or "") != "INTENT" or str(ln.get("field") or "") not in create_fields \
                or aid == action_id:
            continue
        t = _ts_of(ln)
        if (t is None or t >= lim30) and aid not in seen:
            raise Refused("STRUCT_CAP_READ", f"Sổ máy có lệnh tạo {aid} trong 30 ngày mà sổ writer không có dòng nào — "
                                             "sổ writer thiếu / mất, không đếm được trần tạo.")
    counts = {}
    for key, days, code in STRUCT_CAP_WINDOWS:
        since = now - timedelta(days=days)
        lc = la = 0
        for r in _results(writer_lines, outcomes=CREATED_OUTCOMES):
            t = _ts_of(r)
            if t is not None and not since <= t <= now:
                continue
            if r.get("field") == STRUCT_FIELDS["clone"]:
                lc += 1
                la += len((r.get("created") or {}).get("ad_group_ids") or []) or int(r.get("ad_group_count") or 1)
            elif r.get("field") == STRUCT_FIELDS["ad_group"]:
                la += 1
        sc = so.count_created(ledger_lines, kind="campaign", since=since, until=now)
        sa = so.count_created(ledger_lines, kind="ad_group", since=since, until=now)
        bc = sum(1 for t, typ in bot_events if typ == "CAMPAIGN" and t >= since)
        ba = sum(1 for t, typ in bot_events if typ == "AD_GROUP" and t >= since)
        camps, ags = max(lc, sc, bc), max(la, sa, ba)
        counts[key] = {"campaigns": camps, "ad_groups": ags}
        if mode == "clone" and camps + 1 > MAX_NEW_CAMPAIGNS[key]:
            raise Refused(code, f"Đã tạo {camps} camp trong {days} ngày — trần cứng {MAX_NEW_CAMPAIGNS[key]}.")
        if ags + n_ad_groups > MAX_NEW_AD_GROUPS[key]:
            raise Refused(code, f"Đã tạo {ags} ad group trong {days} ngày (+{n_ad_groups}) — trần cứng "
                                f"{MAX_NEW_AD_GROUPS[key]}.")
    return counts


def check_status_cap(writer_lines, now):
    """MAX_STRUCT_STATUS_WRITES_1D: số lệnh tạm dừng / bật ad group, ad đã ghi trong 1 ngày / sản phẩm."""
    since = now - timedelta(days=1)
    n = sum(1 for r in _results(writer_lines, outcomes=CREATED_OUTCOMES)
            if r.get("field") in (STRUCT_FIELDS["ad_group_status"], STRUCT_FIELDS["ad_status"])
            and (_ts_of(r) is None or _ts_of(r) >= since))
    if n + 1 > MAX_STRUCT_STATUS_WRITES_1D:
        raise Refused("STRUCT_CAP_DAY", f"Đã ghi {n} lệnh trạng thái ad group / ad trong 1 ngày — trần cứng "
                                        f"{MAX_STRUCT_STATUS_WRITES_1D}.")
    return n


def _tests_of_cell(writer_lines, cell):
    """Test của ô từ sổ writer (TEST_LOG_LOOKBACK_MONTHS tháng): {id thực thể: bản ghi test_commitment}. Ngân sách ngày /
    hạn theo lệnh ghi thành công mới nhất; `closed_on` = ngày RESULT tạm dừng thành công đầu tiên sau lần tạo."""
    tests = {}
    for r in _results(writer_lines, outcomes=CREATED_OUTCOMES):
        if r.get("field") not in (STRUCT_FIELDS["clone"], STRUCT_FIELDS["ad_group"]) or r.get("purpose") != "test" \
                or str(r.get("cell") or "") != str(cell):
            continue
        t = _ts_of(r)
        start = t.date() if t else None
        made = r.get("created") or {}
        if r["field"] == STRUCT_FIELDS["clone"]:
            ent = str(made.get("campaign_id") or f"name:{r.get('name')}")
            tests[ent] = {"id": ent, "kind": "campaign", "daily_budget": r.get("daily_budget"),
                          "daily_budget_max": r.get("daily_budget"), "start": start,
                          "end_date": r.get("end_date"), "closed_on": None, "_ts": t, "_test_id": r.get("test_id")}
        else:
            ent = str((made.get("ad_group_ids") or [None])[0] or f"name:{r.get('name')}")
            pd = r.get("planned_days")
            tests[ent] = {"id": ent, "kind": "ad_group", "test_budget_total": r.get("test_budget_total"),
                          "start": start, "end_date": (start + timedelta(days=int(pd))).isoformat()
                          if start and isinstance(pd, int) else None, "closed_on": None, "_ts": t,
                          "_test_id": r.get("test_id")}
    for r in _results(writer_lines):
        t = _ts_of(r)
        f = str(r.get("field") or "")
        ent = str((r.get("after") or {}).get("ad_group_id") or "") if f == STRUCT_FIELDS["ad_group_status"] \
            else str(r.get("campaign_id") or "")
        x = tests.get(ent)
        if x is None or (t is not None and x["_ts"] is not None and t <= x["_ts"]):
            continue
        if f == "daily_budget" and x["kind"] == "campaign" and _finite(r.get("after")):
            x["daily_budget"] = float(r["after"])
            # money F2: phần "đã chạy" (khi không đọc được chi live) tính theo mức LỚN NHẤT từng đặt
            if _finite(x.get("daily_budget_max")):
                x["daily_budget_max"] = max(float(x["daily_budget_max"]), x["daily_budget"])
        elif f == STRUCT_FIELDS["end_date"] and x["kind"] == "campaign" and _date_of(r.get("after")):
            x["end_date"] = str(r["after"])[:10]
        elif (f == "status" and str(r.get("after") or "").upper() == "PAUSED") or \
                (f == STRUCT_FIELDS["ad_group_status"] and str((r.get("after") or {}).get("status") or "") == "PAUSED"):
            day = t.date().isoformat() if t else None
            if day and (x["closed_on"] is None or day < x["closed_on"]):
                x["closed_on"] = day
    return tests


def _test_spend(api, test, today):
    """Chi live của thực thể test từ lúc mở tới nay (đơn vị tiền); đọc lỗi / thiếu số → None (structops dùng ngân sách
    ngày × số ngày đã chạy)."""
    try:
        if not _DIGITS_RE.match(str(test["id"])) or test.get("start") is None:
            return None
        frm = "campaign" if test["kind"] == "campaign" else "ad_group"
        rows = api.search(f"SELECT {frm}.id, metrics.cost_micros FROM {frm} WHERE {frm}.id = {int(test['id'])} "
                          f"AND segments.date >= '{test['start']}' AND segments.date <= '{today.isoformat()}'")
        vals = [(r.get("metrics") or {}).get("costMicros") for r in rows]
        if not rows or any(v is None for v in vals):
            return None
        return sum(int(v) for v in vals) / MICROS
    except Exception:  # noqa: BLE001 — đọc lỗi → ngân sách × ngày (SPEC §A.5.1 bước 6)
        return None


def check_test_commitment(api, ct, writer_lines, ledger_lines, *, now, change=None, add=None):
    """Cam kết test của ô (§A.5.1 bước 6) sau lệnh ≤ TEST_SHARE_MAX × ngân sách tháng ô → ngược lại TEST_SHARE_CAP.
    `change` = {id: {trường: giá trị}} đè lên test đang có (bật, gia hạn); `add` = test mới (tạo). Test STRUCT_CREATED
    của ô trên sổ máy mà sổ writer không có dòng tạo → TEST_SHARE_CAP (không tính thiếu cam kết vì mất sổ)."""
    month_budget = ct.get("month_budget")
    if not _finite(month_budget) or float(month_budget) <= 0:
        raise Refused("TEST_SHARE_CAP", f"Ô {ct.get('cell')} chưa khai ngân sách tháng — không tính được trần test.")
    tests = _tests_of_cell(writer_lines, ct["cell"])
    known = set(tests)
    lim = now - timedelta(days=TEST_MAX_PLANNED_DAYS + 30)
    for ln in ledger_lines:
        d = ln.get("detail") if isinstance(ln.get("detail"), dict) else {}
        if str(ln.get("event") or "") != "STRUCT_CREATED" or d.get("purpose") != "test" \
                or str(d.get("cell") or "") != str(ct["cell"]):
            continue
        t = _ts_of(ln)
        if t is not None and t < lim:
            continue
        ids = [str(d.get("campaign_id") or "")] if d.get("kind") in ("campaign_clone", "campaign_create") \
            else [str(x) for x in d.get("ad_group_ids") or []]
        if not any(i in known for i in ids):
            raise Refused("TEST_SHARE_CAP", f"Sổ máy có test {d.get('test_id')} của ô {ct['cell']} mà sổ writer thiếu "
                                            "dòng tạo — không tính đủ cam kết test.")
    for ent, upd in (change or {}).items():
        if ent in tests:
            tests[ent].update(upd)
            x = tests[ent]
            if x["kind"] == "campaign" and _finite(x.get("daily_budget")) and _finite(x.get("daily_budget_max")):
                x["daily_budget_max"] = max(float(x["daily_budget_max"]), float(x["daily_budget"]))
    items = [{k: v for k, v in x.items() if not k.startswith("_")} for x in tests.values()]
    if add:
        items.append(dict(add))
    today = _today(now)
    spent = {x["id"]: _test_spend(api, x, today) for x in items if x["id"] in known}
    try:
        total = _so().test_commitment(items, now=now, spent=spent)
    except (TypeError, ValueError) as exc:
        raise Refused("TEST_SHARE_CAP", f"Không tính được cam kết test của ô {ct['cell']} ({exc}).") from exc
    cap = TEST_SHARE_MAX * float(month_budget)
    if total > cap + 1e-6:
        raise Refused("TEST_SHARE_CAP", f"Cam kết test của ô {ct['cell']} sau lệnh {total:,.0f} > trần cứng "
                                        f"{TEST_SHARE_MAX:.0%} ngân sách tháng ({cap:,.0f}).")
    return round(total, 2)


def read_cell_budgets(api, ids):
    """{campaign_id: {status, budget_micros}} LIVE của các camp (cùng tài khoản) — một truy vấn."""
    ids = sorted({str(x) for x in ids if _DIGITS_RE.match(str(x))})
    if not ids:
        return {}
    out = {}
    for r in api.search("SELECT campaign.id, campaign.status, campaign_budget.amount_micros FROM campaign "
                        f"WHERE campaign.id IN ({', '.join(ids)})"):
        c = r.get("campaign") or {}
        cid = str(c.get("id") or "")
        if cid in ids:
            out[cid] = {"status": str(c.get("status") or ""),
                        "budget_micros": int((r.get("campaignBudget") or {}).get("amountMicros", 0) or 0)}
    return out


def check_cell_ceiling(api, ct, cid, new_status, new_budget_micros):
    """HARD_CELL_DAILY_CEILING_X — Σ ngân sách ngày LIVE các camp ENABLED của ô SAU lệnh ≤ 1,5 × ngân sách tháng ô ÷ số
    ngày tháng (chỉ gọi cho lệnh TĂNG / BẬT; giảm / tạm dừng không bị chặn). Thiếu số → CELL_CEILING."""
    daily = _cell_daily(ct)
    if daily is None:
        raise Refused("CELL_CEILING", f"Ô {ct.get('cell')} chưa khai ngân sách tháng {ct.get('month')} — không tăng / bật.")
    try:
        live = read_cell_budgets(api, set(ct.get("campaigns") or []) | {str(cid)})
    except Exception as exc:  # noqa: BLE001
        raise Refused("CELL_CEILING", f"Không đọc được ngân sách live của ô ({type(exc).__name__}).") from exc
    live[str(cid)] = {"status": new_status, "budget_micros": int(new_budget_micros)}
    total = sum(v["budget_micros"] for v in live.values() if v["status"] == "ENABLED")
    cap = HARD_CELL_DAILY_CEILING_X * daily * MICROS
    if total > cap + MONEY_TOLERANCE_MICROS:
        raise Refused("CELL_CEILING", f"Σ ngân sách ngày các camp đang chạy của ô {ct['cell']} sau lệnh "
                                      f"{fmt_value('daily_budget', total)} > trần cứng {HARD_CELL_DAILY_CEILING_X:g} × "
                                      f"ngân sách ngày bình quân ô ({fmt_value('daily_budget', cap)}).")
    return {"cell_daily_total": total / MICROS, "cell_daily_cap": cap / MICROS}


def _missing_log_months(log_path, now, days):
    """Tháng (YYYY-MM) chạm cửa sổ `days` ngày gần nhất mà file sổ writer KHÔNG tồn tại."""
    if log_path is None:
        return []
    p = Path(log_path)
    end = now.astimezone(timezone.utc)
    d = (end - timedelta(days=int(days))).replace(day=1)
    out = []
    while d <= end:
        m = d.strftime("%Y-%m")
        if not (p.parent / f"{m}.jsonl").exists():
            out.append(m)
        d = (d.replace(day=28) + timedelta(days=4)).replace(day=1)
    return out


def ledger_uncovered_month(ledger_lines, missing_months, *, now, days=28, writer_lines=()):
    """money F4 (vòng chốt): (tháng, mốc cần phủ) của tháng sổ writer THIẾU trong cửa sổ `days` ngày mà sổ máy đã kiểm
    HMAC không phủ — sổ trống, hoặc dòng có thời điểm sớm nhất muộn hơn max(đầu tháng thiếu, đầu cửa sổ). None = phủ đủ
    hoặc không có dấu hiệu sổ máy đã bắt đầu lại.

    Dấu hiệu "sổ máy bắt đầu lại" (runner mới / mất sổ máy): sổ writer còn dòng CŨ HƠN dòng sớm nhất của sổ máy (hoặc sổ
    máy trống mà sổ writer có dòng) — writer đã ghi trước khi chuỗi sổ hiện tại tồn tại, nên các lần đổi ngân sách ở
    tháng sổ writer bị mất không còn nơi nào ghi `before` → đọc lỗi = từ chối. Sản phẩm mới (cả hai sổ đều chưa có gì
    trước) không có dấu hiệu này: mốc vẫn là ngân sách live (trần 2,0 × vẫn áp)."""
    miss = sorted(set(missing_months or ()))
    if not miss:
        return None
    ts = [t for t in (_ts_of(ln) for ln in ledger_lines or ()) if t is not None]
    first = min(ts) if ts else None
    wts = [t for t in (_ts_of(r) for r in writer_lines or ()) if t is not None]
    w_first = min(wts) if wts else None
    if w_first is None or (first is not None and w_first >= first):
        return None
    lim = now - timedelta(days=int(days))
    for m in miss:
        try:
            ms = datetime.strptime(f"{m}-01", "%Y-%m-%d").replace(tzinfo=timezone.utc)
        except ValueError:
            return m, "?"
        need = max(ms, lim)
        if first is None or first > need:
            return m, need.date().isoformat()
    return None


def ledger_budget_befores(ledger_lines, cid, *, now, action_id=None, missing_months=(), writer_lines=()):
    """Bổ sung sổ writer cho MAX_BUDGET_CUM28_X từ sổ máy ĐÃ kiểm HMAC (money F4): `before` của các dòng INTENT /
    MANUAL_ORDER đổi ngân sách ĐÚNG camp trong 28 ngày — mốc thấp nhất không phụ thuộc file sổ writer còn hay mất (mọi
    lần đổi ngân sách qua writer đều có một trong hai dòng này trên sổ máy). Dòng như vậy nằm trong tháng sổ writer bị
    thiếu mà không đọc được `before` (hoặc thời điểm) → BUDGET_CUM_CAP (đọc lỗi = từ chối)."""
    lim = now - timedelta(days=28)
    miss = set(missing_months or ())
    gap = ledger_uncovered_month(ledger_lines, miss, now=now, days=28, writer_lines=writer_lines)
    if gap:
        raise Refused("BUDGET_CUM_CAP", f"Sổ writer tháng {gap[0]} không có và sổ máy đã kiểm không phủ tháng đó (sổ "
                                        f"trống hoặc dòng sớm nhất sau {gap[1]}) — không biết các lần đổi ngân sách "
                                        "trong khoảng đó, không tính được ngân sách thấp nhất 28 ngày, không tăng / bật.")
    out = []
    for ln in ledger_lines or ():
        ev = str(ln.get("event") or "")
        if ev not in ("INTENT", "MANUAL_ORDER") or str(ln.get("field") or "") != "daily_budget" \
                or str(ln.get("campaign_id") or "") != str(cid):
            continue
        if action_id and str(ln.get("action_id") or "") == str(action_id):
            continue                                       # chính lệnh đang chạy
        t = _ts_of(ln)
        b = ln.get("before")
        usable = t is not None and _finite(b) and float(b) > 0
        if not usable and miss and (t is None or t.astimezone(timezone.utc).strftime("%Y-%m") in miss):
            raise Refused("BUDGET_CUM_CAP", f"Sổ writer tháng {', '.join(sorted(miss))} không có và sổ máy có lệnh đổi "
                                            f"ngân sách camp {cid} ({ln.get('action_id') or ev}) không đọc được giá trị "
                                            "trước — không tính được ngân sách thấp nhất 28 ngày, không tăng / bật.")
        if usable and t >= lim:
            out.append((ln.get("ts"), float(b)))
    return out


def check_budget_cum28(writer_lines, cid, live_micros, new_micros, now, extra_befores=()):
    """MAX_BUDGET_CUM28_X — ngân sách sau lệnh ≤ 2,0 × ngân sách thấp nhất 28 ngày (min các `before` trong sổ writer 28
    ngày, `extra_befores` từ sổ máy đã kiểm HMAC và ngân sách live; structops.budget_floor28). Đọc lỗi →
    BUDGET_CUM_CAP."""
    befores = list(extra_befores or ())
    for r in _results(writer_lines, field="daily_budget"):
        if str(r.get("campaign_id") or "") == str(cid) and _finite(r.get("before")) and float(r["before"]) > 0:
            befores.append((r.get("ts"), float(r["before"])))
    try:
        floor = _so().budget_floor28(befores, live_micros / MICROS, now=now)
    except (TypeError, ValueError) as exc:
        raise Refused("BUDGET_CUM_CAP", f"Không tính được ngân sách thấp nhất 28 ngày ({exc}) — không tăng.") from exc
    if new_micros / MICROS > MAX_BUDGET_CUM28_X * floor + MONEY_TOLERANCE_MICROS / MICROS:
        raise Refused("BUDGET_CUM_CAP", f"Ngân sách sau lệnh {fmt_value('daily_budget', new_micros)} > trần cứng "
                                        f"{MAX_BUDGET_CUM28_X:g} × ngân sách thấp nhất 28 ngày "
                                        f"({fmt_value('daily_budget', floor * MICROS)}).")
    return floor


def campaign_v3_checks(api, product, account, cur, field, target, before_live, *, now, authz, terms, log_path,
                       action_id=None):
    """SPEC v3 cho lệnh ghi CAMP (mọi camp UAC), sau uỷ quyền, trước INTENT:
    - camp chỉ có quyền nhờ STRUCT_CREATED (I20): tên máy dựng + ap<intent8> + app live; lệnh TĂNG ngân sách / NÂNG
      tCPA / BẬT còn đòi RESULT tạo thành công đúng camp trong sổ writer. Lệnh PHANH (tạm dừng, giảm ngân sách, hạ
      tCPA) không đòi sổ writer (camp tạo hơn TEST_LOG_LOOKBACK_MONTHS tháng hay mất sổ vẫn phanh được) và chỉ kiểm
      app (người đổi tên camp không làm máy mất phanh) — luật chung "phanh không bị tính năng mới chặn";
    - camp test (I21): tăng ngân sách → TEST_FROZEN; bật lại sau RESULT tạm dừng → TEST_FROZEN; bật lần đầu: ngân sách
      live = ngân sách lúc tạo (BUDGET_CHANGED_SINCE_CREATE) + cam kết test ≤ 20%;
    - lệnh TĂNG ngân sách / BẬT: MAX_BUDGET_CUM28_X (mốc thấp nhất gộp cả `before` trên sổ máy; tháng sổ writer thiếu
      mà sổ máy có lệnh ghi → BUDGET_CUM_CAP) + HARD_CELL_DAILY_CEILING_X."""
    code = product["code"]
    cid = str(cur["id"])
    registered = bool(terms.get("registered"))
    rec = terms.get("struct_record") if isinstance(terms.get("struct_record"), dict) else {}
    purpose = terms.get("purpose")
    up_budget = field == "daily_budget" and int(target) > int(before_live) + MONEY_TOLERANCE_MICROS
    up_tcpa = field == "target_cpa" and int(target) > int(before_live) + MONEY_TOLERANCE_MICROS
    enable = field == "status" and target == "ENABLED" and before_live != "ENABLED"
    grow = bool(up_budget or up_tcpa or enable)
    out = {"registered": registered, "increase": bool(up_budget or enable)}
    lines = None
    if registered:
        if not _check_machine_camp(cur["name"], cur["app_id"], rec, brake=not grow):
            out["name_drift"] = str(cur["name"])         # phanh vẫn chạy; tên lệch chỉ ghi lại
        if grow:
            lines = _logs_or_refuse(log_path, now, TEST_LOG_LOOKBACK_MONTHS, "NOT_IN_CONTROL")
        made = _log_create_of_campaign(lines, cid) if lines is not None else None
        if grow and made is None:
            raise Refused("NOT_IN_CONTROL", f"Sổ writer không có dòng tạo thành công camp {cid} — camp đăng ký không "
                                            "được TĂNG ngân sách / NÂNG tCPA / BẬT (I20).")
        if purpose == "test":
            if up_budget:
                raise Refused("TEST_FROZEN", f"Camp test {cid}: ngân sách chỉ được giảm (I21).")
            if enable and _log_paused_after(lines, "status", None, cid, _ts_of(made) if made else None):
                raise Refused("TEST_FROZEN", f"Camp test {cid} đã tạm dừng (test đóng) — không bật lại (I21).")
        if enable:
            want = rec.get("daily_budget")
            if not _finite(want) or not same_value("daily_budget", cur["budget_micros"], to_target("daily_budget", want)):
                raise Refused("BUDGET_CHANGED_SINCE_CREATE", f"Ngân sách live {fmt_value('daily_budget', cur['budget_micros'])}"
                                                             f" khác ngân sách lúc tạo ({want}) — không bật.")
    if up_budget or enable:
        if lines is None:
            lines = _logs_or_refuse(log_path, now, TEST_LOG_LOOKBACK_MONTHS, "BUDGET_CUM_CAP")
        new_budget = int(target) if up_budget else int(cur["budget_micros"])
        ledger_lines = _verified_ledger(code, authz)
        extra = ledger_budget_befores(ledger_lines, cid, now=now, action_id=action_id,
                                      missing_months=_missing_log_months(log_path, now, 28), writer_lines=lines)
        out["floor28"] = check_budget_cum28(lines, cid, int(cur["budget_micros"]), new_budget, now,
                                            extra_befores=extra)
        ct = _cell_terms(authz, code, account, cid, now, "CELL_CEILING")
        out.update(check_cell_ceiling(api, ct, cid, "ENABLED" if enable else str(cur["status"]), new_budget))
        if registered and purpose == "test" and enable:
            out["test_commitment"] = check_test_commitment(api, ct, lines, ledger_lines, now=now)
    return out


# ---- chạy lệnh đổi khung
class _StructRun:
    """Trạng thái một lượt đổi khung: bản ghi sổ writer, sổ, Api, cờ đã ghi INTENT."""

    def __init__(self, a, out, err, now):
        self.a, self.out = a, out or sys.stdout
        self.human = (err or sys.stderr) if a.json else self.out
        self.now = now or datetime.now(timezone.utc)
        mode = None
        try:
            mode = _struct_mode(a)
        except Refused:
            pass
        self.rec = {"ts": self.now.isoformat(timespec="seconds"), "event": "RESULT",
                    "mode": "struct_apply" if a.apply else "struct_dry_run", "struct_mode": mode,
                    "field": STRUCT_FIELDS.get(mode), "product": None, "account": None, "campaign_id": a.campaign_id,
                    "before": None, "after": None, "validate": None, "applied": False, "readback": None,
                    "outcome": None, "refusal": None, "error": None, "reason": a.reason, "action_id": a.action_id,
                    "manual_order": a.manual_order, "actor": a.actor or _default_actor(), "host": platform.node(),
                    "attempt_retries": 0, "request_ids": [], "writer_sha256": writer_sha256()}
        self.api = self.log_path = None
        self.intent_written = False

    def say(self, msg=""):
        print(msg, file=self.human)

    def finish(self, outcome, exit_code):
        rec = self.rec
        rec["outcome"] = outcome
        if self.api is not None:
            rec["attempt_retries"] = self.api.retries
            rec["request_ids"] = list(self.api.request_ids)
        if self.log_path is not None:
            try:
                append_log(self.log_path, rec)
            except Exception as exc:  # noqa: BLE001
                self.say(f"CẢNH BÁO: không ghi được sổ writer ({self.log_path}): {exc}")
                rec["log_error"] = str(exc)
        if self.a.json:
            print(json.dumps(rec, ensure_ascii=False), file=self.out)
        return exit_code, rec

    def intent(self):
        if self.log_path is None:
            raise Refused("LOG_UNWRITABLE", "Không có sổ writer — không ghi thật.")
        append_log(self.log_path, dict(self.rec, event="INTENT", outcome="INTENT"))
        self.intent_written = True


def execute_struct(a, *, transport=requests_transport, sleep=time.sleep, projects=None, creds=None,
                   out=None, err=None, env=None, now=None, log_dir=None, authz=None):
    """Lệnh đổi khung (SPEC v3 §A.5.1): nhân bản camp / tạo ad group (một lời gọi GoogleAdsService.Mutate nguyên tử),
    tạm dừng / bật ad group, ad, hạn camp. Trả (mã thoát, bản ghi). Mặc định chạy thử (validateOnly); ghi thật chỉ qua
    executor. `authz` như execute() — thêm cell_terms(code, account, campaign_id, now) và ad_group_copy(code, account,
    campaign_id, k, lang, headlines, descriptions, terms)."""
    run = _StructRun(a, out, err, now)
    now = run.now
    env = os.environ if env is None else env
    try:
        if a.apply and _is_real_google(transport) and root_redirected():
            try:
                run.log_path = log_file(None, run.rec["ts"], log_dir) if log_dir else _writer_root_log(run.rec["ts"])
            except Exception as exc:  # noqa: BLE001
                run.say(f"CẢNH BÁO: không mở được sổ writer: {exc}")
            raise Refused("ROOT_REDIRECTED", "Gốc repo đang trỏ khác gốc của writer — không ghi thật.")
        pending, product = None, None
        try:
            projects = load_projects() if projects is None else projects
            product = resolve_product(a, projects, env)
            run.rec["product"] = product["code"]
        except Refused as exc:
            pending = exc
        except Exception as exc:  # noqa: BLE001
            pending = Refused("PROJECTS_UNREADABLE", f"Không đọc được config/projects.json: {exc}")
        try:
            run.log_path = log_file(product["code"] if product else None, run.rec["ts"], log_dir)
        except Exception as exc:  # noqa: BLE001
            if a.apply and pending is None:
                pending = Refused("LOG_UNWRITABLE", f"Không mở được sổ writer: {exc} — không ghi thật.")
            run.say(f"CẢNH BÁO: không mở được sổ writer: {exc}")
        if pending is not None:
            raise pending
        p = preflight_struct(a, product)
        run.rec.update(account=p["account"], campaign_id=p["cid"], struct_mode=p["mode"], field=p["field"])
        creds = load_creds() if creds is None else creds
        run.api = Api(creds, p["account"], direct_access_accounts(projects), transport=transport, sleep=sleep)
        if p["mode"] in CREATE_MODES:
            return _struct_create(run, a, p, product, authz, creds)
        if p["mode"] in ENTITY_MODES:
            return _struct_entity(run, a, p, product, authz)
        return _struct_end_date(run, a, p, product, authz)
    except Refused as exc:
        run.rec["refusal"] = exc.code
        run.rec["error"] = str(exc)
        run.say(f"TỪ CHỐI [{exc.code}]: {exc}")
        return run.finish("REFUSED", EXIT_REFUSED)
    except ApiError as exc:
        run.rec["error"] = str(exc)
        run.say(f"Lỗi Google Ads: {exc}")
        return run.finish("API_ERROR", EXIT_API)
    except Exception as exc:  # noqa: BLE001
        run.rec["error"] = f"{type(exc).__name__}: {exc}"
        if run.intent_written:
            run.rec["applied"] = None
            run.say(f"LỖI ngoài dự kiến SAU khi đã ghi ý định gửi: {run.rec['error']} — trạng thái chưa rõ.")
            return run.finish(UNKNOWN, EXIT_API)
        run.say(f"LỖI ngoài dự kiến, chưa gửi lệnh ghi nào: {run.rec['error']}")
        return run.finish("CRASH", EXIT_API)


def _struct_create(run, a, p, product, authz, creds):
    """Nhân bản camp / tạo ad group: spec → tên → đọc cây live → nguồn (I13) → media (I15) → trần ad group → payload →
    tên đích đã có? → validateOnly → [ghi thật: uỷ quyền → ô / ngân sách / test / tCPA / chữ / trần đếm → INTENT → MỘT
    lời gọi nguyên tử → đọc lại toàn cây]."""
    rec, api, now = run.rec, run.api, run.now
    mode, field, account, cid = p["mode"], p["field"], p["account"], p["cid"]
    code = product["code"]
    spec = load_spec_file(a.spec_file)
    sha = _spec_sha(spec)
    rec.update(spec_sha256=sha, intent_key=spec.get("intent_key"))
    check_spec(spec, mode, product=product, account=account, cid=cid)
    check_struct_names(spec, mode)
    check_struct_dates(spec, mode, today=_today(now))
    ags = spec["ad_groups"]
    name = spec["name"] if mode == "clone" else ags[0]["name"]
    rec.update(name=name, cell=spec["cell"], purpose=spec["purpose"], test_id=spec.get("test_id"),
               ad_group_count=len(ags), key_content=list(ags[0]["key_content"]), language=ags[0]["language"],
               daily_budget=spec.get("daily_budget"), end_date=spec.get("end_date"),
               planned_days=spec.get("planned_days"), test_budget_total=spec.get("test_budget_total"),
               created_status=CREATE_CAMPAIGN_STATUS if mode == "clone" else None,
               before={("source_campaign_id" if mode == "clone" else "container_campaign_id"): cid, "absent": name},
               after={"spec_sha256": sha, "intent_key": spec["intent_key"]})
    texts = [check_new_ad_text(ag["ad"]) for ag in ags]
    tree = read_campaign_tree(api, cid)
    src = tree["campaign"]
    rec.update(tree_sha256=tree_sha256(tree), app_id=src["app_id"], currency=src["currency"],
               source_status=src["status"])
    run.say(f"Camp {'nguồn' if mode == 'clone' else 'chứa'} {cid} — {src['name']} (app {src['app_id']}) | "
            f"{src['status']} | {src['bidding']} · {len(tree['ad_groups'])} ad group")
    check_struct_source(tree, spec, product, mode, currency=a.currency)
    if mode == "clone":
        budget_micros = to_target("daily_budget", spec["daily_budget"])
        if budget_micros < MICROS or budget_micros > src["budget_micros"] + MONEY_TOLERANCE_MICROS:
            raise Refused("NEW_BUDGET_CAP", f"Ngân sách camp nhân bản {fmt_value('daily_budget', budget_micros)} phải "
                                            f"≥ 1 và ≤ ngân sách nguồn ({fmt_value('daily_budget', src['budget_micros'])}).")
        if spec.get("target_cpa") is not None and \
                to_target("target_cpa", spec["target_cpa"]) > src["tcpa_micros"] + MONEY_TOLERANCE_MICROS:
            raise Refused("TCPA_OVER_KPI_CAP", f"tCPA camp nhân bản {spec['target_cpa']} > tCPA nguồn "
                                               f"({fmt_value('target_cpa', src['tcpa_micros'])}) (I13).")
    else:
        if src["status"] not in STATUSES:
            raise Refused("CAMPAIGN_REMOVED", f"Camp chứa {cid} đang {src['status']} — không tạo ad group.")
        if len(tree["ad_groups"]) + 1 > MAX_AD_GROUPS_PER_CAMPAIGN:
            raise Refused("AD_GROUPS_PER_CAMPAIGN_CAP", f"Camp {cid} đã có {len(tree['ad_groups'])} ad group (kể cả "
                                                        f"PAUSED) — trần cứng {MAX_AD_GROUPS_PER_CAMPAIGN}.")
    rec["media"] = asset_provenance(api, product, account, [x for ag in ags for x in ag["ad"].get("images") or []],
                                    [x for ag in ags for x in ag["ad"].get("youtube_videos") or []])
    ops, planned, real_parents = build_struct_ops(account, tree, spec, mode, texts)
    rec["operations"] = len(ops)
    if mode != "clone":       # trạng thái tạo của thực thể đỉnh (STRUCT_CREATED.created_status)
        rec["created_status"] = planned["ad_groups"][name]["status"]
    got = find_struct_target(api, mode, planned, cid)
    if got is not None:
        diffs = planned_diffs(planned, got, mode)
        if diffs:
            raise Refused("NAME_EXISTS", f"Đã có thực thể tên '{name}' nhưng khác spec ({'; '.join(diffs)[:300]}) — "
                                         "không tạo bản thứ hai.")
        if a.apply:     # ghi thật vẫn phải được uỷ quyền đủ dù không gửi gì (executor ghi ALREADY_APPLIED vào sổ)
            hist = _logs_or_refuse(run.log_path, now, 2, "LOG_UNWRITABLE")
            _l, _t, rule = _authorize_struct(a, code, account, cid, field, rec["before"], rec["after"], authz=authz,
                                             history=hist, now=now)
            rec.update(authorization="permit", rule_id=rule)
        rec.update(applied=True, readback="tên đích đã có, cây khớp spec", **_created_fields(planned, got, mode))
        run.say(f"Thực thể '{name}' đã có và khớp spec — KHÔNG gửi lệnh tạo (ALREADY_APPLIED).")
        return run.finish(ALREADY_APPLIED, EXIT_OK)
    try:
        api.mutate_batch(ops, validate_only=True, real_parents=real_parents)
        rec["validate"] = "OK"
    except ApiError as exc:
        rec["validate"] = f"FAIL: {exc}"
        rec["error"] = str(exc)
        run.say(f"Google từ chối khi kiểm hợp lệ (GoogleAdsService.Mutate): {exc}")
        return run.finish("VALIDATE_FAILED", EXIT_API)
    if not a.apply:
        run.say(f"CHẠY THỬ: Google chấp nhận lệnh tạo '{name}' ({len(ops)} operation), CHƯA tạo gì. Ghi thật chỉ qua "
                "executor.")
        return run.finish("DRY_RUN_OK", EXIT_OK)
    hist = _logs_or_refuse(run.log_path, now, TEST_LOG_LOOKBACK_MONTHS, "LOG_UNWRITABLE")
    lines, terms, rule = _authorize_struct(a, code, account, cid, field, rec["before"], rec["after"], authz=authz,
                                           history=hist, now=now)
    rec.update(authorization="permit", rule_id=rule)
    run.say("Uỷ quyền ghi thật: giấy phép khớp spec + action đã DUYỆT trên sổ máy.")
    rec["v3_checks"] = _struct_create_control_checks(run, spec, mode, src, planned, product, account, cid, lines,
                                                     terms, hist, authz, creds)
    run.intent()

    def recheck():
        """Trước khi gửi lại: tên đích đã có → True (không gửi lần hai); chưa có mà đã có lượt gửi mơ hồ → dừng
        (UNKNOWN, I4); đọc lỗi → dừng."""
        try:
            found = find_struct_target(api, mode, planned, cid)
        except Exception as exc:  # noqa: BLE001
            raise RecheckAbort(f"không tìm được tên đích trước khi gửi lại ({exc})") from exc
        if found is not None:
            return True
        if api.unsure_real_sends:
            raise RecheckAbort("không thấy tên đích sau một lượt gửi chưa rõ kết quả — không gửi lần hai")
        return False

    try:
        resp = api.mutate_batch(ops, validate_only=False, recheck=recheck, real_parents=real_parents)
    except RecheckAbort as exc:
        rec.update(applied=None, error=str(exc))
        run.say(f"DỪNG, không gửi lại: {exc}. Trạng thái chưa rõ — cần đối soát.")
        return run.finish(UNKNOWN, EXIT_API)
    except ApiError as exc:
        rec["error"] = str(exc)
        try:
            found = find_struct_target(api, mode, planned, cid)
        except Exception as exc2:  # noqa: BLE001
            rec.update(applied=None, error=f"{exc} | tìm tên đích lỗi: {exc2}")
            return run.finish(UNKNOWN, EXIT_API)
        if found is None:
            if exc.status is not None and 400 <= exc.status < 500 and exc.status != 429 and api.unsure_real_sends == 0:
                rec["applied"] = False
                run.say(f"Google từ chối lệnh tạo: {exc}. Không có gì được tạo.")
                return run.finish("API_ERROR", EXIT_API)
            rec["applied"] = None
            run.say(f"Lỗi khi tạo ({exc}) và không xác định được Google đã tạo hay chưa — cần đối soát.")
            return run.finish(UNKNOWN, EXIT_API)
        resp = ALREADY_APPLIED
    rec["applied"] = True
    if resp is not ALREADY_APPLIED:
        rec["resource_names"] = _response_names(resp)
    try:
        ok, live, diffs = readback_struct(api, mode, planned, cid)
    except Exception as exc:  # noqa: BLE001
        rec["error"] = f"đọc lại sau khi tạo lỗi: {type(exc).__name__}: {exc}"
        run.say(f"ĐÃ GỬI nhưng KHÔNG đọc lại được ({exc}). Không ghi sửa — báo người kiểm.")
        return run.finish("READBACK_UNKNOWN", EXIT_READBACK)
    if live is None:
        run.say("ĐÃ GỬI nhưng đọc lại KHÔNG thấy thực thể theo tên. Không ghi sửa — báo người kiểm.")
        return run.finish("READBACK_UNKNOWN", EXIT_READBACK)
    names = rec.get("resource_names")
    rec.update(_created_fields(planned, live, mode))
    if names:
        rec["resource_names"] = names
    if not ok:
        rec["readback"] = diffs
        run.say(f"ĐÃ TẠO nhưng đọc lại KHÔNG khớp spec: {'; '.join(diffs)[:300]}. Không ghi sửa — báo người kiểm.")
        return run.finish("READBACK_MISMATCH", EXIT_READBACK)
    rec["readback"] = "khớp spec"
    run.say(f"ĐÃ TẠO '{name}' và đọc lại khớp spec." + (" (đã tồn tại sau lỗi mạng — không gửi lần hai)"
                                                        if resp is ALREADY_APPLIED else ""))
    return run.finish(ALREADY_APPLIED if resp is ALREADY_APPLIED else "APPLIED", EXIT_OK)


def _created_fields(planned, tree, mode):
    """Trường của kết quả JSON để executor ghi EXECUTED (detail.resource_names) + STRUCT_CREATED (I5, §A.7)."""
    ids = created_ids(planned, tree, mode)
    return {"created": {"campaign_id": ids["campaign_id"], "ad_group_ids": ids["ad_group_ids"], "ad_ids": ids["ad_ids"]},
            "resource_names": ids["resource_names"], "created_tree_sha256": tree_sha256(tree)}


def readback_struct(api, mode, planned, cid, waits=READBACK_WAITS):
    """Đọc lại toàn cây theo TÊN (ngay, rồi sau từng mốc chờ) tới khi khớp `planned`. Trả (khớp?, cây | None, lệch)."""
    live, diffs = None, ["chưa thấy thực thể"]
    for i in range(len(waits) + 1):
        if i:
            api.sleep(waits[i - 1])
            api.slept.append(waits[i - 1])
        live = find_struct_target(api, mode, planned, cid)
        if live is not None:
            diffs = planned_diffs(planned, live, mode)
            if not diffs:
                return True, live, []
    return False, live, diffs


def _struct_create_control_checks(run, spec, mode, src, planned, product, account, cid, lines, terms, hist, authz,
                                  creds):
    """Điều kiện cần control + sổ của lệnh tạo (chỉ ghi thật): ô writer tự suy (CELL_MISMATCH), app của camp trong
    control, I20 với camp chứa máy tạo, ngân sách camp nhân bản ≤ 1,1 × ngày bình quân ô, tCPA ≤ 1,2 × KPI, hạn camp
    chuyên đề, trần test (ngày, 20% cam kết), cổng chữ lần 3 (thuật ngữ test từ TEST_PLAN), trần đếm (I9)."""
    now, api = run.now, run.api
    code = product["code"]
    ct = _cell_terms(authz, code, account, cid, now, "CONTROL_UNREADABLE")
    out = {"cell": ct["cell"]}
    if str(spec["cell"]) != str(ct["cell"]):
        raise Refused("CELL_MISMATCH", f"Spec ghi ô {spec['cell']} nhưng camp {cid} thuộc ô {ct['cell']} trong control.")
    if str(spec["expect_source"]["app_id"]) != str(ct.get("app_id") or ""):
        raise Refused("CLONE_MISMATCH", f"expect_source.app_id phải bằng app_id của camp {cid} trong control.")
    if terms.get("registered"):
        _check_machine_camp(src["name"], src["app_id"], terms.get("struct_record"))
    daily = _cell_daily(ct)
    purpose = spec["purpose"]
    if mode == "clone":
        if daily is None:
            raise Refused("NEW_BUDGET_CAP", f"Ô {ct['cell']} chưa khai ngân sách tháng {ct.get('month')} — không tạo camp.")
        if float(spec["daily_budget"]) > NEW_CAMPAIGN_BUDGET_MAX_X_CELL_DAILY * daily + 1e-6:
            raise Refused("NEW_BUDGET_CAP", f"Ngân sách camp nhân bản {spec['daily_budget']:,} > "
                                            f"{NEW_CAMPAIGN_BUDGET_MAX_X_CELL_DAILY:g} × ngân sách ngày bình quân ô "
                                            f"({daily:,.0f}).")
        if planned.get("tcpa_micros"):
            kpi = ct.get("kpi")
            if not _finite(kpi) or float(kpi) <= 0:
                raise Refused("NOT_IN_CONTROL", f"Ô {ct['cell']} thiếu KPI tháng — không tạo camp có tCPA.")
            if planned["tcpa_micros"] > MAX_TCPA_KPI_RATIO * to_target("target_cpa", kpi) + MONEY_TOLERANCE_MICROS:
                raise Refused("TCPA_OVER_KPI_CAP", f"tCPA camp mới {fmt_value('target_cpa', planned['tcpa_micros'])} > "
                                                   f"{MAX_TCPA_KPI_RATIO:g} × KPI ({kpi:,}).")
        end_after = _date_of(ct.get("end_after"))
        if TEST_END_REQUIRED and purpose == "thematic" and end_after is not None:
            ed = _date_of(spec.get("end_date"))
            if ed is None or ed > end_after:
                raise Refused("TEST_END_REQUIRED", f"Ô chuyên đề có end_after {end_after.isoformat()} — camp phải có "
                                                   "end_date không muộn hơn (I18).")
    if purpose == "test":
        if daily is None:
            raise Refused("TEST_SHARE_CAP", f"Ô {ct['cell']} chưa khai ngân sách tháng — không mở test.")
        today = _today(now)
        if mode == "clone":
            if float(spec["daily_budget"]) > TEST_DAILY_MAX_X_CELL_DAILY * daily + 1e-6:
                raise Refused("TEST_SHARE_CAP", f"Ngân sách ngày camp test {spec['daily_budget']:,} > "
                                                f"{TEST_DAILY_MAX_X_CELL_DAILY:g} × ngân sách ngày bình quân ô "
                                                f"({daily:,.0f}).")
            new = {"id": "_new", "kind": "campaign", "daily_budget": float(spec["daily_budget"]),
                   "start": today.isoformat(), "end_date": spec["end_date"], "closed_on": None}
        else:
            new = {"id": "_new", "kind": "ad_group", "test_budget_total": float(spec["test_budget_total"]),
                   "start": today.isoformat(),
                   "end_date": (today + timedelta(days=int(spec["planned_days"]))).isoformat(), "closed_on": None}
        out["test_commitment"] = check_test_commitment(api, ct, hist, lines, now=now, add=new)
    out["copy_gate"] = []
    for ag in spec["ad_groups"]:
        tx = check_new_ad_text(ag["ad"])
        tterms = _test_plan_terms(lines, spec["test_id"], ag["language"]) if spec.get("test_id") else None
        try:
            why = _authz_call(authz, "ad_group_copy", code, account, cid, list(ag["key_content"]), ag["language"],
                              tx["headlines"], tx["descriptions"], tterms)
        except Exception as exc:  # noqa: BLE001
            raise Refused("COPY_GATE_UNAVAILABLE", f"Không chạy được bộ kiểm chữ ({type(exc).__name__}: {exc}) — không "
                                                   "tạo.") from exc
        if not isinstance(why, list) or why:
            raise Refused("COPY_GATE", f"Bộ kiểm chữ từ chối ad group {ag['name']}: "
                          + "; ".join(str(x) for x in (why or ["?"]))[:600])
        out["copy_gate"].append({"ad_group": ag["name"], "test_terms": bool(tterms)})
    try:
        bot = _bot_create_events(api, creds, now)
    except Exception as exc:  # noqa: BLE001
        raise Refused("STRUCT_CAP_READ", f"Không đọc được change_event để đếm trần tạo ({type(exc).__name__}).") from exc
    out["caps"] = check_struct_caps(mode, len(spec["ad_groups"]), writer_lines=hist, ledger_lines=lines,
                                    bot_events=bot, now=now, action_id=str(run.a.action_id or "").strip())
    return out


def read_ad_group_entity(api, ad_group_id):
    """Ad group LIVE + camp của nó + các App ad trong nó (để kiểm thuộc camp, trạng thái, mỗi ad group MỘT ad bật)."""
    agid = int(ad_group_id)
    rows = api.search("SELECT campaign.id, campaign.name, campaign.status, campaign.app_campaign_setting.app_id, "
                      "ad_group.id, ad_group.name, ad_group.status, ad_group.resource_name "
                      f"FROM ad_group WHERE ad_group.id = {agid}")
    if not rows:
        return None
    camp, g = rows[0].get("campaign") or {}, rows[0].get("adGroup") or {}
    ads = []
    for r in api.search("SELECT campaign.id, ad_group.id, ad_group_ad.status, ad_group_ad.resource_name, "
                        f"ad_group_ad.ad.id FROM ad_group_ad WHERE ad_group.id = {agid}"):
        aga = r.get("adGroupAd") or {}
        if str((r.get("adGroup") or {}).get("id") or "") != str(agid):
            continue
        ads.append({"ad_id": str((aga.get("ad") or {}).get("id") or ""), "status": str(aga.get("status") or ""),
                    "resource_name": aga.get("resourceName") or ""})
    return {"ad_group_id": str(g.get("id") or agid), "name": g.get("name") or "", "status": str(g.get("status") or ""),
            "resource_name": g.get("resourceName") or "", "campaign_id": str(camp.get("id") or ""),
            "campaign_name": camp.get("name") or "", "campaign_status": str(camp.get("status") or ""),
            "app_id": str((camp.get("appCampaignSetting") or {}).get("appId") or ""), "ads": ads}


def _entity_status(api, mode, agid, ad_id):
    ent = read_ad_group_entity(api, agid)
    if ent is None:
        return None, None
    if mode == "ad_group_status":
        return ent, ent["status"]
    ad = next((x for x in ent["ads"] if x["ad_id"] == str(ad_id)), None)
    return ent, (ad["status"] if ad else None)


def _struct_entity(run, a, p, product, authz):
    """Tạm dừng / bật MỘT ad group hoặc MỘT ad: thuộc đúng --campaign-id (đọc live), so-và-đặt trạng thái, không bao
    giờ đụng thực thể REMOVED, bật ad chỉ khi ad group không còn ad ENABLED khác (ONE_AD_PER_AD_GROUP)."""
    rec, api, now = run.rec, run.api, run.now
    mode, field, account, cid = p["mode"], p["field"], p["account"], p["cid"]
    code = product["code"]
    agid = str(a.ad_group_id).strip()
    ad_id = str(a.ad_id).strip() if mode == "ad_status" else None
    target = p["after"]["status"]
    rec.update(ad_group_id=agid, ad_id=ad_id, after=p["after"], before=p["expect"])
    ent, cur = _entity_status(api, mode, agid, ad_id)
    if ent is None:
        raise Refused("AD_GROUP_NOT_FOUND", f"Không thấy ad group {agid} trong tài khoản {account}.")
    if ent["campaign_id"] != cid:
        raise Refused("AD_GROUP_CAMPAIGN_MISMATCH", f"Ad group {agid} thuộc camp {ent['campaign_id'] or '?'}, không "
                                                    f"phải {cid} — không ghi gì.")
    if not ent["app_id"] or ent["app_id"] not in product["app_ids"]:
        raise Refused("APP_NOT_IN_PRODUCT", f"Camp {cid} chạy app {ent['app_id'] or '?'} — không thuộc sản phẩm {code}.")
    if cur is None:
        raise Refused("AD_NOT_FOUND", f"Không thấy ad {ad_id} trong ad group {agid}.")
    rec.update(app_id=ent["app_id"], campaign_name=ent["campaign_name"], live_status=cur)
    if cur == "REMOVED" or ent["status"] == "REMOVED" or ent["campaign_status"] == "REMOVED":
        raise Refused("ENTITY_REMOVED", "Thực thể / camp đã bị xoá (REMOVED) — máy không đụng tới.")
    if p["expect"] is not None and p["expect"]["status"] != cur:
        raise Refused("CAS_MISMATCH", f"Trạng thái live ({cur}) khác trạng thái trước đã lên kế hoạch "
                                      f"({p['expect']['status']}) — huỷ, lập lại kế hoạch.")
    if mode == "ad_status" and target == "ENABLED":
        others = [x["ad_id"] for x in ent["ads"] if x["ad_id"] != ad_id and x["status"] == "ENABLED"]
        if others:
            raise Refused("ONE_AD_PER_AD_GROUP", f"Ad group {agid} còn ad đang bật ({', '.join(others)}) — mỗi ad group "
                                                 "đúng MỘT App ad bật.")
    acct = _acct(account)
    if mode == "ad_group_status":
        service, rn = "adGroups", f"customers/{acct}/adGroups/{int(agid)}"
    else:
        service, rn = "adGroupAds", f"customers/{acct}/adGroupAds/{int(agid)}~{int(ad_id)}"
    op = {"updateMask": "status", "update": {"resourceName": rn, "status": target}}
    run.say(f"{'Ad group' if mode == 'ad_group_status' else 'Ad'} {ad_id or agid} (camp {cid}): {cur} → {target}")
    try:
        mutate_one(api, service, op, validate_only=True)
        rec["validate"] = "OK"
    except ApiError as exc:
        rec.update(validate=f"FAIL: {exc}", error=str(exc))
        run.say(f"Google từ chối khi kiểm hợp lệ: {exc}")
        return run.finish("VALIDATE_FAILED", EXIT_API)
    if not a.apply:
        run.say("CHẠY THỬ: Google chấp nhận yêu cầu, CHƯA áp dụng. Ghi thật chỉ qua executor.")
        return run.finish("DRY_RUN_OK", EXIT_OK)
    hist = _logs_or_refuse(run.log_path, now, TEST_LOG_LOOKBACK_MONTHS, "LOG_UNWRITABLE")
    lines, terms, rule = _authorize_struct(a, code, account, cid, field, p["expect"], p["after"], authz=authz,
                                           history=hist, now=now)
    rec.update(authorization="permit", rule_id=rule)
    v3 = {"registered": bool(terms.get("registered"))}
    if terms.get("registered"):
        if not _check_machine_camp(ent["campaign_name"], ent["app_id"], terms.get("struct_record"),
                                   brake=target != "ENABLED"):
            v3["name_drift"] = str(ent["campaign_name"])   # tạm dừng vẫn chạy khi người đổi tên camp
        if target == "ENABLED" and _log_create_of_campaign(hist, cid) is None:
            raise Refused("NOT_IN_CONTROL", f"Sổ writer không có dòng tạo thành công camp {cid} — không bật thực thể "
                                            "trong camp đăng ký (I20).")
    if mode == "ad_group_status" and target == "ENABLED":
        made = _test_ad_group_create(hist, lines, agid)
        if made is not None:
            v3["test"] = True
            if _log_paused_after(hist, field, "ad_group_id", agid, _ts_of(made)):
                raise Refused("TEST_FROZEN", f"Ad group test {agid} đã tạm dừng (test đóng) — không bật lại (I21).")
            ct = _cell_terms(authz, code, account, cid, now, "TEST_SHARE_CAP")
            v3["test_commitment"] = check_test_commitment(api, ct, hist, lines, now=now)
    v3["status_writes_1d"] = check_status_cap(hist, now)
    rec["v3_checks"] = v3
    if cur == target:
        rec["readback"] = cur
        run.say("Trạng thái live đã bằng đích — không gửi lệnh ghi.")
        return run.finish("NO_CHANGE", EXIT_OK)
    run.intent()

    def recheck():
        try:
            _e, now_status = _entity_status(api, mode, agid, ad_id)
        except Exception as exc:  # noqa: BLE001
            raise RecheckAbort(f"không đọc lại được trước khi gửi lại ({exc})") from exc
        if now_status == target:
            return True
        if now_status == cur:
            return False
        raise RecheckAbort(f"trạng thái live {now_status} khác cả trước lẫn đích — có thay đổi từ chỗ khác")

    try:
        res = mutate_one(api, service, op, validate_only=False, recheck=recheck)
    except RecheckAbort as exc:
        rec.update(applied=None, error=str(exc))
        return run.finish(UNKNOWN, EXIT_API)
    except ApiError as exc:
        rec["error"] = str(exc)
        try:
            _e, now_status = _entity_status(api, mode, agid, ad_id)
        except Exception:  # noqa: BLE001
            rec["applied"] = None
            return run.finish(UNKNOWN, EXIT_API)
        if now_status == target:
            rec.update(applied=True, readback=now_status)
            return run.finish("APPLIED", EXIT_OK)
        if now_status == cur and exc.status is not None and 400 <= exc.status < 500 and api.unsure_real_sends == 0:
            rec.update(applied=False, readback=now_status)
            return run.finish("API_ERROR", EXIT_API)
        rec["applied"] = None
        return run.finish(UNKNOWN, EXIT_API)
    rec["applied"] = True
    if res == ALREADY_APPLIED:
        rec["readback"] = target
        return run.finish(ALREADY_APPLIED, EXIT_OK)
    live = None
    try:
        for i in range(len(READBACK_WAITS) + 1):
            if i:
                api.sleep(READBACK_WAITS[i - 1])
                api.slept.append(READBACK_WAITS[i - 1])
            _e, live = _entity_status(api, mode, agid, ad_id)
            if live == target:
                break
    except Exception as exc:  # noqa: BLE001
        rec["error"] = f"đọc lại sau khi ghi lỗi: {type(exc).__name__}: {exc}"
        return run.finish("READBACK_UNKNOWN", EXIT_READBACK)
    rec["readback"] = live
    if live != target:
        run.say(f"ĐÃ GỬI nhưng đọc lại thấy {live} — không ghi sửa, báo người kiểm.")
        return run.finish("READBACK_MISMATCH", EXIT_READBACK)
    run.say(f"ĐÃ ĐỔI trạng thái → {target}, đọc lại khớp.")
    return run.finish("APPLIED", EXIT_OK)


def _test_ad_group_create(hist, lines, agid):
    """Dòng tạo của ad group test `agid`: RESULT sổ writer (purpose test) hoặc STRUCT_CREATED trên sổ máy; None = không
    phải test."""
    for r in _results(hist, field=STRUCT_FIELDS["ad_group"], outcomes=CREATED_OUTCOMES):
        if r.get("purpose") == "test" and agid in [str(x) for x in (r.get("created") or {}).get("ad_group_ids") or []]:
            return r
    for ln in lines:
        d = ln.get("detail") if isinstance(ln.get("detail"), dict) else {}
        if str(ln.get("event") or "") == "STRUCT_CREATED" and d.get("purpose") == "test" \
                and agid in [str(x) for x in d.get("ad_group_ids") or []]:
            return dict(d, ts=ln.get("ts"), event="STRUCT_CREATED")
    return None


def _struct_end_date(run, a, p, product, authz):
    """Hạn phía nền tảng của camp máy tạo purpose test / thematic (I18): so-và-đặt hạn live; rút ngắn / đặt hạn luôn
    được; GIA HẠN: ≤ ngày tạo + TEST_MAX_PLANNED_DAYS và cam kết test ≤ 20% (test), ≤ end_after của ô (chuyên đề)."""
    rec, api, now = run.rec, run.api, run.now
    field, account, cid = p["field"], p["account"], p["cid"]
    code = product["code"]
    new = p["after"]
    cur = read_campaign(api, cid)
    rec.update(campaign_name=cur["name"], app_id=cur["app_id"], currency=cur["currency"], before=cur["end_date"],
               after=new)
    if not cur["app_id"] or cur["app_id"] not in product["app_ids"]:
        raise Refused("APP_NOT_IN_PRODUCT", f"Camp {cid} chạy app {cur['app_id'] or '?'} — không thuộc sản phẩm {code}.")
    if cur["status"] == "REMOVED":
        raise Refused("CAMPAIGN_REMOVED", "Campaign đã bị xoá — không đổi được.")
    if a.currency and a.currency.strip().upper() != str(cur["currency"]).upper():
        raise Refused("CURRENCY_MISMATCH", f"Tiền tệ tài khoản là {cur['currency']}, không phải {a.currency.upper()}.")
    if a.expect_before is not None and cur["end_date"] != p["expect"]:
        raise Refused("CAS_MISMATCH", f"Hạn live ({cur['end_date'] or END_DATE_NONE}) khác hạn trước đã lên kế hoạch "
                                      f"({p['expect'] or END_DATE_NONE}) — huỷ, lập lại kế hoạch.")
    if _date_of(new) <= _today(now):
        raise Refused("BAD_END_DATE", f"Ngày kết thúc {new} phải sau hôm nay.")
    extend = cur["end_date"] is not None and new > cur["end_date"]
    op = {"updateMask": "endDateTime",
          "update": {"resourceName": f"customers/{_acct(account)}/campaigns/{cur['id']}",
                     "endDateTime": _end_date_time(new)}}
    run.say(f"Camp {cid} — {cur['name']}: hạn {cur['end_date'] or 'không có'} → {new}"
            f" ({'gia hạn' if extend else 'rút ngắn / đặt hạn'})")
    try:
        mutate_one(api, "campaigns", op, validate_only=True)
        rec["validate"] = "OK"
    except ApiError as exc:
        rec.update(validate=f"FAIL: {exc}", error=str(exc))
        return run.finish("VALIDATE_FAILED", EXIT_API)
    if not a.apply:
        run.say("CHẠY THỬ: Google chấp nhận yêu cầu, CHƯA áp dụng. Ghi thật chỉ qua executor.")
        return run.finish("DRY_RUN_OK", EXIT_OK)
    hist = _logs_or_refuse(run.log_path, now, TEST_LOG_LOOKBACK_MONTHS, "LOG_UNWRITABLE")
    lines, terms, rule = _authorize_struct(a, code, account, cid, field, p["expect"], new, authz=authz, history=hist,
                                           now=now)
    rec.update(authorization="permit", rule_id=rule)
    v3 = {"extend": extend}
    if not terms.get("registered") or terms.get("purpose") not in ("test", "thematic"):
        raise Refused("NOT_IN_CONTROL", f"Hạn camp chỉ đổi ở camp máy tạo purpose test / thematic (camp {cid}).")
    if not _check_machine_camp(cur["name"], cur["app_id"], terms.get("struct_record"), brake=not extend):
        v3["name_drift"] = str(cur["name"])                # rút hạn (phanh) vẫn chạy khi người đổi tên camp
    if extend:
        made = _log_create_of_campaign(hist, cid)
        if made is None:
            raise Refused("NOT_IN_CONTROL", f"Sổ writer không có dòng tạo thành công camp {cid} — không gia hạn (I20).")
        born = _ts_of(made)
        if born is None:
            raise Refused("TEST_SHARE_CAP", f"Không đọc được ngày tạo camp {cid} — không gia hạn.")
        ct = _cell_terms(authz, code, account, cid, now, "TEST_SHARE_CAP")
        if terms.get("purpose") == "test":
            if _date_of(new) > born.date() + timedelta(days=TEST_MAX_PLANNED_DAYS):
                raise Refused("TEST_SHARE_CAP", f"Gia hạn tới {new} vượt ngày tạo + {TEST_MAX_PLANNED_DAYS} ngày (I18).")
            v3["test_commitment"] = check_test_commitment(api, ct, hist, lines, now=now, change={cid: {"end_date": new}})
        else:
            end_after = _date_of(ct.get("end_after"))
            if end_after is None or _date_of(new) > end_after:
                raise Refused("TEST_END_REQUIRED", f"Camp chuyên đề chỉ gia hạn tới end_after của ô "
                                                   f"({ct.get('end_after') or 'chưa khai'}).")
    rec["v3_checks"] = v3
    if cur["end_date"] == new:
        rec["readback"] = new
        return run.finish("NO_CHANGE", EXIT_OK)
    run.intent()

    def recheck():
        try:
            now_end = read_campaign(api, cid)["end_date"]
        except Exception as exc:  # noqa: BLE001
            raise RecheckAbort(f"không đọc lại được trước khi gửi lại ({exc})") from exc
        if now_end == new:
            return True
        if now_end == cur["end_date"]:
            return False
        raise RecheckAbort("hạn live khác cả trước lẫn đích — có thay đổi từ chỗ khác")

    try:
        res = mutate_one(api, "campaigns", op, validate_only=False, recheck=recheck)
    except RecheckAbort as exc:
        rec.update(applied=None, error=str(exc))
        return run.finish(UNKNOWN, EXIT_API)
    except ApiError as exc:
        rec["error"] = str(exc)
        try:
            now_end = read_campaign(api, cid)["end_date"]
        except Exception:  # noqa: BLE001
            rec["applied"] = None
            return run.finish(UNKNOWN, EXIT_API)
        if now_end == new:
            rec.update(applied=True, readback=new)
            return run.finish("APPLIED", EXIT_OK)
        if now_end == cur["end_date"] and exc.status is not None and 400 <= exc.status < 500 \
                and api.unsure_real_sends == 0:
            rec["applied"] = False
            return run.finish("API_ERROR", EXIT_API)
        rec["applied"] = None
        return run.finish(UNKNOWN, EXIT_API)
    rec["applied"] = True
    if res == ALREADY_APPLIED:
        rec["readback"] = new
        return run.finish(ALREADY_APPLIED, EXIT_OK)
    live = None
    try:
        for i in range(len(READBACK_WAITS) + 1):
            if i:
                api.sleep(READBACK_WAITS[i - 1])
                api.slept.append(READBACK_WAITS[i - 1])
            live = read_campaign(api, cid)["end_date"]
            if live == new:
                break
    except Exception as exc:  # noqa: BLE001
        rec["error"] = f"đọc lại sau khi ghi lỗi: {type(exc).__name__}: {exc}"
        return run.finish("READBACK_UNKNOWN", EXIT_READBACK)
    rec["readback"] = live
    if live != new:
        return run.finish("READBACK_MISMATCH", EXIT_READBACK)
    run.say(f"ĐÃ ĐỔI hạn camp → {new} (phục vụ tới hết ngày trước đó), đọc lại khớp.")
    return run.finish("APPLIED", EXIT_OK)


def main(argv=None):
    a = build_parser().parse_args(argv)
    if a.selftest:
        return selftest()
    code, _ = execute(a)
    return code


# ============================================================== SELFTEST
_ZZ_PROJECTS = {
    "ZZ": {"name": "Synthetic ZZ", "google_ads_customer_id": "1110000001",
           "google_ads_accounts": ["1110000001", "111-000-0002"],
           "play_package": "com.example.zz", "asc_app_id": "900000001"},
    "YY": {"name": "Synthetic YY direct", "google_ads_customer_id": "2220000001",
           "google_ads_accounts": ["2220000001"], "google_ads_direct_access": True,
           "play_package": "com.example.yy"},
}
_ZZ_CREDS = {"developer_token": "dev", "client_id": "cid", "client_secret": "sec",
             "refresh_token": "rt", "login_customer_id": "9990000000"}


def _camp(**kw):
    base = {"name": "ZZ_test", "status": "ENABLED", "bidding": "TARGET_CPA", "portfolio": "",
            "tcpa": 10_000 * MICROS, "app": "com.example.zz", "budget_res": "customers/1110000001/campaignBudgets/77",
            "budget": 1_000_000 * MICROS, "shared": False, "refs": 1, "goal": INSTALL_GOAL}
    base.update(kw)
    return base


class _FakeAds:
    """Google Ads giả: giữ trạng thái campaign, kịch bản lỗi theo loại request, ghi lại mọi lời gọi."""

    def __init__(self, camps, currency="XYZ"):
        self.camps, self.currency = camps, currency
        self.calls = []
        self.script = {"search": [], "validate": [], "real": []}
        self.drift = None  # hàm(camp) chạy sau ghi thật → giả lập đọc lại lệch
        self.created = {}  # campaign thử đã tạo theo tên (lời gọi nguyên tử googleAds:mutate)
        self.force_status = None  # giả lập đọc lại thấy trạng thái khác PAUSED
        self.ads = {}      # ad App: {ad_id: {campaign, status, review, headlines, descriptions}} (thay chữ)
        # SPEC v3 — cây đổi khung: ad group {id: {campaign, name, status}}, App ad {id: {campaign, ad_group, status,
        # headlines, descriptions, images, videos}}, criterion camp {cid: [{type, value, negative}]}, criterion ad group
        # {cid: [..]}, change_event giả, chi live {id thực thể: micros}
        self.ad_groups, self.tree_ads, self.criteria, self.ag_criteria = {}, {}, {}, {}
        self.change_events, self.spend = [], {}
        self.readback_drift = None   # hàm(fake) chạy sau lời gọi tạo thật → đọc lại lệch
        self._ids = {"camp": 7000, "budget": 7500, "ag": 8000, "ad": 9100, "crit": 6000}
        # tài khoản đăng nhập TRỰC TIẾP (không dưới MCC): lời gọi mang header login-customer-id → 403
        # USER_PERMISSION_DENIED như Google thật (đo 26/10/2026)
        self.direct_403 = set()

    def _ad_row(self, ad_id):
        d = self.ads[ad_id]
        camp = self.camps.get(d["campaign"]) or {}
        return {"customer": {"currencyCode": self.currency},
                "campaign": {"id": d["campaign"], "appCampaignSetting": {"appId": camp.get("app", "com.example.zz")}},
                "adGroup": {"id": "601"},
                "adGroupAd": {"status": d.get("status", "ENABLED"),
                              "policySummary": {"approvalStatus": "APPROVED", "reviewStatus": d.get("review", "REVIEWED")},
                              "ad": {"id": ad_id, "appAd": {"headlines": [{"text": t} for t in d["headlines"]],
                                                            "descriptions": [{"text": t} for t in d["descriptions"]]}}}}

    def _row(self, cid):
        c = self.camps[cid]
        camp = {"id": cid, "name": c["name"], "status": c["status"], "biddingStrategyType": c["bidding"],
                "appCampaignSetting": {"appId": c["app"], "biddingStrategyGoalType": c["goal"],
                                       "appStore": c.get("store", "GOOGLE_APP_STORE")},
                "campaignBudget": c["budget_res"], "resourceName": f"customers/1110000001/campaigns/{cid}",
                "advertisingChannelType": "MULTI_CHANNEL", "advertisingChannelSubType": c.get("sub", "APP_CAMPAIGN"),
                "selectiveOptimization": {"conversionActions": list(c.get("conv", []))}}
        if c.get("end"):
            camp["endDateTime"] = c["end"]
        if c["tcpa"]:
            camp["targetCpa"] = {"targetCpaMicros": str(c["tcpa"])}
        if c["portfolio"]:
            camp["biddingStrategy"] = c["portfolio"]
        bud = {"resourceName": c["budget_res"], "amountMicros": str(c["budget"]), "explicitlyShared": c["shared"]}
        if c["refs"] is not None:
            bud["referenceCount"] = str(c["refs"])
        return {"customer": {"currencyCode": self.currency}, "campaign": camp, "campaignBudget": bud}

    def _apply_batch(self, body):
        """Lời gọi nguyên tử tạo ngân sách + campaign: ghi campaign mới vào `self.created` theo tên."""
        camp = body["mutateOperations"][1]["campaignOperation"]["create"]
        bud = body["mutateOperations"][0]["campaignBudgetOperation"]["create"]
        self.created[camp["name"]] = {
            "id": "9001", "name": camp["name"], "status": camp["status"],
            "channel": camp["advertisingChannelType"], "sub": camp["advertisingChannelSubType"],
            "app": camp["appCampaignSetting"]["appId"], "net": camp.get("networkSettings") or {},
            "budget": int(bud["amountMicros"]), "body": body}

    def _name_row(self, name):
        c = self.created.get(name)
        if not c:
            return []
        camp = {"id": c["id"], "name": c["name"], "status": self.force_status or c["status"],
                "advertisingChannelType": c["channel"], "advertisingChannelSubType": c["sub"],
                "appCampaignSetting": {"appId": c["app"]}}
        if c["net"]:
            camp["networkSettings"] = c["net"]
        return [{"campaign": camp, "campaignBudget": {"amountMicros": str(c["budget"])}}]

    @staticmethod
    def _is_struct(body):
        return any(k in ("adGroupOperation", "campaignCriterionOperation", "adGroupAdOperation")
                   for op in (body or {}).get("mutateOperations") or [] for k in op)

    def _new(self, kind):
        self._ids[kind] += 1
        return str(self._ids[kind])

    def _struct_batch(self, body, commit):
        """GoogleAdsService.Mutate giả cho lệnh đổi khung: trùng tên → (400, lỗi); commit=False chỉ kiểm. Trả
        (status, payload)."""
        import copy as _copy
        snap = _copy.deepcopy((self.camps, self.ad_groups, self.tree_ads, self.criteria, self._ids, self.change_events))
        temp, resp = {}, []
        for item in body.get("mutateOperations") or []:
            (okey, op), = item.items()
            c = op["create"]
            if okey == "campaignBudgetOperation":
                rn = f"customers/1110000001/campaignBudgets/{self._new('budget')}"
                temp[c["resourceName"]] = (rn, int(c["amountMicros"]))
                resp.append({"campaignBudgetResult": {"resourceName": rn}})
            elif okey == "campaignOperation":
                if any(x["name"] == c["name"] and x["status"] != "REMOVED" for x in self.camps.values()):
                    (self.camps, self.ad_groups, self.tree_ads, self.criteria, self._ids, self.change_events) = snap
                    return 400, {"error": {"status": "INVALID_ARGUMENT", "message": "DUPLICATE_CAMPAIGN_NAME"}}
                cid = self._new("camp")
                bud_rn, amount = temp[c["campaignBudget"]]
                app = c["appCampaignSetting"]
                self.camps[cid] = {"name": c["name"], "status": c["status"],
                                   "bidding": "TARGET_CPA" if "targetCpa" in c else "MAXIMIZE_CONVERSIONS",
                                   "portfolio": "", "tcpa": int((c.get("targetCpa") or {}).get("targetCpaMicros", 0)),
                                   "app": app["appId"], "goal": app["biddingStrategyGoalType"],
                                   "store": app["appStore"], "sub": c["advertisingChannelSubType"],
                                   "conv": list((c.get("selectiveOptimization") or {}).get("conversionActions") or []),
                                   "budget_res": bud_rn, "budget": amount, "shared": False, "refs": 1,
                                   "end": c.get("endDateTime")}
                self.criteria[cid] = []
                temp[c["resourceName"]] = f"customers/1110000001/campaigns/{cid}"
                self.change_events.append({"type": "CAMPAIGN", "op": "CREATE"})
                resp.append({"campaignResult": {"resourceName": temp[c["resourceName"]]}})
            elif okey == "campaignCriterionOperation":
                cid = temp[c["campaign"]].rsplit("/", 1)[1]
                typ = "LOCATION" if "location" in c else "LANGUAGE"
                val = (c.get("location") or {}).get("geoTargetConstant") or \
                    (c.get("language") or {}).get("languageConstant")
                crit_id = self._new("crit")
                self.criteria[cid].append({"type": typ, "value": val, "negative": bool(c.get("negative")),
                                           "id": crit_id})
                resp.append({"campaignCriterionResult": {"resourceName":
                                                         f"customers/1110000001/campaignCriteria/{cid}~{crit_id}"}})
            elif okey == "adGroupOperation":
                parent = temp.get(c["campaign"], c["campaign"])
                cid = parent.rsplit("/", 1)[1]
                if any(g["campaign"] == cid and g["name"] == c["name"] for g in self.ad_groups.values()):
                    (self.camps, self.ad_groups, self.tree_ads, self.criteria, self._ids, self.change_events) = snap
                    return 400, {"error": {"status": "INVALID_ARGUMENT", "message": "DUPLICATE_ADGROUP_NAME"}}
                agid = self._new("ag")
                self.ad_groups[agid] = {"campaign": cid, "name": c["name"], "status": c["status"]}
                temp[c["resourceName"]] = f"customers/1110000001/adGroups/{agid}"
                self.change_events.append({"type": "AD_GROUP", "op": "CREATE"})
                resp.append({"adGroupResult": {"resourceName": temp[c["resourceName"]]}})
            elif okey == "adGroupAdOperation":
                agid = temp[c["adGroup"]].rsplit("/", 1)[1]
                app_ad = c["ad"]["appAd"]
                ad_id = self._new("ad")
                self.tree_ads[ad_id] = {"campaign": self.ad_groups[agid]["campaign"], "ad_group": agid,
                                        "status": c["status"],
                                        "headlines": [x["text"] for x in app_ad.get("headlines") or []],
                                        "descriptions": [x["text"] for x in app_ad.get("descriptions") or []],
                                        "images": [x["asset"] for x in app_ad.get("images") or []],
                                        "videos": [x["asset"] for x in app_ad.get("youtubeVideos") or []]}
                resp.append({"adGroupAdResult": {"resourceName": f"customers/1110000001/adGroupAds/{agid}~{ad_id}"}})
        if not commit:
            (self.camps, self.ad_groups, self.tree_ads, self.criteria, self._ids, self.change_events) = snap
            return 200, {}
        if self.readback_drift:
            self.readback_drift(self)
        return 200, {"mutateOperationResponses": resp}

    def _search(self, q):
        """Truy vấn đọc của selftest (cũ + cây đổi khung)."""
        def eq(field_):
            m = re.search(rf"(?<![\w.]){re.escape(field_)} = (\d+)", q)
            return m.group(1) if m else None
        live = "!= 'REMOVED'" in q
        if "FROM customer" in q:
            return [{"customer": {"currencyCode": self.currency}}]
        if "FROM change_event" in q:
            return [{"changeEvent": {"changeDateTime": e.get("at", "2026-11-05 02:00:00"),
                                     "changeResourceType": e["type"], "resourceChangeOperation": e["op"],
                                     "userEmail": e.get("user", "bot@example.invalid"),
                                     "clientType": e.get("client", "GOOGLE_ADS_API")}} for e in self.change_events]
        if "metrics.cost_micros" in q:
            ent = eq("campaign.id") or eq("ad_group.id")
            return [{"metrics": {"costMicros": str(self.spend[ent])}}] if ent in self.spend else []
        m_in = re.search(r"campaign\.id IN \(([^)]*)\)", q)
        if m_in:
            ids = [x.strip() for x in m_in.group(1).split(",")]
            return [self._row(x) for x in ids if x in self.camps]
        nm = re.search(r"campaign\.name = '([^']*)'", q)
        if nm:
            if nm.group(1) in self.created:
                return self._name_row(nm.group(1))
            return [self._row(c) for c, v in self.camps.items() if v["name"] == nm.group(1)
                    and not (live and v["status"] == "REMOVED")]
        am = re.search(r"ad_group_ad\.ad\.id = (\d+)", q)
        if am:
            return [self._ad_row(am.group(1))] if am.group(1) in self.ads else []
        cid, agid = eq("campaign.id"), eq("ad_group.id")
        if "FROM campaign_criterion" in q:
            return [{"campaign": {"id": cid}, "campaignCriterion": {
                "type": x["type"], "negative": x["negative"], "criterionId": x.get("id", "1"),
                "resourceName": f"customers/1110000001/campaignCriteria/{cid}~{x.get('id', '1')}",
                **({"location": {"geoTargetConstant": x["value"]}} if x["type"] == "LOCATION"
                   else {"language": {"languageConstant": x["value"]}})}} for x in self.criteria.get(cid, [])]
        if "FROM ad_group_criterion" in q:
            return [{"campaign": {"id": cid}, "adGroup": {"id": x.get("ad_group", "1")},
                     "adGroupCriterion": {"type": x["type"], "negative": False}} for x in self.ag_criteria.get(cid, [])]
        if "FROM ad_group_ad" in q:
            out = []
            for ad_id, d in sorted(self.tree_ads.items()):
                if (cid and d["campaign"] != cid) or (agid and d["ad_group"] != agid) or \
                        (live and d["status"] == "REMOVED"):
                    continue
                camp = self.camps.get(d["campaign"]) or {}
                out.append({"campaign": {"id": d["campaign"], "appCampaignSetting": {"appId": camp.get("app", "")}},
                            "adGroup": {"id": d["ad_group"]},
                            "adGroupAd": {"status": d["status"],
                                          "resourceName": f"customers/1110000001/adGroupAds/{d['ad_group']}~{ad_id}",
                                          "ad": {"id": ad_id, "appAd": {
                                              "headlines": [{"text": t} for t in d["headlines"]],
                                              "descriptions": [{"text": t} for t in d["descriptions"]],
                                              "images": [{"asset": t} for t in d["images"]],
                                              "youtubeVideos": [{"asset": t} for t in d["videos"]]}}}})
            return out
        if "FROM ad_group" in q:
            nmg = re.search(r"ad_group\.name = '([^']*)'", q)
            out = []
            for g_id, g in sorted(self.ad_groups.items()):
                if (cid and g["campaign"] != cid) or (agid and g_id != agid) or (nmg and g["name"] != nmg.group(1)) \
                        or (live and g["status"] == "REMOVED"):
                    continue
                camp = self.camps.get(g["campaign"]) or {}
                out.append({"campaign": {"id": g["campaign"], "name": camp.get("name", ""),
                                         "status": camp.get("status", ""),
                                         "appCampaignSetting": {"appId": camp.get("app", "")}},
                            "adGroup": {"id": g_id, "name": g["name"], "status": g["status"],
                                        "resourceName": f"customers/1110000001/adGroups/{g_id}"}})
            return out
        return [self._row(cid)] if cid in self.camps else []

    def _apply(self, url, body):
        if "googleAds:mutate" in url:
            if self._is_struct(body):
                return self._struct_batch(body, commit=True)
            return self._apply_batch(body)
        op = body["operations"][0]
        upd = op["update"]
        if url.endswith("/adGroups:mutate"):
            self.ad_groups[upd["resourceName"].rsplit("/", 1)[1]]["status"] = upd["status"]
            return
        if url.endswith("/adGroupAds:mutate"):
            self.tree_ads[upd["resourceName"].rsplit("~", 1)[1]]["status"] = upd["status"]
            return
        if url.endswith("/campaigns:mutate") and "endDateTime" in upd:
            self.camps[upd["resourceName"].rsplit("/", 1)[1]]["end"] = upd["endDateTime"]
            return
        if url.endswith("/ads:mutate"):
            d = self.ads[upd["resourceName"].rsplit("/", 1)[1]]
            key = op["updateMask"].split(".", 1)[1]
            d[key] = [x["text"] for x in upd["appAd"][key]]
            if self.drift:
                self.drift(d)
            return
        if "campaignBudgets" in url:
            for c in self.camps.values():
                if c["budget_res"] == upd["resourceName"]:
                    c["budget"] = int(upd["amountMicros"])
        else:
            c = self.camps[upd["resourceName"].rsplit("/", 1)[1]]
            if "targetCpa" in upd:
                c["tcpa"] = int(upd["targetCpa"]["targetCpaMicros"])
            if "status" in upd:
                c["status"] = upd["status"]
            if self.drift:
                self.drift(c)
        if "campaignBudgets" in url and self.drift:
            for c in self.camps.values():
                self.drift(c)

    def __call__(self, url, *, headers=None, json_body=None, data=None, timeout=60):
        if "oauth2" in url:
            return 200, '{"access_token": "tok"}', {}
        if "searchStream" in url:
            kind = "search"
        else:
            kind = "validate" if json_body.get("validateOnly") else "real"
        self.calls.append({"kind": kind, "url": url, "headers": dict(headers or {}), "body": json_body})
        m_acct = re.search(r"/customers/(\d+)", url)
        if m_acct and m_acct.group(1) in self.direct_403 and "login-customer-id" in (headers or {}):
            return 403, '{"error": {"code": 403, "status": "PERMISSION_DENIED", "details": [{"errors": ' \
                        '[{"errorCode": {"authorizationError": "USER_PERMISSION_DENIED"}}]}]}}', {}
        beh = self.script[kind].pop(0) if self.script[kind] else None
        if beh == "429":
            return 429, '{"error": {"status": "RESOURCE_EXHAUSTED"}}', {}
        if beh == "500":
            return 500, "backend error", {}
        if beh == "400":
            return 400, '{"error": {"status": "INVALID_ARGUMENT"}}', {}
        if beh == "timeout":
            raise TransportTimeout("giả lập quá giờ")
        if beh == "timeout_after_apply":
            self._apply(url, json_body)
            raise TransportTimeout("giả lập quá giờ sau khi Google đã nhận")
        if beh == "timeout_other":  # trong lúc mất kết nối, có người đổi tCPA ở chỗ khác
            for c in self.camps.values():
                c["tcpa"] += 123 * MICROS
            raise TransportTimeout("giả lập quá giờ")
        if beh == "html200":
            self._apply(url, json_body)
            return 200, "<html>proxy</html>", {}
        if beh == "boom":
            raise RuntimeError("lỗi lạ giả lập")
        if kind == "search":
            q = json_body["query"]
            if getattr(self, "fail_change_event", False) and "FROM change_event" in q:
                return 500, "backend error", {}
            if getattr(self, "fail_name_after_real", False) and "campaign.name =" in q and \
                    any(c["kind"] == "real" for c in self.calls):
                return 500, "backend error", {}
            return 200, json.dumps([{"results": self._search(q)}]), {"request-id": "rid-search"}
        if "googleAds:mutate" in url and self._is_struct(json_body):
            status, payload = self._struct_batch(json_body, commit=(kind == "real"))
            return status, json.dumps(payload), {"request-id": f"rid-{kind}"}
        if kind == "validate":
            return 200, "{}", {"request-id": "rid-validate"}
        if "googleAds:mutate" in url:
            self._apply_batch(json_body)
            return 200, json.dumps({"mutateOperationResponses": [{}, {"campaignResult": {
                "resourceName": "customers/1110000001/campaigns/9001"}}]}), {"request-id": "rid-real"}
        self._apply(url, json_body)
        return 200, json.dumps({"results": [{"resourceName": json_body["operations"][0]["update"]["resourceName"]}]}), \
            {"request-id": "rid-real"}

    def kinds(self):
        return [c["kind"] for c in self.calls]


class _FakeAuthz:
    """Khoá + sổ giả cho selftest (không bao giờ đọc khoá/sổ thật của máy). `runner` = máy giữ khoá sản phẩm."""

    def __init__(self, keys=None, lines=(), chain_ok=True, read_error=False, runner=True, terms=None, kpi=10000.0):
        self.keys, self.lines = dict(keys or {}), [dict(x) for x in lines]
        self.chain_ok, self.read_error = chain_ok, read_error
        self.runner, self.terms, self.kpi = runner, terms, kpi

    def load_key(self, name):
        return self.keys[name]

    def read_ledger(self, code):
        if self.read_error:
            raise OSError("không đọc được sổ (giả lập)")
        return [dict(x) for x in self.lines if str(x.get("product")) == code]

    def verify_chain(self, lines, key):
        return (True, None, "") if self.chain_ok else (False, 2, "hash lệch (giả lập)")

    def is_runner(self, code):
        return self.runner

    def control_terms(self, code, account, campaign_id, field, now):
        if self.terms is not None:
            return self.terms
        return {"ok": True, "why": "", "kpi": self.kpi if field == "target_cpa" else None}

    copy_reasons = ()        # bộ kiểm chữ giả: rỗng = qua; "boom" = lỗi đọc
    copy_calls = 0

    def copy_gate(self, code, account, campaign_id, field_type, before, after):
        self.copy_calls += 1
        if self.copy_reasons == "boom":
            raise RuntimeError("bộ kiểm chữ hỏng (giả lập)")
        return list(self.copy_reasons)

    # SPEC v3: ô của camp (trần Σ ngân sách ngày ô, cam kết test) — mặc định một ô rộng chỉ có camp đang ghi
    cells = None             # {campaign_id: dict cell_terms} — ca v3 đặt
    copy_v3_calls = ()

    def cell_terms(self, code, account, campaign_id, now):
        if self.cells is not None:
            if campaign_id not in self.cells:
                raise LookupError(f"camp {campaign_id} không có ô (giả lập)")
            return dict(self.cells[campaign_id])
        return {"cell": "M1|android|install", "month": "2026-11", "days_in_month": 30, "month_budget": 1e12,
                "kpi": self.kpi, "campaigns": [str(campaign_id)], "app_id": "com.example.zz", "end_after": None,
                "role": "core", "registered": False, "purpose": None}

    def ad_group_copy(self, code, account, campaign_id, k, lang, headlines, descriptions, terms):
        """Cổng chữ giả: "boom" = lỗi đọc; có thuật ngữ test → đòi ≥ 1 dòng chứa một thuật ngữ (đúng hoa / thường)."""
        self.copy_v3_calls = tuple(self.copy_v3_calls) + ((list(k), lang, terms),)
        if self.copy_reasons == "boom":
            raise RuntimeError("bộ kiểm chữ hỏng (giả lập)")
        why = list(self.copy_reasons)
        if terms and not any(t in line for t in terms for line in list(headlines) + list(descriptions)):
            why.append("K_COVERAGE: không dòng nào mang thuật ngữ test")
        return why


_ST_KEYS = {"permit": b"P" * 32, "approval": b"A" * 32, "ledger": b"L" * 32}
_ST_NOW = datetime(2026, 11, 5, 3, 0, tzinfo=timezone.utc)


def _st_ledger(aid, field, before, after, *, cid="501", account="1110000001", product="ZZ", extra=()):
    """Sổ giả của một action đã DUYỆT + INTENT (đúng khuôn action_entry: state = trạng thái SAU sự kiện)."""
    base = {"product": product, "customer_id": account, "campaign_id": cid, "field": field, "before": before,
            "after": after, "action_id": aid}
    lines = [dict(base, seq=1, event="PROPOSED", state="PENDING_APPROVAL", ts=_ST_OLD_TS),
             dict(base, seq=2, event="APPROVED", state="APPROVED"),
             dict(base, seq=3, event="INTENT", state="INTENT")]
    return lines + [dict(base, seq=4 + i, **x) for i, x in enumerate(extra)]


# Thời điểm dòng sổ máy đầu tiên của sổ giả (60 ngày trước _ST_NOW) — sổ "đã chạy lâu", phủ cửa sổ 28 ngày của
# BUDGET_CUM_CAP (money F4 vòng chốt: tháng sổ writer thiếu mà sổ máy không phủ → từ chối)
_ST_OLD_TS = (datetime(2026, 11, 5, 3, 0, tzinfo=timezone.utc) - timedelta(days=60)).isoformat()


def _st_manual(handle, *, after, before, field="status", at=_ST_NOW, key=_ST_KEYS["approval"], cid="501",
               account="1110000001", product="ZZ", seq=1, nonce=None):
    """(mã 6 số, dòng sổ MANUAL_ORDER confirm_issued) — đúng khuôn run.manual_confirm ghi."""
    from uac_autopilot import approvals as _appr
    nonce = nonce or hashlib.sha256(f"{handle}|{seq}|{at.isoformat()}".encode()).hexdigest()[:32]
    req = _appr.manual_write_request(product=product, customer_id=account, campaign_id=cid, field=field,
                                     after=after, expect_before=before, handle=handle)
    code6 = _appr.issue_manual_confirm(handle, req, key, now=at, nonce=nonce)
    line = {"seq": seq, "hash": f"h{seq:063d}", "event": "MANUAL_ORDER", "product": product, "customer_id": account,
            "campaign_id": cid, "field": field, "before": req.expect_before, "after": req.after,
            "actor": f"human:{handle}",
            "detail": {"stage": "confirm_issued", "handle": handle, "issued_minute": _appr.manual_issue_minute(at),
                       "nonce": nonce}}
    return code6, line


def _st_parsed_values(a):
    field, value = _fields_requested(a)[0]
    exp = _norm_expect(field, a.expect_before) if a.expect_before is not None else None
    return field, value, exp


def _st_permit(argv, key=_ST_KEYS["permit"]):
    return hmac.new(key, permit_message(build_parser().parse_args(argv)).encode("utf-8"), hashlib.sha256).hexdigest()


def _st_auto_auth(argv, now):
    """Lệnh --apply hợp lệ của selftest cũ → thêm uỷ quyền ĐÚNG (giấy phép + sổ đã duyệt, hoặc mã 6 số)."""
    if "--apply" not in argv:
        return argv, _FakeAuthz()
    try:
        a = build_parser().parse_args(argv)
        field, value, exp = _st_parsed_values(a)
    except Exception:  # noqa: BLE001 — lệnh hỏng: để writer tự từ chối
        return argv, _FakeAuthz(_ST_KEYS)
    if a.action_id and a.permit is None and a.account and exp is not None:
        lines = _st_ledger(a.action_id, field, exp, value, cid=str(a.campaign_id), account=_acct(a.account),
                           product=str(a.product or "").upper())
        return argv + ["--permit", _st_permit(argv)], _FakeAuthz(_ST_KEYS, lines)
    if a.manual_order and a.confirm_code is None and a.account and exp is not None:
        code6, line = _st_manual(a.manual_order, after=value, before=exp, field=field, at=now,
                                 cid=str(a.campaign_id), account=_acct(a.account), product=str(a.product or "").upper())
        return argv + ["--confirm-code", code6], _FakeAuthz(_ST_KEYS, [line])
    return argv, _FakeAuthz(_ST_KEYS)


def selftest():
    import tempfile
    tmp = Path(tempfile.mkdtemp(prefix="gads_update_selftest_"))
    results = []

    def run(argv, fake, env=None, log_dir=None, authz="auto", now=_ST_NOW, projects=None):
        if authz == "auto":
            argv, authz = _st_auto_auth(argv, now)
        a = build_parser().parse_args(argv)
        slept = []
        # mỗi lượt một sổ writer riêng (trừ khi ca truyền log_dir): giấy phép/mã chỉ dùng một lần THEO sổ writer
        code, rec = execute(a, transport=fake, sleep=slept.append, projects=projects or _ZZ_PROJECTS,
                            creds=dict(_ZZ_CREDS), out=io.StringIO(), err=io.StringIO(),
                            env=env or {}, now=now, log_dir=str(log_dir or tempfile.mkdtemp(dir=tmp)), authz=authz)
        return code, rec, slept

    def log_lines(d):
        p = Path(d) / "2026-11.jsonl"
        return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines()] if p.exists() else []

    base = ["--product", "ZZ", "--account", "1110000001", "--campaign-id", "501"]
    apply_ok = ["--apply", "--reason", "kiểm thử", "--action-id", "GA-ZZ-20261105-01"]

    def fake(**kw):
        return _FakeAds({"501": _camp(**kw)})

    def case(name):
        def deco(fn):
            try:
                fn()
                results.append((name, True, ""))
            except AssertionError as exc:
                results.append((name, False, str(exc)))
            except Exception as exc:  # noqa: BLE001
                results.append((name, False, f"{type(exc).__name__}: {exc}"))
            return fn
        return deco

    def refused(rec, code_):
        assert rec["outcome"] == "REFUSED" and rec["refusal"] == code_, (rec["outcome"], rec["refusal"], rec["error"])

    @case("01 chạy thử tCPA: validateOnly, không đổi trạng thái")
    def _():
        f = fake()
        code, rec, _ = run(base + ["--target-cpa", "11000"], f)
        assert code == 0 and rec["outcome"] == "DRY_RUN_OK", rec
        assert f.kinds() == ["search", "validate"], f.kinds()
        assert f.camps["501"]["tcpa"] == 10_000 * MICROS and rec["step_pct"] == 10.0

    @case("02 tài khoản qua MCC gửi login-customer-id")
    def _():
        f = fake()
        run(base + ["--target-cpa", "10000"], f)
        assert all(c["headers"].get("login-customer-id") == "9990000000" for c in f.calls)

    @case("03 tài khoản direct_access KHÔNG gửi login-customer-id")
    def _():
        f = _FakeAds({"601": _camp(app="com.example.yy", budget_res="customers/2220000001/campaignBudgets/1")})
        code, rec, _ = run(["--product", "YY", "--campaign-id", "601", "--target-cpa", "10000"], f)
        assert code == 0 and rec["account"] == "2220000001", rec
        assert f.calls and all("login-customer-id" not in c["headers"] for c in f.calls)

    @case("04 lệch tiền tệ → CURRENCY_MISMATCH")
    def _():
        f = fake()
        code, rec, _ = run(base + ["--target-cpa", "10000", "--currency", "ABC"], f)
        refused(rec, "CURRENCY_MISMATCH")
        assert code == 2 and "validate" not in f.kinds() and rec["currency"] == "XYZ"

    @case("05 app_id của sản phẩm khác → APP_NOT_IN_PRODUCT")
    def _():
        f = fake(app="com.example.yy")
        _, rec, _ = run(base + ["--target-cpa", "10000"], f)
        refused(rec, "APP_NOT_IN_PRODUCT")
        assert "validate" not in f.kinds()

    @case("06 tài khoản ngoài sản phẩm → từ chối trước khi gọi mạng")
    def _():
        f = fake()
        _, rec, _ = run(["--product", "ZZ", "--account", "2220000001", "--campaign-id", "501",
                         "--target-cpa", "10000"], f)
        refused(rec, "ACCOUNT_NOT_IN_PRODUCT")
        assert f.calls == []

    @case("07 campaign REMOVED → từ chối")
    def _():
        _, rec, _ = run(base + ["--status", "PAUSED"], fake(status="REMOVED"))
        refused(rec, "CAMPAIGN_REMOVED")

    @case("08 ngân sách dùng chung (khai chung hoặc nhiều campaign trỏ vào) → BUDGET_SHARED")
    def _():
        _, rec, _ = run(base + ["--daily-budget", "1100000"], fake(shared=True))
        refused(rec, "BUDGET_SHARED")
        _, rec, _ = run(base + ["--daily-budget", "1100000"], fake(refs=2))
        refused(rec, "BUDGET_SHARED")

    @case("09 tCPA khi không phải TARGET_CPA / dùng portfolio → từ chối")
    def _():
        _, rec, _ = run(base + ["--target-cpa", "10000"], fake(bidding="TARGET_ROAS", tcpa=0))
        refused(rec, "BIDDING_NOT_TCPA")
        _, rec, _ = run(base + ["--target-cpa", "10000"], fake(portfolio="customers/1/biddingStrategies/9"))
        refused(rec, "PORTFOLIO_BIDDING")

    @case("10 trần bước tCPA 20%: +20% qua, +20,1% và −21% từ chối")
    def _():
        code, rec, _ = run(base + ["--target-cpa", "12000"], fake())
        assert code == 0 and rec["step_pct"] == 20.0, rec
        _, rec, _ = run(base + ["--target-cpa", "12010"], fake())
        refused(rec, "STEP_CAP")
        _, rec, _ = run(base + ["--target-cpa", "7900"], fake())
        refused(rec, "STEP_CAP")

    @case("11 trần bước ngân sách 50%: +50% qua, +51% từ chối, −50% qua")
    def _():
        code, rec, _ = run(base + ["--daily-budget", "1500000"], fake())
        assert code == 0 and rec["step_pct"] == 50.0, rec
        _, rec, _ = run(base + ["--daily-budget", "1510000"], fake())
        refused(rec, "STEP_CAP")
        code, rec, _ = run(base + ["--daily-budget", "500000"], fake())
        assert code == 0 and rec["step_pct"] == -50.0, rec

    @case("12 độ lớn vô lý (lỗi micros) và giá trị ≤ 0 → từ chối")
    def _():
        _, rec, _ = run(base + ["--target-cpa", str(10_000 * MICROS)], fake())
        refused(rec, "MAGNITUDE")
        _, rec, _ = run(base + ["--daily-budget", "0.01"], fake())
        refused(rec, "MAGNITUDE")
        f = fake()
        _, rec, _ = run(base + ["--target-cpa", "0"], f)
        refused(rec, "VALUE_NONPOSITIVE")
        assert f.calls == []

    @case("13 đúng một trường mỗi lần (0 hoặc 2 trường → từ chối)")
    def _():
        _, rec, _ = run(base, fake())
        refused(rec, "ONE_FIELD")
        _, rec, _ = run(base + ["--target-cpa", "10000", "--status", "PAUSED"], fake())
        refused(rec, "ONE_FIELD")

    @case("14 --apply thiếu --reason / thiếu uỷ quyền / action-id sai sản phẩm → từ chối, không gọi mạng")
    def _():
        f = fake()
        _, rec, _ = run(base + ["--target-cpa", "10500", "--apply", "--action-id", "GA-ZZ-20261105-01"], f)
        refused(rec, "MISSING_REASON")
        _, rec, _ = run(base + ["--target-cpa", "10500", "--apply", "--reason", "x"], f)
        refused(rec, "MISSING_AUTHORIZATION")
        _, rec, _ = run(base + ["--target-cpa", "10500", "--apply", "--reason", "x",
                                "--action-id", "GA-YY-20261105-01"], f)
        refused(rec, "BAD_ACTION_ID")
        assert f.calls == []

    @case("15 --apply thiếu --product tường minh (chỉ có PROJECT_CODE) → từ chối")
    def _():
        _, rec, _ = run(["--account", "1110000001", "--campaign-id", "501", "--target-cpa", "10500", "--expect-before", "10000"] + apply_ok,
                        fake(), env={"PROJECT_CODE": "ZZ"})
        refused(rec, "MISSING_PRODUCT")
        code, rec, _ = run(["--account", "1110000001", "--campaign-id", "501", "--target-cpa", "10500"],
                           fake(), env={"PROJECT_CODE": "ZZ"})
        assert code == 0 and rec["outcome"] == "DRY_RUN_OK", rec

    @case("16 --apply đủ điều kiện: validate → ghi → đọc lại khớp")
    def _():
        f = fake()
        code, rec, _ = run(base + ["--target-cpa", "10500", "--expect-before", "10000"] + apply_ok, f)
        assert code == 0 and rec["outcome"] == "APPLIED" and rec["applied"], rec
        assert f.kinds() == ["search", "validate", "real", "search"], f.kinds()
        assert f.camps["501"]["tcpa"] == 10_500 * MICROS and rec["readback"] == 10500

    @case("17 429 / RESOURCE_EXHAUSTED rồi 5xx → chờ 5s, 30s rồi qua")
    def _():
        f = fake()
        f.script["validate"] = ["429", "500"]
        code, rec, slept = run(base + ["--target-cpa", "10000"], f)
        assert code == 0 and slept == [5, 30] and rec["attempt_retries"] == 2, (rec, slept)

    @case("18 lỗi tạm hết 3 lượt thử → API_ERROR sau 5/30/120s")
    def _():
        f = fake()
        f.script["search"] = ["500", "500", "500", "500"]
        code, rec, slept = run(base + ["--target-cpa", "10000"], f)
        assert code == 4 and rec["outcome"] == "API_ERROR" and slept == [5, 30, 120], (rec, slept)

    @case("19 400 không thử lại; validateOnly bị từ chối thì KHÔNG ghi thật")
    def _():
        f = fake()
        f.script["validate"] = ["400"]
        code, rec, slept = run(base + ["--target-cpa", "10500", "--expect-before", "10000"] + apply_ok, f)
        assert code == 4 and rec["outcome"] == "VALIDATE_FAILED" and slept == [], (rec, slept)
        assert "real" not in f.kinds() and f.camps["501"]["tcpa"] == 10_000 * MICROS

    @case("20 quá giờ sau khi Google đã nhận → đọc lại → ALREADY_APPLIED, không gửi lần hai")
    def _():
        f = fake()
        f.script["real"] = ["timeout_after_apply"]
        code, rec, slept = run(base + ["--daily-budget", "1200000", "--expect-before", "1000000"] + apply_ok, f)
        assert code == 0 and rec["outcome"] == "ALREADY_APPLIED", rec
        assert f.kinds().count("real") == 1 and slept == [5], (f.kinds(), slept)

    @case("21 quá giờ mà Google CHƯA nhận → gửi lại sau 5s rồi đọc lại khớp")
    def _():
        f = fake()
        f.script["real"] = ["timeout"]
        code, rec, _ = run(base + ["--daily-budget", "1200000", "--expect-before", "1000000"] + apply_ok, f)
        assert code == 0 and rec["outcome"] == "APPLIED" and f.kinds().count("real") == 2, (rec, f.kinds())

    @case("22 đọc lại lệch → READBACK_MISMATCH (chờ 10s, 60s), không ghi sửa")
    def _():
        f = fake()
        f.drift = lambda c: c.update(tcpa=c["tcpa"] - 7 * MICROS)
        code, rec, slept = run(base + ["--target-cpa", "10500", "--expect-before", "10000"] + apply_ok, f)
        assert code == 3 and rec["outcome"] == "READBACK_MISMATCH", rec
        assert slept == [10, 60] and f.kinds().count("real") == 1, (slept, f.kinds())

    @case("23 so-và-đặt: --expect-before lệch live → CAS_MISMATCH; khớp thì qua")
    def _():
        _, rec, _ = run(base + ["--target-cpa", "10500", "--expect-before", "9999"], fake())
        refused(rec, "CAS_MISMATCH")
        code, rec, _ = run(base + ["--target-cpa", "10500", "--expect-before", "10000"], fake())
        assert code == 0, rec
        _, rec, _ = run(base + ["--status", "ENABLED", "--expect-before", "PAUSED"], fake())
        refused(rec, "CAS_MISMATCH")

    @case("24 --apply khi live đã bằng đích → NO_CHANGE, không gửi lệnh ghi")
    def _():
        f = fake()
        code, rec, _ = run(base + ["--status", "ENABLED", "--apply", "--reason", "x",
                                   "--manual-order", "TesterA", "--expect-before", "ENABLED"], f)
        assert code == 0 and rec["outcome"] == "NO_CHANGE" and "real" not in f.kinds(), rec

    @case("25 bật/tắt camp bằng --manual-order: ghi + đọc lại")
    def _():
        f = fake()
        code, rec, _ = run(base + ["--status", "PAUSED", "--apply", "--reason", "x", "--manual-order", "TesterA",
                                   "--expect-before", "ENABLED"], f)
        assert code == 0 and rec["outcome"] == "APPLIED" and f.camps["501"]["status"] == "PAUSED", rec
        op = f.calls[2]["body"]["operations"][0]
        assert op["updateMask"] == "status", op

    @case("26 sản phẩm lạ / chưa khai → PRODUCT_UNKNOWN; nhiều tài khoản mà thiếu --account → ACCOUNT_AMBIGUOUS")
    def _():
        _, rec, _ = run(["--product", "QQ", "--campaign-id", "501", "--target-cpa", "10000"], fake())
        refused(rec, "PRODUCT_UNKNOWN")
        _, rec, _ = run(["--product", "ZZ", "--campaign-id", "501", "--target-cpa", "10000"], fake())
        refused(rec, "ACCOUNT_AMBIGUOUS")

    @case("27 --json in đúng một object; sổ ghi thêm đủ trường, có dòng INTENT khi ghi thật")
    def _():
        argv, az = _st_auto_auth(base + ["--target-cpa", "10500", "--expect-before", "10000", "--json"] + apply_ok,
                                 _ST_NOW)
        a = build_parser().parse_args(argv)
        o = io.StringIO()
        execute(a, transport=fake(), sleep=lambda s: None, projects=_ZZ_PROJECTS, creds=dict(_ZZ_CREDS),
                out=o, err=io.StringIO(), env={}, now=datetime(2026, 11, 5, tzinfo=timezone.utc),
                log_dir=str(tmp / "j"), authz=az)
        obj = json.loads(o.getvalue())
        assert obj["outcome"] == "APPLIED", obj
        lines = [json.loads(x) for x in (tmp / "j" / "2026-11.jsonl").read_text(encoding="utf-8").splitlines()]
        assert [x["event"] for x in lines] == ["INTENT", "RESULT"], lines
        need = {"ts", "product", "account", "campaign_id", "field", "before", "after", "step_pct", "validate",
                "applied", "readback", "reason", "actor", "action_id", "manual_order", "outcome"}
        assert need <= set(lines[-1]), need - set(lines[-1])

    @case("28 hằng số trần cứng đúng giá trị Q6")
    def _():
        assert (MAX_BUDGET_STEP, MAX_TCPA_STEP, MAGNITUDE_MAX_RATIO, MAGNITUDE_MIN_RATIO) == (0.5, 0.2, 50.0, 0.02)
        assert BACKOFF_SECONDS == (5, 30, 120) and MAX_TCPA_KPI_RATIO == 1.2

    @case("29 từ chối ở bước kiểm offline vẫn ghi sổ (MISSING_REASON → sổ sản phẩm; PRODUCT_UNKNOWN → sổ chung)")
    def _():
        d = tmp / "c29"
        _, rec, _ = run(base + ["--target-cpa", "10500", "--apply", "--action-id", "GA-ZZ-20261105-01"], fake(),
                        log_dir=d)
        refused(rec, "MISSING_REASON")
        _, rec, _ = run(base + ["--target-cpa", "10", "--status", "PAUSED"], fake(), log_dir=d)
        refused(rec, "ONE_FIELD")
        assert [x["refusal"] for x in log_lines(d)] == ["MISSING_REASON", "ONE_FIELD"], log_lines(d)
        _, rec, _ = run(["--product", "QQ", "--campaign-id", "501", "--target-cpa", "10000"], fake(), log_dir=d)
        refused(rec, "PRODUCT_UNKNOWN")
        shared = log_lines(d / "_unscoped")
        assert len(shared) == 1 and shared[0]["product_requested"] == "QQ", shared

    @case("30 CLI không còn cờ đổi chỗ ghi sổ (--log-dir bị argparse từ chối)")
    def _():
        import contextlib
        with contextlib.redirect_stderr(io.StringIO()):
            try:
                build_parser().parse_args(base + ["--target-cpa", "1", "--log-dir", str(tmp)])
            except SystemExit:
                return
        raise AssertionError("--log-dir vẫn được nhận")

    @case("31 ghi thật hết lượt: Google áp ở lượt cuối → APPLIED; không áp + toàn quá giờ → UNKNOWN")
    def _():
        f = fake()
        f.script["real"] = ["timeout", "timeout", "timeout", "timeout_after_apply"]
        code, rec, slept = run(base + ["--daily-budget", "1200000", "--expect-before", "1000000"] + apply_ok, f)
        assert code == 0 and rec["outcome"] == "APPLIED" and rec["applied"] is True, rec
        assert f.kinds().count("real") == 4 and slept == [5, 30, 120], (f.kinds(), slept)
        f = fake()
        f.script["real"] = ["timeout"] * 4
        code, rec, _ = run(base + ["--daily-budget", "1200000", "--expect-before", "1000000"] + apply_ok, f)
        assert code == 4 and rec["outcome"] == UNKNOWN and rec["applied"] is None, rec

    @case("31b ghi thật toàn 429 (RESOURCE_EXHAUSTED) + live không đổi → API_ERROR (chưa áp), KHÔNG UNKNOWN; "
          "429 lẫn quá giờ → vẫn UNKNOWN")
    def _():
        f = fake()
        f.script["real"] = ["429"] * 4
        code, rec, slept = run(base + ["--daily-budget", "1200000", "--expect-before", "1000000"] + apply_ok, f)
        assert code == 4 and rec["outcome"] == "API_ERROR" and rec["applied"] is False, rec
        assert f.kinds().count("real") == 4 and slept == [5, 30, 120] and f.camps["501"]["budget"] == 1_000_000 * MICROS
        f = fake()
        f.script["real"] = ["429", "timeout", "429", "429"]
        code, rec, _ = run(base + ["--daily-budget", "1200000", "--expect-before", "1000000"] + apply_ok, f)
        assert code == 4 and rec["outcome"] == UNKNOWN and rec["applied"] is None, rec

    @case("32 quá giờ rồi KHÔNG đọc lại được → dừng, không gửi lần hai (UNKNOWN)")
    def _():
        f = fake()
        f.script["real"] = ["timeout"]
        f.script["search"] = ["ok", "500", "500", "500", "500", "500", "500", "500", "500"]
        code, rec, _ = run(base + ["--target-cpa", "10500", "--expect-before", "10000"] + apply_ok, f)
        assert code == 4 and rec["outcome"] == UNKNOWN and rec["applied"] is None, rec
        assert f.kinds().count("real") == 1, f.kinds()

    @case("33 quá giờ rồi live bị đổi từ chỗ khác → dừng, không ghi đè (UNKNOWN)")
    def _():
        f = fake()
        f.script["real"] = ["timeout_other"]
        code, rec, _ = run(base + ["--target-cpa", "10500", "--expect-before", "10000"] + apply_ok, f)
        assert code == 4 and rec["outcome"] == UNKNOWN and f.kinds().count("real") == 1, (rec, f.kinds())
        assert f.camps["501"]["tcpa"] == 10_123 * MICROS

    @case("34 đầu vào hỏng (id '²', nan, inf, --expect-before abc) → từ chối, có sổ, không gọi mạng")
    def _():
        d = tmp / "c34"
        f = fake()
        for argv, code_ in [
            (["--product", "ZZ", "--account", "1110000001", "--campaign-id", "²", "--target-cpa", "10000"],
             "BAD_CAMPAIGN_ID"),
            (base + ["--target-cpa", "nan"], "BAD_VALUE"),
            (base + ["--daily-budget", "inf"], "BAD_VALUE"),
            (base + ["--target-cpa", "10000", "--expect-before", "abc"], "BAD_EXPECT_BEFORE"),
        ]:
            code, rec, _ = run(argv, f, log_dir=d)
            assert code == 2, rec
            refused(rec, code_)
        assert f.calls == [] and len(log_lines(d)) == 4

    @case("35 200 không phải JSON khi ghi thật → đọc live: đã đạt → APPLIED; lỗi lạ → CRASH có sổ")
    def _():
        f = fake()
        f.script["real"] = ["html200"]
        code, rec, _ = run(base + ["--target-cpa", "10500", "--expect-before", "10000"] + apply_ok, f)
        assert code == 0 and rec["outcome"] == "APPLIED" and rec["applied"] is True, rec
        d = tmp / "c35"
        f = fake()
        f.script["validate"] = ["boom"]
        code, rec, _ = run(base + ["--target-cpa", "10500"], f, log_dir=d)
        assert code == 4 and rec["outcome"] == "CRASH" and "RuntimeError" in rec["error"], rec
        assert [x["outcome"] for x in log_lines(d)] == ["CRASH"]

    @case("36 lỗi lạ SAU dòng INTENT → UNKNOWN_NEEDS_RECONCILE, applied=None")
    def _():
        f = fake()
        f.script["real"] = ["boom"]
        code, rec, _ = run(base + ["--target-cpa", "10500", "--expect-before", "10000"] + apply_ok, f)
        assert code == 4 and rec["outcome"] == UNKNOWN and rec["applied"] is None, rec

    @case("37 400 dứt khoát khi ghi thật → API_ERROR, applied=False, live không đổi")
    def _():
        f = fake()
        f.script["real"] = ["400"]
        code, rec, _ = run(base + ["--target-cpa", "10500", "--expect-before", "10000"] + apply_ok, f)
        assert code == 4 and rec["outcome"] == "API_ERROR" and rec["applied"] is False, rec
        assert f.camps["501"]["tcpa"] == 10_000 * MICROS

    @case("38 tCPA ở camp mục tiêu không phải install → GOAL_NOT_INSTALL; ngân sách camp đó vẫn đổi được")
    def _():
        _, rec, _ = run(base + ["--target-cpa", "10500"],
                        fake(goal="OPTIMIZE_IN_APP_CONVERSIONS_TARGET_CONVERSION_COST"))
        refused(rec, "GOAL_NOT_INSTALL")
        code, rec, _ = run(base + ["--daily-budget", "1100000"],
                           fake(goal="OPTIMIZE_IN_APP_CONVERSIONS_TARGET_CONVERSION_COST"))
        assert code == 0 and rec["outcome"] == "DRY_RUN_OK", rec

    @case("39 trần 1,2 × KPI: 10800 qua, 10900 từ chối; --kpi với ngân sách → từ chối")
    def _():
        code, rec, _ = run(base + ["--target-cpa", "10800", "--kpi", "9000"], fake())
        assert code == 0, rec
        _, rec, _ = run(base + ["--target-cpa", "10900", "--kpi", "9000"], fake())
        refused(rec, "TCPA_OVER_KPI_CAP")
        _, rec, _ = run(base + ["--daily-budget", "1100000", "--kpi", "9000"], fake())
        refused(rec, "KPI_NOT_APPLICABLE")

    @case("40 không đọc được referenceCount → BUDGET_REFCOUNT_UNKNOWN")
    def _():
        _, rec, _ = run(base + ["--daily-budget", "1100000"], fake(refs=None))
        refused(rec, "BUDGET_REFCOUNT_UNKNOWN")

    @case("41 ghi xong mà đọc lại lỗi → READBACK_UNKNOWN (mã 3), applied=True")
    def _():
        f = fake()
        f.script["search"] = ["ok"] + ["500"] * 4
        code, rec, _ = run(base + ["--target-cpa", "10500", "--expect-before", "10000"] + apply_ok, f)
        assert code == 3 and rec["outcome"] == "READBACK_UNKNOWN" and rec["applied"] is True, rec

    @case("42 thiếu tên người dùng hệ thống → actor vẫn có, không văng lỗi")
    def _():
        orig = getpass.getuser
        getpass.getuser = lambda: (_ for _ in ()).throw(OSError("no user"))
        try:
            assert _default_actor().startswith("unknown@")
        finally:
            getpass.getuser = orig

    # ---------------------------------------------------------- P0b: uỷ quyền ghi thật
    aid = "GA-ZZ-20261105-01"
    t_args = base + ["--target-cpa", "10500", "--expect-before", "10000", "--apply", "--reason", "kiểm thử",
                     "--action-id", aid]
    t_ledger = _st_ledger(aid, "target_cpa", 10000.0, 10500.0)
    m_args = base + ["--status", "PAUSED", "--expect-before", "ENABLED", "--apply", "--reason", "x",
                     "--manual-order", "TesterA"]

    def no_real(code, rec, f, code_):
        refused(rec, code_)
        assert code == EXIT_REFUSED and "real" not in f.kinds(), (code, f.kinds())
        assert f.camps["501"]["tcpa"] == 10_000 * MICROS and f.camps["501"]["status"] == "ENABLED"

    def with_permit(argv, permit_argv=None):
        return argv + ["--permit", _st_permit(permit_argv or argv)]

    def mcode(handle="TesterA", at=_ST_NOW, key=_ST_KEYS["approval"], after="PAUSED", before="ENABLED", seq=1):
        """(mã, dòng phát mã) của lệnh tay trên camp 501."""
        return _st_manual(handle, after=after, before=before, at=at, key=key, seq=seq)

    def maz(*issued, **kw):
        """Nguồn uỷ quyền giả có các dòng phát mã."""
        return _FakeAuthz(kw.pop("keys", _ST_KEYS), [ln for _, ln in issued] + list(kw.pop("extra", ())), **kw)

    @case("43 --apply --action-id thiếu --permit → MISSING_PERMIT, 0 lệnh ghi, có dòng sổ writer")
    def _():
        d = tmp / "c43"
        f = fake()
        code, rec, _ = run(t_args, f, authz=_FakeAuthz(_ST_KEYS, t_ledger), log_dir=d)
        no_real(code, rec, f, "MISSING_PERMIT")
        assert [x["refusal"] for x in log_lines(d)] == ["MISSING_PERMIT"], log_lines(d)

    @case("44 giấy phép sai (hex lạ / không phải hex / khoá khác) → BAD_PERMIT")
    def _():
        for p in ("ab" * 32, "không-phải-hex", _st_permit(t_args, key=b"X" * 32)):
            f = fake()
            code, rec, _ = run(t_args + ["--permit", p], f, authz=_FakeAuthz(_ST_KEYS, t_ledger))
            no_real(code, rec, f, "BAD_PERMIT")

    @case("45 giấy phép ký cho giá trị / camp / expect_before / action khác → BAD_PERMIT")
    def _():
        others = [base + ["--target-cpa", "10600", "--expect-before", "10000"],
                  ["--product", "ZZ", "--account", "1110000001", "--campaign-id", "502", "--target-cpa", "10500",
                   "--expect-before", "10000"],
                  base + ["--target-cpa", "10500", "--expect-before", "9900"],
                  base + ["--target-cpa", "10500", "--expect-before", "10000", "--action-id", "GA-ZZ-20261105-02"]]
        for other in others:
            f = fake()
            code, rec, _ = run(with_permit(t_args, other), f, authz=_FakeAuthz(_ST_KEYS, t_ledger))
            no_real(code, rec, f, "BAD_PERMIT")

    @case("46 không nạp được khoá giấy phép → NO_PERMIT_KEY; thiếu --account → MISSING_ACCOUNT")
    def _():
        f = fake()
        keys = {k: v for k, v in _ST_KEYS.items() if k != "permit"}
        code, rec, _ = run(with_permit(t_args), f, authz=_FakeAuthz(keys, t_ledger))
        no_real(code, rec, f, "NO_PERMIT_KEY")
        f = fake()
        code, rec, _ = run(with_permit(t_args), f, authz={"read_ledger": lambda c: t_ledger,
                                                          "is_runner": lambda c: True})
        no_real(code, rec, f, "NO_PERMIT_KEY")
        f = _FakeAds({"601": _camp(app="com.example.yy", budget_res="customers/2220000001/campaignBudgets/1")})
        argv = ["--product", "YY", "--campaign-id", "601", "--target-cpa", "10500", "--expect-before", "10000",
                "--apply", "--reason", "x", "--action-id", "GA-YY-20261105-01", "--permit", "ab" * 32]
        code, rec, _ = run(argv, f, authz=_FakeAuthz(_ST_KEYS))
        refused(rec, "MISSING_ACCOUNT")
        assert "real" not in f.kinds()

    @case("47 sổ không qua kiểm chuỗi / đọc sổ lỗi / thiếu khoá sổ → LEDGER_UNVERIFIED")
    def _():
        keys = {k: v for k, v in _ST_KEYS.items() if k != "ledger"}
        for az in (_FakeAuthz(_ST_KEYS, t_ledger, chain_ok=False), _FakeAuthz(_ST_KEYS, t_ledger, read_error=True),
                   _FakeAuthz(keys, t_ledger)):
            f = fake()
            code, rec, _ = run(with_permit(t_args), f, authz=az)
            no_real(code, rec, f, "LEDGER_UNVERIFIED")

    @case("48 action chưa có dòng APPROVED / không có trên sổ → NOT_APPROVED_IN_LEDGER")
    def _():
        for lines in ([t_ledger[0], t_ledger[2]], [], _st_ledger("GA-ZZ-20261105-09", "target_cpa", 10000.0, 10500.0)):
            f = fake()
            code, rec, _ = run(with_permit(t_args), f, authz=_FakeAuthz(_ST_KEYS, lines))
            no_real(code, rec, f, "NOT_APPROVED_IN_LEDGER")

    @case("49 có APPROVED nhưng chưa có INTENT sau đó (hoặc INTENT trước lần duyệt cuối) → NOT_APPROVED_IN_LEDGER")
    def _():
        reapproved = t_ledger + [dict(t_ledger[1], seq=4)]
        for lines in (t_ledger[:2], reapproved):
            f = fake()
            code, rec, _ = run(with_permit(t_args), f, authz=_FakeAuthz(_ST_KEYS, lines))
            no_real(code, rec, f, "NOT_APPROVED_IN_LEDGER")

    @case("50 đã có dòng kết thúc (EXECUTED / ABORTED / VETOED…) → NOT_APPROVED_IN_LEDGER, không ghi lại")
    def _():
        for ev in ("EXECUTED", "ABORTED", "VETOED", "UNKNOWN", "SUPERSEDED"):
            f = fake()
            lines = _st_ledger(aid, "target_cpa", 10000.0, 10500.0, extra=[{"event": ev, "state": ev}])
            code, rec, _ = run(with_permit(t_args), f, authz=_FakeAuthz(_ST_KEYS, lines))
            no_real(code, rec, f, "NOT_APPROVED_IN_LEDGER")

    @case("51 dòng sổ lệch lệnh (after / camp / trước / tài khoản / trường) → LEDGER_MISMATCH")
    def _():
        for kw in ({"after": 10800.0}, {"campaign_id": "502"}, {"before": 9000.0}, {"customer_id": "1110000002"},
                   {"field": "daily_budget"}):
            lines = [dict(x, **kw) if x["event"] == "APPROVED" else x for x in t_ledger]
            f = fake()
            code, rec, _ = run(with_permit(t_args), f, authz=_FakeAuthz(_ST_KEYS, lines))
            no_real(code, rec, f, "LEDGER_MISMATCH")
        lines = [dict(x, after=10800.0) if x["event"] == "INTENT" else x for x in t_ledger]
        f = fake()
        code, rec, _ = run(with_permit(t_args), f, authz=_FakeAuthz(_ST_KEYS, lines))
        no_real(code, rec, f, "LEDGER_MISMATCH")
        # lệch dưới dung sai tiền (< 0,01) vẫn khớp
        lines = [dict(x, after=10500.004) for x in t_ledger]
        code, rec, _ = run(with_permit(t_args), fake(), authz=_FakeAuthz(_ST_KEYS, lines))
        assert code == 0 and rec["outcome"] == "APPLIED", rec

    @case("52 KILL đang hiệu lực (phạm vi sản phẩm hoặc ALL) → KILLED")
    def _():
        for scope in ("ZZ", "ALL"):
            lines = t_ledger + [{"seq": 9, "event": "KILL", "product": "ZZ", "note": "DUNG",
                                 "detail": {"scope": scope}}]
            f = fake()
            code, rec, _ = run(with_permit(t_args), f, authz=_FakeAuthz(_ST_KEYS, lines))
            no_real(code, rec, f, "KILLED")

    @case("53 KILL rồi RESUME → được ghi")
    def _():
        lines = t_ledger + [{"seq": 9, "event": "KILL", "product": "ZZ", "detail": {"scope": "ALL"}},
                            {"seq": 10, "event": "RESUME", "product": "ZZ", "detail": {"scope": "ZZ"}}]
        f = fake()
        code, rec, _ = run(with_permit(t_args), f, authz=_FakeAuthz(_ST_KEYS, lines))
        assert code == 0 and rec["outcome"] == "APPLIED" and f.kinds().count("real") == 1, rec

    @case("54 đường đúng (giấy phép + sổ đã duyệt + INTENT) → ghi ĐÚNG MỘT lần, đọc lại khớp")
    def _():
        f = fake()
        code, rec, _ = run(with_permit(t_args), f, authz=_FakeAuthz(_ST_KEYS, t_ledger))
        assert code == 0 and rec["outcome"] == "APPLIED" and rec["authorization"] == "permit", rec
        assert f.kinds() == ["search", "validate", "real", "search"], f.kinds()
        assert f.camps["501"]["tcpa"] == 10_500 * MICROS

    @case("55 lệnh tay thiếu mã → MISSING_CONFIRM_CODE; runner thiếu khoá xác nhận → NO_APPROVAL_KEY")
    def _():
        f = fake()
        code, rec, _ = run(m_args, f, authz=_FakeAuthz(_ST_KEYS))
        no_real(code, rec, f, "MISSING_CONFIRM_CODE")
        f = fake()
        keys = {k: v for k, v in _ST_KEYS.items() if k != "approval"}
        iss = mcode()
        code, rec, _ = run(m_args + ["--confirm-code", iss[0]], f, authz=maz(iss, keys=keys))
        no_real(code, rec, f, "NO_APPROVAL_KEY")

    @case("56 lệnh tay mã sai / của người khác / cho giá trị khác / không đủ 6 số → BAD_CONFIRM_CODE")
    def _():
        good = mcode()
        wrong = f"{(int(good[0]) + 1) % 1_000_000:06d}"
        other_h, other_v = mcode(handle="TesterB", seq=2), mcode(after="ENABLED", before="PAUSED", seq=3)
        for c6 in (wrong, other_h[0], other_v[0], "12345", "abcdef"):
            f = fake()
            code, rec, _ = run(m_args + ["--confirm-code", c6], f, authz=maz(good, other_h, other_v))
            no_real(code, rec, f, "BAD_CONFIRM_CODE")
        # mã đúng của TesterA nhưng người chạy khai TesterB
        f = fake()
        argv = [x if x != "TesterA" else "TesterB" for x in m_args] + ["--confirm-code", good[0]]
        code, rec, _ = run(argv, f, authz=maz(good, other_h))
        no_real(code, rec, f, "BAD_CONFIRM_CODE")

    @case("57 lệnh tay mã quá 30 phút (31 phút) → BAD_CONFIRM_CODE; 29 phút vẫn hợp lệ")
    def _():
        from datetime import timedelta as _td
        f = fake()
        iss = mcode(at=_ST_NOW - _td(minutes=31))
        code, rec, _ = run(m_args + ["--confirm-code", iss[0]], f, authz=maz(iss))
        no_real(code, rec, f, "BAD_CONFIRM_CODE")
        f = fake()
        iss = mcode(at=_ST_NOW - _td(minutes=29))
        code, rec, _ = run(m_args + ["--confirm-code", iss[0]], f, authz=maz(iss))
        assert code == 0 and rec["outcome"] == "APPLIED", rec

    @case("58 lệnh tay mã đúng → ghi một lần; mã không lọt vào sổ writer")
    def _():
        d = tmp / "c58"
        f = fake()
        iss = mcode()
        c6 = iss[0]
        code, rec, _ = run(m_args + ["--confirm-code", c6], f, authz=maz(iss), log_dir=d)
        assert code == 0 and rec["outcome"] == "APPLIED" and rec["authorization"] == "manual_confirm", rec
        assert f.kinds().count("real") == 1 and f.camps["501"]["status"] == "PAUSED"
        raw = (d / "2026-11.jsonl").read_text(encoding="utf-8")
        assert c6 not in raw, "mã xác nhận lọt vào sổ writer"

    @case("59 --apply thiếu --expect-before (cả hai đường) → MISSING_EXPECT_BEFORE, không gọi mạng")
    def _():
        for argv in ([x for x in t_args if x not in ("--expect-before", "10000")],
                     [x for x in m_args if x not in ("--expect-before", "ENABLED")] + ["--confirm-code", "123456"]):
            f = fake()
            code, rec, _ = run(argv, f, authz=_FakeAuthz(_ST_KEYS, t_ledger))
            refused(rec, "MISSING_EXPECT_BEFORE")
            assert code == EXIT_REFUSED and f.calls == [], f.kinds()

    @case("60 chạy thử KHÔNG cần giấy phép/sổ (nguồn uỷ quyền không bị chạm)")
    def _():
        class Boom:
            def __getattr__(self, name):
                raise AssertionError(f"chạy thử chạm nguồn uỷ quyền: {name}")
        code, rec, _ = run(base + ["--target-cpa", "10500"], fake(), authz=Boom())
        assert code == 0 and rec["outcome"] == "DRY_RUN_OK", rec

    @case("61 permit_message chuẩn tắc: micros + HOA, tài khoản bỏ gạch; CLI không có cờ tiêm khoá/sổ")
    def _():
        m1 = json.loads(permit_message(build_parser().parse_args(
            ["--product", "zz", "--account", "111-000-0001", "--campaign-id", "501", "--target-cpa", "10500",
             "--expect-before", "10,000", "--action-id", aid])))
        assert m1 == {"product": "ZZ", "customer_id": "1110000001", "campaign_id": "501", "field": "target_cpa",
                      "after": 10_500 * MICROS, "expect_before": 10_000 * MICROS, "action_id": aid}, m1
        p1 = permit_message(build_parser().parse_args(t_args))
        p2 = permit_message(build_parser().parse_args(
            [x if x != "10500" else "10500.0" for x in t_args]))
        assert p1 == p2 and " " not in p1
        dests = {x.dest for x in build_parser()._actions}
        assert not ({"authz", "keys", "ledger", "log_dir", "skip_auth", "no_permit"} & dests), dests

    @case("62 mã do `run.py manual-confirm` phát (gốc giả, hộp thư giả) → writer nhận bằng khoá của máy giữ khoá; "
          "31 phút / người khác → từ chối, 0 lệnh ghi")
    def _():
        import re as _re
        import registry
        from datetime import timedelta as _td
        from uac_autopilot import fakes as F
        from uac_autopilot import run as R
        from uac_autopilot import config as C
        with F.no_network(), F.fake_root(tmp / "c62", control_mode="SHADOW"):
            # money F4 (vòng chốt): sổ máy phải phủ cửa sổ 28 ngày khi sổ writer thiếu tháng — runner đã chạy từ 40 ngày
            # trước (một dòng RUN_START cũ trên chuỗi HMAC thật của gốc giả)
            s_old = R.open_session(F.FAKE_CODE, now=_ST_NOW - _td(days=40), is_runner=True, host="FAKE-RUNNER",
                                   user="uacrunner", worktree=(True, "a" * 40))
            R.append_lines(s_old, [{"event": "RUN_START", "actor": "system", "detail": {}}])
            sess = R.open_session(F.FAKE_CODE, now=_ST_NOW, is_runner=True, host="FAKE-RUNNER", user="uacrunner",
                                  worktree=(True, "a" * 40))
            box = F.FakeMailbox()
            R.manual_confirm(sess, campaign_id="502", field="daily_budget", after="270", expect_before="250",
                             by="ZzLead1", mailbox=box)
            body = box.sent[0]["msg"].get_body(preferencelist=("plain",)).get_content()
            code6 = _re.search(r"Mã xác nhận[^:]*:\s*(\d{6})", body).group(1)

            def w(c6, at, handle="ZzLead1", runner=True):
                client = F.FakeGoogleAdsClient.from_specs(F.default_campaign_specs(), clock=lambda: at)
                argv = ["--product", F.FAKE_CODE, "--account", F.FAKE_ACCOUNT, "--campaign-id", "502",
                        "--daily-budget", "270", "--expect-before", "250", "--apply", "--reason", "lệnh tay thử",
                        "--manual-order", handle, "--confirm-code", c6]
                orig = C.holds_claim
                if runner:  # gốc giả không có sổ khoá: giả lập máy GIỮ khoá (GG, ZZ) (D3 — nguồn thật _RunnerAuthz)
                    C.holds_claim = lambda code, **kw: True
                try:
                    code, rec = execute(build_parser().parse_args(argv), transport=client.transport,
                                        sleep=client.sleep, projects=registry._load("projects.json")["projects"],
                                        creds=client.creds, env={}, now=at, out=io.StringIO(), err=io.StringIO())
                finally:
                    C.holds_claim = orig
                return code, rec, client

            # máy không giữ khoá (GG, ZZ) (gốc giả không có sổ khoá → holds_claim thật = False) → NOT_CLAIM_HOLDER dù
            # có đủ khoá HMAC trên máy — kể cả lệnh tay
            code, rec, cl = w(code6, _ST_NOW + _td(minutes=5), runner=False)
            assert rec["refusal"] == "NOT_CLAIM_HOLDER" and not cl.real_writes(), rec
            code, rec, cl = w(code6, _ST_NOW + _td(minutes=5))
            assert code == 0 and rec["outcome"] == "APPLIED" and len(cl.real_writes()) == 1, rec
            assert abs(cl.value("502", "daily_budget") - 270.0) < 1e-6
            for at, handle in ((_ST_NOW + _td(minutes=31), "ZzLead1"), (_ST_NOW + _td(minutes=5), "ZzLead2")):
                code, rec, cl = w(code6, at, handle)
                assert rec["refusal"] == "BAD_CONFIRM_CODE" and not cl.real_writes(), rec
            # dùng lại cùng mã (trong hạn) → CONFIRM_USED
            code, rec, cl = w(code6, _ST_NOW + _td(minutes=6))
            assert rec["refusal"] == "CONFIRM_USED" and not cl.real_writes(), rec

    # ---------------------------------------------------------- vá sau rà soát P0b (F1–F9)
    class _RealMarked:
        """Client đánh dấu REAL_GOOGLE như client thật của executor — nhưng transport là bản giả (không mạng)."""
        REAL_GOOGLE = True

        def __init__(self, fk):
            self.fk = fk

        def transport(self, url, **kw):
            return self.fk(url, **kw)

    @case("63 F1 gốc repo bị đổi (CLAUDE_PROJECT_DIR) + transport Google thật → ROOT_REDIRECTED trước mọi đọc/ghi; "
          "transport thật chặn mutate ghi thật; hằng số khớp approvals")
    def _():
        from uac_autopilot import approvals as _appr
        from uac_autopilot import fakes as F
        assert CONFIRM_WINDOW_MINUTES == _appr.MANUAL_CONFIRM_MINUTES
        assert not root_redirected(), "selftest phải chạy ở gốc thật (không có CLAUDE_PROJECT_DIR lạ)"
        ts_ = _ST_NOW.isoformat(timespec="seconds")
        want_log = log_file(None, ts_)          # sổ chung của gốc thật (chỉ tính đường dẫn, không ghi dòng nào)
        with F.no_network(), F.fake_root(tmp / "c63", control_mode="SHADOW"):
            assert root_redirected()
            assert _writer_root_log(ts_) == want_log, (_writer_root_log(ts_), want_log)
            f = fake()
            d = tmp / "c63log"
            argv, az = _st_auto_auth(t_args, _ST_NOW)
            for authz_ in (None, az):
                a = build_parser().parse_args(argv)
                code, rec = execute(a, transport=_RealMarked(f).transport, sleep=lambda s: None,
                                    projects=_ZZ_PROJECTS, creds=dict(_ZZ_CREDS), out=io.StringIO(),
                                    err=io.StringIO(), env={}, now=_ST_NOW, log_dir=str(d), authz=authz_)
                refused(rec, "ROOT_REDIRECTED")
                assert code == EXIT_REFUSED and f.calls == [], f.kinds()
            assert [x["refusal"] for x in log_lines(d / "_unscoped")] == ["ROOT_REDIRECTED"] * 2
            try:
                requests_transport("https://googleads.example.invalid/v0/customers/1/campaigns:mutate",
                                   json_body={"operations": [{}], "validateOnly": False})
            except Refused as exc:
                assert exc.code == "ROOT_REDIRECTED", exc.code
            else:
                raise AssertionError("requests_transport gửi mutate ghi thật khi gốc bị đổi")
        # gốc thật + client giả (không đánh dấu) vẫn chạy bình thường
        code, rec, _ = run(with_permit(t_args), fake(), authz=_FakeAuthz(_ST_KEYS, t_ledger))
        assert code == 0 and rec["outcome"] == "APPLIED", rec

    @case("64 F4 không giữ khoá sản phẩm (có khoá HMAC vẫn vậy) → NOT_CLAIM_HOLDER, 0 lệnh ghi; cả hai đường; "
          "nguồn mới holds_claim thắng is_runner cũ")
    def _():
        f = fake()
        code, rec, _ = run(with_permit(t_args), f, authz=_FakeAuthz(_ST_KEYS, t_ledger, runner=False))
        no_real(code, rec, f, "NOT_CLAIM_HOLDER")
        iss = mcode()
        f = fake()
        code, rec, _ = run(m_args + ["--confirm-code", iss[0]], f, authz=maz(iss, runner=False))
        no_real(code, rec, f, "NOT_CLAIM_HOLDER")
        f = fake()
        code, rec, _ = run(with_permit(t_args), f, authz={k: getattr(_FakeAuthz(_ST_KEYS, t_ledger), k) for k in
                                                          ("load_key", "read_ledger", "verify_chain",
                                                           "control_terms")})
        no_real(code, rec, f, "NOT_CLAIM_HOLDER")
        # nguồn có cả holds_claim (mới) lẫn is_runner (cũ): holds_claim quyết — is_runner=True không vượt được
        az = _FakeAuthz(_ST_KEYS, t_ledger)
        f = fake()
        code, rec, _ = run(with_permit(t_args), f, authz={**{k: getattr(az, k) for k in
                                                             ("load_key", "read_ledger", "verify_chain",
                                                              "control_terms")},
                                                          "is_runner": lambda c: True, "holds_claim": lambda c: False})
        no_real(code, rec, f, "NOT_CLAIM_HOLDER")
        assert "install --yes" in str(rec.get("error") or rec.get("message") or rec), rec

    @case("65 F2 mã chưa từng được phát (không có dòng MANUAL_ORDER) / dòng phát của lệnh khác → BAD_CONFIRM_CODE; "
          "chỉ đúng phút phát được nhận (không quét 31 phút)")
    def _():
        from datetime import timedelta as _td
        from uac_autopilot import approvals as _appr
        iss = mcode()
        f = fake()
        code, rec, _ = run(m_args + ["--confirm-code", iss[0]], f, authz=_FakeAuthz(_ST_KEYS))
        no_real(code, rec, f, "BAD_CONFIRM_CODE")
        other = dict(iss[1], campaign_id="502")
        f = fake()
        code, rec, _ = run(m_args + ["--confirm-code", iss[0]], f, authz=_FakeAuthz(_ST_KEYS, [other]))
        no_real(code, rec, f, "BAD_CONFIRM_CODE")
        # mã của phút khác (cùng nonce) không khớp dòng phát → chỉ một mã hợp lệ cho mỗi lần phát
        req = _appr.manual_write_request(product="ZZ", customer_id="1110000001", campaign_id="501", field="status",
                                         after="PAUSED", expect_before="ENABLED", handle="TesterA")
        shifted = _appr.issue_manual_confirm("TesterA", req, _ST_KEYS["approval"], now=_ST_NOW - _td(minutes=3),
                                             nonce=iss[1]["detail"]["nonce"])
        if shifted != iss[0]:
            f = fake()
            code, rec, _ = run(m_args + ["--confirm-code", shifted], f, authz=maz(iss))
            no_real(code, rec, f, "BAD_CONFIRM_CODE")
        # mã của 30 phút trước đó (cùng nonce) không cái nào được nhận — mỗi lần phát đúng một mã
        det = iss[1]["detail"]
        others = {_appr.issue_manual_confirm("TesterA", req, _ST_KEYS["approval"], now=_ST_NOW - _td(minutes=k),
                                             nonce=det["nonce"]) for k in range(1, 31)} - {iss[0]}
        assert not any(_appr.verify_manual_confirm(c, "TesterA", req, _ST_KEYS["approval"], now=_ST_NOW,
                                                   issued_minute=det["issued_minute"], nonce=det["nonce"])
                       for c in others)
        assert _appr.verify_manual_confirm(iss[0], "TesterA", req, _ST_KEYS["approval"], now=_ST_NOW,
                                           issued_minute=det["issued_minute"], nonce=det["nonce"])

    @case("66 F2 mã dùng một lần: lượt thứ hai (kể cả khi camp đã về giá trị cũ) → CONFIRM_USED")
    def _():
        d = tmp / "c66"
        iss = mcode()
        f = fake()
        code, rec, _ = run(m_args + ["--confirm-code", iss[0]], f, authz=maz(iss), log_dir=d)
        assert code == 0 and rec["outcome"] == "APPLIED" and rec.get("confirm_ref") == iss[1]["hash"], rec
        f = fake()   # người khác bật lại camp trên giao diện → live lại ENABLED
        code, rec, _ = run(m_args + ["--confirm-code", iss[0]], f, authz=maz(iss), log_dir=d)
        no_real(code, rec, f, "CONFIRM_USED")

    @case("67 F2 sai mã 5 lần / 30 phút của cùng người → CONFIRM_LOCKED, kể cả mã đúng; người khác không bị khoá")
    def _():
        from datetime import timedelta as _td
        d = tmp / "c67"
        iss = mcode()
        wrong = f"{(int(iss[0]) + 1) % 1_000_000:06d}"
        for i in range(MAX_CONFIRM_FAILURES):
            f = fake()
            code, rec, _ = run(m_args + ["--confirm-code", wrong], f, authz=maz(iss), log_dir=d,
                               now=_ST_NOW + _td(seconds=i))
            no_real(code, rec, f, "BAD_CONFIRM_CODE")
        f = fake()
        code, rec, _ = run(m_args + ["--confirm-code", iss[0]], f, authz=maz(iss), log_dir=d,
                           now=_ST_NOW + _td(minutes=1))
        no_real(code, rec, f, "CONFIRM_LOCKED")
        other = mcode(handle="TesterB", seq=2)
        f = fake()
        argv = [x if x != "TesterA" else "TesterB" for x in m_args] + ["--confirm-code", other[0]]
        code, rec, _ = run(argv, f, authz=maz(iss, other), log_dir=d, now=_ST_NOW + _td(minutes=1))
        assert code == 0 and rec["outcome"] == "APPLIED", rec

    @case("68 F3 control file: camp ngoài danh sách / đòn bẩy không cho phép → NOT_IN_CONTROL; tCPA lệnh tay "
          "không --kpi vẫn bị trần 1,2 × KPI của control; control đọc lỗi → CONTROL_UNREADABLE")
    def _():
        tm = base + ["--target-cpa", "11900", "--expect-before", "10000", "--apply", "--reason", "x",
                     "--manual-order", "TesterA"]
        iss = _st_manual("TesterA", field="target_cpa", after=11900.0, before=10000.0)
        f = fake()
        code, rec, _ = run(tm + ["--confirm-code", iss[0]], f, authz=maz(iss, kpi=5000.0))
        no_real(code, rec, f, "TCPA_OVER_KPI_CAP")
        f = fake()
        code, rec, _ = run(tm + ["--confirm-code", iss[0]], f, authz=maz(iss, kpi=10000.0))
        assert code == 0 and rec["outcome"] == "APPLIED", rec
        for terms, code_ in (({"ok": False, "why": "camp không có trong control", "kpi": None}, "NOT_IN_CONTROL"),
                             ({"ok": True, "why": "", "kpi": None}, "NOT_IN_CONTROL")):
            iss2 = _st_manual("TesterA", field="target_cpa", after=11900.0, before=10000.0, seq=2)
            f = fake()
            code, rec, _ = run(tm + ["--confirm-code", iss2[0]], f, authz=maz(iss2, terms=terms))
            no_real(code, rec, f, code_)
        f = fake()
        code, rec, _ = run(with_permit(t_args), f, authz=_FakeAuthz(_ST_KEYS, t_ledger, terms={
            "ok": False, "why": "camp ngoài danh sách", "kpi": None}))
        no_real(code, rec, f, "NOT_IN_CONTROL")
        f = fake()
        az = {k: getattr(_FakeAuthz(_ST_KEYS, t_ledger), k) for k in ("load_key", "read_ledger", "verify_chain",
                                                                      "is_runner")}
        code, rec, _ = run(with_permit(t_args), f, authz=az)
        no_real(code, rec, f, "CONTROL_UNREADABLE")

    @case("69 F3 control_write_terms (config) trên control giả: camp ngoài danh sách / sai tài khoản / đòn bẩy cấm / "
          "thiếu KPI tháng → không ok; đúng → KPI tháng của ô")
    def _():
        from uac_autopilot import config as C
        from uac_autopilot import fakes as F
        from uac_autopilot import types as T
        with F.fake_root(tmp / "c69", control_mode="SHADOW"):
            ctl = C.load_control(F.FAKE_CODE)
            month = C.control_month(ctl, _ST_NOW)
            ok = C.control_write_terms(ctl, customer_id=F.FAKE_ACCOUNT, campaign_id="501", field="target_cpa",
                                       month=month)
            assert ok["ok"] and ok["kpi"] and ok["kpi"] > 0, ok
            assert not C.control_write_terms(ctl, customer_id=F.FAKE_ACCOUNT, campaign_id="509",
                                             field="daily_budget", month=month)["ok"]
            assert not C.control_write_terms(ctl, customer_id="9999999999", campaign_id="501",
                                             field="daily_budget", month=month)["ok"]
            assert not C.control_write_terms(ctl, customer_id=F.FAKE_ACCOUNT, campaign_id="501",
                                             field="target_cpa", month="1999-01")["ok"]
            camp = ctl.campaigns["501"]
            camp.allowed_levers = [T.Field.DAILY_BUDGET]
            assert not C.control_write_terms(ctl, customer_id=F.FAKE_ACCOUNT, campaign_id="501", field="status",
                                             month=month)["ok"]

    @case("70 F5/F6 dừng sản phẩm: lệnh tay dưới KILL → KILLED; action ở UNKNOWN / READBACK_MISMATCH chưa RESUME "
          "(dòng KILL tự động chưa kịp ghi) → KILLED; RESUME sau đó → được ghi")
    def _():
        iss = mcode()
        f = fake()
        kill = {"seq": 9, "event": "KILL", "product": "ZZ", "note": "DUNG", "detail": {"scope": "ZZ"}}
        code, rec, _ = run(m_args + ["--confirm-code", iss[0]], f, authz=maz(iss, extra=[kill]))
        no_real(code, rec, f, "KILLED")
        for st in ("UNKNOWN", "READBACK_MISMATCH"):
            bad = {"seq": 8, "event": st, "state": st, "product": "ZZ", "action_id": "GA-ZZ-20261104-01"}
            f = fake()
            code, rec, _ = run(with_permit(t_args), f, authz=_FakeAuthz(_ST_KEYS, [bad] + t_ledger))
            no_real(code, rec, f, "KILLED")
            f = fake()
            code, rec, _ = run(m_args + ["--confirm-code", iss[0]], f, authz=maz(iss, extra=[bad]))
            no_real(code, rec, f, "KILLED")
        resume = {"seq": 10, "event": "RESUME", "product": "ZZ", "detail": {"scope": "ZZ"}}
        bad = {"seq": 8, "event": "UNKNOWN", "state": "UNKNOWN", "product": "ZZ", "action_id": "GA-ZZ-20261104-01"}
        f = fake()
        code, rec, _ = run(with_permit(t_args), f, authz=_FakeAuthz(_ST_KEYS, [bad] + t_ledger + [resume]))
        assert code == 0 and rec["outcome"] == "APPLIED", rec

    @case("71 F7 giấy phép dùng một lần: chạy lại cùng argv + permit khi INTENT còn treo → PERMIT_USED")
    def _():
        d = tmp / "c71"
        f = fake(status="ENABLED")
        sargs = base + ["--status", "PAUSED", "--expect-before", "ENABLED", "--apply", "--reason", "x",
                        "--action-id", aid]
        led = _st_ledger(aid, "status", "ENABLED", "PAUSED")
        code, rec, _ = run(with_permit(sargs), f, authz=_FakeAuthz(_ST_KEYS, led), log_dir=d)
        assert code == 0 and rec["outcome"] == "APPLIED", rec
        f = fake(status="ENABLED")   # camp được bật lại trên giao diện
        code, rec, _ = run(with_permit(sargs), f, authz=_FakeAuthz(_ST_KEYS, led), log_dir=d)
        refused(rec, "PERMIT_USED")
        assert "real" not in f.kinds() and f.camps["501"]["status"] == "ENABLED", f.kinds()

    @case("72 F9 chữ số Unicode / xuống dòng trong mã, action-id → từ chối sạch (không CRASH)")
    def _():
        iss = mcode()
        for c6 in ("١٢٣٤٥٦", "１２３４５６", "۱۲۳۴۵۶"):
            f = fake()
            code, rec, _ = run(m_args + ["--confirm-code", c6], f, authz=maz(iss))
            no_real(code, rec, f, "BAD_CONFIRM_CODE")
        f = fake()
        code, rec, _ = run(base + ["--target-cpa", "10500", "--expect-before", "10000", "--apply", "--reason", "x",
                                   "--action-id", "GA-ZZ-٢٠٢٦١١٠٥-01"], f)
        refused(rec, "BAD_ACTION_ID")

    cbase = ["--product", "ZZ", "--account", "1110000001", "--create-test-campaign",
             "--app-id", "com.example.zz", "--name", "probe", "--daily-budget", "50000"]
    capply = ["--apply", "--reason", "kiểm thử", "--manual-order", "LuongTD"]

    def cfake(currency="VND"):
        return _FakeAds({}, currency=currency)

    def real_calls(f):
        return [c for c in f.calls if c["kind"] == "real"]

    @case("73 tạo thử: chạy thử chỉ validateOnly, chưa tạo gì")
    def _():
        f = cfake()
        code, rec, _ = run(cbase, f)
        assert code == 0 and rec["outcome"] == "DRY_RUN_OK" and rec["mode"] == "create_dry_run", rec
        assert f.kinds() == ["search", "search", "validate"] and not f.created, f.kinds()
        body = f.calls[-1]["body"]
        assert body["validateOnly"] is True and "mutateOperations" in body
        camp = body["mutateOperations"][1]["campaignOperation"]["create"]
        assert camp["status"] == "PAUSED" and camp["name"] == "[TEST] probe", camp
        assert rec["campaign_name"] == "[TEST] probe" and rec["budget_micros"] == 50_000 * MICROS

    @case("74 tạo thật: campaign luôn PAUSED, đọc lại khớp, sổ ghi INTENT + RESULT")
    def _():
        f, d = cfake(), tmp / "c44"
        code, rec, _ = run(cbase + capply, f, log_dir=d)
        assert code == 0 and rec["outcome"] == "APPLIED" and rec["applied"] is True, rec
        assert len(real_calls(f)) == 1 and rec["campaign_id"] == "9001", f.kinds()
        assert f.created["[TEST] probe"]["status"] == "PAUSED" and rec["readback"]["status"] == "PAUSED"
        assert [x["event"] for x in log_lines(d)] == ["INTENT", "RESULT"], log_lines(d)

    @case("75 --youtube-only gửi cài đặt mạng chỉ YouTube; không có cờ thì không gửi")
    def _():
        f = cfake()
        run(cbase + ["--youtube-only"] + capply, f)
        camp = real_calls(f)[0]["body"]["mutateOperations"][1]["campaignOperation"]["create"]
        assert camp["networkSettings"] == {"targetGoogleSearch": False, "targetSearchNetwork": False,
                                           "targetContentNetwork": False, "targetYoutube": True}, camp
        f = cfake()
        run(cbase + capply, f)
        assert "networkSettings" not in real_calls(f)[0]["body"]["mutateOperations"][1]["campaignOperation"]["create"]

    @case("76 từ chối trước khi ghi: action-id · thiếu manual-order · vượt trần · tiền tệ lạ · app lạ · tên xấu · cờ thừa")
    def _():
        for argv, code_ in (
                (cbase + ["--apply", "--reason", "x", "--action-id", "GA-ZZ-20261106-01"], "CREATE_MANUAL_ONLY"),
                (cbase + ["--apply", "--reason", "x"], "MISSING_AUTHORIZATION"),
                (["--product", "ZZ", "--account", "1110000001", "--create-test-campaign",
                  "--app-id", "com.example.zz", "--name", "probe", "--daily-budget", "100001"], "TEST_BUDGET_CAP"),
                (["--product", "ZZ", "--account", "1110000001", "--create-test-campaign",
                  "--app-id", "com.example.yy", "--name", "probe", "--daily-budget", "10"], "APP_NOT_IN_PRODUCT"),
                (["--product", "ZZ", "--account", "1110000001", "--create-test-campaign",
                  "--app-id", "com.example.zz", "--name", "a'b", "--daily-budget", "10"], "BAD_NAME"),
                (cbase + ["--campaign-id", "501"], "CREATE_FLAGS"),
                (cbase + ["--status", "ENABLED"], "CREATE_FLAGS"),
                (["--product", "ZZ", "--account", "1110000001", "--create-test-campaign",
                  "--app-id", "com.example.zz", "--name", "probe"], "BAD_BUDGET")):
            f = cfake()
            _, rec, _ = run(argv, f)
            refused(rec, code_)
            assert not real_calls(f) and "validate" not in f.kinds(), (code_, f.kinds())
        f = cfake(currency="XYZ")
        _, rec, _ = run(cbase + capply, f)
        refused(rec, "CURRENCY_NOT_ALLOWED")
        assert not real_calls(f) and "validate" not in f.kinds()

    @case("77 trùng tên → CAMPAIGN_EXISTS, không tạo bản sao")
    def _():
        f = cfake()
        run(cbase + capply, f)
        _, rec, _ = run(cbase + capply, f)
        refused(rec, "CAMPAIGN_EXISTS")
        assert len(real_calls(f)) == 1

    @case("78 đọc lại thấy trạng thái khác PAUSED → READBACK_MISMATCH (mã 3), KHÔNG ghi sửa")
    def _():
        f = cfake()
        f.force_status = "ENABLED"
        code, rec, _ = run(cbase + capply, f)
        assert code == 3 and rec["outcome"] == "READBACK_MISMATCH", rec
        assert len(real_calls(f)) == 1

    @case("79 quá giờ sau khi Google đã tạo → đọc lại thấy → ALREADY_APPLIED, chỉ MỘT lần gửi thật")
    def _():
        f = cfake()
        f.script["real"] = ["timeout_after_apply"]
        code, rec, _ = run(cbase + capply, f)
        assert code == 0 and rec["outcome"] == "ALREADY_APPLIED" and rec["applied"] is True, rec
        assert len(real_calls(f)) == 1, f.kinds()

    @case("80 Google từ chối khi kiểm hợp lệ → VALIDATE_FAILED, không gửi thật")
    def _():
        f = cfake()
        f.script["validate"] = ["400"]
        code, rec, _ = run(cbase + capply, f)
        assert code == 4 and rec["outcome"] == "VALIDATE_FAILED" and not real_calls(f) and not f.created, rec

    @case("81 lỗi 400 dứt khoát khi tạo thật → API_ERROR, applied=False, không có campaign")
    def _():
        f = cfake()
        f.script["real"] = ["400"]
        code, rec, _ = run(cbase + capply, f)
        assert code == 4 and rec["outcome"] == "API_ERROR" and rec["applied"] is False and not f.created, rec

    @case("82 tạo thật trên máy không giữ khoá sản phẩm (có khoá HMAC vẫn vậy) → NOT_CLAIM_HOLDER, 0 lệnh ghi; chạy "
          "thử vẫn được")
    def _():
        f = cfake()
        code, rec, _ = run(cbase + capply, f, authz=_FakeAuthz(_ST_KEYS, runner=False))
        refused(rec, "NOT_CLAIM_HOLDER")
        assert code == EXIT_REFUSED and not real_calls(f) and not f.created, (code, f.kinds())
        f = cfake()
        code, rec, _ = run(cbase, f, authz=_FakeAuthz(_ST_KEYS, runner=False))
        assert code == 0 and rec["outcome"] == "DRY_RUN_OK", rec

    @case("83 tạo thật khi sản phẩm đang DỪNG theo sổ máy → KILLED; KILL rồi RESUME → được tạo")
    def _():
        kill = {"seq": 9, "event": "KILL", "product": "ZZ", "note": "DUNG", "detail": {"scope": "ZZ"}}
        f = cfake()
        code, rec, _ = run(cbase + capply, f, authz=_FakeAuthz(_ST_KEYS, [kill]))
        refused(rec, "KILLED")
        assert not real_calls(f) and not f.created, f.kinds()
        resume = {"seq": 10, "event": "RESUME", "product": "ZZ", "detail": {"scope": "ZZ"}}
        f = cfake()
        code, rec, _ = run(cbase + capply, f, authz=_FakeAuthz(_ST_KEYS, [kill, resume]))
        assert code == 0 and rec["outcome"] == "APPLIED" and rec["authorization"] == "manual_runner", rec

    @case("84 tạo thật khi sổ máy hỏng chuỗi / đọc sổ lỗi / thiếu khoá sổ / thiếu hàm uỷ quyền → từ chối, 0 lệnh ghi")
    def _():
        for az, code_ in ((_FakeAuthz(_ST_KEYS, chain_ok=False), "LEDGER_UNVERIFIED"),
                          (_FakeAuthz(_ST_KEYS, read_error=True), "LEDGER_UNVERIFIED"),
                          (_FakeAuthz({"permit": b"P" * 32}), "LEDGER_UNVERIFIED"),
                          ({k: getattr(_FakeAuthz(_ST_KEYS), k) for k in ("load_key", "read_ledger", "verify_chain")},
                           "NOT_CLAIM_HOLDER")):
            f = cfake()
            _, rec, _ = run(cbase + capply, f, authz=az)
            refused(rec, code_)
            assert not real_calls(f) and not f.created, (code_, f.kinds())

    @case("85 tạo thật: nguồn uỷ quyền chỉ bị chạm khi --apply (chạy thử không đọc khoá/sổ)")
    def _():
        class Boom:
            def __getattr__(self, name):
                raise AssertionError(f"chạy thử không được chạm nguồn uỷ quyền ({name})")
        f = cfake()
        code, rec, _ = run(cbase, f, authz=Boom())
        assert code == 0 and rec["outcome"] == "DRY_RUN_OK", rec

    # ------------------------------------------------------------ thay chữ (--text-swap, 10/11/2026)
    H0 = ["Alpha one", "Beta two", "Gamma three", "Delta four", "Eps five"]
    D0 = ["Desc one", "Desc two", "Desc three", "Desc four", "Desc five"]

    def tfake(**kw):
        f = _FakeAds({"501": _camp()})
        f.ads["801"] = {"campaign": "501", "headlines": list(H0), "descriptions": list(D0), **kw}
        return f

    def tfile(before, after):
        p = Path(tempfile.mkdtemp(dir=tmp)) / "text.json"
        p.write_text(json.dumps({"before": before, "after": after}, ensure_ascii=False), encoding="utf-8")
        return str(p)

    def targv(before, after, *extra, ft="HEADLINE", ad="801"):
        return base + ["--text-swap", "--ad-id", ad, "--field-type", ft, "--text-file", tfile(before, after),
                       *extra]

    H1 = H0[:4] + ["Zeta new line"]
    taid = "GA-ZZ-20261105-07"
    tapply = ["--apply", "--reason", "TEXT_SWAP kiểm thử", "--action-id", taid]

    def tledger(before, after, *, aid=taid, rule="TEXT_SWAP", parent=None, ft="HEADLINE", extra_lines=()):
        b = {"ad_id": "801", "field_type": ft, "texts": list(before)}
        af = {"ad_id": "801", "field_type": ft, "texts": list(after)}
        base_ln = {"product": "ZZ", "customer_id": "1110000001", "campaign_id": "501", "field": TEXT_FIELD,
                   "before": b, "after": af, "action_id": aid, "rule_id": rule, "parent_id": parent}
        return list(extra_lines) + [dict(base_ln, seq=11, event="PROPOSED", state="PENDING_VETO"),
                                    dict(base_ln, seq=12, event="APPROVED", state="APPROVED"),
                                    dict(base_ln, seq=13, event="INTENT", state="INTENT")]

    def tauth(argv, lines, **kw):
        az = _FakeAuthz(_ST_KEYS, lines)
        for k, v in kw.items():
            setattr(az, k, v)
        return argv + ["--permit", _st_permit(argv)], az

    @case("86 thay chữ chạy thử: đọc ad, validateOnly đúng payload (ads:mutate, 5 dòng, mask appAd.headlines)")
    def _():
        f = tfake()
        az = _FakeAuthz()
        code, rec, _ = run(targv(H0, H1), f, authz=az)
        assert code == 0 and rec["outcome"] == "DRY_RUN_OK", rec
        v = [c for c in f.calls if c["kind"] == "validate"]
        assert len(v) == 1 and v[0]["url"].endswith("/ads:mutate"), f.kinds()
        op = v[0]["body"]["operations"][0]
        assert op["updateMask"] == "appAd.headlines" and \
            [x["text"] for x in op["update"]["appAd"]["headlines"]] == H1, op
        assert f.ads["801"]["headlines"] == H0 and az.copy_calls == 1 and rec["field"] == TEXT_FIELD

    @case("87 thay chữ: từ chối >1 dòng đổi / khác 5 dòng / trùng dòng / quá độ rộng (CJK tính 2) — 0 lệnh ghi")
    def _():
        wide = "字" * 16                     # len 16 ≤ 30 nhưng độ rộng 32 > 30
        for after, code_ in ((H0[:3] + ["X a", "Y b"], "TEXT_LINES_CHANGED"),
                             (H0 + ["Six six"], "TEXT_LIST_LEN"),
                             (H0[:4] + ["Alpha one"], "TEXT_DUPLICATE"),
                             (H0[:4] + [wide], "TEXT_TOO_WIDE")):
            f = tfake()
            _, rec, _ = run(targv(H0, after), f, authz=_FakeAuthz())
            refused(rec, code_)
            assert "validate" not in f.kinds() and "real" not in f.kinds(), (code_, f.kinds())
        assert len(wide) <= 30 and text_width(wide) == 32

    @case("88 thay chữ: so-và-đặt lệch / ad camp khác / ad đang duyệt / ad tạm dừng → từ chối")
    def _():
        for fk, code_ in ((tfake(headlines=H0[:4] + ["Someone edited"]), "TEXT_CAS_MISMATCH"),
                          (tfake(campaign="502"), "AD_CAMPAIGN_MISMATCH"),
                          (tfake(review="REVIEW_IN_PROGRESS"), "AD_IN_REVIEW"),
                          (tfake(status="PAUSED"), "AD_NOT_ENABLED")):
            if fk.ads["801"]["campaign"] == "502":
                fk.camps["502"] = _camp()
            _, rec, _ = run(targv(H0, H1), fk, authz=_FakeAuthz())
            refused(rec, code_)
            assert "real" not in fk.kinds()

    @case("89 thay chữ: bộ kiểm chữ (copy_gate) chạy lại trong writer — từ chối / lỗi đọc = từ chối")
    def _():
        for reasons, code_ in ((["LEXICON: trúng bộ từ"], "COPY_GATE"), ("boom", "COPY_GATE_UNAVAILABLE")):
            az = _FakeAuthz()
            az.copy_reasons = reasons
            f = tfake()
            _, rec, _ = run(targv(H0, H1), f, authz=az)
            refused(rec, code_)
            assert "validate" not in f.kinds()

    @case("90 thay chữ ghi thật: giấy phép + sổ APPROVED→INTENT → ghi đúng 1 lệnh, đọc lại khớp")
    def _():
        f = tfake()
        argv, az = tauth(targv(H0, H1, *tapply), tledger(H0, H1))
        code, rec, _ = run(argv, f, authz=az)
        assert code == 0 and rec["outcome"] == "APPLIED", rec
        assert f.ads["801"]["headlines"] == H1 and f.kinds().count("real") == 1, f.kinds()
        assert rec["readback"] == H1 and rec["authorization"] == "permit"

    @case("91 thay chữ ghi thật: thiếu giấy phép / giấy phép của danh sách khác / lệnh tay → từ chối, 0 lệnh ghi")
    def _():
        f = tfake()
        _, rec, _ = run(targv(H0, H1, *tapply), f, authz=_FakeAuthz(_ST_KEYS, tledger(H0, H1)))
        refused(rec, "MISSING_PERMIT")
        other = targv(H0, H0[:4] + ["Other line"], *tapply)
        bad = _st_permit(other)
        f = tfake()
        _, rec, _ = run(targv(H0, H1, *tapply) + ["--permit", bad], f, authz=_FakeAuthz(_ST_KEYS, tledger(H0, H1)))
        refused(rec, "BAD_PERMIT")
        f = tfake()
        man = targv(H0, H1, "--apply", "--reason", "tay", "--manual-order", "ZzLead1")
        _, rec, _ = run(man, f, authz=_FakeAuthz(_ST_KEYS))
        refused(rec, "TEXT_SWAP_EXECUTOR_ONLY")
        assert "real" not in f.kinds()

    @case("92 thay chữ ghi thật: sổ lệch danh sách / sổ chưa duyệt / sản phẩm đang DỪNG / control không cho → từ chối")
    def _():
        cases = (
            (tledger(H0, H0[:4] + ["Other line"]), {}, "LEDGER_MISMATCH"),
            ([x for x in tledger(H0, H1) if x["event"] != "APPROVED"], {}, "NOT_APPROVED_IN_LEDGER"),
            (tledger(H0, H1, extra_lines=[{"seq": 1, "event": "KILL", "product": "ZZ", "detail": {"scope": "ZZ"}}]),
             {}, "KILLED"),
            (tledger(H0, H1), {"terms": {"ok": False, "why": "chưa khai text_languages"}}, "NOT_IN_CONTROL"),
        )
        for lines, kw, code_ in cases:
            f = tfake()
            argv, az = tauth(targv(H0, H1, *tapply), lines, **kw)
            _, rec, _ = run(argv, f, authz=az)
            refused(rec, code_)
            assert "real" not in f.kinds(), (code_, f.kinds())

    @case("93 hoàn chữ (--text-restore): chỉ nhận khi sổ chứng minh đích = danh sách trước của lệnh cha; bỏ copy_gate")
    def _():
        parent = tledger(H0, H1, aid="GA-ZZ-20261104-03")
        child_aid = "GA-ZZ-20261105-09"
        rb = ["--apply", "--reason", "WATCH_ROLLBACK", "--action-id", child_aid]
        f = tfake(headlines=list(H1))
        argv, az = tauth(targv(H1, H0, "--text-restore", *rb),
                         [dict(x, seq=x["seq"] - 10) for x in parent]
                         + tledger(H1, H0, aid=child_aid, rule="WATCH_ROLLBACK", parent="GA-ZZ-20261104-03"))
        az.copy_reasons = "boom"
        code, rec, _ = run(argv, f, authz=az)
        assert code == 0 and rec["outcome"] == "APPLIED" and f.ads["801"]["headlines"] == H0, rec
        assert az.copy_calls == 0
        f = tfake(headlines=list(H1))
        argv, az = tauth(targv(H1, H0, "--text-restore", *rb), tledger(H1, H0, aid=child_aid, rule="WATCH_ROLLBACK"))
        _, rec, _ = run(argv, f, authz=az)
        refused(rec, "LEDGER_MISMATCH")
        assert "real" not in f.kinds()

    @case("94 thay chữ: đọc lại lệch → READBACK_MISMATCH (không ghi sửa); --text-swap kèm --target-cpa → ONE_FIELD")
    def _():
        f = tfake()
        f.drift = lambda d: d.__setitem__("headlines", H0[:4] + ["Google changed"])
        argv, az = tauth(targv(H0, H1, *tapply), tledger(H0, H1))
        code, rec, _ = run(argv, f, authz=az)
        assert code == EXIT_READBACK and rec["outcome"] == "READBACK_MISMATCH" and f.kinds().count("real") == 1, rec
        f = tfake()
        _, rec, _ = run(targv(H0, H1, "--target-cpa", "9000"), f, authz=_FakeAuthz())
        refused(rec, "ONE_FIELD")

    @case("95 giấy phép thay chữ băm danh sách: đổi một chữ → giấy phép khác; tập trước không phụ thuộc thứ tự")
    def _():
        a1 = build_parser().parse_args(targv(H0, H1, *tapply))
        a2 = build_parser().parse_args(targv(H0, H0[:4] + ["Zeta new linE"], *tapply))
        a3 = build_parser().parse_args(targv(list(reversed(H0)), H1, *tapply))
        m1, m2, m3 = permit_message(a1), permit_message(a2), permit_message(a3)
        assert m1 != m2 and m1 == m3 and json.loads(m1)["field"] == TEXT_FIELD, (m1, m2)
        assert TEXT_MAX_WIDTH == {"HEADLINE": 30, "DESCRIPTION": 90} and TEXT_LIST_LEN == 5 \
            and MAX_TEXT_LINES_CHANGED == 1

    @case("96 thay chữ: dòng KHÔNG đổi gửi đúng chữ live (toàn hình/nửa hình, khoảng trắng U+3000), chỉ dòng mới "
          "chuẩn hoá — 1 dòng đổi thật")
    def _():
        hj = ["辞書！今すぐ", "ｶﾝﾀﾝ検索",
              "漢字　書き順", "単語帳ＡＢＣ", "Old line five"]
        new = "New　line  six"
        hj1 = hj[:4] + [new]
        f = tfake(headlines=list(hj))
        code, rec, _ = run(targv(hj, hj1), f, authz=_FakeAuthz())
        assert code == 0 and rec["outcome"] == "DRY_RUN_OK", rec
        op = [c for c in f.calls if c["kind"] == "validate"][0]["body"]["operations"][0]
        sent = [x["text"] for x in op["update"]["appAd"]["headlines"]]
        assert sent[:4] == hj[:4] and sent[4] == "New line six", sent
        assert sum(1 for x, y in zip(hj, sent) if x != y) == 1, sent

    @case("97 --text-file: mặc định trả chữ đã text_norm (để so/băm), raw=True trả nguyên văn (lệnh hoàn)")
    def _():
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "t.json"
            p.write_text(json.dumps({"before": ["Ａ　b"], "after": ["ｶﾀ  c"]}, ensure_ascii=False), encoding="utf-8")
            b, a2 = load_text_file(p)
            rb, ra = load_text_file(p, raw=True)
        assert b == ["A b"] and a2 == ["カタ c"], (b, a2)
        assert rb == ["Ａ　b"] and ra == ["ｶﾀ  c"], (rb, ra)

    # ============================================ SPEC v3 — đổi khung (W1–W27), LuongTD cấp quyền 11/11/2026
    rm_key = "rem" + "ove"                       # khoá thao tác xoá dựng bằng ghép chuỗi (không viết nguyên văn)
    ik0, tid0 = "1a2b3c4d5e", "GA-ZZ-20261105-9001"
    img, vid = "customers/1110000001/assets/5001", "customers/1110000001/assets/5002"
    conv = "customers/1110000001/conversionActions/11"
    n_spec = [0]

    def v3_fake(**kw):
        f = _FakeAds({"501": _camp(conv=[conv], **kw)})
        f.criteria["501"] = [{"type": "LOCATION", "value": "geoTargetConstants/9000001", "negative": False, "id": "1"},
                             {"type": "LANGUAGE", "value": "languageConstants/1000", "negative": False, "id": "2"}]
        f.ad_groups["601"] = {"campaign": "501", "name": "core_group", "status": "ENABLED"}
        f.tree_ads["901"] = {"campaign": "501", "ad_group": "601", "status": "ENABLED",
                             "headlines": ["Quiz Pro mỗi ngày", "Ôn tập nhanh"], "descriptions": ["Ôn tập mỗi ngày"],
                             "images": [img], "videos": [vid]}
        return f

    def v3_cell(**kw):
        base_ = {"cell": "M1|android|install", "month": "2026-11", "days_in_month": 30, "month_budget": 30_000_000.0,
                 "kpi": 10_000.0, "campaigns": ["501"], "app_id": "com.example.zz", "end_after": None, "role": "core",
                 "registered": False, "purpose": None}
        base_.update(kw)
        return base_

    def v3_spec(mode="clone", *, purpose="thematic", test_id=None, daily=500_000, tcpa=None, end_date=None,
                planned_days=None, tbt=None, ik=ik0, name=None, ag_name=None, cell="M1|android|install", heads=None,
                descs=None, images=(img,), videos=(vid,), extra=None, cid="501", expect=None):
        i8 = ik[:8]
        ag = {"name": ag_name or f"quiz_en_ap{i8}", "key_content": ["quiz"], "language": "en",
              "ad": {"headlines": list(heads or ["Quiz Pro mỗi ngày", "Ôn tập nhanh gọn"]),
                     "descriptions": list(descs or ["Quiz Pro giúp ôn tập mỗi ngày"]), "images": list(images),
                     "youtube_videos": list(videos)}}
        s = {"kind": STRUCT_FIELDS[mode], "product": "ZZ", "customer_id": "1110000001", "cell": cell,
             "purpose": purpose, "intent_key": ik, "ad_groups": [ag],
             "expect_source": expect or {"app_id": "com.example.zz", "bidding_strategy_type": "TARGET_CPA",
                                         "goal": INSTALL_GOAL, "conversion_actions": [conv]}}
        if mode == "clone":
            pre = TEST_NAME_PREFIX if purpose == "test" else "[AP] "
            s.update(source_campaign_id=cid, name=name or f"{pre}M1_ZZ_AND_quiz_ap{i8}", daily_budget=daily,
                     criteria="same_as_source")
            if tcpa is not None:
                s["target_cpa"] = tcpa
        else:
            s["campaign_id"] = cid
        for k_, v_ in (("test_id", test_id), ("end_date", end_date), ("planned_days", planned_days),
                       ("test_budget_total", tbt)):
            if v_ is not None:
                s[k_] = v_
        s.update(extra or {})
        return s

    def v3_argv(spec, mode="clone", aid="GA-ZZ-20261105-21", apply=True, cid="501"):
        n_spec[0] += 1
        p = tmp / f"spec_{n_spec[0]}.json"
        p.write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
        argv = ["--product", "ZZ", "--account", "1110000001", "--campaign-id", cid,
                "--clone-campaign" if mode == "clone" else "--create-ad-group", "--spec-file", str(p)]
        if apply:
            argv += ["--apply", "--reason", "đổi khung thử", "--action-id", aid]
        return argv

    def v3_lines(aid, field, before, after, *, rule, cid="501", ts=_ST_NOW):
        b = {"product": "ZZ", "customer_id": "1110000001", "campaign_id": cid, "field": field, "before": before,
             "after": after, "action_id": aid, "rule_id": rule}
        return [dict(b, seq=1, event="PROPOSED", state="PENDING_APPROVAL", ts=_ST_OLD_TS),
                dict(b, seq=2, event="APPROVED", state="APPROVED"),
                dict(b, seq=3, event="INTENT", state="INTENT", ts=ts.isoformat())]

    def plan_lines(tid=tid0, terms=("Quiz Pro",)):
        from autopilot_core import testing as _tt
        plan = {"test_id": tid, "terms": {"*": list(terms)}, "content": {"required_terms": {"en": list(terms)}}}
        sha = _tt.plan_sha256(plan)
        return [{"product": "ZZ", "event": "TEST_PLAN", "detail": {"test_id": tid, "plan": plan, "plan_sha256": sha,
                                                                    "confirm_expires_at": "2026-11-06T00:00:00+00:00"}},
                {"product": "ZZ", "event": "TEST_CONFIRM", "detail": {"test_id": tid, "plan_sha256": sha,
                                                                       "by": "ZzLead1", "channel": "email"}}]

    def v3_run(spec, *, mode="clone", f=None, apply=True, aid="GA-ZZ-20261105-21", extra_lines=(), log_dir=None,
               rule=None, cid="501", cells=None, authz=None, intent_spec=None):
        f = f or v3_fake()
        argv = v3_argv(spec, mode, aid, apply, cid)
        if not apply:
            code, rec, _ = run(argv, f, authz=authz or _FakeAuthz(), log_dir=log_dir)
            return code, rec, f, None
        name = spec["name"] if mode == "clone" else spec["ad_groups"][0]["name"]
        before = {("source_campaign_id" if mode == "clone" else "container_campaign_id"): cid, "absent": name}
        after = {"spec": spec, "spec_sha256": _so().spec_sha256(spec), "intent_key": spec["intent_key"]}
        lines = v3_lines(aid, STRUCT_FIELDS[mode], before, after, cid=cid,
                         rule=rule or ("T_OPEN" if spec.get("purpose") == "test" else "STRUCT_THEMATIC_CAMP"))
        if intent_spec is not None:      # INTENT lệch APPROVED (I5)
            lines[2]["after"] = {"spec": intent_spec, "spec_sha256": _so().spec_sha256(intent_spec),
                                 "intent_key": spec["intent_key"]}
        if authz is None:
            authz = _FakeAuthz(_ST_KEYS, lines + list(extra_lines))
            authz.cells = cells or {cid: v3_cell()}
        code, rec, _ = run(argv + ["--permit", _st_permit(argv)], f, authz=authz, log_dir=log_dir)
        return code, rec, f, authz

    def wlog(d, *recs):
        """Sổ writer giả (đúng khuôn dòng RESULT của writer) — viết vào thư mục `d` theo tháng của ts."""
        Path(d).mkdir(parents=True, exist_ok=True)
        for r in recs:
            with open(Path(d) / f"{r['ts'][:7]}.jsonl", "a", encoding="utf-8") as fh:
                fh.write(json.dumps(dict({"event": "RESULT", "product": "ZZ"}, **r), ensure_ascii=False) + "\n")
        return d

    def ago(days, hours=0):
        return (_ST_NOW - timedelta(days=days, hours=hours)).isoformat(timespec="seconds")

    def writes(f):
        return [c for c in f.calls if c["kind"] == "real"]

    @case("W1 nhân bản chạy thử: MỘT lời gọi GoogleAdsService.Mutate validateOnly; budget→camp→criterion→ad group→ad; "
          "camp PAUSED; không khoá xoá")
    def _():
        code, rec, f, _a = v3_run(v3_spec(), apply=False)
        assert code == 0 and rec["outcome"] == "DRY_RUN_OK", rec
        vals = [c for c in f.calls if c["kind"] == "validate"]
        assert len(vals) == 1 and vals[0]["url"].endswith("/googleAds:mutate") and not writes(f), f.kinds()
        body = vals[0]["body"]
        keys = [next(iter(op)) for op in body["mutateOperations"]]
        assert keys == ["campaignBudgetOperation", "campaignOperation", "campaignCriterionOperation",
                        "campaignCriterionOperation", "adGroupOperation", "adGroupAdOperation"], keys
        camp = body["mutateOperations"][1]["campaignOperation"]["create"]
        assert camp["status"] == "PAUSED" and camp["targetCpa"] == {"targetCpaMicros": str(10_000 * MICROS)}, camp
        assert camp["selectiveOptimization"] == {"conversionActions": [conv]} and "endDateTime" not in camp
        assert body["partialFailure"] is False and body["validateOnly"] is True
        assert f'"{rm_key}"' not in json.dumps(body) and "REMOVED" not in json.dumps(body)
        ag = body["mutateOperations"][4]["adGroupOperation"]["create"]
        assert ag["status"] == "ENABLED" and ag["campaign"].endswith("/campaigns/-2"), ag

    @case("W2 spec lén khoá xoá / trạng thái xoá / partialFailure / khoá lạ / bid hay conversion khác nguồn → từ chối, "
          "0 lời gọi ghi; payload xoá / partialFailure bị quét trước khi gửi")
    def _():
        for extra in ({"status": "REMOVED"}, {"partialFailure": True}, {rm_key: True}, {"labels": ["x"]}):
            code, rec, f, _a = v3_run(v3_spec(extra=extra), apply=False)
            refused(rec, "SPEC_KEY_UNKNOWN")
            assert f.calls == [], f.kinds()
        sp = v3_spec()
        sp["ad_groups"][0]["ad"]["status"] = "REMOVED"
        code, rec, f, _a = v3_run(sp, apply=False)
        refused(rec, "SPEC_KEY_UNKNOWN")
        for exp in ({"app_id": "com.example.zz", "bidding_strategy_type": "MAXIMIZE_CONVERSIONS"},
                    {"app_id": "com.example.zz", "conversion_actions": ["customers/1110000001/conversionActions/99"]}):
            code, rec, f, _a = v3_run(v3_spec(expect=exp), apply=False)
            refused(rec, "CLONE_MISMATCH")
            assert "validate" not in f.kinds() and not writes(f), f.kinds()
        f = v3_fake()
        api = Api(dict(_ZZ_CREDS), "1110000001", set(), transport=f, sleep=lambda s: None)
        for body_ops, want in (([{"campaignOperation": {rm_key: "customers/1110000001/campaigns/501"}}],
                                "REMOVE_FORBIDDEN"),
                               ([{"adGroupOperation": {"update": {"resourceName": "customers/1/adGroups/601",
                                                                  "status": "REMOVED"}}}], "REMOVE_FORBIDDEN"),
                               ([{"campaignSharedSetOperation": {"create": {"campaign": "x"}}}], "OP_SCOPE")):
            try:
                api.mutate_batch(body_ops, validate_only=True)
                raise AssertionError("không bị chặn")
            except Refused as exc:
                assert exc.code == want, (exc.code, str(exc))
        try:
            scan_payload({"mutateOperations": [], "partialFailure": True}, struct=True)
            raise AssertionError("partialFailure không bị chặn")
        except Refused as exc:
            assert exc.code == "PARTIAL_FAILURE_FORBIDDEN", exc.code
        assert f.calls == [], f.kinds()

    @case("W3 quá giờ sau khi Google đã tạo → tìm theo tên → ALREADY_APPLIED, đúng 1 lần gửi thật; tìm theo tên lỗi / "
          "không thấy tên sau lượt gửi mơ hồ → UNKNOWN, không gửi lần hai")
    def _():
        f = v3_fake()
        f.script["real"] = ["timeout_after_apply"]
        code, rec, f, _a = v3_run(v3_spec(), f=f)
        assert code == 0 and rec["outcome"] == ALREADY_APPLIED and len(writes(f)) == 1, (rec, f.kinds())
        assert rec["created"]["campaign_id"] in f.camps and rec["resource_names"], rec
        f = v3_fake()
        f.script["real"] = ["timeout"]
        code, rec, f, _a = v3_run(v3_spec(), f=f)
        assert code == 4 and rec["outcome"] == UNKNOWN and len(writes(f)) == 1, (rec, f.kinds())
        f = v3_fake()
        f.script["real"] = ["timeout_after_apply"]
        f.fail_name_after_real = True
        code, rec, f, _a = v3_run(v3_spec(), f=f)
        assert code == 4 and rec["outcome"] == UNKNOWN and len(writes(f)) == 1, (rec, f.kinds())

    @case("W4 chạy lại cùng action_id → PERMIT_USED; cùng ý định, action khác → ALREADY_APPLIED (cây khớp) / "
          "NAME_EXISTS (cây lệch) — không có bản thứ hai")
    def _():
        d = Path(tempfile.mkdtemp(dir=tmp))
        f = v3_fake()
        code, rec, f, authz = v3_run(v3_spec(), f=f, log_dir=d)
        assert code == 0 and rec["outcome"] == "APPLIED", rec
        new_id = rec["created"]["campaign_id"]
        assert f.camps[new_id]["status"] == "PAUSED" and len(rec["created"]["ad_group_ids"]) == 1, rec
        assert rec["spec_sha256"] and rec["tree_sha256"] and len(rec["resource_names"]) >= 5, rec
        argv = v3_argv(v3_spec(), aid="GA-ZZ-20261105-21")
        code, rec2, _ = run(argv + ["--permit", _st_permit(argv)], f, authz=authz, log_dir=d)
        refused(rec2, "PERMIT_USED")
        n_real = len(writes(f))
        code, rec3, f, _a = v3_run(v3_spec(), f=f, aid="GA-ZZ-20261105-22", log_dir=d)
        assert code == 0 and rec3["outcome"] == ALREADY_APPLIED and len(writes(f)) == n_real, (rec3, f.kinds())
        f.camps[new_id]["budget"] += 3 * MICROS
        code, rec4, f, _a = v3_run(v3_spec(), f=f, aid="GA-ZZ-20261105-23", log_dir=d)
        refused(rec4, "NAME_EXISTS")
        assert len(writes(f)) == n_real and sum(1 for c in f.camps.values() if c["name"].endswith("_ap1a2b3c4d")) == 1

    @case("W5 vượt MAX_NEW_CAMPAIGNS / MAX_NEW_AD_GROUPS theo 1d / 7d / 30d → STRUCT_CAP_*; đọc change_event lỗi → "
          "STRUCT_CAP_READ")
    def _():
        d = wlog(tempfile.mkdtemp(dir=tmp), {"ts": ago(0, 2), "outcome": "APPLIED", "field": "campaign_clone",
                                             "action_id": "GA-ZZ-20261105-01", "created": {"campaign_id": "7100",
                                                                                           "ad_group_ids": ["8100"]}})
        code, rec, f, _a = v3_run(v3_spec(), log_dir=d)
        refused(rec, "STRUCT_CAP_DAY")
        assert not writes(f)
        d = wlog(tempfile.mkdtemp(dir=tmp), *[{"ts": ago(2 + i % 4, 1), "outcome": "APPLIED",
                                               "field": "ad_group_create", "action_id": f"GA-ZZ-2026110{i % 3}-{i:02d}",
                                               "created": {"ad_group_ids": [str(8200 + i)]}} for i in range(10)])
        code, rec, f, _a = v3_run(v3_spec("ad_group", purpose="key_content"), mode="ad_group", log_dir=d,
                                  rule="STRUCT_KEY_CONTENT")
        refused(rec, "STRUCT_CAP_WEEK")
        d = wlog(tempfile.mkdtemp(dir=tmp), *[{"ts": ago(9 + 2 * i), "outcome": "APPLIED", "field": "campaign_clone",
                                               "action_id": f"GA-ZZ-202610{20 + i}-01",
                                               "created": {"campaign_id": str(7200 + i), "ad_group_ids": []},
                                               "ad_group_count": 1} for i in range(8)])
        code, rec, f, _a = v3_run(v3_spec(), log_dir=d)
        refused(rec, "STRUCT_CAP_MONTH")
        f = v3_fake()
        f.fail_change_event = True
        code, rec, f, _a = v3_run(v3_spec(), f=f)
        refused(rec, "STRUCT_CAP_READ")
        assert not writes(f)

    @case("W6 asset của app khác cùng tài khoản / tài khoản khác → ASSET_NOT_IN_PRODUCT")
    def _():
        f = v3_fake()
        f.camps["502"] = _camp(app="com.example.other", name="Other app")
        f.tree_ads["902"] = {"campaign": "502", "ad_group": "602", "status": "ENABLED", "headlines": ["x", "y"],
                             "descriptions": ["z"], "images": ["customers/1110000001/assets/5003"], "videos": []}
        code, rec, f, _a = v3_run(v3_spec(images=("customers/1110000001/assets/5003",)), f=f, apply=False)
        refused(rec, "ASSET_NOT_IN_PRODUCT")
        code, rec, f, _a = v3_run(v3_spec(videos=("customers/2220000001/assets/1",)), apply=False)
        refused(rec, "ASSET_NOT_IN_PRODUCT")
        assert "validate" not in f.kinds()

    @case("W7 test: cam kết > 20% ngân sách tháng ô → TEST_SHARE_CAP; ngày > 0,5 × ngày bình quân ô → từ chối; "
          "planned_days 43 → từ chối; trong trần → tạo, end_date_time = hạn")
    def _():
        def t(daily, days=20):
            return v3_spec(purpose="test", test_id=tid0, daily=daily, planned_days=days,
                           end_date=(_ST_NOW.date() + timedelta(days=days)).isoformat())
        code, rec, f, _a = v3_run(t(600_000), extra_lines=plan_lines())
        refused(rec, "TEST_SHARE_CAP")
        code, rec, f, _a = v3_run(t(400_000), extra_lines=plan_lines())     # 400k × 20 = 8 tr > 6 tr
        refused(rec, "TEST_SHARE_CAP")
        code, rec, f, _a = v3_run(t(100_000, 43), apply=False)
        refused(rec, "TEST_SHARE_CAP")
        code, rec, f, _a = v3_run(t(250_000), extra_lines=plan_lines())     # 5 tr ≤ 6 tr
        assert code == 0 and rec["outcome"] == "APPLIED", rec
        new = f.camps[rec["created"]["campaign_id"]]
        assert new["end"] == "2026-11-24 23:59:59" and new["name"].startswith(TEST_NAME_PREFIX), new
        assert rec["v3_checks"]["test_commitment"] == 5_000_000, rec["v3_checks"]

    @case("W8 lệnh tay cấu trúc kèm --apply → STRUCT_EXECUTOR_ONLY, 0 lời gọi")
    def _():
        f = v3_fake()
        argv = v3_argv(v3_spec(), apply=False) + ["--apply", "--reason", "tay", "--manual-order", "ZzLead1"]
        code, rec, _ = run(argv, f, authz=_FakeAuthz(_ST_KEYS))
        refused(rec, "STRUCT_EXECUTOR_ONLY")
        argv = ["--product", "ZZ", "--account", "1110000001", "--campaign-id", "501", "--ad-group-id", "601",
                "--ad-group-status", "PAUSED", "--expect-before", "ENABLED", "--apply", "--reason", "tay",
                "--manual-order", "ZzLead1"]
        code, rec, _ = run(argv, f, authz=_FakeAuthz(_ST_KEYS))
        refused(rec, "STRUCT_EXECUTOR_ONLY")
        assert f.calls == [], f.kinds()

    ag_base = ["--product", "ZZ", "--account", "1110000001", "--campaign-id", "501", "--ad-group-id", "601"]

    def ent_run(f, argv_tail, before, after, *, field="ad_group_status", rule="STRUCT_PAUSE_LOSER", terms=None,
                log_dir=None, aid="GA-ZZ-20261105-31", cid="501", cells=None, extra_lines=()):
        argv = (ag_base if cid == "501" else [x if x != "501" else cid for x in ag_base]) + argv_tail + \
            ["--apply", "--reason", "đổi khung thử", "--action-id", aid]
        authz = _FakeAuthz(_ST_KEYS, v3_lines(aid, field, before, after, rule=rule, cid=cid) + list(extra_lines),
                           terms=terms)
        authz.cells = cells or {cid: v3_cell()}
        return run(argv + ["--permit", _st_permit(argv)], f, authz=authz, log_dir=log_dir)

    @case("W9 trạng thái ad group / ad: CAS lệch → CAS_MISMATCH; live REMOVED → từ chối; bật ad thứ hai → "
          "ONE_AD_PER_AD_GROUP; tạm dừng đúng → APPLIED")
    def _():
        f = v3_fake()
        e_on, e_off = {"ad_group_id": "601", "status": "ENABLED"}, {"ad_group_id": "601", "status": "PAUSED"}
        code, rec, _ = ent_run(f, ["--ad-group-status", "PAUSED", "--expect-before", "PAUSED"], e_off, e_off)
        refused(rec, "CAS_MISMATCH")
        code, rec, _ = ent_run(f, ["--ad-group-status", "PAUSED", "--expect-before", "ENABLED"], e_on, e_off)
        assert code == 0 and rec["outcome"] == "APPLIED" and f.ad_groups["601"]["status"] == "PAUSED", rec
        assert writes(f)[0]["url"].endswith("/adGroups:mutate"), writes(f)
        f = v3_fake()
        f.ad_groups["601"]["status"] = "REMOVED"
        code, rec, _ = ent_run(f, ["--ad-group-status", "ENABLED", "--expect-before", "PAUSED"], e_off, e_on,
                               rule="STRUCT_ENABLE")
        refused(rec, "ENTITY_REMOVED")
        f = v3_fake()
        f.tree_ads["903"] = dict(f.tree_ads["901"], status="PAUSED")
        a_b = {"ad_group_id": "601", "ad_id": "903", "status": "PAUSED"}
        code, rec, _ = ent_run(f, ["--ad-id", "903", "--ad-status", "ENABLED", "--expect-before", "PAUSED"], a_b,
                               dict(a_b, status="ENABLED"), field="ad_status", rule="STRUCT_ENABLE")
        refused(rec, "ONE_AD_PER_AD_GROUP")
        assert not writes(f)

    @case("W10 tên thiếu ap<intent8> / sai mẫu → NAME_FORMAT")
    def _():
        for kw in ({"name": "[AP] M1_ZZ_AND_quiz_ap99999999"}, {"name": "M1_ZZ_AND_quiz_ap1a2b3c4d"},
                   {"ag_name": "Quiz_EN_ap1a2b3c4d"}, {"ag_name": "quiz_en_ap1a2b3c4"}):
            code, rec, f, _a = v3_run(v3_spec(**kw), apply=False)
            refused(rec, "NAME_FORMAT")
            assert f.calls == []

    @case("W11 cây đọc lại lệch tCPA → READBACK_MISMATCH (mã 3), không ghi sửa")
    def _():
        f = v3_fake()

        def drift(fk):
            for c_id, c in fk.camps.items():
                if c["name"].endswith("_ap1a2b3c4d"):
                    c["tcpa"] += MICROS
        f.readback_drift = drift
        code, rec, f, _a = v3_run(v3_spec(), f=f)
        assert code == 3 and rec["outcome"] == "READBACK_MISMATCH" and len(writes(f)) == 1, (rec, f.kinds())

    @case("W12 nguồn có criterion ad group (audience) → ADGROUP_HAS_CRITERIA")
    def _():
        f = v3_fake()
        f.ag_criteria["501"] = [{"type": "USER_INTEREST", "ad_group": "601"}]
        code, rec, f, _a = v3_run(v3_spec(), f=f, apply=False)
        refused(rec, "ADGROUP_HAS_CRITERIA")

    @case("W13 1 headline → AD_TEXT_COUNT; chữ CJK quá rộng → TEXT_TOO_WIDE; copy_gate từ chối / lỗi trong writer → "
          "COPY_GATE / COPY_GATE_UNAVAILABLE")
    def _():
        code, rec, f, _a = v3_run(v3_spec(heads=["Quiz Pro mỗi ngày"]), apply=False)
        refused(rec, "AD_TEXT_COUNT")
        code, rec, f, _a = v3_run(v3_spec(heads=["日本語日本語日本語日本語日本語日本", "Ôn tập"]), apply=False)
        refused(rec, "TEXT_TOO_WIDE")
        for reasons, want in ((["BANNED: chữ cấm"], "COPY_GATE"), ("boom", "COPY_GATE_UNAVAILABLE")):
            sp = v3_spec()
            argv = v3_argv(sp)
            lines = v3_lines("GA-ZZ-20261105-21", "campaign_clone",
                             {"source_campaign_id": "501", "absent": sp["name"]},
                             {"spec": sp, "spec_sha256": _so().spec_sha256(sp), "intent_key": ik0},
                             rule="STRUCT_THEMATIC_CAMP")
            authz = _FakeAuthz(_ST_KEYS, lines)
            authz.cells, authz.copy_reasons = {"501": v3_cell()}, reasons
            f = v3_fake()
            code, rec, _ = run(argv + ["--permit", _st_permit(argv)], f, authz=authz)
            refused(rec, want)
            assert not writes(f)

    @case("W14 camp đích đã có 50 ad group (kể cả PAUSED) → AD_GROUPS_PER_CAMPAIGN_CAP")
    def _():
        f = v3_fake()
        for i in range(49):
            f.ad_groups[str(700 + i)] = {"campaign": "501", "name": f"g{i}", "status": "PAUSED"}
        code, rec, f, _a = v3_run(v3_spec("ad_group", purpose="key_content"), mode="ad_group", f=f, apply=False)
        refused(rec, "AD_GROUPS_PER_CAMPAIGN_CAP")

    @case("W15 ngân sách camp nhân bản > nguồn hoặc > 1,1 × ngày bình quân ô → NEW_BUDGET_CAP")
    def _():
        code, rec, f, _a = v3_run(v3_spec(daily=1_000_001), apply=False)
        refused(rec, "NEW_BUDGET_CAP")
        code, rec, f, _a = v3_run(v3_spec(daily=600_000), cells={"501": v3_cell(month_budget=15_000_000.0)})
        refused(rec, "NEW_BUDGET_CAP")
        assert not writes(f)

    mname = "[AP] M1_ZZ_AND_quiz_ap1a2b3c4d"
    reg = {"intent_key": ik0, "app_id": "com.example.zz", "daily_budget": 400_000, "kind": "campaign_clone"}

    def reg_fake(**kw):
        f = v3_fake()
        f.camps["7001"] = _camp(**dict({"name": mname, "budget": 400_000 * MICROS,
                                        "budget_res": "customers/1110000001/campaignBudgets/88"}, **kw))
        return f

    def reg_terms(purpose="thematic", **kw):
        return {"ok": True, "why": "", "kpi": 10_000.0, "registered": True, "purpose": purpose,
                "test_id": tid0 if purpose == "test" else None, "struct_record": dict(reg, **kw)}

    def camp_run(f, field_args, before, after, field, *, terms, log_dir=None, cells=None, chain_ok=True,
                 aid="GA-ZZ-20261105-41", cid="7001", extra_lines=()):
        argv = ["--product", "ZZ", "--account", "1110000001", "--campaign-id", cid] + field_args + apply_ok[:-1] + [aid]
        lines = _st_ledger(aid, field, before, after, cid=cid) + list(extra_lines)
        authz = _FakeAuthz(_ST_KEYS, lines, chain_ok=chain_ok, terms=terms)
        authz.cells = cells or {cid: v3_cell(campaigns=["501", cid])}
        return run(argv + ["--permit", _st_permit(argv)], f, authz=authz, log_dir=log_dir)

    def made_log(cid="7001", purpose="thematic", days=4, **kw):
        return dict({"ts": ago(days), "outcome": "APPLIED", "field": "campaign_clone", "action_id": "GA-ZZ-20261101-07",
                     "purpose": purpose, "cell": "M1|android|install", "created": {"campaign_id": cid,
                                                                                  "ad_group_ids": ["8001"]},
                     "daily_budget": 400_000}, **kw)

    @case("W16 camp đăng ký bằng STRUCT_CREATED: đổi ngân sách / tạm dừng được; sổ thiếu HMAC → từ chối; tên / app "
          "lệch → NOT_IN_CONTROL; tăng khi sổ writer không có RESULT tạo → NOT_IN_CONTROL, tạm dừng vẫn qua (I20)")
    def _():
        d = wlog(tempfile.mkdtemp(dir=tmp), made_log())
        code, rec, _ = camp_run(reg_fake(), ["--daily-budget", "300000", "--expect-before", "400000"], 400000, 300000,
                                "daily_budget", terms=reg_terms(), log_dir=d)
        assert code == 0 and rec["outcome"] == "APPLIED", rec
        code, rec, _ = camp_run(reg_fake(), ["--status", "PAUSED", "--expect-before", "ENABLED"], "ENABLED", "PAUSED",
                                "status", terms=reg_terms())
        assert code == 0 and rec["outcome"] == "APPLIED", rec            # tạm dừng không cần sổ writer
        code, rec, _ = camp_run(reg_fake(), ["--status", "PAUSED", "--expect-before", "ENABLED"], "ENABLED", "PAUSED",
                                "status", terms=reg_terms(), chain_ok=False)
        refused(rec, "LEDGER_UNVERIFIED")
        f = reg_fake()
        f.camps["7001"]["name"] = "Camp người đặt tên"
        code, rec, _ = camp_run(f, ["--status", "PAUSED", "--expect-before", "ENABLED"], "ENABLED", "PAUSED", "status",
                                terms=reg_terms())
        assert code == 0 and rec["outcome"] == "APPLIED", rec            # nodelete F3(b): đổi tên không mất phanh
        assert rec["v3_checks"]["name_drift"] == "Camp người đặt tên", rec["v3_checks"]
        f = reg_fake(status="PAUSED")
        f.camps["7001"]["name"] = mname + " - Q4"
        code, rec, _ = camp_run(f, ["--status", "ENABLED", "--expect-before", "PAUSED"], "PAUSED", "ENABLED", "status",
                                terms=reg_terms(), log_dir=wlog(tempfile.mkdtemp(dir=tmp), made_log()))
        refused(rec, "NOT_IN_CONTROL")                                   # bật vẫn đòi tên máy dựng
        code, rec, _ = camp_run(reg_fake(), ["--status", "PAUSED", "--expect-before", "ENABLED"], "ENABLED", "PAUSED",
                                "status", terms=reg_terms(app_id="com.example.yy"))
        refused(rec, "NOT_IN_CONTROL")
        f = reg_fake()
        code, rec, _ = camp_run(f, ["--daily-budget", "440000", "--expect-before", "400000"], 400000, 440000,
                                "daily_budget", terms=reg_terms())
        refused(rec, "NOT_IN_CONTROL")
        assert not writes(f)

    @case("W17 hợp đồng sổ I5: APPROVED mang after.spec_sha256 + before.absent → ghi; INTENT lệch spec_sha256 → "
          "LEDGER_MISMATCH; expect_source.app_id lệch live → CLONE_MISMATCH; tạo ad group trong camp đang chạy → PAUSED")
    def _():
        sp = v3_spec()
        code, rec, f, authz = v3_run(sp)
        assert code == 0 and rec["outcome"] == "APPLIED", rec
        ap = [x for x in authz.lines if x["state"] == "APPROVED"][0]
        assert ap["after"]["spec_sha256"] == rec["spec_sha256"] and ap["before"]["absent"] == sp["name"]
        code, rec, f, _a = v3_run(sp, intent_spec=dict(sp, daily_budget=450_000))
        refused(rec, "LEDGER_MISMATCH")
        assert not writes(f)
        code, rec, f, _a = v3_run(v3_spec(expect={"app_id": "com.example.zz2"}), apply=False)
        refused(rec, "CLONE_MISMATCH")
        code, rec, f, _a = v3_run(v3_spec("ad_group", purpose="key_content"), mode="ad_group",
                                  rule="STRUCT_KEY_CONTENT")
        assert code == 0 and rec["outcome"] == "APPLIED", rec
        ag = f.ad_groups[rec["created"]["ad_group_ids"][0]]
        body = writes(f)[0]["body"]
        assert ag["status"] == "PAUSED" and ag["campaign"] == "501", ag
        assert body["mutateOperations"][0]["adGroupOperation"]["create"]["campaign"] == \
            "customers/1110000001/campaigns/501", body

    @case("W18 --ad-group-id + --status (cờ camp) → từ chối; --ad-group-status + --daily-budget → FLAG_CONFLICT; thiếu "
          "--campaign-id → từ chối; ad group live thuộc camp khác → từ chối, 0 lời gọi ghi")
    def _():
        f = v3_fake()
        code, rec, _ = run(ag_base + ["--status", "PAUSED"], f, authz=_FakeAuthz())
        refused(rec, "FLAG_CONFLICT")
        code, rec, _ = run(ag_base + ["--ad-group-status", "PAUSED", "--daily-budget", "5"], f, authz=_FakeAuthz())
        refused(rec, "FLAG_CONFLICT")
        code, rec, _ = run(["--product", "ZZ", "--account", "1110000001", "--ad-group-id", "601", "--ad-group-status",
                            "PAUSED"], f, authz=_FakeAuthz())
        refused(rec, "BAD_CAMPAIGN_ID")
        assert f.calls == [], f.kinds()
        f.camps["502"] = _camp(name="Other")
        f.ad_groups["601"]["campaign"] = "502"
        code, rec, _ = run(ag_base + ["--ad-group-status", "PAUSED", "--expect-before", "ENABLED"], f,
                           authz=_FakeAuthz())
        refused(rec, "AD_GROUP_CAMPAIGN_MISMATCH")
        assert "validate" not in f.kinds() and not writes(f), f.kinds()

    t_name = "[TEST] M1_ZZ_AND_quiz_ap1a2b3c4d"

    def test_fake(end="2026-11-25 23:59:59", status="PAUSED", budget=200_000):
        f = v3_fake()
        f.camps["7001"] = _camp(name=t_name, status=status, budget=budget * MICROS, end=end,
                                budget_res="customers/1110000001/campaignBudgets/88")
        return f

    def test_log():
        return made_log(purpose="test", ts=ago(4), daily_budget=200_000, end_date="2026-11-26", test_id=tid0)

    def end_run(f, new, *, log_dir, before="2026-11-26"):
        argv = ["--product", "ZZ", "--account", "1110000001", "--campaign-id", "7001", "--end-date", new,
                "--expect-before", before, "--apply", "--reason", "gia hạn", "--action-id", "GA-ZZ-20261105-51"]
        authz = _FakeAuthz(_ST_KEYS, v3_lines("GA-ZZ-20261105-51", "end_date", before, new, rule="T_EXTEND",
                                              cid="7001"), terms=reg_terms("test", daily_budget=200_000))
        authz.cells = {"7001": v3_cell(campaigns=["501", "7001"])}
        return run(argv + ["--permit", _st_permit(argv)], f, authz=authz, log_dir=log_dir)

    @case("W19 camp test thiếu end_date → TEST_END_REQUIRED; --end-date gia hạn vượt 42 ngày / vượt cam kết 20% → "
          "TEST_SHARE_CAP; gia hạn trong trần / rút ngắn → qua")
    def _():
        code, rec, f, _a = v3_run(v3_spec(purpose="test", test_id=tid0, planned_days=21, daily=200_000), apply=False)
        refused(rec, "TEST_END_REQUIRED")
        d = wlog(tempfile.mkdtemp(dir=tmp), test_log())
        f = test_fake()
        code, rec, _ = end_run(f, "2026-12-14", log_dir=d)
        refused(rec, "TEST_SHARE_CAP")
        code, rec, _ = end_run(f, "2026-12-10", log_dir=d)          # 0,8 tr + 200 nghìn × 35 = 7,8 tr > 6 tr
        refused(rec, "TEST_SHARE_CAP")
        assert not writes(f)
        code, rec, _ = end_run(f, "2026-11-28", log_dir=d)          # 0,8 tr + 200 nghìn × 23 = 5,4 tr
        assert code == 0 and rec["outcome"] == "APPLIED" and f.camps["7001"]["end"] == "2026-11-27 23:59:59", rec
        code, rec, _ = end_run(test_fake(), "2026-11-20", log_dir=wlog(tempfile.mkdtemp(dir=tmp)))
        assert code == 0 and rec["outcome"] == "APPLIED", rec

    @case("W20 camp test: tăng ngân sách → TEST_FROZEN; bật lại sau RESULT tạm dừng → TEST_FROZEN; bật lần đầu → qua")
    def _():
        d = wlog(tempfile.mkdtemp(dir=tmp), test_log())
        code, rec, _ = camp_run(test_fake(status="ENABLED"), ["--daily-budget", "220000", "--expect-before", "200000"],
                                200000, 220000, "daily_budget", terms=reg_terms("test", daily_budget=200_000),
                                log_dir=d)
        refused(rec, "TEST_FROZEN")
        d2 = wlog(tempfile.mkdtemp(dir=tmp), test_log(), {"ts": ago(2), "outcome": "APPLIED", "field": "status",
                                                          "campaign_id": "7001", "after": "PAUSED",
                                                          "action_id": "GA-ZZ-20261103-02"})
        code, rec, _ = camp_run(test_fake(), ["--status", "ENABLED", "--expect-before", "PAUSED"], "PAUSED", "ENABLED",
                                "status", terms=reg_terms("test", daily_budget=200_000), log_dir=d2)
        refused(rec, "TEST_FROZEN")
        f = test_fake()
        code, rec, _ = camp_run(f, ["--status", "ENABLED", "--expect-before", "PAUSED"], "PAUSED", "ENABLED", "status",
                                terms=reg_terms("test", daily_budget=200_000), log_dir=d)
        assert code == 0 and rec["outcome"] == "APPLIED" and f.camps["7001"]["status"] == "ENABLED", rec
        assert rec["v3_checks"]["test_commitment"] == 5_000_000, rec["v3_checks"]

    @case("W21 cam kết test: test A đóng sớm (chi live 3 tr) + test B mới, trần 10 tr: B 6 tr → qua; B 8 tr → "
          "TEST_SHARE_CAP; test ad group thiếu test_budget_total → lược đồ")
    def _():
        def go(daily):
            d = wlog(tempfile.mkdtemp(dir=tmp),
                     made_log("7050", purpose="test", days=10, daily_budget=500_000, end_date="2026-11-16",
                              test_id="GA-ZZ-20261026-9001"),
                     {"ts": ago(5), "outcome": "APPLIED", "field": "status", "campaign_id": "7050", "after": "PAUSED",
                      "action_id": "GA-ZZ-20261031-03"})
            f = v3_fake()
            f.spend["7050"] = 3_000_000 * MICROS
            sp = v3_spec(purpose="test", test_id=tid0, daily=daily, planned_days=20,
                         end_date=(_ST_NOW.date() + timedelta(days=20)).isoformat())
            return v3_run(sp, f=f, log_dir=d, extra_lines=plan_lines(),
                          cells={"501": v3_cell(month_budget=50_000_000.0)})
        code, rec, f, _a = go(300_000)
        assert code == 0 and rec["outcome"] == "APPLIED" and rec["v3_checks"]["test_commitment"] == 9_000_000, rec
        code, rec, f, _a = go(400_000)
        refused(rec, "TEST_SHARE_CAP")
        sp = v3_spec("ad_group", purpose="test", test_id=tid0, planned_days=21)
        code, rec, f, _a = v3_run(sp, mode="ad_group", apply=False)
        refused(rec, "SPEC_SCHEMA")

    @case("W22 mất sổ writer khi sổ máy có INTENT lệnh tạo trong tháng → STRUCT_CAP_READ; change_event 4 CREATE của "
          "bot trong 7 ngày → trần 7d chặn dù sổ writer chỉ thấy 1")
    def _():
        other = v3_lines("GA-ZZ-20261104-05", "campaign_clone", {"source_campaign_id": "501", "absent": "x"}, {},
                         rule="STRUCT_THEMATIC_CAMP", ts=_ST_NOW - timedelta(days=1))
        code, rec, f, _a = v3_run(v3_spec(), extra_lines=other[2:])
        refused(rec, "STRUCT_CAP_READ")
        f = v3_fake()
        f.change_events = [{"type": "CAMPAIGN", "op": "CREATE", "at": "2026-11-02 10:00:00"} for _ in range(4)]
        d = wlog(tempfile.mkdtemp(dir=tmp), {"ts": ago(3), "outcome": "APPLIED", "field": "campaign_clone",
                                             "action_id": "GA-ZZ-20261102-01", "created": {"campaign_id": "7300"}})
        code, rec, f, _a = v3_run(v3_spec(), f=f, log_dir=d)
        refused(rec, "STRUCT_CAP_WEEK")
        assert not writes(f)

    @case("W23 tên [TEST] với purpose thematic / purpose test thiếu tiền tố → TEST_LABEL_MISMATCH; cell spec khác ô "
          "của camp nguồn → CELL_MISMATCH")
    def _():
        code, rec, f, _a = v3_run(v3_spec(name="[TEST] M1_ZZ_AND_quiz_ap1a2b3c4d"), apply=False)
        refused(rec, "TEST_LABEL_MISMATCH")
        end = (_ST_NOW.date() + timedelta(days=21)).isoformat()
        code, rec, f, _a = v3_run(v3_spec(purpose="test", test_id=tid0, planned_days=21, end_date=end,
                                          name="[AP] M1_ZZ_AND_quiz_ap1a2b3c4d"), apply=False)
        refused(rec, "TEST_LABEL_MISMATCH")
        code, rec, f, _a = v3_run(v3_spec(purpose="thematic", test_id=tid0), apply=False)
        refused(rec, "TEST_LABEL_MISMATCH")
        code, rec, f, _a = v3_run(v3_spec(cell="M2|android|install"))
        refused(rec, "CELL_MISMATCH")
        assert not writes(f)

    @case("W24 tăng ngân sách camp người khai: 2,1 × thấp nhất 28 ngày → BUDGET_CUM_CAP; Σ ngân sách ENABLED ô vượt "
          "1,5 × → CELL_CEILING; giảm luôn qua")
    def _():
        d = wlog(tempfile.mkdtemp(dir=tmp), {"ts": ago(10), "outcome": "APPLIED", "field": "daily_budget",
                                             "campaign_id": "501", "before": 400_000.0, "after": 500_000.0,
                                             "action_id": "GA-ZZ-20261026-02"})
        f = v3_fake()
        code, rec, _ = camp_run(f, ["--daily-budget", "1200000", "--expect-before", "1000000"], 1_000_000, 1_200_000,
                                "daily_budget", terms=None, cid="501", log_dir=d)
        refused(rec, "BUDGET_CUM_CAP")
        f = v3_fake()
        f.camps["502"] = _camp(name="Cùng ô", budget=600_000 * MICROS)
        code, rec, _ = camp_run(f, ["--daily-budget", "1200000", "--expect-before", "1000000"], 1_000_000, 1_200_000,
                                "daily_budget", terms=None, cid="501", cells={"501": v3_cell(campaigns=["501", "502"])})
        refused(rec, "CELL_CEILING")
        assert not writes(f)
        code, rec, _ = camp_run(f, ["--daily-budget", "900000", "--expect-before", "1000000"], 1_000_000, 900_000,
                                "daily_budget", terms=None, cid="501", log_dir=d,
                                cells={"501": v3_cell(campaigns=["501", "502"], month_budget=1.0)})
        assert code == 0 and rec["outcome"] == "APPLIED", rec

    @case("W25 bật camp máy tạo mà ngân sách live đã khác lúc tạo → BUDGET_CHANGED_SINCE_CREATE")
    def _():
        d = wlog(tempfile.mkdtemp(dir=tmp), made_log())
        f = reg_fake(status="PAUSED", budget=300_000 * MICROS)
        code, rec, _ = camp_run(f, ["--status", "ENABLED", "--expect-before", "PAUSED"], "PAUSED", "ENABLED", "status",
                                terms=reg_terms(), log_dir=d)
        refused(rec, "BUDGET_CHANGED_SINCE_CREATE")
        f = reg_fake(status="PAUSED")
        code, rec, _ = camp_run(f, ["--status", "ENABLED", "--expect-before", "PAUSED"], "PAUSED", "ENABLED", "status",
                                terms=reg_terms(), log_dir=d)
        assert code == 0 and rec["outcome"] == "APPLIED", rec

    @case("W26 criterion / ad group trỏ camp thật (không phải id tạm) hoặc negative → OP_SCOPE; service ngoài "
          "SERVICE_ALLOWLIST → SERVICE_FORBIDDEN — 0 lời gọi")
    def _():
        f = v3_fake()
        api = Api(dict(_ZZ_CREDS), "1110000001", set(), transport=f, sleep=lambda s: None)
        real = "customers/1110000001/campaigns/501"
        bad_sets = (
            [{"campaignCriterionOperation": {"create": {"campaign": real, "negative": False,
                                                        "location": {"geoTargetConstant": "geoTargetConstants/1"}}}}],
            [{"adGroupOperation": {"create": {"resourceName": "customers/1110000001/adGroups/-3", "campaign": real,
                                              "name": "x", "status": "ENABLED"}}}],
            [{"campaignBudgetOperation": {"create": {"resourceName": "customers/1110000001/campaignBudgets/-1",
                                                     "amountMicros": "1"}}},
             {"campaignOperation": {"create": {"resourceName": "customers/1110000001/campaigns/-2",
                                               "campaignBudget": "customers/1110000001/campaignBudgets/-1"}}},
             {"campaignCriterionOperation": {"create": {"campaign": "customers/1110000001/campaigns/-2",
                                                        "negative": True,
                                                        "location": {"geoTargetConstant": "geoTargetConstants/1"}}}}],
            [{"adGroupAdOperation": {"create": {"adGroup": "customers/1110000001/adGroups/601", "ad": {}}}}])
        for ops in bad_sets:
            try:
                api.mutate_batch(ops, validate_only=True)
                raise AssertionError(f"không bị chặn: {ops}")
            except Refused as exc:
                assert exc.code == "OP_SCOPE", (exc.code, str(exc))
        for svc in ("recommendations:apply", "customers:mutate", "campaignSharedSets:mutate"):
            try:
                api._post(f"{api.base}/{svc}", {"operations": []})
                raise AssertionError(f"{svc} không bị chặn")
            except Refused as exc:
                assert exc.code == "SERVICE_FORBIDDEN", exc.code
        assert f.calls == [], f.kinds()
        assert set(SERVICE_ALLOWLIST) == set(REST_SERVICES.values()) and PARTIAL_FAILURE is False
        assert FORBIDDEN_OP_KEYS == (rm_key,) and FORBIDDEN_STATUS == ("REMOVED",)

    @case("W27 thuật ngữ test lấy từ TEST_PLAN trên sổ (HMAC); spec không mang thuật ngữ được; chữ không chứa thuật "
          "ngữ TEST_PLAN → copy_gate từ chối; thiếu phiếu đã xác nhận → COPY_GATE_UNAVAILABLE")
    def _():
        end = (_ST_NOW.date() + timedelta(days=21)).isoformat()

        def t(**kw):
            return v3_spec(purpose="test", test_id=tid0, planned_days=21, end_date=end, daily=200_000, **kw)
        code, rec, f, authz = v3_run(t(), extra_lines=plan_lines())
        assert code == 0 and rec["outcome"] == "APPLIED", rec
        assert authz.copy_v3_calls and authz.copy_v3_calls[-1][2] == ["Quiz Pro"], authz.copy_v3_calls
        code, rec, f, authz = v3_run(t(heads=["Học tiếng mỗi ngày", "Ôn tập nhanh"], descs=["Ôn bài dễ dàng"]),
                                     extra_lines=plan_lines())
        refused(rec, "COPY_GATE")
        code, rec, f, _a = v3_run(t(extra={"terms": ["Học"]}), apply=False)
        refused(rec, "SPEC_KEY_UNKNOWN")
        code, rec, f, _a = v3_run(t(), extra_lines=plan_lines()[:1])     # phiếu chưa xác nhận
        refused(rec, "COPY_GATE_UNAVAILABLE")
        assert not writes(f)

    @case("W28 hằng số writer: trần + trạng thái tạo + mẫu tên (một ca cho mỗi hằng số); end_date ↔ end_date_time")
    def _():
        assert (CREATE_CAMPAIGN_STATUS, CREATE_AD_GROUP_STATUS_IN_LIVE, CREATE_AD_GROUP_STATUS_IN_NEW_CAMPAIGN,
                CREATE_AD_STATUS) == ("PAUSED", "PAUSED", "ENABLED", "ENABLED")
        assert MAX_NEW_CAMPAIGNS == {"1d": 1, "7d": 3, "30d": 8} and MAX_NEW_AD_GROUPS == {"1d": 3, "7d": 10, "30d": 30}
        assert (TEST_SHARE_MAX, TEST_DAILY_MAX_X_CELL_DAILY, TEST_MAX_PLANNED_DAYS, MAX_BUDGET_CUM28_X,
                HARD_CELL_DAILY_CEILING_X, NEW_CAMPAIGN_BUDGET_MAX_X_CELL_DAILY) == (0.20, 0.5, 42, 2.0, 1.5, 1.1)
        assert (MAX_AD_GROUPS_PER_CLONE, MAX_AD_GROUPS_PER_CAMPAIGN, MAX_CRITERIA_PER_CLONE,
                MAX_STRUCT_STATUS_WRITES_1D, TEST_LOG_LOOKBACK_MONTHS) == (5, 50, 200, 20, 3)
        assert NEW_AD_HEADLINES == (2, 5) and NEW_AD_DESCRIPTIONS == (1, 5) and TEST_END_REQUIRED is True
        assert re.match(MACHINE_AD_GROUP_NAME_RE, "quiz_zh-Hant_ap1a2b3c4d") and \
            re.match(MACHINE_CAMPAIGN_NAME_RE, "[TEST] M2_ZZ_AND_quiz_ap1a2b3c4d")
        assert not re.match(MACHINE_CAMPAIGN_NAME_RE, "M2_ZZ_AND_quiz_ap1a2b3c4d")
        assert _end_date_time("2026-12-03") == "2026-12-02 23:59:59" and _end_date_of("2026-12-02 23:59:59") == \
            "2026-12-03" and _end_date_of("2037-12-30 23:59:59") is None and _end_date_of(None) is None
        sp = v3_spec(daily=600_000)
        ops = build_struct_ops("1110000001", {"campaign": dict(_camp_from_row(v3_fake()._row("501")), app_store="X"),
                                              "criteria": [], "ad_groups": [], "ads": [], "ad_group_criteria": []},
                               sp, "clone", [check_new_ad_text(sp["ad_groups"][0]["ad"])])[0]
        assert len(ops) == 4 and ops[1]["campaignOperation"]["create"]["status"] == "PAUSED"
        f = v3_fake()                                      # trần lệnh trạng thái 1 ngày
        d = wlog(tempfile.mkdtemp(dir=tmp), *[{"ts": ago(0, 1 + i % 5), "outcome": "APPLIED",
                                               "field": "ad_group_status", "action_id": f"GA-ZZ-20261105-{60 + i}",
                                               "after": {"ad_group_id": "601", "status": "PAUSED"}} for i in range(20)])
        e_on, e_off = {"ad_group_id": "601", "status": "ENABLED"}, {"ad_group_id": "601", "status": "PAUSED"}
        code, rec, _ = ent_run(f, ["--ad-group-status", "PAUSED", "--expect-before", "ENABLED"], e_on, e_off,
                               log_dir=d)
        refused(rec, "STRUCT_CAP_DAY")

    @case("W29 permit_message rẽ nhánh: lệnh tạo băm qua structops.struct_permit_message (= executor); lệnh trạng "
          "thái ad group gắn đúng thực thể (G ≠ G2); --create-test-campaign giữ nguyên đường cũ")
    def _():
        sp = v3_spec()
        argv = v3_argv(sp, apply=False) + ["--action-id", "GA-ZZ-20261105-21"]
        msg = permit_message(build_parser().parse_args(argv))
        want = _so().struct_permit_message(product="ZZ", customer_id="1110000001", campaign_id="501",
                                           field="campaign_clone", spec_sha256=_so().spec_sha256(sp),
                                           intent_key=ik0, action_id="GA-ZZ-20261105-21").decode("utf-8")
        assert msg == want, (msg, want)
        m1 = permit_message(build_parser().parse_args(ag_base + ["--ad-group-status", "PAUSED", "--expect-before",
                                                                 "ENABLED", "--action-id", "GA-ZZ-20261105-31"]))
        m2 = permit_message(build_parser().parse_args([x if x != "601" else "602" for x in ag_base] +
                                                      ["--ad-group-status", "PAUSED", "--expect-before", "ENABLED",
                                                       "--action-id", "GA-ZZ-20261105-31"]))
        assert m1 != m2 and json.loads(m1)["after"] == {"ad_group_id": "601", "status": "PAUSED"}, (m1, m2)
        m3 = permit_message(build_parser().parse_args(["--product", "ZZ", "--account", "1110000001", "--campaign-id",
                                                       "7001", "--end-date", "2026-11-28", "--expect-before", "none"]))
        assert json.loads(m3)["expect_before"] is None and json.loads(m3)["after"] == "2026-11-28", m3

    @case("W30 bật ad group test: lần đầu trong cam kết → qua; sau RESULT tạm dừng → TEST_FROZEN; test_budget_total "
          "vượt 20% → TEST_SHARE_CAP")
    def _():
        def ag_log(tbt):
            return {"ts": ago(4), "outcome": "APPLIED", "field": "ad_group_create", "action_id": "GA-ZZ-20261101-08",
                    "purpose": "test", "cell": "M1|android|install", "test_id": tid0, "planned_days": 21,
                    "test_budget_total": tbt, "created": {"campaign_id": "501", "ad_group_ids": ["8001"]}}

        def go(d):
            f = v3_fake()
            f.ad_groups["8001"] = {"campaign": "501", "name": "quiz_en_ap1a2b3c4d", "status": "PAUSED"}
            b, a2 = {"ad_group_id": "8001", "status": "PAUSED"}, {"ad_group_id": "8001", "status": "ENABLED"}
            argv = ["--product", "ZZ", "--account", "1110000001", "--campaign-id", "501", "--ad-group-id", "8001",
                    "--ad-group-status", "ENABLED", "--expect-before", "PAUSED", "--apply", "--reason", "bật test",
                    "--action-id", "GA-ZZ-20261105-32"]
            authz = _FakeAuthz(_ST_KEYS, v3_lines("GA-ZZ-20261105-32", "ad_group_status", b, a2, rule="STRUCT_ENABLE"))
            authz.cells = {"501": v3_cell()}
            code, rec, _ = run(argv + ["--permit", _st_permit(argv)], f, authz=authz, log_dir=d)
            return code, rec, f

        code, rec, f = go(wlog(tempfile.mkdtemp(dir=tmp), ag_log(3_000_000)))
        assert code == 0 and rec["outcome"] == "APPLIED" and rec["v3_checks"]["test_commitment"] == 3_000_000, rec
        code, rec, f = go(wlog(tempfile.mkdtemp(dir=tmp), ag_log(3_000_000),
                               {"ts": ago(1), "outcome": "APPLIED", "field": "ad_group_status",
                                "after": {"ad_group_id": "8001", "status": "PAUSED"}, "action_id": "GA-ZZ-20261104-09"}))
        refused(rec, "TEST_FROZEN")
        code, rec, f = go(wlog(tempfile.mkdtemp(dir=tmp), ag_log(7_000_000)))
        refused(rec, "TEST_SHARE_CAP")
        assert not writes(f)

    @case("W31 nodelete F2: camp máy tạo hơn 3 tháng (sổ writer 3 tháng không còn RESULT tạo): GIẢM ngân sách / HẠ "
          "tCPA → qua; NÂNG tCPA / TĂNG ngân sách → NOT_IN_CONTROL")
    def _():
        def old():
            return wlog(tempfile.mkdtemp(dir=tmp), made_log(days=130))  # RESULT tạo nằm ngoài cửa sổ 3 tháng
        code, rec, _ = camp_run(reg_fake(), ["--daily-budget", "300000", "--expect-before", "400000"], 400000, 300000,
                                "daily_budget", terms=reg_terms(), log_dir=old())
        assert code == 0 and rec["outcome"] == "APPLIED", rec
        code, rec, _ = camp_run(reg_fake(), ["--target-cpa", "9000", "--expect-before", "10000"], 10000, 9000,
                                "target_cpa", terms=reg_terms(), log_dir=old())
        assert code == 0 and rec["outcome"] == "APPLIED", rec
        f = reg_fake()
        code, rec, _ = camp_run(f, ["--target-cpa", "11000", "--expect-before", "10000"], 10000, 11000, "target_cpa",
                                terms=reg_terms(), log_dir=old())
        refused(rec, "NOT_IN_CONTROL")
        code, rec, _ = camp_run(f, ["--daily-budget", "440000", "--expect-before", "400000"], 400000, 440000,
                                "daily_budget", terms=reg_terms(), log_dir=old())
        refused(rec, "NOT_IN_CONTROL")
        assert not writes(f)

    @case("W32 money F4: mất sổ writer tháng 10 — mốc thấp nhất 28 ngày lấy `before` của lệnh đổi ngân sách trên sổ "
          "máy (HMAC) nên trần không bị nới; lệnh đó không đọc được giá trị trước → BUDGET_CUM_CAP; lệnh của camp khác "
          "không chặn")
    def _():
        def intent(cid, ts, before=400_000.0):
            return {"product": "ZZ", "customer_id": "1110000001", "campaign_id": cid, "field": "daily_budget",
                    "before": before, "after": (before or 0) * 1.2, "action_id": "GA-ZZ-20261020-02",
                    "event": "INTENT", "state": "INTENT", "ts": ts}
        nov_line = {"ts": ago(1), "outcome": "APPLIED", "field": "status", "campaign_id": "502", "after": "PAUSED",
                    "action_id": "GA-ZZ-20261104-01"}
        up = (["--daily-budget", "1100000", "--expect-before", "1000000"], 1_000_000, 1_100_000, "daily_budget")
        oct20 = "2026-10-20T03:00:00+00:00"

        def nov_only():
            return wlog(tempfile.mkdtemp(dir=tmp), nov_line)              # sổ writer tháng 10 đã mất
        f = v3_fake()
        code, rec, _ = camp_run(f, *up, terms=None, cid="501", log_dir=nov_only(), extra_lines=[intent("501", oct20)])
        refused(rec, "BUDGET_CUM_CAP")                                   # 1,1 tr > 2 × 400 nghìn (mốc từ sổ máy)
        assert not writes(f)
        code, rec, _ = camp_run(v3_fake(), *up, terms=None, cid="501", log_dir=nov_only(),
                                extra_lines=[intent("501", oct20, before=None)])
        refused(rec, "BUDGET_CUM_CAP")                                   # lệnh tháng mất sổ, không đọc được trước
        code, rec, _ = camp_run(v3_fake(), *up, terms=None, cid="501", log_dir=nov_only(),
                                extra_lines=[intent("502", oct20)])
        assert code == 0 and rec["outcome"] == "APPLIED", rec            # camp khác: 1,1 tr ≤ 2 × 1 tr
        # money F4 (vòng chốt): sổ máy MỚI (runner mới — chuỗi bắt đầu lại hôm nay) + sổ writer còn dòng cũ hơn (01/11)
        # + mất sổ writer tháng 10 → không biết các lần đổi ngân sách 08/10–31/10 → BUDGET_CUM_CAP; sổ máy phủ từ trước
        # cửa sổ, hoặc sản phẩm mới (sổ writer không có dòng nào cũ hơn sổ máy) → không chặn
        fresh = [{"event": "RUN_START", "ts": ago(0)}, {"event": "MANUAL_ORDER", "ts": ago(0), "detail": {}}]
        wl_nov = [{"ts": ago(4), "outcome": "APPLIED", "field": "daily_budget", "campaign_id": "501",
                   "before": 1_400_000.0, "after": 1_700_000.0}]
        try:
            ledger_budget_befores(fresh, "501", now=_ST_NOW, missing_months=["2026-10"], writer_lines=wl_nov)
            got = None
        except Refused as exc:
            got = exc.code
        assert got == "BUDGET_CUM_CAP", got
        assert ledger_uncovered_month([], ["2026-10"], now=_ST_NOW, writer_lines=wl_nov) is not None   # sổ máy trống
        assert ledger_uncovered_month([{"ts": ago(40)}], ["2026-10"], now=_ST_NOW, writer_lines=wl_nov) is None
        assert ledger_uncovered_month(fresh, ["2026-10"], now=_ST_NOW, writer_lines=()) is None   # sản phẩm mới
        assert ledger_uncovered_month(fresh, [], now=_ST_NOW, writer_lines=wl_nov) is None
        code, rec, _ = camp_run(v3_fake(), *up, terms=None, cid="501", log_dir=nov_only())
        assert code == 0 and rec["outcome"] == "APPLIED", rec            # sổ giả phủ 60 ngày → qua

    @case("W33 money F2: camp test 100 nghìn / ngày bị hạ còn 50 nghìn giữa kỳ, KHÔNG đọc được chi live → phần đã chạy "
          "tính theo mức LỚN NHẤT từng đặt (100 × 14 + 50 × 7 = 1,75 tr > trần 1,5 tr → TEST_SHARE_CAP)")
    def _():
        class _NoSpend:
            def search(self, *_a, **_k):
                raise RuntimeError("đọc chi lỗi (giả)")
        lines = [dict({"event": "RESULT", "product": "ZZ"}, **made_log(
                     "7060", purpose="test", days=14, daily_budget=100_000, test_id="GA-ZZ-20261022-9001",
                     end_date=(_ST_NOW.date() + timedelta(days=7)).isoformat())),
                 {"event": "RESULT", "product": "ZZ", "ts": ago(2), "outcome": "APPLIED", "field": "daily_budget",
                  "campaign_id": "7060", "before": 100_000, "after": 50_000, "action_id": "GA-ZZ-20261103-04"}]
        ct = {"cell": "M1|android|install", "month_budget": 7_500_000}         # trần 20% = 1,5 tr
        try:
            total = check_test_commitment(_NoSpend(), ct, lines, [], now=_ST_NOW)
            got = f"không từ chối (cam kết {total:,.0f})"
        except Refused as exc:
            got = exc.code
        assert got == "TEST_SHARE_CAP", got
        ct2 = {"cell": "M1|android|install", "month_budget": 10_000_000}       # trần 2 tr ≥ 1,75 tr
        assert check_test_commitment(_NoSpend(), ct2, lines, [], now=_ST_NOW) == 1_750_000

    # ------------------------------------------- tài khoản đăng nhập trực tiếp (google_ads_direct_access) mọi đường
    yacct = "2220000001"
    ybase = ["--product", "YY", "--account", yacct, "--campaign-id", "601"]

    def yfake(currency="XYZ"):
        """Google giả của YY: lời gọi tới tài khoản trực tiếp mà mang header MCC → 403 như Google thật."""
        f = _FakeAds({"601": _camp(app="com.example.yy", budget_res=f"customers/{yacct}/campaignBudgets/1")},
                     currency=currency)
        f.ads["801"] = {"campaign": "601", "headlines": list(H0), "descriptions": list(D0)}
        f.direct_403 = {yacct}
        return f

    def no_mcc(f):
        return bool(f.calls) and all("login-customer-id" not in c["headers"] for c in f.calls)

    yaid = "GA-YY-20261105-07"

    def yledger(before, after):
        b = {"ad_id": "801", "field_type": "HEADLINE", "texts": list(before)}
        af = {"ad_id": "801", "field_type": "HEADLINE", "texts": list(after)}
        ln = {"product": "YY", "customer_id": yacct, "campaign_id": "601", "field": TEXT_FIELD, "before": b,
              "after": af, "action_id": yaid, "rule_id": "TEXT_SWAP", "parent_id": None}
        return [dict(ln, seq=1, event="PROPOSED", state="PENDING_VETO"), dict(ln, seq=2, event="APPROVED", state="APPROVED"),
                dict(ln, seq=3, event="INTENT", state="INTENT")]

    def ywrites():
        """(tên đường, argv, Google giả, nguồn uỷ quyền) — đủ 4 đường ghi THẬT của writer trên tài khoản trực tiếp."""
        out = [("lệnh tay mã 6 số (trạng thái)", ybase + ["--status", "PAUSED", "--expect-before", "ENABLED", "--apply",
                                                          "--reason", "x", "--manual-order", "TesterA"], yfake(), "auto"),
               ("executor giấy phép (tCPA)", ybase + ["--target-cpa", "10500", "--expect-before", "10000", "--apply",
                                                      "--reason", "kiểm thử", "--action-id", "GA-YY-20261105-01"],
                yfake(), "auto"),
               ("tạo camp thử", ["--product", "YY", "--account", yacct, "--create-test-campaign", "--app-id",
                                 "com.example.yy", "--name", "probe", "--daily-budget", "50000", "--apply", "--reason",
                                 "kiểm thử", "--manual-order", "TesterA"], yfake("VND"), "auto")]
        targs = ybase + ["--text-swap", "--ad-id", "801", "--field-type", "HEADLINE", "--text-file", tfile(H0, H1),
                         "--apply", "--reason", "TEXT_SWAP kiểm thử", "--action-id", yaid]
        targs, taz = tauth(targs, yledger(H0, H1))
        out.append(("thay chữ executor", targs, yfake(), taz))
        return out

    @case("98 tài khoản direct_access: lệnh tay · executor · tạo camp thử · thay chữ đều ghi được, KHÔNG một lời gọi "
          "nào mang login-customer-id (Google giả trả 403 nếu có)")
    def _():
        for what, argv, f, az in ywrites():
            code, rec, _ = run(argv, f, authz=az)
            assert code == 0 and rec["outcome"] == "APPLIED" and rec["account"] == yacct, (what, rec)
            assert f.kinds().count("real") == 1 and "validate" in f.kinds() and no_mcc(f), (what, f.kinds())
        f = yfake()
        code, rec, _ = run(ybase + ["--text-swap", "--ad-id", "801", "--field-type", "HEADLINE", "--text-file",
                                    tfile(H0, H1)], f, authz=_FakeAuthz())
        assert code == 0 and rec["outcome"] == "DRY_RUN_OK" and no_mcc(f), (rec, f.kinds())

    @case("99 (đối chứng) cùng tài khoản mà projects.json bỏ cờ direct_access → header MCC → 403, 0 lệnh ghi thật; "
          "tài khoản qua MCC vẫn gửi header trên đường tạo camp + thay chữ")
    def _():
        mcc_projects = dict(_ZZ_PROJECTS, YY={k: v for k, v in _ZZ_PROJECTS["YY"].items()
                                              if k != "google_ads_direct_access"})
        for what, argv, f, az in ywrites():
            _, rec, _ = run(argv, f, authz=az, projects=mcc_projects)
            assert rec["outcome"] != "APPLIED" and "real" not in f.kinds(), (what, rec["outcome"], f.kinds())
            assert f.calls and all(c["headers"].get("login-customer-id") == "9990000000" for c in f.calls), what
            assert "403" in str(rec["error"] or ""), (what, rec["error"])
        f = cfake()
        run(cbase, f)
        assert f.calls and all(c["headers"].get("login-customer-id") == "9990000000" for c in f.calls), f.kinds()
        f = tfake()
        run(targv(H0, H1), f, authz=_FakeAuthz())
        assert f.calls and all(c["headers"].get("login-customer-id") == "9990000000" for c in f.calls), f.kinds()

    @case("100 chìa HAI lớp (google_ads_creds, như google_ads_pull): local chỉ developer_token + refresh_token, lớp "
          "commit có client_id/secret → auth đủ khoá; local kiểu cũ đủ khoá vẫn thắng; thiếu client_id ở cả hai lớp → "
          "NO_CREDENTIALS trước khi mở kết nối (không KeyError)")
    def _():
        g = globals()
        old = g["CRED"], g["CRED_SHARED"]
        d = Path(tempfile.mkdtemp(dir=tmp))
        try:
            g["CRED"], g["CRED_SHARED"] = d / "local.json", d / "shared.json"
            g["CRED"].write_text(json.dumps({"developer_token": "dev", "refresh_token": "rt"}), encoding="utf-8")
            g["CRED_SHARED"].write_text(json.dumps({"_note": "chú thích", "client_id": "cid", "client_secret": "cs",
                                                    "api_version": "v99"}), encoding="utf-8")
            c = load_creds()
            assert [c.get(k) for k in CRED_REQUIRED] == ["cid", "cs", "rt", "dev"] and "_note" not in c, c
            assert "api_version" not in c, "khoá khác của lớp commit (api_version) không được đổi hành vi writer"
            sent = []

            def tr(url, **kw):
                sent.append(dict(kw.get("data") or {}))
                return 200, json.dumps({"access_token": "at"}), {}
            api = Api(c, "1110000001", set(), transport=tr, sleep=lambda s: None)
            api.auth()
            assert api.token == "at" and sent and sent[0].get("client_id") == "cid", sent
            g["CRED"].write_text(json.dumps({"developer_token": "dev", "refresh_token": "rt", "client_id": "cu",
                                             "client_secret": "csu"}), encoding="utf-8")
            assert load_creds()["client_id"] == "cu"
            g["CRED"].write_text(json.dumps({"developer_token": "dev", "refresh_token": "rt"}), encoding="utf-8")
            g["CRED_SHARED"].unlink()
            try:
                load_creds()
                raise AssertionError("thiếu client_id / client_secret ở cả hai lớp mà load_creds không từ chối")
            except Refused as exc:
                assert exc.code == "NO_CREDENTIALS" and "client_id" in str(exc), (exc.code, str(exc))
        finally:
            g["CRED"], g["CRED_SHARED"] = old

    for name, ok, msg in results:
        print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"\n      → {msg}" if msg else ""))
    n_ok = sum(1 for _, ok, _ in results if ok)
    print(f"selftest google_ads_update: {n_ok}/{len(results)} PASS")
    return 0 if n_ok == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
