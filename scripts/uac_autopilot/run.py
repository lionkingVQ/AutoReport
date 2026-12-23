"""run — CLI của UAC Autopilot. Chủ: integrator.

    python scripts/uac_autopilot/run.py --product <MÃ> <lệnh> [tuỳ chọn]

Lệnh: preflight · pull · plan · notify · poll · execute · watch · pacing · reconcile · rollback · kill · resume ·
status · report · replay · install · uninstall · manual-confirm · export · digest · selftest. Hợp đồng: contract.md
§4.16 (trình tự một lượt, slot giờ chạy).

- `pull --assets` (lịch ASSETS thứ Hai 09:00, thử lại 09:10/09:20): chỉ nhóm asset tuần (asset_performance 7 ngày,
  asset_content, ad_strength, recommendation chỉ đọc) → facts.load_assets → D12 / brief R9_ASSET.
- Preset cấp tài khoản (ACCOUNT_LEVEL_PRESETS) kéo MỘT lần mỗi tài khoản mỗi ngày cho mọi sản phẩm: sản phẩm sau cùng
  tài khoản thấy dấu kéo xong (`.autopilot-runtime/pull-done/`, dưới khoá kéo chung) thì bỏ qua — chỉ khi file của chính
  nó còn và dấu không phải của chính nó ở lượt LỊCH chưa RUN_DONE (dấu của lệnh `pull`/ASSETS dùng lại khi file còn
  tươi — lượt thử lại 09:10/09:20 không kéo lại); `pull --force` bỏ qua mọi dấu.
- `digest` (chỉ máy giữ khoá, lịch DIGEST thứ Hai 09:40, thử lại 09:50/09:55): thư tổng tuần "bạn đã duyệt …" cho từng người
  duyệt, mỗi tuần một lần/người (dòng NOTIFIED kind=WEEKLY_DIGEST); gửi lỗi một người không chặn người khác, lượt thử
  lại chỉ gửi người còn thiếu.
- Mọi lượt `execute --slot MAIN` và `preflight`: kiểm chìa Google Ads (token_health — một truy vấn đọc/tài khoản);
  hỏng → cảnh báo (AUTH = P1) + lượt đó SHADOW, không mở đường ghi. Lỗi tạm (mạng/5xx/hết giờ, không AUTH) → dò lại
  một lần; vẫn lỗi mà còn lượt thử lại → hoãn cả lượt (không RUN_DONE) cho lượt 10:20/11:00 chạy trọn ngày.
- Thư ngày: một thư mỗi (ngày, slot) — dòng NOTIFIED kind=DAILY chặn gửi lại.
- `replay`: ảnh chụp cài đặt từng ngày dựng NGƯỢC từ lịch sử thay đổi (giao diện + API); bước người/công cụ trong ngày
  được phân lớp như lệnh máy + soát trần cứng writer (vụ nhân đôi tCPA phải ra CẤM).

- `manual-confirm` (chỉ máy giữ khoá): phát mã 6 số cho MỘT lệnh tay, gửi tới email của chính người ra lệnh qua
  hộp thư của máy, ghi dòng MANUAL_ORDER (không mã, không email); mã không bao giờ in ra. Hạn 30 phút.
- `export` (chỉ máy giữ khoá, lịch thứ Hai 09:30): bản xuất sổ đã làm sạch cho báo cáo UA tuần + learning loop.
- Đề nghị KICHHOAT (lượt MAIN/POLL/ADHOC, chỉ máy giữ khoá — request_activation): sản phẩm NOT_ACTIVATED /
  HASH_MISMATCH theo mã KHOÁ (control_sha + approvers_sha — D5) → máy TỰ gửi thư 1/2 (thay đổi đọc được, không mã) +
  thư 2/2 (mã) tới người T3 hiệu lực, Cc always_cc; một lần mỗi bộ mã khoá (nhắc lại sau approval.renotify_days khi mã
  hết hạn). Không cần khai khối `activation` trong control. Máy không bao giờ tự kích hoạt — chỉ thư KICHHOAT của
  người T3 ghi CONTROL_ACTIVATE.

- `plan` / `report` LUÔN ở chế độ chỉ đề xuất (P0.5): không ghi sổ, không gửi thư, không gọi Google. `--out <thư mục>`
  ghi JSON quyết định + báo cáo .md + bản dựng email vào thư mục đó (không đụng cây sản phẩm).
- `execute --slot MAIN|AUTO_UP|REFRESH|PACING|QUALITY` = trọn một lượt của lịch chạy; `poll` = lượt 30 phút (đọc thư duyệt →
  thực thi). Các lệnh có bước ghi (execute, poll, rollback, resume) bị google_ads_write_guard chặn khi gọi từ phiên
  Claude — chỉ tiến trình theo lịch (Task Scheduler của người dùng trên máy giữ khoá) chạy chúng.
- Quyền chạy (D3 — nhiều máy, 14/11/2026): máy GIỮ KHOÁ (GG, MÃ) còn hạn trong sổ khoá chung `autopilot-claims`
  (scripts/autopilot_core/claims.py; config.claim_hold). Máy không giữ khoá: chế độ báo cáo (dry_run) — không ghi sổ,
  không gửi thư, không mở client Google (G03). Lượt execute/poll gia hạn khoá + đẩy bản sao sổ (claims.heartbeat — chỉ
  ghi khi nhịp tim cũ hơn heartbeat_hours) TRƯỚC khi đọc khoá; mất mạng → dùng khoá đã lưu còn hạn.
- `install [--yes] [--mailbox NHÃN] [--handle H] [--takeover --reason "…"]` (D8): (1) .autopilot-runtime/machine.json
  (2) khoá HMAC của máy (3) xin khoá (GG, MÃ) — máy khác đang giữ → dừng, nêu ai giữ (4) nhập bản sao sổ của máy
  trước (D4) (5) đăng ký Task Scheduler cho NGƯỜI DÙNG HIỆN TẠI (Interactive, không mật khẩu, không admin) (6)
  .autopilot-runtime/installed.json (7) core.hooksPath=.githooks (8) xin khoá (GG, LOOP) nếu trống. `uninstall [--yes]
  [--reason "…"]`: gỡ đúng các task đã ghi, đẩy bản sao sổ cuối, nhả khoá (lỗi mạng → task vẫn gỡ, in lệnh thử lại).
- Năng lực ghi (D7) tính TRƯỚC khi lập kế hoạch: WRITE_OK | NOT_HOLDER | NO_HMAC | NO_WRITE_KEY | NO_BOT_IDENTITY —
  khác WRITE_OK → lượt tối đa SHADOW, một dòng rõ trong báo cáo, mã thoát 0 (không chết lượt).
- Mã engine đổi (D5): engine_sha khác lần SELFCHECK_OK cuối → dòng ENGINE_UPDATE → tự kiểm (selftest engine trong
  tiến trình con, ≤ 15 phút) → đạt: SELFCHECK_OK, chạy thường; trượt / quá giờ: SELFCHECK_FAIL, lượt CHỈ giảm / phanh /
  dừng + cảnh báo P1. policy_sha đổi → POLICY_UPDATE (tóm tắt khoá nới / siết), báo trong thư ngày, KHÔNG chặn.
- Mọi lượt đọc lệnh DUNG trong hộp thư HIỆU LỰC của máy (machine.json → projects.json, D6) TRƯỚC TIÊN; RUN_DONE
  trong sổ chống trùng lượt. Thư ngày ghi rõ hộp nhận DUNG, luôn Cc always_cc (thiếu email → P1 trong báo cáo).

Chất lượng user kéo 1 LẦN/TUẦN (LuongTD chốt 07/11/2026): lượt QUALITY (global.quality.weekly_run, mặc định thứ
Năm 13:45) kéo GA4 tuần cohort T2–CN vừa xong (`bq_extract.py --only uac_quality --period <T2>:<CN>` → --week),
phân tích, ghi đề xuất hoàn theo chất lượng (R2) — không gọi Google, không gửi thư. MAIN/REFRESH không kéo GA4.

Trình tự lượt MAIN (10:00): preflight → hộp thư (DUNG trước) → pull Google (máy giữ khoá) → facts.load_facts →
facts.integrity_gate → stats.campaign_metrics/cell_metrics → quality.assess_all → diagnose.diagnose →
watch.due/evaluate (+ đề xuất hoàn) → policy.plan → guards.round_safe → classify.classify → guards.evaluate(PLAN) →
classify.initial_state → ledger (PROPOSED/CLASSIFIED) → executor.execute_due → reconcile → report.build_decisions →
report.narrative → report.render_markdown → email_report.uac_daily + approvals.build_proposal_email → RUN_DONE.

File chạy trực tiếp: KHÔNG `from __future__`, khối BOOTSTRAP (types.BOOTSTRAP_SNIPPET) đứng trước mọi import.
"""
import os as _os, sys as _sys  # BOOTSTRAP — gỡ thư mục gói khỏi sys.path (types.py trùng tên module chuẩn)
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_sys.path[:] = [p for p in _sys.path
                if _os.path.normcase(_os.path.abspath(p or _os.curdir)) != _os.path.normcase(_HERE)]
_SCRIPTS = _os.path.dirname(_HERE)
if _SCRIPTS not in _sys.path:
    _sys.path.insert(0, _SCRIPTS)

import argparse  # noqa: E402
import dataclasses  # noqa: E402
import getpass  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
import platform  # noqa: E402
import re  # noqa: E402
import secrets  # noqa: E402
import statistics  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from datetime import date, datetime, timedelta, timezone  # noqa: E402
from pathlib import Path  # noqa: E402
from typing import Any, Callable, Iterable, Mapping, Optional, Sequence  # noqa: E402

from autopilot_core import activation as _CORE_ACT  # noqa: E402
from autopilot_core import imapbox as _IMAPBOX  # noqa: E402
from autopilot_core import schedule as _CORE_SCHEDULE  # noqa: E402
from autopilot_core import runner as _CORE_RUNNER  # noqa: E402
from autopilot_core import receipts as _CORE_RECEIPTS  # noqa: E402
from autopilot_core import networks as _NET_MB  # noqa: E402
from autopilot_core import people as _PEOPLE  # noqa: E402
from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import (account_state, approvals, classify, config, diagnose, facts, guards,  # noqa: E402
                           kpi_feasibility, ledger, policy as policy_mod, quality, reconcile, report, stats,
                           text_swap, token_health, value_guard, watch)

COMMANDS = ("preflight", "pull", "plan", "notify", "poll", "execute", "watch", "pacing", "reconcile", "rollback",
            "kill", "resume", "status", "report", "replay", "install", "uninstall", "manual-confirm", "export", "digest",
            "selftest")
SLOTS = {"MAIN": T.RunSlot.MAIN, "POLL": T.RunSlot.POLL, "AUTO_UP": T.RunSlot.AUTO_UP,
         "REFRESH": T.RunSlot.REFRESH, "PACING": T.RunSlot.PACING, "QUALITY": T.RunSlot.QUALITY,
         "ADHOC": T.RunSlot.ADHOC}
SCRIPTS_DIR = Path(_SCRIPTS)
_CORE_NETWORK = config.CORE_NETWORK      # "GG" — mã network của engine này trong autopilot_core
CODE_ROOT = SCRIPTS_DIR.parent
_HASH_KEYS = ("control_sha", "policy_sha", "engine_sha", "approvers_sha")
QUALITY_LOOKBACK_DAYS = 120          # đủ 8 tuần nền + tuần chấm + độ chín R3
FREEZE_LOOKBACK_DAYS = 35
FREEZE_LOOKAHEAD_DAYS = 35
PULL_DAILY_DAYS = 7                  # lượt thường: kéo lại D-7…D-1 (ngày cũ đã có file)
PULL_BACKFILL_DAYS = 60              # lần đầu: windows.facts_days
QUALITY_BACKFILL_WEEKS_DEFAULT = 8   # lần đầu: quality.baseline_weeks lượt trích tuần (mỗi tuần một lượt)
PULL_TIMEOUT_S = 1800
VALUE_PULL_SCRIPT = "powerbi_api_pull.py"   # lệnh kéo BusMetrics của phanh giá trị (hỏng không chặn RUN_DONE)
# (preset, có cửa sổ ngày, cờ thêm) — một lượt cho MỖI tài khoản, kéo theo app (--by-app)
PULL_PRESETS: tuple[tuple[str, bool, tuple[str, ...]], ...] = (
    ("campaign_daily", True, ()),
    ("campaign_settings", False, ()),
    ("campaign_conv_action_daily", True, ()),
    ("change_events", False, ()),
    ("campaign_network_daily", True, ()),
    ("adgroup_network_daily", True, ()),
    ("geo_daily", True, ("--geo-presence-only",)),
    # cấu hình conversion_action (cấp tài khoản, --by-app tách theo app_id của action): băm CONV_ACTION_HASH mỗi ngày
    ("conversion_action", False, ()),
    # cây live camp → ad group → ad + asset (SPEC v3 §A.5.3-d/-j, CHỈ ĐỌC): tên đích, "cái cuối cùng", media thuộc sản
    # phẩm, ad DISAPPROVED — facts.load_tree bỏ bản chụp cũ hơn 3 ngày
    ("ad_groups", False, ()),
    ("ad_group_ad_media", False, ()),
)
# Lượt ASSETS hằng tuần (thứ Hai, trước EXPORT/MAIN): số asset 7 ngày (backfill 14) + nội dung/trạng thái duyệt +
# ad strength + recommendation (CHỈ ĐỌC) → facts.load_assets → diagnose D12 / R9_ASSET. Lượt MAIN không kéo nhóm này.
ASSET_PULL_PRESETS: tuple[tuple[str, bool, tuple[str, ...]], ...] = (
    ("asset_performance", True, ()),
    ("asset_content", False, ()),
    ("ad_strength", False, ()),
    ("recommendation", False, ()),
)
ASSET_PULL_DAYS = 7
ASSET_BACKFILL_DAYS = 14
# Chữ theo ad (đòn thay chữ, SPEC v2 §E) — chỉ kéo khi control có camp bật `text_assets` (pull_commands)
TEXT_PULL_PRESET: tuple[str, bool, tuple[str, ...]] = ("ad_text", False, ())
# Preset CẤP TÀI KHOẢN (plan §7: kéo một lần mỗi TÀI KHOẢN, không mỗi sản phẩm): một lượt `--by-app` ghi file có ngày
# cho MỌI sản phẩm dùng tài khoản đó và không ghi sổ riêng nào của sản phẩm chạy lệnh → sản phẩm thứ hai cùng tài
# khoản, cùng ngày, cùng cửa sổ bỏ qua (dấu kéo xong `.autopilot-runtime/pull-done/`, đọc + ghi dưới khoá kéo chung).
# Preset ngày (campaign_daily, conv_action_daily, network/adgroup/geo) và change_events KHÔNG thuộc nhóm này: chúng
# ghi sổ độ phủ `_pull_coverage.json` của CHÍNH sản phẩm chạy lệnh — cổng toàn vẹn (DAILY_COVERAGE,
# CHANGE_EVENTS_TODAY) của từng sản phẩm đọc sổ đó, nên mỗi sản phẩm vẫn tự kéo.
ACCOUNT_LEVEL_PRESETS = frozenset({"campaign_settings", "conversion_action", "asset_content", "ad_strength",
                                   "recommendation", "asset_performance", "ad_groups", "ad_group_ad_media"})
PULL_DONE_REL = (".autopilot-runtime", "pull-done")
PULL_DONE_KEEP_DAYS = 14
DIGEST_DAYS = 7
# dòng NOTIFIED của thư tổng tuần (detail.kind): ý định gửi → đã gửi | gửi lỗi (at-most-once, xem weekly_digest)
DIGEST_SENT, DIGEST_SENDING, DIGEST_FAILED = "WEEKLY_DIGEST", "WEEKLY_DIGEST_SENDING", "WEEKLY_DIGEST_FAILED"
# Lịch chạy (giờ theo global.schedule_tz): MỘT sổ lịch cho mọi engine trên một máy (scripts/autopilot_core/schedule.py
# — UAC giữ nguyên giờ cũ, ASA lệch phút; kiểm trùng phút xuyên engine khi install). Mỗi job đọc DUNG trước tiên;
# RUN_DONE chống chạy trùng khi thử lại.
# MAIN kéo số Google trước cổng toàn vẹn; REFRESH không kéo gì. GA4 chất lượng chỉ kéo ở lượt QUALITY 1 lần/tuần — thứ/giờ
# đọc từ global.quality.weekly_run (`schedule(policy)`). LOOP (thứ Hai 11:20) = learning loop tuần
# (scripts/autopilot_core/loop_job.py, không phải run.py).
SCHEDULE = _CORE_SCHEDULE.jobs(_CORE_NETWORK)
_CRON_DOW = {"Monday": 1, "Tuesday": 2, "Wednesday": 3, "Thursday": 4, "Friday": 5, "Saturday": 6, "Sunday": 0}
_DOW_LONG = {"MON": "Monday", "TUE": "Tuesday", "WED": "Wednesday", "THU": "Thursday", "FRI": "Friday",
             "SAT": "Saturday", "SUN": "Sunday"}
QUALITY_RETRY_MINUTES = (0, 20, 60)  # lượt QUALITY + 2 lần thử lại (kéo hỏng / tuần chưa chín → chưa RUN_DONE)
QUALITY_CATCHUP_WEEKS = 2            # lượt thường xét tuần sẵn sàng + tuần trước đó (tuần lỡ kéo được bù tuần sau)


def _hhmm_plus(t: str, minutes: int) -> str:
    h, m = (int(x) for x in t.split(":"))
    tot = min(h * 60 + m + int(minutes), 23 * 60 + 59)
    return f"{tot // 60:02d}:{tot % 60:02d}"


def schedule(policy: Optional[T.PolicyBundle]) -> tuple[dict[str, Any], ...]:
    """SCHEDULE với lượt QUALITY lấy thứ/giờ từ global.quality.weekly_run (thiếu → mặc định trong SCHEDULE)."""
    wr = (((policy.global_ if policy is not None else None) or {}).get("quality") or {}).get("weekly_run") or {}
    out = []
    for job in SCHEDULE:
        j = dict(job)
        if j.pop("from_policy", None) and wr.get("dow") in _DOW_LONG and wr.get("time"):
            j["weekday"] = _DOW_LONG[wr["dow"]]
            j["times"] = [_hhmm_plus(str(wr["time"]), m) for m in QUALITY_RETRY_MINUTES]
        out.append(j)
    return tuple(out)
# D5 — tự kiểm khi mã engine đổi: selftest engine trong tiến trình con (giới hạn giờ). Biến môi trường đánh dấu "đang ở
# trong selftest" — selftest.py đặt cho chính nó → mọi _dispatch chạy bên trong selftest (và tiến trình tự kiểm) KHÔNG
# lồng thêm một lượt tự kiểm.
SELFCHECK_ENV = "UAC_AUTOPILOT_SELFCHECK_CHILD"
SELFCHECK_TIMEOUT_S = 900          # ~15 phút (D5)
SELFCHECK_RETRY_HOURS = 24         # tự kiểm trượt cho một mã engine → không chạy lại trong 24 giờ (lượt POLL 30')
SELFCHECK_ALERT = "SELFCHECK"
POLICY_UPDATE_EVENT, ENGINE_UPDATE_EVENT = "POLICY_UPDATE", "ENGINE_UPDATE"
SELFCHECK_OK_EVENT, SELFCHECK_FAIL_EVENT = "SELFCHECK_OK", "SELFCHECK_FAIL"


# ============================================================================ phiên chạy
@dataclasses.dataclass
class Session:
    """Mọi thứ một lượt cần, dựng MỘT lần ở đầu lượt (đọc lỗi = chế độ báo cáo, không ghi)."""
    code: str
    run: T.RunContext
    ctx: T.ProductCtx
    control: T.ControlFile
    policy: T.PolicyBundle
    keys: dict[str, bytes]
    directory: Optional[T.ApproversDirectory]
    lines: list[dict[str, Any]]
    ledger: T.LedgerState
    activation: T.Activation
    kill: T.KillState
    mode: T.Mode
    report_only: bool
    account_tz: str
    out_dir: Optional[Path] = None
    bot_identities: list[str] = dataclasses.field(default_factory=list)
    worktree: tuple[Optional[bool], Optional[str]] = (None, None)
    notes: list[str] = dataclasses.field(default_factory=list)
    alerts: list[dict[str, Any]] = dataclasses.field(default_factory=list)
    data_gaps: list[dict[str, Any]] = dataclasses.field(default_factory=list)
    written: list[dict[str, Any]] = dataclasses.field(default_factory=list)   # dòng sổ lượt này đã ghi
    pending_rollbacks: list[dict[str, Any]] = dataclasses.field(default_factory=list)  # HOAN chờ dựng action
    pending_kills: list[dict[str, Any]] = dataclasses.field(default_factory=list)      # KILL của DUNG HOAN (ghi sau hoàn)
    stop_rollback_ids: list[str] = dataclasses.field(default_factory=list)             # action hoàn của DUNG HOAN
    force_shadow: bool = False      # lượt này tối đa SHADOW (chìa Google hỏng) — giữ qua mọi lần đọc lại sổ
    mailbox_conflict: Optional[str] = None   # UAC/ASA của sản phẩm đọc hai hộp thư khác nhau (networks.mailbox_conflict)
    # bộ hiểu câu trả lời tự nhiên (SPEC v2 §D): None = tự chọn (`claude -p` thật nếu máy có lệnh `claude`);
    # selftest gán autopilot_core.nl_intent.FakeClassifier — KHÔNG gọi LLM thật
    nl_classifier: Any = None
    # bộ sinh ứng viên chữ quảng cáo (SPEC v2 §E, copygen): None = lượt này KHÔNG sinh chữ (chỉ báo chỗ thay). Lượt
    # MAIN/ADHOC của máy giữ khoá gán bộ sinh thật (`claude -p` không công cụ) khi có camp bật đòn chữ; selftest gán
    # copygen.FakeGenerator. `text_cache` nhớ ứng viên theo gói dữ liệu trong phiên (analyze chạy nhiều lần một lượt).
    text_generator: Any = None
    text_cache: dict[str, Any] = dataclasses.field(default_factory=dict)
    # SPEC v3 I19: `control` là bản HIỆU LỰC (config.effective_control trên phần sổ đã kiểm HMAC — camp / ad group máy
    # tạo đăng ký qua STRUCT_CREATED), dựng MỘT lần mỗi lần nạp sổ và truyền cho facts, policy, quality, classify,
    # guards, executor, watch, report; `control_file` = control file nguyên văn (cùng control.sha)
    control_file: Optional[T.ControlFile] = None
    # Hộp thư bot không dùng được ở lượt này (token hết hạn / hộp chưa gắn / Gmail lỗi — T.MailboxError khi đọc thư):
    # lý do ≠ "" → cảnh báo P1, lượt này CHỈ GIẢM (đóng băng mọi lệnh tăng, chỉ chạy lệnh chiều giảm), không gửi thư
    # nữa. Không bao giờ dừng ngang lượt trước phanh (mailbox_unavailable).
    mailbox_down: str = ""
    bot_mailbox_addr: str = ""      # địa chỉ thật của hộp thư bot (Gmail profile), nhớ trong lượt
    # nhiều máy (14/11/2026): khoá sản phẩm (D3), worktree đường ghi (D5/G05), tự kiểm engine (D5/G04), trần dùng chung
    # (D7/G16/G24), năng lực ghi (D7) — gắn vào GuardContext ở gctx_for
    claim_hold: Any = None          # claims.HoldResult (GG, MÃ) lúc mở phiên; None = selftest tiêm is_runner
    worktree_dirty: Optional[list[str]] = None   # file ĐƯỜNG GHI đang sửa dở; None = không đọc được git
    account_holders: Optional[dict[str, int]] = None   # {customer_id: số máy giữ khoá cùng tài khoản}
    api_holders: Optional[int] = None                    # số máy giữ khoá GG (quota API dùng chung)
    engine_selfcheck: Optional[bool] = None    # None = không theo dõi; False = mã engine mới chưa tự kiểm đạt
    write_capability: str = ""                 # executor.WRITE_OK | NOT_HOLDER | NO_HMAC | NO_WRITE_KEY | NO_BOT_IDENTITY
    write_capability_why: str = ""

    @property
    def can_write(self) -> bool:
        """Được ghi sổ / gửi thư: máy GIỮ KHOÁ (GG, sản phẩm) — `run.is_runner` (tên cũ) —, không dry_run, đủ khoá sổ."""
        return bool(self.run.is_runner and not self.run.dry_run and self.keys.get("ledger"))

    @property
    def hashes(self) -> dict[str, str]:
        return {k: str(self.activation.computed.get(k) or "") for k in _HASH_KEYS}


def _zone(name: str):
    from zoneinfo import ZoneInfo
    return ZoneInfo(name)


def _account_tz(control: T.ControlFile, policy: T.PolicyBundle) -> tuple[str, bool]:
    """(múi giờ ngày dữ liệu, có khai trong control?) — thiếu thì dùng global.schedule_tz (ghi chú khoảng trống)."""
    if control.time_zone:
        return str(control.time_zone), True
    return str((policy.global_ or {}).get("schedule_tz") or "UTC"), False


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds")


def _parse_iso(s: Any) -> Optional[datetime]:
    if not s:
        return None
    try:
        d = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def _load_keys(create: bool = False) -> tuple[dict[str, bytes], list[str]]:
    keys: dict[str, bytes] = {}
    missing: list[str] = []
    for name in T.SECRET_KEY_NAMES:
        try:
            keys[name] = config.load_secret_key(name, create=create)
        except T.ConfigError:
            missing.append(name)
    return keys, missing


def open_session(code: str, *, slot: T.RunSlot = T.RunSlot.ADHOC, now: Optional[datetime] = None,
                 dry_run: bool = False, report_only: bool = False, out_dir: Optional[Path] = None,
                 is_runner: Optional[bool] = None, host: Optional[str] = None, user: Optional[str] = None,
                 worktree: Optional[tuple[Optional[bool], Optional[str]]] = None,
                 bot_identities: Iterable[str] = (), holds: Optional[Callable[..., Any]] = None,
                 fetch_claim: bool = False, claims_view: Optional[Sequence[Mapping[str, Any]]] = None) -> Session:
    """Dựng phiên. Quyền chạy (D3) = máy GIỮ KHOÁ (GG, sản phẩm) còn hạn trong sổ khoá chung (config.claim_hold —
    `holds` tiêm được; `fetch_claim` = fetch nhánh khoá trước khi đọc, mặc định đọc ref đã fetch). Máy giữ khoá: nạp
    khoá HMAC + danh bạ, đọc sổ, worktree đường ghi (G05), số máy dùng chung tài khoản / quota (D7 — `claims_view` tiêm
    được). `is_runner`/`host`/`user`/`worktree` chỉ để selftest tiêm (CLI không có cờ nào cho chúng): tiêm `is_runner`
    = bỏ qua sổ khoá; trên máy thật luôn đọc sổ khoá + platform/getpass + git."""
    code = str(code or "").strip().upper()
    if not code:
        raise T.ConfigError("Thiếu --product <MÃ> (strict_product_scope đang bật).")
    now = now or _now()
    if now.tzinfo is None:
        raise T.ConfigError("`now` phải có múi giờ.")
    ctx = config.product_ctx(code)
    if not ctx.autopilot_enabled:
        raise T.ConfigError(f"Sản phẩm {code} chưa bật `google_uac_autopilot` trong config/projects.json — "
                            "UAC Autopilot không chạy cho sản phẩm này.")
    pol = config.load_policy(code)
    control = config.load_control(code, ctx)
    hold = None
    if is_runner is None:
        hold = config.claim_hold(code, fetch=fetch_claim, holds=holds)
        runner = bool(hold is not None and getattr(hold, "ok", False))
    else:
        runner = bool(is_runner)
    notes: list[str] = []
    gaps: list[dict[str, Any]] = []
    if hold is not None and not runner:
        notes.append(f"Máy này không giữ khoá (GG, {code}) — chỉ báo cáo: {claim_reason(hold)}.")
    elif hold is not None and getattr(hold, "offline", False):
        notes.append(f"Sổ khoá: {claim_reason(hold)}.")
    tz, declared = _account_tz(control, pol)
    if not declared:
        notes.append(f"Control chưa khai time_zone — tạm lấy ngày theo {tz} (global.schedule_tz).")
        gaps.append({"field": "time_zone", "source": "control file (google_uac_control.json)",
                     "why": "chưa khai múi giờ tài khoản; ngày dữ liệu tạm theo lịch chạy"})
    if control.core_reason:
        notes.append("Đặc tính cốt lõi sản phẩm (product_core) không dùng được — lượt này tối đa SHADOW: "
                     + control.core_reason)
    for w in (control.core_warnings or [])[:3]:
        notes.append(f"product_core: {w}")
    as_of = now.astimezone(_zone(tz)).date()
    keys: dict[str, bytes] = {}
    directory: Optional[T.ApproversDirectory] = None
    if runner:
        keys, missing = _load_keys(create=False)
        if missing:
            notes.append("Máy giữ khoá sản phẩm nhưng thiếu khoá HMAC " + ", ".join(missing) + " — chạy `install --yes` "
                         "để tạo; lượt này chỉ báo cáo.")
            dry_run = True
        try:
            # MUST-1: danh bạ HỢP NHẤT (approvers.json của máy ∪ config/autopilot_people.json — email gộp) cho MỌI việc
            # của phiên: xác thực người gửi lệnh, người nhận mọi thư, preflight. Máy mới chưa có approvers.json vẫn có
            # danh bạ (bậc theo control / super_approvers)
            directory = config.load_unified_approvers(code, control, policy=pol)
        except T.ConfigError as exc:
            notes.append(f"Danh bạ người duyệt hỏng: {exc}")
            directory = None
    dry = bool(dry_run or report_only or not runner)
    run = T.RunContext(run_id=f"{code}-{now.astimezone(timezone.utc):%Y%m%dT%H%M%S}-{slot.value}", product=code,
                       slot=slot, now=now, as_of=as_of, is_runner=runner, dry_run=dry,
                       host=host if host is not None else platform.node(),
                       user=user if user is not None else _whoami())
    if hold is not None and not runner:
        run.claim_note = claim_reason(hold)   # type: ignore[attr-defined] — report._mode_reasons
    lines: list[dict[str, Any]] = []
    if keys.get("ledger"):
        try:
            lines = [dict(x) for x in ledger.read(code)]
        except T.LedgerError as exc:
            notes.append(f"Không đọc được sổ: {exc}")
        st = ledger.load_state(code, key=keys["ledger"], now=now, policy=pol)
    else:
        st = T.LedgerState(product=code)   # máy không giữ khoá sản phẩm: không có sổ (contract §0)
    activation = config.activation_status(control, pol, directory, st)
    kill = config.kill_state(code, control, pol, st)
    mode = config.effective_mode(control, activation, kill, is_runner=runner)
    # D6: UAC / ASA của cùng sản phẩm đọc hai hộp thư khác nhau (thường vì hai máy giữ hai network) → THÔNG TIN trong
    # báo cáo / preflight (DUNG phải gửi vào cả hai hộp), KHÔNG hạ SHADOW
    mb_conflict = _mailbox_conflict(code)
    if mb_conflict:
        notes.append(mb_conflict)
    if report_only or dry:
        mode = T.mode_min(mode, T.Mode.SHADOW)
    if worktree is not None:
        wt = worktree
        dirty: Optional[list[str]] = [] if wt[0] is True else None
    elif runner:
        dirty = guards.worktree_dirty_files(CODE_ROOT, product=code)
        wt = guards.worktree_state(CODE_ROOT, product=code)
    else:
        wt, dirty = (None, None), None
    sess = Session(code=code, run=run, ctx=ctx, control=effective_control_for(control, st, notes), policy=pol,
                   keys=keys, directory=directory,
                   lines=lines, ledger=st, activation=activation, kill=kill, mode=mode, report_only=bool(report_only),
                   account_tz=tz, out_dir=Path(out_dir) if out_dir else None,
                   bot_identities=[b for b in bot_identities if b], worktree=wt, notes=notes, data_gaps=gaps,
                   control_file=control)
    sess.mailbox_conflict = mb_conflict
    sess.claim_hold = hold
    sess.worktree_dirty = dirty
    if hold is not None and runner:
        # D7: trần cấp tài khoản (G16) / quota API (G24) chia cho số MÁY đang giữ khoá trên cùng tài khoản / mọi máy GG
        view = list(claims_view) if claims_view is not None else _claims_view()
        try:
            sess.account_holders = config.account_holders(code, list(ctx.accounts), claims=view)
            sess.api_holders = config.api_holders(claims=view)
        except Exception as exc:  # noqa: BLE001 — đọc lỗi: guard coi như một máy (không chia)
            notes.append(f"Không đọc được số máy dùng chung tài khoản: {type(exc).__name__}: {exc}")
    try:
        mb = config.mailbox_info(code)
        if mb.get("warning") and mb["warning"] not in notes:
            notes.append(f"Hộp thư: {mb['warning']}")
    except Exception:  # noqa: BLE001 — chỉ là ghi chú
        pass
    return sess


def claim_reason(hold: Any) -> str:
    """Một dòng dễ hiểu về khoá (GG, MÃ) của máy này: ai đang giữ / hạn / vì sao không giữ (claims.HoldResult.reason)."""
    if hold is None:
        return "không đọc được sổ khoá"
    why = str(getattr(hold, "reason", "") or "").strip()
    # lý do đi vào báo cáo / JSON quyết định / sổ (không bao giờ chứa email): giữ NHÃN hộp thư, bỏ địa chỉ
    why = approvals._scrub(re.sub(r"\s*<[^<>\s@]+@[^<>\s]+>", "", why))
    return why or ("máy này giữ khoá" if getattr(hold, "ok", False) else "máy này không giữ khoá")


def _claims_view() -> list[dict[str, Any]]:
    """Mọi file khoá GG trong sổ khoá chung (ref đã fetch, không mạng) — D7 đếm số máy. Đọc lỗi → []."""
    try:
        st = _claims_mod().status(_CORE_NETWORK, None, fetch=False, root=config._claims_root())
        return [dict(c) for c in st.claims] if st.ok else []
    except Exception:  # noqa: BLE001
        return []


def effective_control_for(control: T.ControlFile, st: T.LedgerState, notes: Optional[list[str]] = None
                          ) -> T.ControlFile:
    """Bản control HIỆU LỰC của lượt (SPEC v3 I19): config.effective_control(control file, LedgerState đã kiểm chuỗi).
    Giữ control.sha (không đưa sản phẩm về SHADOW). Dựng lỗi → control file nguyên văn (camp máy tạo KHÔNG được quản —
    không lệnh ghi nào tới chúng: chiều an toàn) + ghi chú."""
    try:
        eff = config.effective_control(control, st)
    except Exception as exc:  # noqa: BLE001 — đọc lỗi = không nhận camp máy tạo (không ghi tới chúng)
        if notes is not None:
            msg = f"Không dựng được bản control hiệu lực (camp máy tạo không được quản lượt này): {type(exc).__name__}: {exc}"
            if msg not in notes:
                notes.append(msg)
        return control
    for w in (getattr(eff, "effective_warnings", None) or [])[:5]:
        if notes is not None and f"Đăng ký thực thể máy tạo: {w}" not in notes:
            notes.append(f"Đăng ký thực thể máy tạo: {w}")
    return eff


def _mailbox_conflict(code: str) -> Optional[str]:
    """autopilot_core.networks.mailbox_conflict trên khai báo sản phẩm + nhãn hộp của máy — câu THÔNG TIN (D6), không
    hạ chế độ. Không đọc được → câu thông tin nêu lỗi."""
    try:
        proj = config._registry().project(code)
        mlabel = config.mailbox_info(code, project=proj).get("machine_label") or None
        return _NET_MB.mailbox_conflict(proj, machine_label=mlabel)
    except Exception as exc:  # noqa: BLE001
        return f"Thông tin: không đọc được khai báo hộp thư của {code}: {type(exc).__name__}: {exc}"


def _whoami() -> str:
    try:
        return getpass.getuser()
    except Exception:  # noqa: BLE001
        return ""


def reload_ledger(sess: Session) -> None:
    """Đọc lại sổ sau khi ghi (trạng thái chỉ suy ra từ sổ)."""
    if not sess.keys.get("ledger"):
        return
    sess.lines = [dict(x) for x in ledger.read(sess.code)]
    sess.ledger = ledger.load_state(sess.code, key=sess.keys["ledger"], now=sess.run.now, policy=sess.policy)
    base = sess.control_file or sess.control
    sess.control = effective_control_for(base, sess.ledger, sess.notes)     # STRUCT_CREATED vừa ghi → camp được quản
    sess.activation = config.activation_status(base, sess.policy, sess.directory, sess.ledger)
    sess.kill = config.kill_state(sess.code, base, sess.policy, sess.ledger)
    m = config.effective_mode(sess.control, sess.activation, sess.kill, is_runner=sess.run.is_runner)
    sess.mode = T.mode_min(m, T.Mode.SHADOW) if (sess.report_only or sess.run.dry_run or sess.force_shadow) else m


def append_lines(sess: Session, entries: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Ghi dòng sổ (chỉ máy giữ khoá, không dry_run). Bổ sung product/run_id/4 mã băm khi thiếu (kiểm toán); KICHHOAT
    thêm commit đang chạy của worktree (thông tin — G05 không còn đối chiếu commit, D5)."""
    if not entries:
        return []
    if not sess.can_write:
        return []
    out = []
    for e in entries:
        x = dict(e)
        x.setdefault("product", sess.code)
        if not x.get("run_id"):
            x["run_id"] = sess.run.run_id
        if x.get("event") != T.LedgerEvent.CONTROL_ACTIVATE.value:
            for k in _HASH_KEYS:
                if not x.get(k):
                    x[k] = sess.hashes.get(k, "")
        else:
            d = dict(x.get("detail") or {})
            if sess.worktree[1] and not d.get("commit"):
                d["commit"] = sess.worktree[1]
            x["detail"] = d
        out.append(x)
    written = ledger.append_many(sess.code, out, key=sess.keys["ledger"], now=sess.run.now)
    sess.written.extend(dict(w) for w in written)
    reload_ledger(sess)
    return [dict(w) for w in written]


# ============================================================================ phân tích (lập kế hoạch)
@dataclasses.dataclass
class Analysis:
    bundle: Optional[T.FactsBundle] = None
    integrity: Optional[T.IntegrityResult] = None
    metrics: dict[str, T.CampaignMetrics] = dataclasses.field(default_factory=dict)
    cells: dict[str, T.CellMetrics] = dataclasses.field(default_factory=dict)
    quality: dict[str, T.QualityVerdict] = dataclasses.field(default_factory=dict)
    flags: list[T.Flag] = dataclasses.field(default_factory=list)
    plan: Optional[T.PlanResult] = None
    freeze: list[T.FreezeWindow] = dataclasses.field(default_factory=list)
    watch_results: list[T.WatchResult] = dataclasses.field(default_factory=list)
    extra_proposals: list[T.Proposal] = dataclasses.field(default_factory=list)   # watch/pacing/chất lượng
    actions: list[T.Action] = dataclasses.field(default_factory=list)
    tokens: dict[str, str] = dataclasses.field(default_factory=dict)            # chỉ trong bộ nhớ (email)
    conv_hash: Optional[str] = None
    unassigned: list[str] = dataclasses.field(default_factory=list)
    feasibility: dict[str, dict[str, Any]] = dataclasses.field(default_factory=dict)   # ô → kpi_feasibility
    kpi_overrides: dict[str, dict[str, Any]] = dataclasses.field(default_factory=dict)  # ô → KPI duyệt trên sổ
    value: dict[str, Any] = dataclasses.field(default_factory=dict)   # value_guard.assess_all (LTV/CAC thị trường)
    ad_text: dict[str, Any] = dataclasses.field(default_factory=dict)  # facts.load_ad_text (đòn thay chữ, SPEC v2 §E)
    text_carry: list[T.Proposal] = dataclasses.field(default_factory=list)  # đề xuất của action chữ đang sống (G22)
    text_slots: list[dict[str, Any]] = dataclasses.field(default_factory=list)  # chỗ thay D12T (báo cáo)
    # SPEC v3 §A.5.3-j: đề xuất đổi khung + test (structure / testing_uac — sau luật số, trước classify) và dòng sổ
    # TEST_* mà lượt theo dõi test sinh (record_plan ghi cùng đề xuất)
    struct_proposals: list[T.Proposal] = dataclasses.field(default_factory=list)
    struct_lines: list[dict[str, Any]] = dataclasses.field(default_factory=list)
    test_rows: list[dict[str, Any]] = dataclasses.field(default_factory=list)
    # phiếu test lập ở lượt này (testing_uac.design_pending: TEST_PLAN / TEST_ABORT cho TEST_REQUEST chưa có phiếu) —
    # cũng nằm trong struct_lines; tách riêng để lượt POLL ghi phiếu + gửi thư phiếu mà không ghi dòng theo dõi test
    test_design_lines: list[dict[str, Any]] = dataclasses.field(default_factory=list)
    # đề xuất GỐC của lệnh đổi khung / test đang chờ mà kế hoạch hôm nay vẫn sinh lại (chỉ cho G22, không ghi lại)
    struct_carry: list[T.Proposal] = dataclasses.field(default_factory=list)


def _prev_conv_hash(lines: Sequence[Mapping[str, Any]], *, before: Optional[date] = None) -> Optional[str]:
    """Mốc băm conversion_action lượt trước (khác phiên bản cách băm → None). `before`: phát lại — chỉ sổ trước ngày."""
    return facts.prev_conv_hash(lines, before=before)


def _platform_of(ctx: T.ProductCtx, app_id: Optional[str], cell: Optional[T.Cell]) -> T.Platform:
    if cell is not None:
        return T.Platform(cell.platform)
    p = (ctx.app_ids or {}).get(str(app_id or ""))
    return T.Platform(p) if p is not None else T.Platform.ANDROID


def _settings_extra(row: Optional[Mapping[str, Any]]) -> dict[str, Any]:
    """Cột snapshot → khoá ngắn mà guards/diagnose đọc (labels, status, primary_status, bidding_system_status)."""
    if not row:
        return {}
    labels = row.get("label_names")
    if labels is None:
        labels = row.get("campaign.labels")
    lab = [x for x in str(labels or "").split("|") if x.strip()] if not isinstance(labels, list) else labels
    return {"labels": lab, "status": row.get("campaign.status"), "primary_status": row.get("campaign.primaryStatus"),
            "primary_status_reasons": row.get("campaign.primaryStatusReasons"),
            "bidding_system_status": row.get("campaign.biddingStrategySystemStatus")}


def _lineage_ancestors(control: T.ControlFile) -> set[str]:
    out: set[str] = set()
    for c in control.campaigns.values():
        out.update(str(x) for x in (c.replaces or []))
    return out


def analyze(sess: Session, *, quality_rows: Optional[list[T.QualityRow]] = None, replay_: bool = False) -> Analysis:
    """facts → integrity → stats → quality → diagnose → watch → policy → round_safe → classify → guards(PLAN) →
    initial_state. Không ghi gì (người gọi quyết định ghi sổ). `replay_`: facts dựng ảnh chụp cài đặt NGƯỢC từ lịch
    sử thay đổi (giao diện + API) cho ngày đã qua — chỉ lệnh replay dùng."""
    a = Analysis()
    code, ctx, control, pol, st = sess.code, sess.ctx, sess.control, sess.policy, sess.ledger
    as_of = sess.run.as_of
    try:
        # SPEC v3 (I19): `control` = bản hiệu lực → ngày của camp máy tạo vào month_days của ô; cây live (with_tree)
        bundle = facts.load_facts(ctx, control, pol, as_of=as_of, ledger_lines=sess.lines or None,
                                  bot_identities=sess.bot_identities, replay=replay_, with_tree=not replay_)
    except T.DataError as exc:
        sess.data_gaps.append({"field": "campaign_daily", "source": "Raw Data/UA/Paid Ads/Google Ads",
                               "why": str(exc)})
        sess.alerts.append({"p": "P2", "code": "NO_DATA", "text": str(exc)})
        _kill_struct_alert(sess, None)
        return a
    a.bundle = bundle
    for w in bundle.warnings:
        sess.notes.append(w)
    _kill_struct_alert(sess, bundle.tree)
    _copy_policy_gap(sess)
    level = quality.capability(ctx, control)
    rows = quality_rows
    if rows is None and level is T.QualityLevel.CAMPAIGN:
        try:
            rows = quality.load_quality_rows(code, as_of - timedelta(days=QUALITY_LOOKBACK_DAYS), as_of)
        except (T.DataError, T.ConfigError) as exc:
            rows = []
            sess.data_gaps.append({"field": "uac_quality", "source": "Raw Data/GA4/uac_quality", "why": str(exc)})
    a.conv_hash = facts.conv_action_hash(bundle)
    # phát lại: mốc băm + ngày đổi chỉ từ sổ TRƯỚC ngày phát lại (không so với băm của tương lai)
    before = as_of if replay_ else None
    a.integrity = facts.integrity_gate(ctx, control, pol, bundle, as_of=as_of,
                                       prev_conv_action_hash=_prev_conv_hash(sess.lines, before=before),
                                       quality_rows=rows if level is T.QualityLevel.CAMPAIGN else None,
                                       conv_changed_on=facts.conv_change_since(sess.lines, before=before))
    cah = next((c for c in a.integrity.checks if c.check is T.IntegrityCheckId.CONV_ACTION_HASH), None)
    if cah is not None and (cah.numbers or {}).get("fresh") is False:
        # bản chụp conversion_action không phải của hôm nay → KHÔNG ghi băm cũ/thiếu vào RUN_DONE làm mốc
        a.conv_hash = None
        sess.data_gaps.append({"field": "cấu hình conversion_action",
                               "source": "google_ads_pull --preset conversion_action --by-app", "why": cah.detail})
    f0, f1 = as_of - timedelta(days=FREEZE_LOOKBACK_DAYS), as_of + timedelta(days=FREEZE_LOOKAHEAD_DAYS)
    try:
        a.freeze = config.freeze_windows(control, pol, f0, f1)
    except T.ConfigError as exc:
        # lịch đọc lỗi = từ chối TĂNG (phanh/giảm vẫn chạy) — không âm thầm coi như "không đóng băng"
        a.freeze = [T.FreezeWindow(start=f0, end=f1, scope="ALL", why=f"Lịch đóng băng đọc lỗi: {exc}",
                                   blocks_increase_only=True)]
        sess.alerts.append({"p": "P2", "code": "FREEZE_CALENDAR", "text": f"Lịch đóng băng đọc lỗi — chặn mọi lệnh "
                                                                          f"tăng tới khi sửa: {exc}"})
    # ---- chỉ số camp
    ancestors = _lineage_ancestors(control)
    by_camp: dict[str, list[T.CampaignDay]] = {}
    for d in bundle.days:
        by_camp.setdefault(str(d.campaign_id), []).append(d)
    pooled: dict[Optional[str], list[float]] = {}
    for cid, mem in (st.memory or {}).items():
        mc = control.campaigns.get(cid)
        pooled.setdefault(mc.cell if mc else None, []).extend(float(x) for x in mem.eps_samples or [])
    geo = {}
    try:
        geo = facts.load_geo(ctx, control, as_of=as_of)
    except Exception as exc:  # noqa: BLE001 — geo chỉ để chẩn đoán D13
        sess.notes.append(f"Không đọc được geo_daily: {type(exc).__name__}: {exc}")
    assets: dict[str, dict[str, Any]] = {}
    try:
        assets = facts.load_assets(ctx, control, as_of=as_of)
    except Exception as exc:  # noqa: BLE001 — asset chỉ để chẩn đoán D12 / brief R9
        sess.notes.append(f"Không đọc được số asset tuần: {type(exc).__name__}: {exc}")
    for cid, rows_c in sorted(by_camp.items()):
        if cid in ancestors and cid not in control.campaigns:
            continue
        mc = control.campaigns.get(cid)
        cell = control.cells.get(mc.cell) if mc else None
        days = facts.campaign_days(bundle, cid, settled_only=False)
        if not days:
            continue
        samples = pooled.get(mc.cell if mc else None) or []
        pooled_eps = statistics.median(samples) if samples else None
        m = stats.campaign_metrics(days, as_of=as_of, policy=pol,
                                   platform=_platform_of(ctx, rows_c[-1].app_id, cell),
                                   memory=st.memory.get(cid), pooled_eps=pooled_eps)
        m.extra.update(_settings_extra(bundle.settings_latest.get(cid)))
        m.extra["campaign_name"] = rows_c[-1].campaign_name
        m.extra["managed"] = mc is not None
        if cid in geo:
            m.extra["geo"] = geo[cid]
        if cid in assets:
            m.extra.update(assets[cid])
        a.metrics[cid] = m
    # ---- chỉ số ô (camp người quản cùng app gán vào ô khi ô DUY NHẤT cùng nền tảng — không đoán theo tên)
    month = f"{as_of:%Y-%m}"
    by_platform: dict[str, list[str]] = {}
    for cell_id, cell in control.cells.items():
        by_platform.setdefault(T.Platform(cell.platform).value, []).append(cell_id)
    unmanaged_by_cell: dict[str, list[T.CampaignDay]] = {}
    # SPEC v3 §A.5.3-j: camp máy tạo (đăng ký qua STRUCT_CREATED) = camp được quản của ô nó (đã ở control hiệu lực);
    # camp `ignore` bỏ qua hẳn; camp `unmanaged_assign` → tải cố định của đúng ô khai (không đoán theo nền tảng)
    ignore = {str(x) for x in (getattr(control, "ignore", None) or [])}
    assign = {str(k): str(v) for k, v in (getattr(control, "unmanaged_assign", None) or {}).items()}
    respend: list[str] = []
    for cid, rows_c in by_camp.items():
        if cid in control.campaigns or cid in ancestors:
            continue
        if cid in ignore:
            # structure R7: `ignore` = camp đã ENDED / không liên quan; nếu nó CHI LẠI (7 ngày gần nhất) thì khai báo đã
            # sai — không bỏ im: coi như camp chưa gán ô (G15 chỉ cho giảm ở ô cùng nền tảng) + báo trong mục thiếu số
            if any(float(d.cost or 0.0) > 0 and (as_of - d.date).days <= 7 for d in rows_c):
                respend.append(cid)
                a.unassigned.append(cid)
            continue
        if cid in assign and assign[cid] in control.cells:
            unmanaged_by_cell.setdefault(assign[cid], []).extend(rows_c)
            continue
        plat = _platform_of(ctx, rows_c[-1].app_id, None).value
        targets = by_platform.get(plat) or []
        if len(targets) == 1:
            unmanaged_by_cell.setdefault(targets[0], []).extend(rows_c)
        else:
            a.unassigned.append(cid)
    if respend:
        sess.data_gaps.append({"field": "camp `ignore` chi lại", "source": "control file",
                               "why": "camp khai ở `ignore` (đã kết thúc / không liên quan) lại có chi trong 7 ngày gần "
                                      "nhất — chi của chúng chưa tính vào phong bì ô, máy chỉ cho giảm ở ô cùng nền tảng "
                                      "tới khi khai lại (`unmanaged_assign` / `campaigns`): " + ", ".join(sorted(respend))})
    if a.unassigned and set(a.unassigned) - set(respend):
        sess.data_gaps.append({"field": "tải cố định (camp người quản)", "source": "control file",
                               "why": "camp cùng app không khai control và có nhiều ô cùng nền tảng nên không gán được "
                                      "vào ô: " + ", ".join(sorted(set(a.unassigned) - set(respend)))})
    # KPI đã DUYET qua KPI_REVIEW (kpi_override trên sổ, ≤ 1,3 × KPI control, hết tháng hết hiệu lực) — chỉ đổi mục
    # tiêu của engine; trần cứng writer + guard vẫn theo KPI control
    try:
        a.kpi_overrides = kpi_feasibility.kpi_overrides(st, control, month, pol)
    except T.ConfigError as exc:
        a.kpi_overrides = {}
        sess.alerts.append({"p": "P2", "code": "FEASIBILITY_CONFIG", "text": f"Không đọc được KPI duyệt trên sổ: {exc}"})
    # phanh giá trị LTV/CAC cấp thị trường (SPEC v2 §C): hệ số k_m ≤ 1 nhân trần tháng ở phong bì + nhịp volume
    _attach_value(a, sess, recompute=(sess.run.slot is T.RunSlot.QUALITY and not replay_))
    for cell_id, cell in control.cells.items():
        reasons = config.cell_invalid_reasons(control, cell_id, month)
        plan_m = cell.month_plan(month)
        ov = a.kpi_overrides.get(cell_id)
        plan_eff = dataclasses.replace(plan_m, kpi_cpi=float(ov["kpi"])) if (plan_m is not None and ov) else plan_m
        managed = {cid: m for cid, m in a.metrics.items()
                   if cid in control.campaigns and control.campaigns[cid].cell == cell_id}
        month_days = [d for d in bundle.days if d.managed and d.cell == cell_id]
        cm = stats.cell_metrics(cell, plan_eff, managed, unmanaged_by_cell.get(cell_id, []), month_days, as_of=as_of,
                                policy=pol, budget_factor=value_guard.k_env_for(a.value, cell.market))
        cm.kpi_control = float(plan_m.kpi_cpi) if plan_m is not None else None
        cm.value_guard = value_guard.cell_view(a.value, cell.market)
        if ov:
            sess.notes.append(f"Ô {cell_id}: KPI tháng {month} theo KPI đã duyệt {report._money(ov['kpi'])} "
                              f"({ov['action_id']}, KPI control {report._money(ov['kpi_control'])}).")
        if reasons and cm.valid:
            cm.valid, cm.invalid_reason = False, "; ".join(reasons)
        # camp người quản cùng nền tảng không gán được ô → tải cố định của ô THIẾU → G15 chỉ cho giảm (plan: camp
        # bot không quản tính là tải cố định theo chi TB 7 ngày — thiếu thì không được tăng dựa trên số hụt)
        plat = T.Platform(cell.platform).value
        cm.unassigned_unmanaged = sorted(cid for cid in a.unassigned
                                         if _platform_of(ctx, by_camp[cid][-1].app_id, None).value == plat)
        a.cells[cell_id] = cm
    # ---- chất lượng + chẩn đoán
    a.quality = quality.assess_all(ctx, control, pol, bundle, as_of=as_of, freeze_windows=a.freeze, rows=rows)
    try:
        _attach_cpr3(a, bundle, pol)
    except Exception as exc:  # noqa: BLE001 — CPR3 thiếu thì guard/luật coi như không có (đứng yên)
        sess.notes.append(f"Không tính được CPR3: {type(exc).__name__}: {exc}")
    try:
        _attach_step_signals(a, sess, bundle, rows)
    except Exception as exc:  # noqa: BLE001
        sess.notes.append(f"Không tính được mCPI/thang ép: {type(exc).__name__}: {exc}")
    _attach_feasibility(a, sess)
    a.flags = diagnose.diagnose(ctx, control, pol, bundle, a.metrics, a.cells, a.quality, a.integrity, st,
                                as_of=as_of)
    # ---- theo dõi sau thay đổi + hoàn tự động + nhịp chi
    for aid in watch.due(st, as_of=as_of, policy=pol):
        act = st.actions.get(aid)
        if act is None:
            continue
        try:
            wr = watch.evaluate(act, bundle, a.metrics, a.quality, control, pol, st, as_of=as_of, cells=a.cells,
                                control_series=organic_series(control, act.proposal.cell, rows))
        except Exception as exc:  # noqa: BLE001 — một phán quyết hỏng không làm hỏng lượt
            sess.notes.append(f"Không chấm được {aid}: {type(exc).__name__}: {exc}")
            continue
        a.watch_results.append(wr)
        if wr.rollback is not None:
            a.extra_proposals.append(wr.rollback)
    try:
        a.extra_proposals.extend(watch.quality_rollbacks(st, a.quality, pol, as_of=as_of))
    except Exception as exc:  # noqa: BLE001
        sess.notes.append(f"Không dựng được hoàn theo chất lượng: {type(exc).__name__}: {exc}")
    pace_frozen: set[str] = set()
    try:
        a.extra_proposals.extend(watch.pacing(ctx, control, pol, bundle, a.cells, st, as_of=as_of))
        for al in watch.pacing_alerts(control, pol, bundle, a.cells, as_of=as_of):
            sess.alerts.append({"p": al.get("p", "P2"), "code": al.get("code", "PACING"), "text": al.get("text", "")})
            if al.get("freeze_increases") and al.get("cell"):
                pace_frozen.add(str(al["cell"]))
    except Exception as exc:  # noqa: BLE001
        sess.notes.append(f"Không tính được nhịp chi: {type(exc).__name__}: {exc}")
    a.plan = policy_mod.plan(ctx, control, pol, bundle, a.metrics, a.cells, a.quality, a.flags, a.integrity, st,
                             a.freeze, as_of=as_of)
    if pace_frozen:
        # plan §8: nhịp chi > 1,15 × kế hoạch → đóng băng MỌI lệnh tăng của ô (không chỉ camp bị cắt)
        keep = []
        for p in a.plan.proposals:
            if p.is_increase and str(p.cell) in pace_frozen:
                a.plan.frozen.setdefault(str(p.campaign_id), []).append(
                    f"ô {p.cell} vượt nhịp chi — đóng băng lệnh tăng ({p.rule_id.value})")
                continue
            keep.append(p)
        a.plan.proposals = keep
    for cid, rg in (a.plan.regimes or {}).items():
        if cid in a.cells:
            a.cells[cid].regime = rg
    for p in a.plan.manual:
        if p.rule_id is T.RuleId.FLOOR_HOLD and (p.evidence or {}).get("review_hold"):
            sess.alerts.append({"p": "P1", "code": "KPI_REVIEW_HOLD", "text": (
                f"Ô {report.cell_label(p.cell)} đang chờ xem lại KPI: lệnh {(p.evidence or {}).get('held_rule')} của camp "
                f"{p.campaign_id} bị giữ lại thành việc tay — máy không siết thêm tới khi người trả lời thư xem lại KPI")})
        elif p.rule_id is T.RuleId.FLOOR_HOLD:
            fl = (p.evidence or {}).get("floor") or {}
            sess.alerts.append({"p": "P1", "code": "VOLUME_FLOOR", "text": (
                f"Ô {report.cell_label(p.cell)}: lệnh {(p.evidence or {}).get('held_rule')} của camp {p.campaign_id} bị sàn volume giữ lại "
                f"(volume dự phóng {report._num(fl.get('projected_ipd'), 1)} < sàn "
                f"{report._num(fl.get('floor_ipd'), 1)} install/ngày) — máy không cắt thêm, người quyết")})
    for p in a.plan.proposals:
        if (p.evidence or {}).get("floor_verdict") == "ALLOW_T1" and (p.evidence or {}).get("review_hold"):
            fl = (p.evidence or {}).get("floor") or {}
            sess.alerts.append({"p": "P1", "code": "VOLUME_FLOOR_BREACH", "text": (
                f"Ô {report.cell_label(p.cell)} đang chờ xem lại KPI nhưng camp {p.campaign_id} có CPI "
                f"{report._money(fl.get('cpi'))} vượt trần chống đốt tiền {report._money(fl.get('hard_max_cpi'))} — "
                f"máy vẫn đề xuất {p.rule_id.value}, cần người duyệt (T1)")})
        elif (p.evidence or {}).get("floor_verdict") == "ALLOW_T1":
            fl = (p.evidence or {}).get("floor") or {}
            sess.alerts.append({"p": "P1", "code": "VOLUME_FLOOR_BREACH", "text": (
                f"Ô {report.cell_label(p.cell)}: lệnh {p.rule_id.value} camp {p.campaign_id} làm volume dự phóng "
                f"{report._num(fl.get('projected_ipd'), 1)} rơi dưới sàn {report._num(fl.get('floor_ipd'), 1)} "
                f"install/ngày — chỉ đề xuất vì CPI {report._money(fl.get('cpi'))} vượt trần chống đốt tiền "
                f"{report._money(fl.get('hard_max_cpi'))}; cần người duyệt (T1)")})
    if not replay_:
        _attach_struct(a, sess, pace_frozen)
    _attach_text(a, sess)
    mailbox_down_hold(sess, a)
    a.actions = build_actions(sess, a)
    return a


def _note_once(sess: Session, text: str) -> None:
    if text and text not in sess.notes:
        sess.notes.append(text)


def _attach_struct(a: Analysis, sess: Session, pace_frozen: Iterable[str] = ()) -> None:
    """Luật ĐỔI KHUNG + TEST (SPEC v3 §A.5.3-j; module của U5) — sau luật số, trước classify. Thứ tự: structure.plan →
    testing_uac.design_pending (phiếu cho thư TEST đã đọc) → testing_uac.plan → structure.watch → testing_uac.watch
    (bản `review` có dòng sổ TEST_* thì dùng bản đó). Kết quả là
    Proposal như luật khác (đi round_safe → classify → guard → initial_state); dòng TEST_* ghi ở record_plan. Một bước
    lỗi → ghi chú + P2, các bước khác vẫn chạy (bước lỗi không đề xuất gì — không bao giờ tạo / bật khi đọc lỗi)."""
    if a.plan is None or a.bundle is None:
        return
    try:
        from uac_autopilot import structure, testing_uac
        sctx = structure.ctx_from(sess, a)
    except Exception as exc:  # noqa: BLE001
        _note_once(sess, f"Đổi khung: không dựng được ngữ cảnh ({type(exc).__name__}: {exc}) — lượt này không đổi khung.")
        return
    steps = (("structure.plan", structure, ("plan_result", "plan")),
             ("testing_uac.design", testing_uac, ("design_pending", "design_pending")),
             ("testing_uac.plan", testing_uac, ("plan_result", "plan")),
             ("structure.watch", structure, ("watch_result", "watch")),
             ("testing_uac.watch", testing_uac, ("review", "watch")))
    props: list[T.Proposal] = []
    lines: list[dict[str, Any]] = []
    for label, mod, (rich, plain) in steps:
        try:
            fn = getattr(mod, rich, None)
            if label == "testing_uac.design":
                # SPEC v3 §D.2: lập phiếu cho TEST_REQUEST chưa có phiếu (thư TEST đọc trước phân tích) → dòng sổ
                res = {"lines": list(fn(sctx) or [])}
                a.test_design_lines = [dict(x) for x in res["lines"] if isinstance(x, Mapping)]
            else:
                res = fn(sctx) if callable(fn) else {"proposals": getattr(mod, plain)(sctx)}
            if not isinstance(res, Mapping):
                res = {"proposals": list(res or [])}
        except Exception as exc:  # noqa: BLE001 — một bước lỗi: không đề xuất gì từ bước đó
            msg = f"Đổi khung: {label} lỗi ({type(exc).__name__}: {exc}) — lượt này không có đề xuất từ bước này."
            _note_once(sess, msg)
            if not any(x.get("text") == msg for x in sess.alerts):
                sess.alerts.append({"p": "P2", "code": "STRUCT_PLAN_ERROR", "text": msg})
            continue
        for n in res.get("notes") or []:
            _note_once(sess, str(n))
        props += [p for p in res.get("proposals") or [] if isinstance(p, T.Proposal)]
        lines += [dict(x) for x in res.get("lines") or [] if isinstance(x, Mapping)]
        if label == "testing_uac.watch" and res.get("rows") is not None:
            a.test_rows = [dict(x) for x in res.get("rows") or []]
    frozen = {str(c) for c in pace_frozen}
    keep: list[T.Proposal] = []
    for p in props:
        if p.product != sess.code:
            continue
        if p.is_increase and str(p.cell) in frozen:
            a.plan.frozen.setdefault(str(p.campaign_id), []).append(
                f"ô {p.cell} vượt nhịp chi — đóng băng lệnh tăng ({p.rule_id.value})")
            continue
        keep.append(p)
    a.struct_proposals = keep
    a.struct_lines = lines
    a.struct_carry = _struct_carry(sess, sctx, steps)


# lệnh đổi khung / test còn chờ chạy (G22 đối chiếu "kế hoạch hôm nay vẫn sinh")
_STRUCT_WAITING = frozenset({T.ActionState.PENDING_VETO, T.ActionState.PENDING_APPROVAL, T.ActionState.APPROVED,
                             T.ActionState.INTENT})


def _struct_carry(sess: Session, sctx: Any, steps: Sequence[tuple[str, Any, tuple[str, str]]]) -> list[T.Proposal]:
    """G22 cho lệnh đổi khung / test (SPEC v3 §A.4): bộ lập kế hoạch structure / testing_uac KHÔNG sinh lại một ý định đã
    có lệnh sống trên sổ (chống tạo trùng), nên lệnh đã duyệt / hết VETO luôn bị G22 coi là STALE. Chạy lại các bước
    trên bản sổ ẨN các lệnh đổi khung còn chờ: lệnh nào vẫn được sinh lại đúng camp + trường + luật + chiều + thực thể
    (ý định) thì mang đề xuất GỐC của nó theo cho G22 (KHÔNG ghi lại, không thành đề xuất mới) — điều kiện đã đổi thì
    không mang → STALE như lệnh số. Một bước lỗi → không mang gì từ bước đó (đọc lỗi = từ chối)."""
    live = {aid: x for aid, x in sess.ledger.actions.items()
            if x.state in _STRUCT_WAITING and x.proposal.field is not None
            and (x.proposal.rule_id in T.STRUCT_RULES or T.Field(x.proposal.field) in T.STRUCT_FIELDS)}
    if not live:
        return []
    try:
        view = dataclasses.replace(sess.ledger, actions={k: v for k, v in sess.ledger.actions.items() if k not in live})
        vctx = dataclasses.replace(sctx, ledger=view)
    except Exception:  # noqa: BLE001
        return []
    regen: list[T.Proposal] = []
    for label, mod, (rich, plain) in steps:
        if label == "testing_uac.design":
            continue
        try:
            fn = getattr(mod, rich, None)
            res = fn(vctx) if callable(fn) else {"proposals": getattr(mod, plain)(vctx)}
            if not isinstance(res, Mapping):
                res = {"proposals": list(res or [])}
        except Exception:  # noqa: BLE001
            continue
        regen += [p for p in res.get("proposals") or [] if isinstance(p, T.Proposal) and p.field is not None]

    def key(p: T.Proposal) -> tuple:
        return (str(p.campaign_id), T.Field(p.field).value, p.rule_id.value, T.Direction(p.direction).value,
                struct_disc(p))
    have = {key(p) for p in regen}
    return [x.proposal for x in live.values() if key(x.proposal) in have]


def _kill_struct_alert(sess: Session, tree: Optional[T.LiveTree]) -> None:
    """I8 / §A.10: sản phẩm đang KILL mà còn thực thể máy tạo ENABLED → cảnh báo P1 MỖI lượt, liệt kê từng thực thể +
    ngày nền tảng tự dừng, kèm việc tay (executor.kill_struct_alert). Máy không ghi gì khi đang KILL."""
    from uac_autopilot import executor
    orphans = orphan_machine_entities(sess.control, getattr(sess, "ledger", None), tree)
    al = executor.kill_struct_alert(sess.control, tree, sess.kill, extra=orphans)
    if al is None and orphans:
        # nodelete F3(a): thực thể máy tạo còn ENABLED mà control hiệu lực không nhận (ô bị gỡ khỏi control, tài khoản /
        # app lệch…) → máy không phanh được (engine coi là ngoài control, writer từ chối) → P1 MỖI lượt, không ghi chú
        items = "; ".join(f"{e['kind']} {e['id']}" + (f" «{e['name']}»" if e.get("name") else "")
                          + (f" (camp {e['campaign_id']})" if e["kind"] != "camp" else "")
                          + f" — trạng thái {e.get('status') or '?'}"
                          + (f", nền tảng tự dừng ngày {executor._dmy(e['end_date'])}" if e.get("end_date")
                             else ", không có ngày tự dừng") for e in orphans)
        al = {"p": "P1", "code": "STRUCT_UNMANAGED_ENABLED", "entities": [dict(e) for e in orphans],
              "text": f"{len(orphans)} thực thể máy tạo có thể đang chạy (trạng thái ? = không đọc được cây live) nhưng "
                      f"không còn được quản (ô / camp chứa không còn trong control hiệu lực): {items}. Máy không phanh / "
                      "tạm dừng được các thực thể này — việc tay: tạm dừng trên giao diện Google Ads, hoặc khai lại ô "
                      "trong control."}
    if al is None:
        return
    sess.alerts[:] = [x for x in sess.alerts if x.get("code") != al["code"]]
    sess.alerts.append(al)


def _copy_policy_gap(sess: Session) -> None:
    """structure R4: ô bật `structure.allow_test` / `allow_create` mà control chưa khai `copy_policy` → cổng chữ từ chối
    mọi dòng (GATE_SETUP), mọi lệnh tạo / mở test rơi về việc tay — ghi vào mục thiếu dữ liệu của báo cáo mỗi lượt."""
    ctl = sess.control
    if getattr(ctl, "copy_policy", None) is not None:
        return
    on = sorted(cid for cid, c in (ctl.cells or {}).items()
                if getattr(c.structure, "allow_test", False) or getattr(c.structure, "allow_create", False))
    if not on:
        return
    why = (f"ô {', '.join(on)} bật allow_test / allow_create nhưng control chưa khai `copy_policy` — máy không viết "
           "được chữ cho ad group / camp mới hay thực thể test (yêu cầu TEST bị từ chối ngay, lệnh tạo thành việc tay)")
    if not any(g.get("field") == "copy_policy" for g in sess.data_gaps):
        sess.data_gaps.append({"field": "copy_policy", "source": "control file", "why": why})


def orphan_machine_entities(control: T.ControlFile, ledger: Optional[T.LedgerState], tree: Optional[T.LiveTree]
                            ) -> list[dict[str, Any]]:
    """Thực thể MÁY tạo (STRUCT_CREATED trên sổ đã kiểm chuỗi) có thể đang chi tiền mà bản control HIỆU LỰC không
    quản: camp không có trong `control.campaigns`; ad group không được đăng ký vào camp chứa. Lấy thẳng từ sổ
    (structure.struct_records), không từ cây: cây ghi ENABLED → trạng thái ENABLED; không có cây / cây không thấy thực
    thể → trạng thái "?" và VẪN liệt kê (đọc lỗi = báo người, I8 — như executor.kill_struct_entities); cây ghi rõ
    trạng thái khác ENABLED → bỏ. Mỗi mục mang `orphan=True` (chỉ tắt được bằng tay)."""
    from uac_autopilot import structure
    if ledger is None:
        return []
    try:
        recs = structure.struct_records(ledger)
    except Exception:  # noqa: BLE001
        return []
    camps = control.campaigns or {}
    live = (tree.campaigns if tree is not None else {}) or {}
    out: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()

    def add(kind: str, eid: str, cid: str, st: Optional[str], name: Any, end: Any) -> None:
        if (kind, eid) in seen:
            return
        seen.add((kind, eid))
        out.append({"kind": kind, "id": eid, "campaign_id": cid, "status": st or "?", "name": str(name or ""),
                    "end_date": end, "orphan": True})

    for rec in recs:
        cid = str(rec.get("campaign_id"))
        node = live.get(cid)
        camp_st = str(node.status).upper() if node is not None and node.status else None
        if camp_st not in (None, "ENABLED"):
            continue
        end = (node.end_date if node is not None else None) or rec.get("end_date")
        mc = camps.get(cid)
        if rec.get("kind") in structure.S.CAMPAIGN_KINDS:
            if mc is None:
                add("camp", cid, cid, camp_st, (node.name if node is not None else None) or rec.get("name"), end)
            continue
        for agid in rec.get("ad_group_ids") or []:
            agid = str(agid)
            if mc is not None and any(ag.ad_group_id == agid for ag in mc.ad_groups or ()):
                continue
            g = node.ad_groups.get(agid) if node is not None else None
            st = str(g.status).upper() if g is not None and g.status else None
            if st not in (None, "ENABLED"):
                continue
            add("ad group", agid, cid, st, (g.name if g is not None else None) or rec.get("name"), None)
    return out


def default_text_generator(sess: Session) -> Any:
    """Bộ sinh chữ thật (copygen: `claude -p` không công cụ) cho lượt MAIN/ADHOC của máy giữ khoá — chỉ khi có camp bật đòn
    chữ VÀ máy có lệnh `claude`; thiếu → None + cảnh báo P2 (đòn chữ chỉ báo chỗ thay, không ghi gì)."""
    if not text_swap.enabled_campaigns(sess.control):
        return None
    from autopilot_core import nl_intent as _NL
    from uac_autopilot import copygen
    ok, why = _NL.available()
    if not ok:
        sess.alerts.append({"p": "P2", "code": "TEXT_GEN_UNAVAILABLE", "text": f"Không sinh được chữ quảng cáo: {why}"})
        return None
    return copygen.default_generator(sess.policy)


def _text_generator(sess: Session) -> Any:
    """Bộ sinh chữ của phiên, nhớ kết quả theo gói dữ liệu (analyze chạy nhiều lần trong một lượt → một lần gọi LLM)."""
    gen = sess.text_generator
    if gen is None:
        return None

    def _g(packet: Mapping[str, Any]) -> Any:
        k = T.sha256_hex(T.canonical_json(dict(packet)))
        if k not in sess.text_cache:
            sess.text_cache[k] = gen(packet)
        return sess.text_cache[k]
    return _g


def _attach_text(a: Analysis, sess: Session) -> None:
    """Đòn thay chữ (SPEC v2 §E): đọc chữ theo ad, theo dõi/chấm lệnh thay chữ đã chạy (DISAPPROVED → tự hoàn; chấm
    ở eval_days), rồi lập kế hoạch TEXT_SWAP (D12T → copygen → copy_gate). Không camp nào bật đòn chữ và sổ không có
    lệnh chữ nào → không làm gì. Lỗi đọc không làm hỏng lượt (đòn chữ đứng yên)."""
    camps = text_swap.enabled_campaigns(sess.control)
    has_text = any(text_swap.is_text(x.proposal) for x in (sess.ledger.actions or {}).values())
    if not camps and not has_text:
        return
    try:
        max_age = int(sess.policy.get("text_swap.data_max_age_days", 3))
        a.ad_text = facts.load_ad_text(sess.ctx, sess.control, as_of=sess.run.as_of, max_age_days=max_age)
    except Exception as exc:  # noqa: BLE001
        a.ad_text = {"snapshot_date": None, "campaigns": {}, "perf": {}, "why": f"{type(exc).__name__}: {exc}"}
    if camps and not a.ad_text.get("snapshot_date"):
        sess.data_gaps.append({"field": "chữ quảng cáo theo ad", "source": "google_ads_pull --preset ad_text --by-app",
                               "why": str(a.ad_text.get("why") or "không có bản chụp")})
    if a.bundle is not None:
        for cid in camps:
            m = a.metrics.get(cid)
            if m is None:
                continue
            days = facts.campaign_days(a.bundle, cid, settled_only=False)
            last = max((d.date for d in days), default=None)
            if last is not None:
                m.extra["conv28"] = sum(float(d.installs or 0.0) for d in days if (last - d.date).days < 28)
    for aid in text_swap.due(sess.ledger, as_of=sess.run.as_of, policy=sess.policy):
        act = sess.ledger.actions.get(aid)
        if act is None:
            continue
        try:
            wr = text_swap.watch(act, a.ad_text, a.metrics, sess.ledger, sess.policy, now=sess.run.now)
        except Exception as exc:  # noqa: BLE001
            sess.notes.append(f"Không chấm được lệnh thay chữ {aid}: {type(exc).__name__}: {exc}")
            continue
        a.watch_results.append(wr)
        if wr.rollback is not None:
            a.extra_proposals.append(wr.rollback)
            sess.alerts.append({"p": "P2", "code": "TEXT_SWAP_REVERT", "text": (
                f"Máy tự hoàn lệnh thay chữ {aid} (camp {act.proposal.campaign_id}): {wr.numbers.get('why')}")})
    if camps and a.plan is not None:
        res = text_swap.plan(sess.ctx, sess.control, sess.policy, a.ad_text, a.metrics, sess.ledger,
                             as_of=sess.run.as_of, generator=_text_generator(sess), frozen=a.plan.frozen)
        a.plan.text_swaps = list(res["proposals"])
        a.text_carry = list(res["carry"])
        a.text_slots = list(res["slots"])
        a.flags.extend(res["flags"])
        sess.notes.extend(res["notes"])


def _attach_value(a: Analysis, sess: Session, *, recompute: bool) -> None:
    """LTV/CAC thị trường (value_guard.assess_all) → a.value + cảnh báo / khoảng trống dữ liệu. Không ghi sổ (record_value
    ghi các lần tính mới). Đọc lỗi không làm hỏng lượt: tính năng coi như chặn nới (khối bật) hoặc chỉ ghi chú."""
    try:
        a.value = value_guard.assess_all(code=sess.code, control=sess.control, policy=sess.policy, lines=sess.lines,
                                         as_of=sess.run.as_of, recompute=recompute)
    except Exception as exc:  # noqa: BLE001 — phòng thủ: không để phanh giá trị làm sập phân tích
        a.value = {"present": True, "enabled": False, "applied": False, "markets": {},
                   "errors": [f"{type(exc).__name__}: {exc}"]}
        sess.alerts.append({"p": "P2", "code": "VALUE_GUARD", "text": f"Không tính được LTV/CAC thị trường: {exc}"})
        return
    va = a.value
    if not va.get("present"):
        return
    if va.get("errors"):
        sess.alerts.append({"p": "P2", "code": "VALUE_GUARD_CONFIG", "text": (
            "Khối phanh giá trị LTV/CAC (value_guard) sai — "
            + ("đã chặn đề xuất mở rộng phong bì tới khi sửa: " if va.get("enabled") else "chưa tính được: ")
            + "; ".join(str(e) for e in va["errors"][:3]))})
    for mk, m in sorted((va.get("markets") or {}).items()):
        if m.get("fresh") and m.get("data_reasons") and m.get("target") is not None:
            sess.data_gaps.append({"field": f"LTV/CAC 28 ngày thị trường {mk}", "source": "Raw Data/Business Metrics",
                                   "why": "; ".join(m["data_reasons"][:3])
                                          + (" — giữ hệ số trần chi cũ / về 1,0, chặn mở rộng phong bì"
                                             if m.get("applied") else "")})
        if m.get("applied") and m.get("infeasible"):
            sess.alerts.append({"p": "P1", "code": "VALUE_INFEASIBLE", "text": (
                f"LTV/CAC thị trường {mk} = {report._num(m.get('ratio'), 2)} so với mục tiêu "
                f"{report._num(m.get('target'), 2)} (Me/Re {report._ratio_pct1(m.get('me_re'))}) — dưới ngưỡng "
                f"{m.get('weeks_below')} lần tính liền; máy ngừng cắt trần chi, cần người xem lại KPI Me/Re")})


def record_value(sess: Session, a: Analysis) -> list[dict[str, Any]]:
    """Ghi dòng sổ VALUE_FACTOR cho các lần tính MỚI của lượt (chỉ máy giữ khoá; lần tính đọc lại từ sổ không ghi lại)."""
    rows = value_guard.ledger_entries(a.value)
    if not rows:
        return []
    try:
        return append_lines(sess, rows)
    except Exception as exc:  # noqa: BLE001 — ghi hỏng: lượt sau tính lại (k chỉ đổi theo nhịp tuần)
        sess.notes.append(f"Không ghi được hệ số trần chi LTV/CAC vào sổ: {type(exc).__name__}: {exc}")
        return []


def _attach_feasibility(a: Analysis, sess: Session) -> None:
    """KPI không khả thi (rep_39 §6): chấm từng ô → cells[ô].feasibility (policy/diagnose/report đọc) + cảnh báo
    P1 khi volume sụp / KPI không khả thi. Cấu hình feasibility đọc lỗi → P2 + ô không chấm (luật siết chạy như cũ;
    phanh/giảm không bị tính năng mới chặn)."""
    if a.bundle is None:
        return
    try:
        a.feasibility = kpi_feasibility.assess_all(
            control=sess.control, policy=sess.policy, bundle=a.bundle, cells=a.cells, metrics=a.metrics,
            ledger=sess.ledger, integrity=a.integrity, freeze=a.freeze, as_of=sess.run.as_of,
            overrides=a.kpi_overrides)
    except T.ConfigError as exc:
        sess.alerts.append({"p": "P2", "code": "FEASIBILITY_CONFIG", "text": f"Không chấm được khả thi KPI: {exc}"})
        return
    cur = sess.control.currency
    for cell_id, fz in sorted(a.feasibility.items()):
        if not fz or fz.get("state") is None:
            continue
        if fz.get("collapse"):
            why = []
            if "volume_below_baseline" in (fz.get("collapse_why") or []):
                why.append(f"install/ngày {report._num(fz.get('ipd7'), 1)} = {report._ratio_pct(fz.get('volume_ratio'))}"
                           f" mốc {report._num(fz.get('baseline_ipd'), 1)}")
            if "zero_spend" in (fz.get("collapse_why") or []):
                why.append(f"chi = 0 liên tục {fz.get('zero_spend_days')} ngày")
            sess.alerts.append({"p": "P1", "code": "VOLUME_COLLAPSE",
                                "text": f"Volume ô {report.cell_label(cell_id)} sụp ({'; '.join(why)}) — KPI hiện tại có thể không khả "
                                        f"thi, cần người quyết"})
        if fz.get("state") == "INFEASIBLE":
            sess.alerts.append({"p": "P1", "code": "KPI_INFEASIBLE", "text": (
                f"KPI ô {report.cell_label(cell_id)} không khả thi {fz.get('streak_days')} ngày liên tục: CPI 14 ngày "
                f"{report._money(fz.get('cpi14'))} {cur} (cận dưới 80% {report._money(fz.get('cpi14_lo80'))}) so với "
                f"KPI {report._money(fz.get('kpi'))} {cur}"
                + (" — đã đề xuất xem lại KPI, ô giữ ở sàn volume" if fz.get("review_due") else ""))})


CPR3_BASE_MIN_DAYS = 14


def _attach_cpr3(a: Analysis, bundle: T.FactsBundle, pol: T.PolicyBundle) -> None:
    """CPR3 = chi ÷ (install × R3) (plan §3.2) cho camp có verdict chất lượng cấp camp: tuần chấm (R3 tuần đó) và nền
    (các tuần nền của verdict, R3 nền p0) — gán m.cpr3, m.extra['cpr3_baseline'] và q.metrics['cpr3'] để R2/watch
    đọc. Thiếu R3 / chưa đủ ngày nền → để trống (không đoán)."""
    lim = float(pol.get("pressure.verdict.cpr3_worse_max", 0.10) or 0.10)
    for cid, m in a.metrics.items():
        q = a.quality.get(cid)
        if q is None or q.level is not T.QualityLevel.CAMPAIGN or not q.week:
            continue
        r3 = q.metrics.get("r3") or {}
        unit = q.metrics.get("unit") or {}
        try:
            wk = date.fromisoformat(str(q.week))
        except ValueError:
            continue
        sample = [date.fromisoformat(x) for x in unit.get("sample_weeks") or [q.week]]
        base = [date.fromisoformat(x) for x in unit.get("base_weeks") or []]
        rows = [d for d in bundle.days if str(d.campaign_id) == cid and d.settled]

        def _sum(mondays: Sequence[date]) -> tuple[float, float, int]:
            ds = {mo + timedelta(days=i) for mo in mondays for i in range(7)}
            sel = [d for d in rows if d.date in ds]
            return sum(d.cost for d in sel), sum(d.installs for d in sel), len({d.date for d in sel})
        c1, i1, n1 = _sum(sample or [wk])
        cur = stats.cpr3(c1, i1, r3.get("p")) if n1 else None
        c0, i0, n0 = _sum(base)
        b = stats.cpr3(c0, i0, r3.get("p0")) if n0 >= CPR3_BASE_MIN_DAYS else None
        m.cpr3 = cur
        m.extra["cpr3_baseline"] = b
        if cur is not None and b:
            rel = cur / b - 1.0
            q.metrics["cpr3"] = {"value": round(cur, 6), "baseline": round(b, 6), "rel": round(rel, 6),
                                 "base_days": n0, "state": "AMBER" if rel > lim else "GREEN"}


def _attach_step_signals(a: Analysis, sess: Session, bundle: T.FactsBundle,
                         rows: Optional[Sequence[T.QualityRow]]) -> None:
    """(1) mCPI của bước tăng ngân sách gần nhất (trong scale.cum_window_days) → m.mcpi cho R4/R8/phong bì;
    (2) chấm cả thang ép tCPA luỹ kế (watch.ladder, có đối chứng) → m.extra['ladder']; thang trượt → R6 dừng + P2."""
    st, pol, control = sess.ledger, sess.policy, sess.control
    window = int(pol.get("scale.cum_window_days", 21) or 21)
    for cid, m in a.metrics.items():
        mc = control.campaigns.get(cid)
        if mc is None:
            continue
        series = organic_series(control, mc.cell, rows)
        ups = [c for c in policy_mod.bot_changes(st, cid, T.Field.DAILY_BUDGET)
               if not c.is_rollback and T.direction_of(c.field, c.before, c.after) is T.Direction.UP]
        if ups:
            d0 = _parse_iso(ups[-1].ts)
            if d0 is not None and 0 <= (sess.run.as_of - d0.date()).days < window and m.mcpi is None:
                m.mcpi = watch.step_mcpi(bundle, cid, d0.date(), policy=pol, phi=float(m.phi or 1.0),
                                         control_series=series)
        if T.Field.TARGET_CPA not in (mc.allowed_levers or []):
            continue
        lad = watch.ladder(cid, st, bundle, pol, as_of=sess.run.as_of, control_series=series)
        if lad.get("steps"):
            m.extra["ladder"] = {k: lad.get(k) for k in ("ok", "verdict", "net_volume_ratio", "raw_ratio",
                                                       "rollback_to", "stop_until", "steps", "start_date")}
            if lad.get("ok") is False:
                # số định dạng kiểu Việt (E1, rep_39 §4: float thô ở đây làm cổng hình thức trượt → MAIN sập)
                sess.alerts.append({"p": "P2", "code": "PRESSURE_LADDER",
                                    "text": f"Thang ép tCPA camp {cid}: volume ròng "
                                            f"{report._ratio_pct(lad.get('net_volume_ratio'))} so với đầu thang, dưới "
                                            f"ngưỡng — ngừng ép; cân nhắc hoàn tCPA về "
                                            f"{report._money(lad.get('rollback_to'))}"})


def organic_series(control: T.ControlFile, cell_id: Optional[str],
                   rows: Optional[Sequence[T.QualityRow]]) -> Optional[dict[date, float]]:
    """Đối chứng của watch: install organic cùng thị trường theo ngày (GA4 uac_quality, nhóm organic_play, nước
    thuộc ô). Không có bảng GA4 / không có dòng → None (watch ra NO_CONTROL, không hoàn theo ε)."""
    cell = control.cells.get(cell_id or "")
    if cell is None or not rows:
        return None
    countries = {c.strip().upper() for c in (cell.countries or [cell.market])}
    plat = T.Platform(cell.platform).value.upper()
    out: dict[date, float] = {}
    for r in rows:
        if r.traffic_group != "organic_play" or str(r.country or "").strip().upper() not in countries:
            continue
        if r.platform and str(r.platform).upper() != plat:
            continue
        out[r.cohort_date] = out.get(r.cohort_date, 0.0) + float(r.n or 0)
    return out or None


def struct_disc(p: T.Proposal) -> Any:
    """Phần phân biệt thực thể của lệnh cấu trúc (cùng camp + trường + luật vẫn là hai lệnh khác nhau): lệnh tạo →
    intent_key; lệnh trạng thái ad group / ad → (ad group, ad). Lệnh khác → None."""
    if p.field is None:
        return None
    f = T.Field(p.field)
    v = p.after if isinstance(p.after, Mapping) else {}
    if f in T.CREATE_FIELDS:
        return str(v.get("intent_key") or "")
    if f in T.ENTITY_STATUS_FIELDS:
        return (str(v.get("ad_group_id") or ""), str(v.get("ad_id") or ""))
    return None


def _merge_proposals(plan: T.PlanResult, extra: Sequence[T.Proposal],
                     struct: Sequence[T.Proposal] = ()) -> list[T.Proposal]:
    """Đề xuất an toàn (hoàn/nhịp chi) thắng đề xuất policy cùng camp + trường; ≤ 1 ghi/camp (trừ cặp R8).
    Đề xuất đổi khung / test (SPEC v3, `struct`) đứng SAU luật số: bỏ khi đã có lệnh cùng camp + trường + thực thể;
    việc tay của chúng đứng cạnh việc tay của policy. Executor vẫn chạy ≤ 1 lệnh / camp / lượt."""
    taken: set[tuple[str, Optional[str]]] = set()
    out: list[T.Proposal] = []
    for p in extra:
        k = (str(p.campaign_id), p.field.value if p.field else None)
        if k in taken:
            continue
        taken.add(k)
        out.append(p)
    camps = {str(p.campaign_id) for p in out}
    for p in plan.proposals:
        if str(p.campaign_id) in camps and p.rule_id not in (T.RuleId.R8_REALLOC_ADD, T.RuleId.R8_REALLOC_CUT):
            continue
        out.append(p)
    # thay chữ (SPEC v2 §E): chỉ khi camp không có lệnh ghi nào khác lượt này (một thay đổi/camp — chấm không lẫn)
    written = {str(p.campaign_id) for p in out if p.field is not None}
    text = [p for p in getattr(plan, "text_swaps", None) or [] if str(p.campaign_id) not in written]
    keys = {(str(p.campaign_id), p.field.value, struct_disc(p)) for p in out + text if p.field is not None}
    st_write: list[T.Proposal] = []
    st_manual: list[T.Proposal] = []
    for p in struct or ():
        if p.field is None:
            st_manual.append(p)
            continue
        k = (str(p.campaign_id), p.field.value, struct_disc(p))
        if k in keys:
            continue
        keys.add(k)
        st_write.append(p)
    return out + text + st_write + list(plan.manual) + st_manual + list(plan.envelope)


def gctx_for(sess: Session, a: Analysis, *, todays_plan: Optional[list[T.Proposal]] = None,
             client_counts: bool = True) -> T.GuardContext:
    """GuardContext của lượt (pha PLAN; executor tự đặt live/validate cho pha EXECUTE)."""
    acct_today: dict[str, int] = {}
    ops_left: Optional[int] = None
    if client_counts and sess.keys.get("account"):
        try:
            acct_today = account_state.counts_on(list(sess.ctx.accounts), sess.run.as_of, tz=sess.account_tz,
                                                 key=sess.keys["account"])
            ops_left = account_state.api_ops_left(sess.run.as_of, sess.policy, key=sess.keys["account"])
        except Exception as exc:  # noqa: BLE001 — đọc lỗi = guard G16/G24 chặn
            sess.notes.append(f"Không đọc được bộ đếm cấp tài khoản: {type(exc).__name__}: {exc}")
            acct_today = {}
    elif not sess.run.is_runner:
        acct_today = {c: 0 for c in sess.ctx.accounts}       # máy không giữ khoá: chỉ để guard PLAN chạy hết
    g = T.GuardContext(run=sess.run, ctx=sess.ctx, control=sess.control, policy=sess.policy,
                       activation=sess.activation, ledger=sess.ledger, integrity=a.integrity, metrics=a.metrics,
                       cells=a.cells, quality=a.quality, freeze_windows=a.freeze, account_changes_today=acct_today,
                       api_ops_left=ops_left, effective_mode=sess.mode, worktree_clean=sess.worktree[0],
                       worktree_commit=sess.worktree[1],
                       todays_plan=todays_plan if todays_plan is not None else _todays(a))
    g.settings = dict(a.bundle.settings_latest) if a.bundle else {}   # type: ignore[attr-defined]
    # cây live camp → ad group → ad (SPEC v3: G28 tên đích / media / số ad group; classify "cái cuối cùng")
    g.tree = a.bundle.tree if a.bundle else None   # type: ignore[attr-defined]
    # nhiều máy (14/11/2026): khoá sản phẩm (G03), file đường ghi sửa dở (G05), tự kiểm mã engine (G04), trần cấp tài
    # khoản / quota chia theo số máy (G16 / G24) — None = không theo dõi (guard chạy như một máy); executor._carry giữ
    g.claim_hold = sess.claim_hold   # type: ignore[attr-defined]
    g.worktree_dirty = sess.worktree_dirty   # type: ignore[attr-defined]
    g.engine_selfcheck = sess.engine_selfcheck   # type: ignore[attr-defined]
    g.account_holders = sess.account_holders   # type: ignore[attr-defined]
    g.api_holders = sess.api_holders   # type: ignore[attr-defined]
    g.account_changes_live = None      # type: ignore[attr-defined] — SAFETY-7: executor điền ở pha EXECUTE (đọc live)
    return g


def _todays(a: Analysis) -> list[T.Proposal]:
    out = [x.proposal for x in a.actions if x.proposal.field is not None]
    if not out and a.plan is not None:
        out = [p for p in _merge_proposals(a.plan, a.extra_proposals, a.struct_proposals) if p.field is not None]
    # lệnh thay chữ đang chờ (đề xuất lượt trước, chỗ thay vẫn còn nguyên) — kế hoạch hôm nay "vẫn sinh" nó (G22);
    # lệnh đổi khung / test đang chờ mà bộ lập kế hoạch vẫn sinh lại khi ẩn chính nó (_struct_carry)
    return out + list(a.text_carry) + list(a.struct_carry)


def _camp_mode(sess: Session, cid: str) -> T.Mode:
    m = config.effective_mode(sess.control, sess.activation, sess.kill, is_runner=sess.run.is_runner,
                              campaign_id=cid or None) if cid else sess.mode
    return T.mode_min(m, sess.mode)


def make_action(sess: Session, a: Analysis, prop: T.Proposal, action_id: str, gctx: T.GuardContext,
                *, approvals_: Sequence[T.ApprovalRecord] = ()) -> T.Action:
    """round_safe → classify → guards(PLAN) → initial_state. Lỗi đọc (tiền tệ lạ…) → CẤM, không đoán."""
    now = sess.run.now
    ttl = int(sess.policy.get("approval.ttl_hours", approvals.DEFAULT_TTL_HOURS))
    reasons: list[str] = []
    p = prop
    if p.field is not None:
        try:
            p = guards.round_safe(prop, sess.control.currency, sess.policy)
        except T.UacError as exc:
            reasons.append(f"Không làm tròn được theo tiền tệ: {exc}")
    try:
        cls = classify.classify(p, ctx=sess.ctx, control=sess.control, policy=sess.policy, cells=a.cells,
                                quality=a.quality, ledger=sess.ledger, as_of=sess.run.as_of, integrity=a.integrity,
                                tree=getattr(gctx, "tree", None))
    except T.UacError as exc:
        cls = T.Classification(T.ActionClass.FORBIDDEN, [f"Không phân lớp được: {exc}"])
    if reasons:
        cls = T.Classification(T.ActionClass.FORBIDDEN, list(cls.reasons) + reasons)
    veto = None
    # thay chữ chiều tới + lệnh TẠO (SPEC v3 §A.8: AUTO + VETO structure.veto_minutes_create) đi cửa sổ phủ quyết
    text_fwd = (p.field is not None and T.is_text_field(p.field) and p.rule_id is T.RuleId.TEXT_SWAP) or \
        (p.field is not None and T.Field(p.field) in T.CREATE_FIELDS)
    if cls.veto_minutes and (p.is_increase or text_fwd):
        veto = _iso(now + timedelta(minutes=int(cls.veto_minutes)))
    act = T.Action(action_id=action_id, proposal=p, classification=cls, state=T.ActionState.PROPOSED,
                   run_id=sess.run.run_id, created_at=_iso(now), expires_at=_iso(now + timedelta(hours=ttl)),
                   veto_deadline=veto, approvals=list(approvals_), policy_sha=sess.policy.sha,
                   control_sha=sess.control.sha)
    results: list[T.GuardResult] = []
    if p.field is not None and cls.action_class not in (T.ActionClass.FORBIDDEN, T.ActionClass.MANUAL):
        results = list(guards.evaluate(act, gctx, T.Phase.PLAN))
        blocked = [r for r in results if r.outcome is T.GuardOutcome.BLOCK]
        if blocked and all(r.guard_id is T.GuardId.G21 for r in blocked):
            # G21 dead-man (plan §6: "về chế độ chỉ duyệt"): AUTO tăng thành cần duyệt (T1 + thư xin duyệt), không chặn
            # im lặng — chặn im lặng thì không ai được hỏi, nên không ai tương tác lại và lệnh tăng bị chặn mãi.
            cls = T.Classification(T.max_class(cls.action_class, T.ActionClass.T1),
                                   list(cls.reasons) + [f"T1: {blocked[0].reason}"],
                                   overspend_pct_after=cls.overspend_pct_after, veto_minutes=None)
            act = dataclasses.replace(act, classification=cls, veto_deadline=None)
            results = list(guards.evaluate(act, gctx, T.Phase.PLAN))
    act.guards = results
    summ = T.summarize_guards(results)
    # thay chữ chiều tới: lớp AUTO đi cửa sổ VETO như lệnh tăng (PENDING_VETO), không chạy ngay
    act.state = classify.initial_state(cls, _camp_mode(sess, str(p.campaign_id or "")), summ,
                                       is_increase=p.is_increase or text_fwd, rule_id=p.rule_id)
    return act


def build_actions(sess: Session, a: Analysis) -> list[T.Action]:
    if a.plan is None:
        return []
    props = _merge_proposals(a.plan, a.extra_proposals, a.struct_proposals)
    taken: list[str] = []
    ids: list[str] = []
    for _ in props:
        aid = ledger.next_action_id(sess.code, sess.run.as_of, sess.ledger, taken=taken)
        taken.append(aid)
        ids.append(aid)
    # cặp R8: lệnh CỘNG trỏ về lệnh CẮT (chỉ chạy khi cắt đã áp)
    cut_of: dict[str, str] = {}
    for p, aid in zip(props, ids):
        if p.rule_id is T.RuleId.R8_REALLOC_CUT:
            cut_of[str((p.evidence or {}).get("r8_pair", {}).get("cell") or p.cell)] = aid
    for p in props:
        if p.rule_id is T.RuleId.R8_REALLOC_ADD and not p.parent_id:
            p.parent_id = cut_of.get(str((p.evidence or {}).get("r8_pair", {}).get("cell") or p.cell))
    gctx = gctx_for(sess, a, todays_plan=[p for p in props if p.field is not None])
    out = []
    for p, aid in zip(props, ids):
        out.append(make_action(sess, a, p, aid, gctx))
    return out


PLAN_WRITE_TRIES = 4      # mã action trùng với lượt chạy song song → đọc lại sổ, cấp lại mã (ledger.ActionIdTaken)


def _reissue(sess: Session, a: Analysis, acts: Sequence[T.Action]) -> list[T.Action]:
    """Cấp lại mã + phân lớp + guard PLAN cho các action trên sổ VỪA đọc lại (giữ đề xuất và bản ghi duyệt); cặp R8
    trỏ theo mã mới."""
    taken: list[str] = []
    remap: dict[str, str] = {}
    for act in acts:
        aid = ledger.next_action_id(sess.code, sess.run.as_of, sess.ledger, taken=taken)
        taken.append(aid)
        remap[act.action_id] = aid
    gctx = gctx_for(sess, a, todays_plan=[x.proposal for x in acts if x.proposal.field is not None])
    out = []
    for act in acts:
        p = act.proposal
        if p.parent_id in remap:
            p = dataclasses.replace(p, parent_id=remap[p.parent_id])
        out.append(make_action(sess, a, p, remap[act.action_id], gctx, approvals_=list(act.approvals)))
    return out


def record_plan(sess: Session, a: Analysis, *, rules: Optional[set[T.RuleId]] = None) -> None:
    """PROPOSED + CLASSIFIED cho từng action (chỉ luật trong `rules` nếu có), WATCH_RESULT/MEMORY_UPDATE (khi không lọc
    luật) — máy giữ khoá, không dry_run. Mã action do một lượt khác (cùng phút) vừa cấp → đọc lại sổ, cấp mã + guard lại,
    lọc trùng trên sổ mới rồi ghi lại (sổ từ chối mã trùng dưới khoá ghi)."""
    if not sess.can_write:
        return
    acts = [x for x in a.actions if rules is None or x.proposal.rule_id in rules]
    results = list(a.watch_results) if rules is None else []
    # dòng TEST_* do lượt theo dõi test sinh (SPEC v3 §D, testing_uac.review) — ghi một lần cùng đề xuất của lượt
    test_lines = [dict(x) for x in a.struct_lines] if rules is None else []
    for _ in range(PLAN_WRITE_TRIES):
        try:
            append_lines(sess, _plan_entries(sess, acts, results) + test_lines)
            a.struct_lines = []
            if rules is None:
                a.test_design_lines = []
            return
        except ledger.ActionIdTaken as exc:
            sess.notes.append(f"Ghi đề xuất: {exc} — cấp lại mã trên sổ mới.")
            reload_ledger(sess)
            acts = _reissue(sess, a, acts)
            if rules is None or len(acts) == len(a.actions):
                a.actions = acts
    raise T.LedgerError(f"Không cấp được mã action không trùng sau {PLAN_WRITE_TRIES} lần — dừng ghi đề xuất")


def _plan_entries(sess: Session, acts: Sequence[T.Action], results: Sequence[T.WatchResult]) -> list[dict[str, Any]]:
    # lượt thử lại (10:20/11:00) sau một lượt hỏng giữa chừng, hoặc lượt khác cùng ngày: không ghi trùng đề xuất còn
    # sống của hôm nay (đọc từ sổ hiện có của phiên — record_plan đọc lại khi mã trùng)
    today = f"{sess.run.as_of:%Y%m%d}"

    def _key(x: T.Action) -> tuple:
        # lệnh cấu trúc: thêm thực thể / ý định (hai ad group khác nhau cùng camp + luật là hai đề xuất)
        return (str(x.proposal.campaign_id), x.proposal.field.value if x.proposal.field else None,
                x.proposal.rule_id.value, T.Direction(x.proposal.direction).value, struct_disc(x.proposal))
    alive: set[tuple] = set()
    seen_states: dict[tuple, set[T.ActionState]] = {}
    for aid, x in sess.ledger.actions.items():
        if aid.split("-")[2:3] != [today]:
            continue
        if x.state not in T.TERMINAL_STATES:
            alive.add(_key(x))
        seen_states.setdefault(_key(x), set()).add(x.state)
    entries: list[dict[str, Any]] = []
    for act in acts:
        k = _key(act)
        prior = seen_states.get(k) or set()
        # còn sống · đã ghi cùng kết cục (chạy lại y hệt) · MANUAL/CẤM (phân lớp tất định, ghi lại chỉ làm trùng báo
        # cáo) → không ghi lần hai. Kết cục đổi (vd SHADOW_ONLY lúc sáng → nay chờ duyệt) vẫn được ghi.
        if k in alive or act.state in prior or prior & {T.ActionState.MANUAL_OPEN, T.ActionState.FORBIDDEN}:
            continue
        st = act.state
        act.state = T.ActionState.PROPOSED
        entries.append(ledger.action_entry(T.LedgerEvent.PROPOSED, act, sess.run, sess.hashes, actor="system"))
        act.state = st
        entries.append(ledger.action_entry(T.LedgerEvent.CLASSIFIED, act, sess.run, sess.hashes, actor="system",
                                           guards=[T.to_jsonable(g) for g in act.guards]))
    entries.extend(watch.watch_entries(results))
    entries.extend(watch.memory_updates(results))
    return entries


def run_done(sess: Session, a: Optional[Analysis]) -> None:
    detail: dict[str, Any] = {"day": sess.run.as_of.isoformat(), "slot": sess.run.slot.value}
    if a is not None:
        if a.conv_hash:
            detail["conv_action_hash"] = a.conv_hash
        if a.plan is not None and a.plan.regimes:
            detail["regimes"] = {k: T.CellRegime(v).value for k, v in a.plan.regimes.items()}
    append_lines(sess, [{"event": T.LedgerEvent.RUN_DONE.value, "actor": "system",
                         "note": f"Xong lượt {sess.run.slot.value}", "detail": detail}])


def send_receipt(sess: Session, mailbox: Optional[T.MailClient], kind: str) -> Optional[dict[str, Any]]:
    """Biên nhận máy-đọc (autopilot_core.receipts) gửi tới CHÍNH hộp thư bot (địa chỉ THẬT đọc từ Gmail profile, không
    phải nhãn token, không phải danh tính bot Google Ads) sau RUN_DONE của lượt không có thư người đọc (QUALITY) — máy
    canh trên máy dev đọc nó. Hộp thư không cho đọc địa chỉ (bản giả cũ) → danh tính bot như trước. Chỉ máy giữ khoá ghi
    được; lỗi gửi không làm hỏng lượt (ghi chú)."""
    if mailbox is None or not sess.can_write:
        return None
    try:
        own = _mailbox_addr(sess, mailbox)
    except T.MailboxError as exc:
        sess.notes.append(f"Không đọc được địa chỉ hộp thư bot để gửi biên nhận {kind}: {exc}")
        return None
    to = [own] if own else [b for b in sess.bot_identities if "@" in b][:1]
    if not to:
        return None
    subject, text = _CORE_RECEIPTS.receipt(_CORE_NETWORK, sess.code, kind, sess.run.as_of)
    try:
        return mailbox.send(approvals._build(sess.ctx, to=to, cc=[], subject=subject, text=text), thread_id=None)
    except Exception as exc:  # noqa: BLE001
        sess.notes.append(f"Không gửi được biên nhận {kind} cho máy canh: {type(exc).__name__}: {exc}")
        return None


def already_done(sess: Session) -> bool:
    return f"{sess.run.as_of.isoformat()}/{sess.run.slot.value}" in (sess.ledger.run_done or set())


# ============================================================================ hộp thư + duyệt
def _mailbox_error(exc: BaseException) -> T.MailboxError:
    """Mọi lỗi hộp thư bot → T.MailboxError (bên gọi bắt được như mọi lỗi, lượt chạy không dừng ngang trước phanh):
    SystemExit của send_email (token hết hạn/thu hồi, hộp thư chưa gắn sản phẩm, Gmail trả lỗi HTTP, thư bị từ chối
    trước khi gửi) VÀ lỗi đường truyền / dữ liệu (mất kết nối, hết giờ, SSL, JSON hỏng, thư Gmail sai dạng).
    `origin` = tên lớp lỗi gốc (digest_send_not_delivered xét theo nó), `status` = mã HTTP nếu có."""
    label = "" if isinstance(exc, SystemExit) else f"{type(exc).__name__}: "
    return T.MailboxError(f"Hộp thư bot: {label}{exc}", origin=type(exc).__name__, status=_http_status(exc))


class _AsMailboxError:
    """Khối `with`: mọi lỗi bên trong (trừ T.MailboxError đã đổi sẵn, KeyboardInterrupt) → T.MailboxError."""

    def __enter__(self) -> None:
        return None

    def __exit__(self, et: Any, ev: Any, tb: Any) -> bool:
        if ev is None or isinstance(ev, T.MailboxError) or not isinstance(ev, (SystemExit, Exception)):
            return False
        raise _mailbox_error(ev) from None


class GmailMailClient:
    """Hộp thư HIỆU LỰC thật của máy giữ khoá (D6: nhãn machine.json → lùi về uac_autopilot_mailbox) — đọc qua Gmail
    API, gửi qua send_email.send_built_message. ĐIỂM GỬI DUY NHẤT của engine: mọi thư (trừ `private=True` — thư mang mã xác nhận) được Cc người `approval_people.always_cc` (`always_cc` =
    email đã phân giải). MỌI lỗi khi gọi Gmail — SystemExit của send_email, lỗi mạng / hết giờ / SSL (requests), JSON
    hỏng, thư sai dạng — đổi thành T.MailboxError (lượt chạy chỉ giảm + P1, không dừng ngang trước phanh)."""

    def __init__(self, account: str, always_cc: Iterable[str] = ()):
        self.account = account
        self.always_cc = [str(x) for x in always_cc or [] if str(x).strip()]

    def _api(self, method: str, path: str, **kw: Any) -> dict:
        import send_email
        prev = send_email._ACCOUNT
        send_email._ACCOUNT = self.account
        try:
            with _AsMailboxError():
                res = send_email._api(method, path, **kw)
                if not isinstance(res, dict):
                    raise ValueError(f"Gmail trả dữ liệu sai dạng ({type(res).__name__})")
                return res
        finally:
            send_email._ACCOUNT = prev

    def address(self) -> str:
        """Địa chỉ THẬT của hộp thư bot (send_email.mailbox_address — Gmail users/me/profile, nhớ trong phiên)."""
        import send_email
        with _AsMailboxError():
            return send_email.mailbox_address(self.account)

    def list_messages(self, query: str, since: Optional[datetime] = None) -> list[str]:
        q = query + (f" after:{int(since.timestamp())}" if since else "")
        res = self._api("GET", "messages", params={"q": q, "maxResults": 100})
        with _AsMailboxError():
            return [str(m["id"]) for m in res.get("messages") or []]

    def get_message(self, message_id: str) -> T.InboundMail:
        import send_email
        msg = self._api("GET", f"messages/{message_id}", params={"format": "full"})
        with _AsMailboxError():
            v = send_email.message_view(msg)
            html_parts: list[str] = []
            send_email._walk(msg.get("payload") or {}, [], html_parts, [])
            headers = [(h.get("name", ""), h.get("value", "")) for h in (msg.get("payload") or {}).get("headers", [])]
            ts = datetime.fromtimestamp(int(msg.get("internalDate", "0")) / 1000, tz=timezone.utc)
            return T.InboundMail(message_id=v.get("messageId") or str(v.get("id")), thread_id=str(v.get("threadId")),
                                 received_at=ts, from_addr=v.get("from") or "", subject=v.get("subject") or "",
                                 text=v.get("text") or "", html="\n".join(html_parts), headers=headers)

    def send(self, msg: Any, *, thread_id: Optional[str] = None, private: bool = False) -> dict:
        import send_email
        if not private:
            _PEOPLE.add_cc(msg, self.always_cc)
        with _AsMailboxError():
            return send_email.send_built_message(msg, account=self.account, thread_id=thread_id)

    def message_id_of(self, sent_id: str) -> str:
        """Message-ID THẬT của thư vừa gửi (Gmail có thể thay Message-ID tự đặt) — chỉ đọc header, không đọc nội dung."""
        import send_email
        msg = self._api("GET", f"messages/{sent_id}", params={"format": "metadata", "metadataHeaders": ["Message-ID"]})
        with _AsMailboxError():
            return send_email._header(msg, "Message-ID") or ""


class ImapMailClient:
    """Hộp thư bot trên MÁY CHỦ THƯ NỘI BỘ (IMAP đọc + SMTP gửi) — cùng giao diện GmailMailClient, chọn khi nhãn hộp có
    config/mail-imap-<nhãn>-credentials.json (autopilot_core.imapbox.backend_for). ĐIỂM GỬI DUY NHẤT của engine như bản Gmail:
    mọi thư (trừ `private=True`) được Cc người `approval_people.always_cc`; mọi lỗi (chìa thiếu, sai mật khẩu, mất kết nối,
    thư bị cổng gửi từ chối) → T.MailboxError. Truy vấn Gmail (`in:inbox newer_than:3d`) không dùng: đọc INBOX từ mốc
    `since`. Message-ID của thư vừa gửi là id máy tự đặt (nguồn "built") — máy chủ nhận không có bản đọc lại để đối chiếu."""

    def __init__(self, account: str, always_cc: Iterable[str] = (), *, box: Any = None):
        self.account = account
        self.always_cc = [str(x) for x in always_cc or [] if str(x).strip()]
        self._box = box

    def _open(self) -> Any:
        if self._box is None:
            with _AsMailboxError():
                self._box = _IMAPBOX.ImapBox.open(self.account, Path(config._claims_root()))
        return self._box

    def address(self) -> str:
        with _AsMailboxError():
            return self._open().address()

    def list_messages(self, query: str, since: Optional[datetime] = None) -> list[str]:
        box = self._open()
        with _AsMailboxError():
            return box.list_inbox(since)

    def get_message(self, message_id: str) -> T.InboundMail:
        box = self._open()
        with _AsMailboxError():
            d = box.fetch(message_id)
            return T.InboundMail(message_id=d["message_id"], thread_id=d["thread_id"], received_at=d["received_at"],
                                 from_addr=d["from_addr"], subject=d["subject"], text=d["text"], html=d["html"],
                                 headers=list(d["headers"]))

    def send(self, msg: Any, *, thread_id: Optional[str] = None, private: bool = False) -> dict:
        box = self._open()
        with _AsMailboxError():
            return box.send(msg, thread_id=thread_id, always_cc=self.always_cc, private=private)

    def message_id_of(self, sent_id: str) -> str:
        return ""        # không đọc lại được từ máy chủ nhận → sent_message_id dùng id tự đặt (nguồn "built")

    def auth_probe(self) -> dict[str, Any]:
        box = self._open()
        with _AsMailboxError():
            return box.auth_probe()


def mail_backend(label: Any) -> str:
    """"imap" (mail nội bộ) hoặc "gmail" theo file chìa của nhãn trên máy này (autopilot_core.imapbox.backend_for)."""
    try:
        return _IMAPBOX.backend_for(label, Path(config._claims_root()))
    except Exception:  # noqa: BLE001 — không phân giải được: đường Gmail cũ
        return _IMAPBOX.BACKEND_GMAIL


def make_mailbox(label: str, always_cc: Iterable[str] = ()) -> Any:
    """Hộp thư thật theo nhãn: mail nội bộ nếu có chìa IMAP của nhãn, không thì Gmail (như trước)."""
    if mail_backend(label) == _IMAPBOX.BACKEND_IMAP:
        return ImapMailClient(label, always_cc)
    return GmailMailClient(label, always_cc)


def imap_auth_problems(sess: Session, mailbox: Any) -> tuple[list[str], list[str]]:
    """(vấn đề chặn, thông tin) về Authentication-Results của hộp thư nội bộ — chỉ khi hộp là ImapMailClient. Máy chủ nhận
    KHÔNG ghi Authentication-Results → engine từ chối MỌI lệnh qua thư (kể cả DUNG): vấn đề. Chưa có thư nào để đo → thông tin."""
    if not isinstance(mailbox, ImapMailClient):
        return [], []
    try:
        r = mailbox.auth_probe()
    except Exception as exc:  # noqa: BLE001
        return [], [f"Không đo được Authentication-Results của hộp thư nội bộ ({type(exc).__name__}) — lượt chạy sau thử lại."]
    if not r.get("checked"):
        return [], ["Hộp thư nội bộ chưa có thư nào từ người khác trong 30 ngày nên chưa đo được máy chủ có ghi "
                    "Authentication-Results không — nhờ một người trong công ty gửi thư tới hộp bot rồi chạy "
                    f"`{_CORE_RUNNER.py_cmd()} scripts/autopilot_core/imapbox.py probe --account {sess.ctx.mailbox_account}`."]
    if not r.get("with_auth"):
        return [f"Máy chủ thư nội bộ KHÔNG ghi Authentication-Results vào {r['checked']} thư đến gần nhất — engine sẽ từ "
                "chối MỌI lệnh qua thư (kể cả DUNG). Quản trị máy chủ thư phải bật ghi header này, hoặc đổi nhãn hộp về Gmail "
                "(xoá config/mail-imap-<nhãn>-credentials.json)."], []
    if not r.get("with_pass"):
        return [], ["Thư đến có Authentication-Results nhưng chưa thấy dkim/spf/dmarc=pass — lệnh của người có thể vẫn bị từ "
                    "chối (kiểm DKIM/SPF của người gửi)."]
    return [], []


def sent_message_id(mailbox: Any, msg: Any, sent: Optional[Mapping[str, Any]]) -> tuple[str, str]:
    """(Message-ID, nguồn) của thư bot vừa gửi: ĐỌC LẠI từ hộp thư ("readback") — không giả định Gmail giữ id tự đặt;
    đọc lỗi → id tự đặt trong thư ("built": nếu Gmail đã thay thì câu trả lời không ràng buộc được = không làm gì)."""
    reader = getattr(mailbox, "message_id_of", None)
    sid = str((sent or {}).get("id") or "")
    if callable(reader) and sid:
        try:
            mid = reader(sid)
            if mid:
                return str(mid), "readback"
        except Exception:  # noqa: BLE001 — đọc lại lỗi: lùi về id tự đặt
            pass
    try:
        built = msg["Message-ID"] if msg is not None and hasattr(msg, "get") else None
    except Exception:  # noqa: BLE001
        built = None
    return (str(built), "built") if built else ("", "")


def _bot_detail(mailbox: Any, msg: Any, sent: Optional[Mapping[str, Any]]) -> dict[str, Any]:
    mid, src = sent_message_id(mailbox, msg, sent)
    return approvals.bot_mail_detail(sent or {}, bot_msgid=mid, msgid_source=src)


def people_directory(sess: Session) -> Any:
    """Danh bạ EMAIL hợp nhất (D6 — autopilot_core.people.load_directory): config/autopilot_people.json (commit chung)
    ∪ danh bạ của phiên (sess.directory — đã hợp nhất ở open_session, MUST-1: email của một handle = GỘP hai nguồn).
    Dùng cho always_cc; mọi người nhận khác + xác thực người gửi dùng thẳng sess.directory (cùng nguồn)."""
    local = None
    if sess.directory is not None:
        local = {"approvers": {h: {"emails": list(e.emails or [])} for h, e in (sess.directory.approvers or {}).items()}}
    try:
        return _PEOPLE.load_directory(Path(config._claims_root()), local_raw=local)
    except Exception:  # noqa: BLE001 — file chung đọc lỗi: chỉ danh bạ cục bộ
        return _PEOPLE.merge_directories({}, _PEOPLE.local_emails(local))


def always_cc_status(sess: Session) -> tuple[list[str], list[str]]:
    """(email phân giải được, handle THIẾU email) của `approval_people.always_cc` qua danh bạ hợp nhất (D6/R4)."""
    hs = config.approval_people(sess.policy)["always_cc"]
    return _PEOPLE.always_cc_status(hs, people_directory(sess))


def always_cc_emails(sess: Session) -> list[str]:
    """Email của người `approval_people.always_cc` (Cc MỌI thư ở điểm gửi). Người thiếu email → bỏ, báo P1
    (missing_cc_problems) — thư VẪN gửi."""
    try:
        return always_cc_status(sess)[0]
    except Exception:  # noqa: BLE001
        return []


def missing_cc_problems(sess: Session) -> list[str]:
    """Câu P1 (autopilot_core.people.missing_cc_problem) cho từng người always_cc chưa có email — preflight + báo cáo."""
    try:
        return [_PEOPLE.missing_cc_problem(h) for h in always_cc_status(sess)[1]]
    except Exception as exc:  # noqa: BLE001
        return [f"không kiểm được email người luôn Cc: {type(exc).__name__}: {exc}"]


MISSING_CC_ALERT = "ALWAYS_CC_MISSING"
SCHEDULE_HEALTH_ALERT = "SCHEDULE_HEALTH"


def schedule_health_problems() -> list[dict[str, str]]:
    """E2E-REAL-5 / GIT-CLAIMS-4: sức khoẻ lịch đã cài của MÁY NÀY (autopilot_core.autoupdate.health — không mạng): lần tự
    cập nhật lịch sau pull lỗi (P1), lịch Task Scheduler lệch code / policy / múi giờ (P2 — reset/rebase không qua hook),
    python đã ghi lúc cài mất (P1). Máy chưa cài (không installed.json) → []. Preflight + cảnh báo đầu thư ngày."""
    try:
        from autopilot_core import autoupdate as _AU   # noqa: WPS433
        hh = _AU.health(Path(config._claims_root()))
    except Exception as exc:  # noqa: BLE001 — không bao giờ làm hỏng lượt
        return [{"severity": "P2", "text": f"không kiểm được lịch đã cài trên máy: {type(exc).__name__}: {exc}"[:240]}]
    return [{"severity": str(p.get("severity") or "P2"), "text": str(p.get("text") or "")}
            for p in (hh.get("problems") or []) if isinstance(p, Mapping) and p.get("text")]


def schedule_label(root: Optional[Path] = None) -> str:
    """MAC-REAL-10: tiền tố dòng sức khoẻ lịch trong thư ngày / preflight theo NỀN đã ghi lúc cài (installed.json →
    taskreg.scheduler_name): Windows "Lịch Task Scheduler của máy", macOS "Lịch launchd (LaunchAgent) của máy" — không
    ghi cứng Task Scheduler trên Mac. Nhiều nền / không đọc được → nền đang chạy; lỗi → "Lịch của máy"."""
    try:
        tr = _taskreg()
        inst = tr.load_installed(Path(root) if root is not None else Path(config._claims_root()))
        plats = {str(e.get("platform") or "") for e in (inst.get("entries") or {}).values()
                 if isinstance(e, Mapping)} - {""}
        return f"Lịch {tr.scheduler_name(next(iter(plats)) if len(plats) == 1 else None)} của máy"
    except Exception:  # noqa: BLE001 — chữ in, không bao giờ làm hỏng lượt
        return "Lịch của máy"


def mailbox_for(sess: Session) -> Optional[T.MailClient]:
    """Hộp thư thật của lượt: máy GIỮ KHOÁ (can_write) + có hộp hiệu lực (D6: machine.json → projects.json). Cả gửi lẫn
    đọc lệnh dùng cùng nhãn."""
    if not sess.can_write or not sess.ctx.mailbox_account:
        return None
    return make_mailbox(sess.ctx.mailbox_account, always_cc_emails(sess))


def mailbox_address(sess: Session, mailbox: Any = None) -> str:
    """Địa chỉ hộp thư hiệu lực (thư ngày ghi "trả lời DUNG vào hộp …"): đọc từ hộp (Gmail profile) → lùi về địa chỉ
    đã ghi trong machine.json. Không đọc được → ""."""
    if mailbox is not None:
        try:
            addr = _mailbox_addr(sess, mailbox)
            if addr:
                return addr
        except Exception:  # noqa: BLE001
            pass
    try:
        return str(config.mailbox_info(sess.code).get("address") or "")
    except Exception:  # noqa: BLE001
        return ""


def stop_hint(sess: Session, mailbox: Any = None) -> str:
    """Một dòng thư ngày (D6): trả lời DUNG vào ĐÚNG hộp máy đang đọc (networks.stop_hint)."""
    return _NET_MB.stop_hint(sess.code, mailbox_address(sess, mailbox), _CORE_NETWORK)


def _mailbox_addr(sess: Session, mailbox: Any) -> str:
    """Địa chỉ thật của hộp thư bot (mailbox.address(), nhớ trong lượt); hộp thư không có address() → "". Hộp thư hỏng
    → T.MailboxError (bên gọi quyết)."""
    if sess.bot_mailbox_addr:
        return sess.bot_mailbox_addr
    fn = getattr(mailbox, "address", None)
    if not callable(fn):
        return ""
    addr = str(fn() or "").strip().lower()
    sess.bot_mailbox_addr = addr if "@" in addr else ""
    if sess.bot_mailbox_addr and sess.can_write:
        _remember_mailbox_address(sess.ctx.mailbox_account, sess.bot_mailbox_addr)
    return sess.bot_mailbox_addr


def _remember_mailbox_address(label: Optional[str], addr: str) -> bool:
    """E2E-REAL-3: máy giữ khoá đọc được địa chỉ hộp của CHÍNH nhãn trong machine.json mà machine.json chưa ghi / ghi
    khác → ghi lại (nhịp tim kế đưa địa chỉ vào file khoá — claims.py status hiện hộp nhận DUNG). Không có machine.json /
    nhãn khác → không làm gì. Không bao giờ ném."""
    try:
        from autopilot_core import machine as _MC   # noqa: WPS433
        root = Path(config._claims_root())
        mc = _MC.machine_config(root) or {}
        lab = str(label or "").strip().lower()
        if not mc or not lab or str(mc.get("mailbox") or "").strip().lower() != lab:
            return False
        if str(mc.get("mailbox_address") or "").strip().lower() == addr:
            return False
        _MC.ensure_machine_config(mailbox_address=addr, root=root)
        return True
    except Exception:  # noqa: BLE001
        return False


def _activation_request(lines: Sequence[Mapping[str, Any]], *, current: Optional[Mapping[str, Any]] = None
                        ) -> Optional[dict[str, Any]]:
    """Đề nghị KICHHOAT mới nhất trên sổ (dòng NOTIFIED detail.activation_request — request_activation ghi). `current`
    (4 mã băm tính lúc chạy): chỉ nhận đề nghị cho ĐÚNG bộ mã đó — cấu hình đổi sau thư thì mã cũ không kích hoạt được
    bộ mã cũ (fail-closed, như ASA _scope_current)."""
    want = approvals.activation_hashes(current) if current is not None else None
    foreign = ledger.imported_seqs(lines)     # MAIL-ACTIVATION-1: đề nghị máy CŨ phát (ký khoá máy cũ) không tính
    for ln in reversed(list(lines)):
        d = ln.get("detail") or {}
        if ln.get("seq") in foreign:
            continue
        if ln.get("event") == T.LedgerEvent.NOTIFIED.value and isinstance(d.get("activation_request"), Mapping):
            req = dict(d["activation_request"])
            if want is not None and approvals.activation_hashes(req.get("hashes")) != want:
                continue
            return req
    return None


def nl_classifier_for(sess: Session) -> tuple[Any, list[str]]:
    """(bộ phân loại LLM câu tự nhiên | None, cảnh báo). Hiểu câu tự nhiên BẬT MẶC ĐỊNH (DESIGN v5 N-a) và KHÔNG phụ
    thuộc bộ phân loại: None chỉ bỏ bước LLM — cú pháp cứng, lọc DỪNG, luật cụm từ tất định và hỏi lại bằng lựa chọn
    đánh số vẫn chạy (approvals._nl_read). Tắt tường minh → None, không cảnh báo. Bật mà máy không có lệnh `claude` /
    chưa ghim model → None + cảnh báo (người gọi ghi P3, N-e). Selftest gán sess.nl_classifier (LLM giả)."""
    if not approvals.nl_on(sess.policy, sess.control):
        return None, []
    if sess.nl_classifier is not None:
        return sess.nl_classifier, []
    from autopilot_core import nl_intent
    ok, why = nl_intent.available()
    if not ok:
        return None, [f"Hiểu câu trả lời tự nhiên: {why}."]
    if not nl_intent.nl_policy(sess.policy)["model"]:
        return None, ["Hiểu câu trả lời tự nhiên: chưa ghim model (approval.nl.model) — bỏ bước LLM, vẫn đọc luật cụm "
                      "từ tất định và hỏi lại bằng lựa chọn đánh số."]
    return nl_intent.default_classifier(), []


def preflight_nl(sess: Session) -> list[str]:
    """Cảnh báo KHÔNG chặn về hiểu câu trả lời tự nhiên (lệnh `claude` trên máy, model ghim)."""
    try:
        return nl_classifier_for(sess)[1]
    except Exception as exc:  # noqa: BLE001
        return [f"Không kiểm được bộ hiểu câu trả lời tự nhiên: {type(exc).__name__}: {exc}"]


def _reply_subject(subject: str) -> str:
    return subject if re.match(r"^\s*re\s*:", subject or "", re.I) else f"Re: {subject}".strip()


def send_nl_replies(sess: Session, mailbox: Optional[T.MailClient], outbox: Sequence[Mapping[str, Any]]) -> list[dict]:
    """Gửi thư "Đã hiểu: … — đã làm: …" / thư hỏi lại / thư xin xác nhận TRONG CÙNG LUỒNG của thư người duyệt, đọc lại
    Message-ID, ghi sổ (NOTIFIED kind=NL_ACK | NL_CONFIRM_PENDING). Thư báo có `ack_record` (DỪNG: không mục — trả lời
    "chạy lại"; "Đã hiểu … — đã làm": CHỈ các mục vừa làm — NL-SAFETY-4) ghi kèm hạn → ràng buộc được
    (approvals.nl_ack_detail). Gửi lỗi: ghi chú + cảnh báo; thư xin xác nhận / hỏi lại không gửi được
    thì không có bản ghi chờ → không lệnh nào được làm (phía an toàn)."""
    if mailbox is None or not outbox or sess.directory is None:
        return []
    import send_email
    entries: list[dict[str, Any]] = []
    for spec in outbox:
        mail = spec["mail"]
        hdr = {str(k).lower(): str(v) for k, v in (mail.headers or [])}
        try:
            if spec.get("kind") == approvals.HANDOVER_REDIRECT_KIND:
                # SAFETY-5: trả lời ĐÚNG người gửi DUNG (always_cc được Cc ở điểm gửi)
                to, cc = [approvals._addr(mail.from_addr)], []
            else:
                to, cc = approvals._recipients(sess.control, sess.directory, t3=False)
            rc = send_email.ReplyContext(thread_id=str(mail.thread_id),
                                         message_id=hdr.get("message-id") or str(mail.message_id),
                                         references=hdr.get("references", ""), subject=mail.subject or "")
            msg = send_email.build_autopilot_message(to=to, cc=cc or None, subject=_reply_subject(mail.subject or ""),
                                                     product=sess.code, text=str(spec["text"]), reply=rc)
            sent = mailbox.send(msg, thread_id=str(mail.thread_id)) or {}
        except Exception as exc:  # noqa: BLE001
            sess.notes.append(f"Không gửi được thư báo lại cho câu trả lời tự nhiên: {type(exc).__name__}: {exc}")
            sess.alerts.append({"p": "P2", "code": "NL_REPLY_FAILED", "text": "Không gửi được thư báo lại 'Đã hiểu' "
                                "— lệnh cần xác nhận / chờ chọn KHÔNG được làm."})
            continue
        det = _bot_detail(mailbox, msg, sent)
        if not det.get("thread_id"):
            det["thread_id"] = str(mail.thread_id)
        if spec.get("kind") == approvals.NL_CONFIRM_KIND and spec.get("confirm") is not None:
            if not det.get("bot_msgid_sha256"):
                sess.alerts.append({"p": "P2", "code": "NL_CONFIRM_UNBOUND", "text": "Thư xin xác nhận đã gửi nhưng "
                                    "không đọc được Message-ID — câu trả lời 'đúng' sẽ không được nhận."})
                continue
            rec = dict(spec["confirm"])
            rec.update(det)
            entries.append({"event": T.LedgerEvent.NL_CONFIRM_PENDING.value, "actor": "system",
                            "note": "Đã gửi thư xin xác nhận câu trả lời tự nhiên", "detail": rec})
        elif spec.get("kind") == approvals.HANDOVER_REDIRECT_KIND:
            entries.append({"event": T.LedgerEvent.NOTIFIED.value, "actor": "system",
                            "note": f"Đã trả lời thư DỪNG {spec.get('target')}: sản phẩm đã chuyển sang máy / hộp khác",
                            "detail": {"kind": approvals.HANDOVER_REDIRECT_KIND, "target": str(spec.get("target") or ""),
                                       **det}})
        else:
            entries.append({"event": T.LedgerEvent.NOTIFIED.value, "actor": "system",
                            "note": "Đã gửi thư báo lại 'Đã hiểu' cho câu trả lời tự nhiên",
                            "detail": approvals.nl_ack_detail(spec, det)})
    return append_lines(sess, entries)


# ============================================================================ bàn giao: thư DỪNG lạc hộp (SAFETY-5)
def handed_over_products(sess: Session, *, claims_view: Optional[Sequence[Mapping[str, Any]]] = None
                         ) -> dict[str, str]:
    """{mã: nơi đang chạy} các sản phẩm GG máy này ĐÃ BÀN GIAO: sổ cục bộ có (máy từng chạy), khoá (GG, mã) ACTIVE đang
    ở máy KHÁC (sổ khoá đã fetch — không mạng). Thư DỪNG nhắm các mã này vào hộp của máy này → chuyển hướng + chuyển yêu
    cầu dừng (SAFETY-5), không bỏ im. Đọc lỗi → {}."""
    view = list(claims_view) if claims_view is not None else _claims_view()
    mid = _my_machine_id(config._claims_root())
    out: dict[str, str] = {}
    for c in view:
        try:
            code = str(c.get("product") or "").upper()
            if not code or code == sess.code or code == "LOOP" or c.get("status") != "ACTIVE":
                continue
            holder = c.get("holder") if isinstance(c.get("holder"), Mapping) else {}
            if c.get("_mine") or (mid and str(holder.get("machine_id") or "") == mid):
                continue
            if not ledger.month_files(ledger.ledger_dir(code)):
                continue
            mb = c.get("mailbox") if isinstance(c.get("mailbox"), Mapping) else {}
            box = str(mb.get("address") or mb.get("label") or "").strip()
            who = "/".join(str(holder.get(k) or "?") for k in ("host", "user"))
            out[code] = (f"hộp {box} (máy {who})" if box else f"máy {who}")
        except Exception:  # noqa: BLE001 — một khoá đọc lỗi: bỏ khoá đó
            continue
    return out


def relay_stop(target: str, *, by: str, reason: str, claims_mod: Any = None) -> str:
    """Chuyển yêu cầu DỪNG `target` lên nhánh khoá (claims.request_stop của lõi — máy đang giữ khoá đọc mỗi lượt,
    apply_stop_requests). Lõi chưa có hàm → chỉ trả lời người gửi (đã làm) + báo. Không bao giờ ném."""
    try:
        cl = claims_mod if claims_mod is not None else _claims_mod()
        fn = getattr(cl, "request_stop", None)
        if fn is None:
            return "lõi sổ khoá chưa có request_stop — người gửi đã được báo gửi lại vào hộp mới"
        r = fn(_CORE_NETWORK, target, **_call_kw(fn, by=by, reason=reason, via="mail", root=config._claims_root()))
        ok = bool(getattr(r, "ok", r if isinstance(r, bool) else False))
        return ("đã chuyển yêu cầu dừng lên sổ khoá" if ok else
                f"chưa chuyển được yêu cầu dừng ({approvals._scrub(str(getattr(r, 'message', '') or '?'))[:160]})")
    except Exception as exc:  # noqa: BLE001
        return f"chưa chuyển được yêu cầu dừng ({type(exc).__name__})"


def apply_stop_requests(sess: Session, *, claims_mod: Any = None) -> list[dict]:
    """SAFETY-5 (máy GIỮ khoá): yêu cầu DỪNG chuyển qua nhánh khoá (autopilot_core.claims.stop_requests — stops/GG/<MÃ>
    .json, [{id, at, by, via, reason}]; máy cũ nhận thư DUNG lạc hộp ghi bằng claims.request_stop; `stop_requests` trong
    file khoá cũng nhận) chưa áp (relay_id trên sổ) và chưa bị TIEPTUC sau đó → dòng KILL (source relay). Đọc ref đã fetch
    (đầu lượt đã fetch), không mạng. KILL luôn thắng: đọc lỗi một mục → vẫn dừng."""
    if not sess.can_write:
        return []
    reqs: list[Any] = []
    try:
        cl = claims_mod if claims_mod is not None else _claims_mod()
        fn = getattr(cl, "stop_requests", None)
        if fn is not None:
            reqs.extend(fn(_CORE_NETWORK, sess.code, **_call_kw(fn, fetch=False, root=config._claims_root())) or [])
    except Exception as exc:  # noqa: BLE001 — đọc lỗi: chỉ ghi chú (lượt sau đọc lại)
        sess.notes.append(f"Không đọc được yêu cầu dừng trên sổ khoá: {type(exc).__name__}")
    claim = getattr(sess.claim_hold, "claim", None) if sess.claim_hold is not None else None
    if isinstance(sess.claim_hold, Mapping):
        claim = sess.claim_hold.get("claim")
    extra = claim.get("stop_requests") if isinstance(claim, Mapping) else None
    if isinstance(extra, list):
        reqs.extend(extra)
    if not reqs:
        return []
    applied = {str((ln.get("detail") or {}).get("relay_id") or "") for ln in sess.lines
               if ln.get("event") == T.LedgerEvent.KILL.value and (ln.get("detail") or {}).get("source") == "relay"}
    resumes = [_parse_iso(ln.get("ts")) for ln in sess.lines if ln.get("event") == T.LedgerEvent.RESUME.value]
    last_resume = max((t for t in resumes if t is not None), default=None)
    entries: list[dict[str, Any]] = []
    for r in reqs:
        r = r if isinstance(r, Mapping) else {"raw": str(r)}
        rid = str(r.get("id") or T.sha256_hex(T.canonical_json(r))[:24])
        if rid in applied:
            continue
        at = _parse_iso(r.get("at"))
        if last_resume is not None and at is not None and at <= last_resume:
            continue
        by = approvals._scrub(str(r.get("by") or "relay"))[:60]
        why = approvals._scrub(f"Yêu cầu DỪNG {sess.code} chuyển từ máy giữ khoá trước (thư DUNG gửi vào hộp cũ, "
                               f"người gửi {by}{', lúc ' + str(r.get('at')) if r.get('at') else ''}) — "
                               f"{str(r.get('reason') or '').strip()}")[:300]
        entries.append({"event": T.LedgerEvent.KILL.value, "actor": "system", "note": why,
                        "detail": {"scope": sess.code, "by": by, "source": "relay", "relay_id": rid, "reason": why}})
        applied.add(rid)
    if not entries:
        return []
    written = append_lines(sess, entries)
    reload_ledger(sess)
    sess.alerts.append({"p": "P1", "code": "STOP_RELAYED", "text": entries[0]["note"]})
    return written


def send_handover_notice(sess: Session, mailbox: Optional[T.MailClient]) -> list[dict]:
    """SAFETY-5 (máy NHẬN khoá): sau dòng IMPORT (nhập sổ của máy khác) → MỘT thư tới người nhận thư ngày (+ always_cc ở
    điểm gửi): "từ nay trả lời vào hộp <địa chỉ>; thư cũ từ hộp của máy trước không còn hiệu lực". Một lần cho mỗi dòng
    IMPORT (NOTIFIED kind HANDOVER_NOTICE mang import_seq). Gửi lỗi → lượt sau gửi lại."""
    if mailbox is None or sess.directory is None or not sess.can_write or sess.mailbox_down:
        return []
    imports = [ln for ln in sess.lines if ln.get("event") == ledger.IMPORT_EVENT
               and int((ln.get("detail") or {}).get("imported") or 0) > 0]
    if not imports:
        return []
    last = imports[-1]
    src = (last.get("detail") or {}).get("source") or {}
    mid = _my_machine_id(config._claims_root())
    if mid and str(src.get("machine_id") or "") == mid:
        return []
    done = {(ln.get("detail") or {}).get("import_seq") for ln in sess.lines
            if ln.get("event") == T.LedgerEvent.NOTIFIED.value
            and (ln.get("detail") or {}).get("kind") == approvals.HANDOVER_NOTICE_KIND}
    if last.get("seq") in done:
        return []
    addr = mailbox_address(sess, mailbox) or (sess.ctx.mailbox_account or "?")
    old = "/".join(str(src.get(k) or "?") for k in ("host", "user"))
    text = "\n".join([
        f"UAC Autopilot {sess.code} đã chuyển sang máy {sess.run.host or '?'}/{sess.run.user or '?'} "
        f"(từ {str(last.get('ts') or '')[:10]}).",
        f"Từ nay muốn DỪNG / duyệt {sess.code}: trả lời vào hộp {addr} (thư từ máy này).",
        f"Thư cũ gửi từ hộp của máy trước ({old}) KHÔNG còn hiệu lực — trả lời vào đó máy mới không đọc được "
        "(máy cũ còn chạy thì chỉ chuyển tiếp yêu cầu dừng, chậm hơn).",
        "", f"Dừng ngay: trả lời DUNG {sess.code} vào hộp {addr}."])
    try:
        import send_email
        to, cc = daily_recipients(sess)
        if not to:
            return []
        msg = send_email.build_autopilot_message(to=to, cc=cc or None, product=sess.code, text=text,
                                                 subject=f"[UAC-BAN-GIAO] {sess.code} — đổi hộp thư nhận lệnh")
        sent = mailbox.send(msg, thread_id=None) or {}
    except Exception as exc:  # noqa: BLE001 — lượt sau gửi lại
        sess.notes.append(f"Chưa gửi được thư báo đổi hộp thư sau bàn giao: {type(exc).__name__}: "
                          f"{approvals._scrub(str(exc))[:160]}")
        return []
    return append_lines(sess, [{"event": T.LedgerEvent.NOTIFIED.value, "actor": "system",
                                "note": f"Đã báo đổi hộp thư nhận lệnh sau bàn giao {sess.code}",
                                "detail": {"kind": approvals.HANDOVER_NOTICE_KIND, "import_seq": last.get("seq"),
                                           **_bot_detail(mailbox, msg, sent)}}])


def _safe_handed_over(sess: Session) -> dict[str, str]:
    try:
        return handed_over_products(sess)
    except Exception:  # noqa: BLE001
        return {}


def read_inbox(sess: Session, mailbox: Optional[T.MailClient], *, a: Optional[Analysis] = None) -> list[dict]:
    """Đọc thư trả lời (DUNG xử lý TRƯỚC mọi lệnh) → ghi sổ. HOAN/DUNG HOAN thành action hoàn (qua classify+guard).
    Câu trả lời tự nhiên (SPEC v2 §D, DESIGN v5 N): lọc DỪNG luôn chạy; hiểu câu BẬT mặc định (luật tất định luôn chạy,
    LLM khi máy có `claude`, vẫn mơ hồ thì hỏi lại đánh số); đổi mức thành đề xuất con (dựng như lệnh hoàn); thư "Đã
    hiểu: … — đã làm: …" / hỏi lại / xin xác nhận gửi trong cùng luồng sau khi ghi sổ."""
    if mailbox is None or sess.directory is None or not sess.can_write:
        return []
    try:
        # D6: chống tự duyệt trên máy = CẢNH BÁO P2 (ghi chú báo cáo), không DỪNG sản phẩm
        for w in approvals.preflight_self_approval(sess.directory) or []:
            if w not in sess.notes:
                sess.notes.append(w)
    except Exception as exc:  # noqa: BLE001 — chỉ là cảnh báo
        sess.notes.append(f"Không kiểm được token trên máy (chống tự duyệt): {type(exc).__name__}: {exc}")
    try:
        import registry
        codes = set((registry._load("projects.json").get("projects") or {}).keys())
    except Exception:  # noqa: BLE001
        codes = None
    recover_stop_kills(sess)
    classifier, warn = nl_classifier_for(sess)
    for w in warn:
        if w not in sess.notes:
            sess.notes.append(w)
            sess.alerts.append({"p": "P3", "code": "NL_UNAVAILABLE", "text": w})     # N-e: không chặn, không ồn
    outbox: list[dict[str, Any]] = []
    try:
        own = _mailbox_addr(sess, mailbox)
        for w in approvals.bot_mailbox_warnings(sess.directory, label=sess.ctx.mailbox_account, address=own):
            if w not in sess.notes:      # D6: hộp gửi của máy trùng email người duyệt → P2 (thư người đó bị bỏ như thư bot)
                sess.notes.append(w)
        bad = approvals.preflight_bot_mailbox(sess.directory, label=sess.ctx.mailbox_account, address=own)
        if bad:
            # nhãn `personal` (token cá nhân) làm hộp bot — vẫn cấm (D6): DỪNG sản phẩm như trước
            why = "Preflight chống tự duyệt từ chối chạy: " + " | ".join(bad)
            append_lines(sess, [{"event": T.LedgerEvent.KILL.value, "actor": "system", "note": why,
                                 "detail": {"scope": sess.code, "by": "auto", "source": "preflight", "reason": why}}])
            return []
        lines = approvals.process_inbox(
            sess.code, mailbox, ledger=sess.ledger, directory=sess.directory, policy=sess.policy, keys=sess.keys,
            now=sess.run.now, thread_ids=approvals.thread_ids_from_lines(sess.lines),
            seen_message_ids=approvals.seen_from_lines(sess.lines),
            bot_mailbox_addrs=_bot_addrs(sess) + ([own] if own else []),
            activation_request=_activation_request(sess.lines, current=sess.hashes), codes=codes, classifier=classifier,
            control=sess.control, nl_records_=approvals.nl_records(sess.lines, sess.code), outbox=outbox,
            handed_over=_safe_handed_over(sess))
    except T.MailboxError as exc:
        # token hết hạn / hộp thư chưa gắn / Gmail lỗi / mạng: KHÔNG dừng ngang lượt (phanh vẫn chạy), KHÔNG chạy tiếp như
        # thường (thư DUNG không đọc được) → P1 + lượt này chỉ giảm
        mailbox_unavailable(sess, exc, mailbox)
        return []
    except Exception as exc:  # noqa: BLE001 — hộp thư khác GmailMailClient / lỗi lạ khi đọc thư: xử như hộp thư hỏng
        mailbox_unavailable(sess, T.MailboxError(f"đọc thư lỗi {type(exc).__name__}: {exc}",
                                                 origin=type(exc).__name__), mailbox)
        return []
    unreadable = approvals.unreadable_lines(lines)
    rollbacks = [ln for ln in lines if ln.get("event") == T.LedgerEvent.PROPOSED.value and not ln.get("action_id")]
    # DUNG HOAN (SPEC v3 I8, Z.4): ngoài lệnh hoàn các lệnh tăng (approvals gom), tạm dừng MỌI thực thể test đang mở
    # bất kể tuổi (testing_uac.stop_all) — đi cùng đường lệnh hoàn của thư (KILL hoãn tới sau khi chúng chạy)
    marks = [ln for ln in lines if ln.get("event") == T.LedgerEvent.KILL.value
             and (ln.get("detail") or {}).get("stop_rollback")]
    if marks:
        stop_tests, aborts = _stop_all_tests(sess, marks[0])
        rollbacks += stop_tests
        lines = list(lines) + aborts
    # KILL của DUNG HOAN: hoãn tới sau khi lệnh hoàn đã dựng + chạy (cycle ghi ở `finally`); không có lệnh hoàn nào
    # thì ghi ngay như DUNG thường
    stop_kills = [ln for ln in lines if ln.get("event") == T.LedgerEvent.KILL.value
                  and (ln.get("detail") or {}).get("stop_rollback")] if rollbacks else []
    plain = [ln for ln in lines if not (ln.get("event") == T.LedgerEvent.PROPOSED.value and not ln.get("action_id"))
             and not any(ln is k for k in stop_kills)]
    written = append_lines(sess, plain)
    for ln in plain:      # SAFETY-5: thư DỪNG cho sản phẩm đã bàn giao → chuyển yêu cầu dừng lên sổ khoá
        d = ln.get("detail") or {}
        if ln.get("event") == T.LedgerEvent.ALERT.value and d.get("code") == approvals.HANDED_OVER_STOP:
            msg = relay_stop(str(d.get("target") or ""), by=str(d.get("by") or ""),
                             reason=f"thư DUNG gửi vào hộp của máy {sess.run.host or '?'} (đọc lúc "
                                    f"{sess.run.now.astimezone(timezone.utc):%Y-%m-%dT%H:%MZ})")
            sess.alerts.append({"p": "P1", "code": approvals.HANDED_OVER_STOP,
                                "text": f"{d.get('text') or ''} [{msg}]"[:400]})
    if stop_kills:
        # process_inbox áp dòng KILL vào trạng thái trong bộ nhớ — đọc lại sổ để KILL hoãn chưa có hiệu lực
        reload_ledger(sess)
    sess.pending_kills.extend(stop_kills)
    if rollbacks:
        if a is not None:
            written += _rollback_actions_from_mail(sess, rollbacks, a)
        else:
            sess.pending_rollbacks.extend(rollbacks)     # cần chỉ số lượt này (KPI ô) → dựng sau analyze
    if unreadable:
        # có thư liệt kê được mà đọc lỗi — có thể là DUNG chưa đọc: lệnh đọc được ở trên đã ghi (kể cả DUNG), còn lượt
        # này CHỈ GIẢM + P1 như hộp thư hỏng (không fail-open); thư lỗi chưa đánh dấu đã đọc → lượt sau đọc lại
        origins = sorted({str((ln.get("detail") or {}).get("origin") or "?") for ln in unreadable})
        mailbox_unavailable(sess, T.MailboxError(f"không đọc được {len(unreadable)} thư trong hộp thư "
                                                 f"({', '.join(origins)}) — có thể là thư DỪNG chưa đọc",
                                                 origin=origins[0]), mailbox)
    if outbox and sess.mailbox_down:
        sess.notes.append(f"Chưa gửi {len(outbox)} thư báo lại câu trả lời tự nhiên: lượt này chỉ giảm (hộp thư bot "
                          "không đọc được trọn) — không gửi thư.")
    elif outbox:
        try:
            written += send_nl_replies(sess, mailbox, outbox)
        except Exception as exc:  # noqa: BLE001 — thư báo lại lỗi không làm hỏng lượt (lệnh đã ghi sổ)
            sess.notes.append(f"Gửi thư báo lại câu trả lời tự nhiên lỗi: {type(exc).__name__}: {exc}")
    return written


MAILBOX_ALERT = "MAILBOX_UNAVAILABLE"
MAILBOX_FREEZE_WHY = "hộp thư bot không dùng được — lượt này chỉ giảm"
_NO_ACTION_ID = "-"     # `only` của execute_due không khớp action nào (không phải dạng action_id)


def mailbox_unavailable(sess: Session, exc: BaseException, mailbox: Optional[T.MailClient] = None) -> None:
    """Hộp thư bot hỏng (T.MailboxError khi đọc thư): đánh dấu lượt CHỈ GIẢM (sess.mailbox_down → analyze bỏ đề xuất
    tăng / thay chữ khỏi kế hoạch hôm nay — mailbox_down_hold; promote_vetoed không nâng; execute_stage chỉ chạy lệnh
    chiều giảm), cảnh báo P1 vào báo cáo + dòng ALERT trên sổ (một lần mỗi ngày) + thử gửi MỘT thư cảnh báo (hộp thư
    có thể chỉ hỏng chiều đọc). Không ném — lượt chạy tiếp tới phanh."""
    why = approvals._scrub(str(exc))[:400]
    text = (f"Hộp thư bot '{sess.ctx.mailbox_account or '?'}' của {sess.code} không dùng được ({why}) — máy KHÔNG đọc "
            "được thư duyệt / DỪNG. Lượt này CHỈ GIẢM: mọi lệnh tăng chi và thay chữ bị hoãn, phanh + lệnh giảm vẫn chạy, "
            f"không gửi thư. Sửa trên máy đang giữ khoá: chạy lại `{_CORE_RUNNER.py_cmd()} "
            + ("scripts/autopilot_core/imapbox.py check --account <nhãn>`" if mail_backend(sess.ctx.mailbox_account)
               == _IMAPBOX.BACKEND_IMAP else "scripts/gmail_oauth.py --account <nhãn>` cho")
            + " hộp thư của máy (hoặc `install --yes --mailbox <nhãn>`), hoặc khai đúng hộp thư trong config/projects.json.")
    text = approvals._scrub(text)
    first = not sess.mailbox_down
    sess.mailbox_down = text
    if not first:
        return
    sess.alerts.append({"p": "P1", "code": MAILBOX_ALERT, "text": text})
    day = sess.run.as_of.isoformat()
    sent_today = any(ln.get("event") == T.LedgerEvent.ALERT.value and (ln.get("detail") or {}).get("code") == MAILBOX_ALERT
                     and (ln.get("detail") or {}).get("day") == day for ln in sess.lines)
    if not sess.can_write or sent_today:
        return
    try:
        append_lines(sess, [{"event": T.LedgerEvent.ALERT.value, "actor": "system", "note": text,
                             "detail": {"p": "P1", "code": MAILBOX_ALERT, "text": text, "day": day}}])
    except Exception as exc2:  # noqa: BLE001 — ghi sổ lỗi không làm dừng lượt
        sess.notes.append(f"Không ghi được cảnh báo hộp thư bot vào sổ: {type(exc2).__name__}: {exc2}")
    if mailbox is not None and sess.directory is not None:
        try:
            mailbox.send(approvals.build_alert_email(sess.ctx, MAILBOX_ALERT, text, sess.directory, sess.control,
                                                     now=sess.run.now, p="P1"), thread_id=None)
        except Exception as exc3:  # noqa: BLE001 — hộp thư hỏng cả chiều gửi: cảnh báo nằm ở sổ + báo cáo
            sess.notes.append(f"Không gửi được thư cảnh báo hộp thư bot: {type(exc3).__name__}")


def _down_only(p: T.Proposal) -> bool:
    """Lệnh được làm khi hộp thư bot hỏng: việc tay (không ghi) hoặc lệnh CHIỀU GIẢM chi (giảm ngân sách / hạ tCPA /
    tắt camp / hoàn một lần tăng). Tăng chi, bật camp, thay chữ (chiều NONE) → giữ lại."""
    return p.field is None or p.direction is T.Direction.DOWN


def mailbox_down_hold(sess: Session, a: Analysis) -> None:
    """Lượt có hộp thư bot hỏng: bỏ khỏi kế hoạch HÔM NAY mọi đề xuất của luật (policy) + thay chữ không phải chiều giảm
    (ghi lý do vào plan.frozen — báo cáo thấy), lệnh giảm giữ nguyên (G22 vẫn thấy kế hoạch sinh lại lệnh giảm đã duyệt).
    Không dùng cửa sổ đóng băng mùa vụ: cửa sổ đó cũng chặn ép giá (hạ tCPA) nên lệnh hạ tCPA người đã duyệt sẽ thành
    STALE. Đề xuất theo dõi / nhịp chi / hoàn (extra_proposals) giữ nguyên để không mất — cổng cứng là execute_stage
    (chỉ chạy lệnh chiều giảm). Đề xuất đổi khung / test (a.struct_proposals — SPEC v3: tạo camp / ad group chiều NONE,
    bật / gia hạn chiều UP) cũng chỉ giữ chiều giảm (tạm dừng, rút hạn) như đề xuất của luật. Hộp thư ổn → không làm gì."""
    if not sess.mailbox_down or a.plan is None:
        return

    def _hold(props: Sequence[T.Proposal]) -> list[T.Proposal]:
        keep = []
        for p in list(props or []):
            if _down_only(p):
                keep.append(p)
                continue
            a.plan.frozen.setdefault(str(p.campaign_id), []).append(f"{MAILBOX_FREEZE_WHY} ({p.rule_id.value})")
        return keep
    for attr in ("proposals", "text_swaps"):
        setattr(a.plan, attr, _hold(getattr(a.plan, attr, None) or []))
    a.struct_proposals = _hold(a.struct_proposals)


def flush_pending_kills(sess: Session) -> list[dict]:
    """Ghi KILL của DUNG HOAN đã hoãn (sau khi lệnh hoàn STOP_ROLLBACK của nó đã dựng + chạy)."""
    if not sess.pending_kills:
        return []
    pend, sess.pending_kills = list(sess.pending_kills), []
    return append_lines(sess, pend)


def recover_stop_kills(sess: Session) -> list[dict]:
    """Khôi phục sau khi tiến trình chết giữa DUNG HOAN: có dòng lệnh hoàn STOP_ROLLBACK mang mã thư X mà sổ chưa có
    KILL của thư X → ghi KILL ngay (thư X đã đánh dấu là đã đọc nên sẽ không được xử lý lại)."""
    if not sess.can_write:
        return []
    kill_msgs: set[str] = set()
    stop_msgs: dict[str, dict[str, Any]] = {}
    for ln in sess.lines:
        appr = ln.get("approval") if isinstance(ln.get("approval"), Mapping) else {}
        mid = str((appr or {}).get("message_id_sha256") or "")
        if not mid:
            continue
        if ln.get("event") == T.LedgerEvent.KILL.value:
            kill_msgs.add(mid)
        elif ln.get("rule_id") == T.RuleId.STOP_ROLLBACK.value and ln.get("event") == T.LedgerEvent.PROPOSED.value:
            stop_msgs.setdefault(mid, dict(appr))
    entries = []
    for mid, appr in sorted(stop_msgs.items()):
        if mid in kill_msgs:
            continue
        by = str(appr.get("by") or "")
        entries.append({"event": T.LedgerEvent.KILL.value, "actor": f"human:{by}" if by else "system",
                        "approval": appr, "note": f"DUNG HOAN {sess.code} qua email (khôi phục — lượt trước dừng giữa chừng)",
                        "detail": {"scope": sess.code, "by": by or "auto", "source": "email",
                                   "reason": "DUNG HOAN qua email", "stop_rollback": True, "recovered": True}})
    return append_lines(sess, entries)


def _stop_all_tests(sess: Session, kill_line: Mapping[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """DUNG HOAN → (dòng PROPOSED không mã — khuôn lệnh hoàn qua thư — cho mọi lệnh tạm dừng thực thể test đang mở của
    testing_uac.stop_all, dòng TEST_ABORT). Bản ghi duyệt = bản ghi của thư DUNG HOAN. Dựng lỗi → P1 + việc tay."""
    try:
        from uac_autopilot import testing_uac
        props = list(testing_uac.stop_all(sess.ledger, sess.run.now) or [])
        fn = getattr(testing_uac, "stop_all_lines", None)
        appr = dict(kill_line.get("approval") or {}) if isinstance(kill_line.get("approval"), Mapping) else {}
        aborts = [dict(x) for x in (fn(sess.ledger, sess.run.now, by=str(appr.get("by") or "")) if callable(fn)
                                    else [])]
    except Exception as exc:  # noqa: BLE001 — không dựng được lệnh dừng test → người tắt tay
        sess.alerts.append({"p": "P1", "code": "STOP_TESTS_FAILED", "text": (
            f"DUNG HOAN: không dựng được lệnh tạm dừng các thực thể test đang mở ({type(exc).__name__}: {exc}) — "
            "tắt tay trên giao diện Google Ads; camp test vẫn tự dừng ở ngày kết thúc phía nền tảng.")})
        return [], []
    out = [{"event": T.LedgerEvent.PROPOSED.value, "actor": str(kill_line.get("actor") or "system"),
            "approval": dict(kill_line.get("approval") or {}),
            "note": "DUNG HOAN — tạm dừng thực thể test đang mở (I8)",
            "detail": {"proposal": T.to_jsonable(p), "stop_all": True}}
           for p in props if isinstance(p, T.Proposal)]
    return out, aborts


def flush_mail_rollbacks(sess: Session, a: Analysis) -> list[dict]:
    """Lệnh hoàn qua thư đọc ở đầu lượt → action hoàn (classify + guard với chỉ số của lượt)."""
    if not sess.pending_rollbacks:
        return []
    pend, sess.pending_rollbacks = list(sess.pending_rollbacks), []
    return _rollback_actions_from_mail(sess, pend, a)


def _bot_addrs(sess: Session) -> list[str]:
    return [b for b in sess.bot_identities if "@" in b]


def _rollback_actions_from_mail(sess: Session, lines: Sequence[Mapping[str, Any]],
                                a: Optional[Analysis]) -> list[dict]:
    """Dòng PROPOSED (không action_id) của HOAN / DUNG HOAN → action hoàn có mã, phân lớp + guard PLAN, ghi sổ.
    Lệnh hoàn đã được người duyệt qua thư (bản ghi duyệt gắn vào action, mã đã dùng ghi vào sổ)."""
    a = a or Analysis()
    for _ in range(PLAN_WRITE_TRIES):
        entries, stop_ids = _mail_rollback_entries(sess, lines, a)
        try:
            written = append_lines(sess, entries)
        except ledger.ActionIdTaken as exc:      # lượt khác vừa cấp mã này → đọc lại sổ, cấp mã mới
            sess.notes.append(f"Ghi lệnh hoàn qua thư: {exc} — cấp lại mã trên sổ mới.")
            reload_ledger(sess)
            continue
        sess.stop_rollback_ids.extend(stop_ids)
        return written
    raise T.LedgerError(f"Không cấp được mã action không trùng sau {PLAN_WRITE_TRIES} lần — dừng ghi lệnh hoàn")


def _mail_rollback_entries(sess: Session, lines: Sequence[Mapping[str, Any]], a: Analysis
                           ) -> tuple[list[dict[str, Any]], list[str]]:
    gctx = gctx_for(sess, a)
    taken: list[str] = []
    stop_ids: list[str] = []
    entries: list[dict[str, Any]] = []
    for ln in lines:
        d = ln.get("detail") or {}
        try:
            prop = T.proposal_from_dict(d.get("proposal") or {})
        except Exception as exc:  # noqa: BLE001
            sess.alerts.append({"p": "P2", "code": "ROLLBACK_PARSE", "text": f"Không dựng được lệnh hoàn: {exc}"})
            continue
        aid = ledger.next_action_id(sess.code, sess.run.as_of, sess.ledger, taken=taken)
        taken.append(aid)
        appr = ln.get("approval") or {}
        rec = T.ApprovalRecord(verb=T.ApprovalVerb(appr.get("verb", "HOAN")), by_handle=str(appr.get("by") or ""),
                               at=_iso(sess.run.now), header_sha256=str(appr.get("header_sha256") or ""),
                               message_id_sha256=str(appr.get("message_id_sha256") or ""))
        act = make_action(sess, a, prop, aid, gctx, approvals_=[rec])
        if prop.rule_id is T.RuleId.STOP_ROLLBACK or d.get("stop_all"):
            stop_ids.append(aid)          # DUNG HOAN: lệnh hoàn + lệnh dừng test chạy trước KILL hoãn
        st = act.state
        act.state = T.ActionState.PROPOSED
        entries.append(ledger.action_entry(T.LedgerEvent.PROPOSED, act, sess.run, sess.hashes,
                                           actor=str(ln.get("actor") or "system"), approval=dict(appr),
                                           note=str(ln.get("note") or "")))
        act.state = st
        entries.append(ledger.action_entry(T.LedgerEvent.CLASSIFIED, act, sess.run, sess.hashes, actor="system",
                                           guards=[T.to_jsonable(g) for g in act.guards]))
        if st is T.ActionState.PENDING_APPROVAL and _tier_ok(sess, rec.by_handle, act):
            # người đủ lớp đã ra lệnh hoàn qua thư (mã HOAN đã kiểm) — bản ghi duyệt mang động từ HOAN
            act.state = T.ActionState.APPROVED
            entries.append(ledger.action_entry(
                T.LedgerEvent.APPROVED, act, sess.run, sess.hashes, actor=f"human:{rec.by_handle}",
                approval={k: appr[k] for k in ("verb", "by", "header_sha256", "message_id_sha256") if k in appr},
                note=f"Lệnh hoàn qua thư của {rec.by_handle}"))
    return entries, stop_ids


def _tier_ok(sess: Session, handle: str, act: T.Action) -> bool:
    need = act.classification.action_class
    if need in (T.ActionClass.MANUAL, T.ActionClass.FORBIDDEN):
        return False
    need = need if need in (T.ActionClass.T1, T.ActionClass.T2, T.ActionClass.T3) else T.ActionClass.T1
    best = None
    for tier, hs in (sess.control.approver_tiers or {}).items():
        if handle in (hs or []) and tier in ("T1", "T2", "T3"):
            t = T.ActionClass(tier)
            if best is None or T.TIER_RANK[t] > T.TIER_RANK[best]:
                best = t
    return best is not None and T.tier_at_least(best, need)


def _notified_at(lines: Sequence[Mapping[str, Any]]) -> dict[str, datetime]:
    """action_id → thời điểm SỚM NHẤT đã gửi thư đề xuất (dòng NOTIFIED trong sổ)."""
    out: dict[str, datetime] = {}
    for ln in lines:
        if ln.get("event") != T.LedgerEvent.NOTIFIED.value:
            continue
        ts = _parse_iso(ln.get("ts"))
        if ts is None:
            continue
        for aid in (ln.get("detail") or {}).get("action_ids") or []:
            if aid not in out or ts < out[aid]:
                out[str(aid)] = ts
    return out


def promote_vetoed(sess: Session) -> list[dict]:
    """AUTO tăng hết cửa sổ phủ quyết mà không ai VETO → APPROVED (dòng sổ, actor system).

    Cửa sổ phủ quyết chỉ có nghĩa khi người duyệt ĐÃ được báo: cần dòng NOTIFIED chứa action_id, và hạn tính lại
    từ lúc báo (hạn = max(veto_deadline, lúc báo + số phút phủ quyết)). Chưa báo → để nguyên (hết 24 giờ thì EXPIRED).
    Hộp thư bot hỏng ở lượt này → không nâng (không đọc được thư VETO thì "không ai phủ quyết" chưa kiểm được)."""
    if sess.mailbox_down:
        return []
    entries = []
    notified = _notified_at(sess.lines)
    for aid, act in sorted(sess.ledger.actions.items()):
        if act.state is not T.ActionState.PENDING_VETO:
            continue
        dl = _parse_iso(act.veto_deadline)
        if dl is None:
            continue
        sent = notified.get(aid)
        if sent is None:
            continue
        cands = [float(act.classification.veto_minutes or 0) if act.classification is not None else 0.0]
        try:
            cands.append(float(sess.policy.get("auto_caps.veto_minutes", 0) or 0))
        except (TypeError, ValueError):
            pass
        created = _parse_iso(act.created_at)
        if created is not None:
            cands.append((dl - created).total_seconds() / 60.0)
        minutes = max(0.0, *cands)
        dl = max(dl, sent + timedelta(minutes=minutes))
        if dl > sess.run.now:
            continue
        if any(T.ApprovalVerb(r.verb) is T.ApprovalVerb.VETO for r in act.approvals or []):
            continue
        act2 = dataclasses.replace(act, state=T.ActionState.APPROVED)
        entries.append(ledger.action_entry(T.LedgerEvent.APPROVED, act2, sess.run, sess.hashes, actor="system",
                                           note="Hết cửa sổ phủ quyết, không có VETO"))
    return append_lines(sess, entries)


def expire_stale(sess: Session) -> list[dict]:
    """Đề xuất quá hạn 24 giờ chưa được duyệt → EXPIRED (không giữ lệnh treo)."""
    entries = []
    for aid, act in sorted(sess.ledger.actions.items()):
        if act.state not in (T.ActionState.PENDING_APPROVAL, T.ActionState.PENDING_VETO, T.ActionState.APPROVED):
            continue
        exp = _parse_iso(act.expires_at)
        if exp is not None and exp <= sess.run.now:
            act2 = dataclasses.replace(act, state=T.ActionState.EXPIRED)
            entries.append(ledger.action_entry(T.LedgerEvent.EXPIRED, act2, sess.run, sess.hashes, actor="system",
                                               note="Hết hạn 24 giờ"))
    return append_lines(sess, entries)


def tokens_for(sess: Session, actions: Sequence[T.Action], verb: T.ApprovalVerb = T.ApprovalVerb.DUYET
               ) -> dict[str, str]:
    key = sess.keys.get("approval")
    if not key:
        return {}
    ttl = int(sess.policy.get("approval.ttl_hours", approvals.DEFAULT_TTL_HOURS))
    out = {}
    for act in actions:
        try:
            out[act.action_id] = approvals.issue_token(approvals.action_scope(act, verb, ttl_hours=ttl), key)
        except Exception as exc:  # noqa: BLE001
            sess.notes.append(f"Không phát được mã {verb.value} cho {act.action_id}: {exc}")
    return out


def proposal_content_key(p: T.Proposal) -> tuple:
    """Khoá NỘI DUNG của một đề xuất (không theo mã action — mã cấp lại mỗi ngày): camp/ô + luật + trường + giá trị."""
    after = p.after
    try:
        after = round(float(after), 4)
    except (TypeError, ValueError):
        after = str(after)
    return (str(p.campaign_id or ""), str(p.cell or ""), p.rule_id.value,
            p.field.value if p.field is not None else None, after)


def _drop_recently_notified(sess: Session, acts: Sequence[T.Action]) -> list[T.Action]:
    """Thư DUYET trùng nội dung chỉ gửi MỘT lần, nhắc lại sau approval.renotify_days ngày (P5, rep_39 §6: người im
    lặng nhận 35 thư giống nhau). Lệnh chờ PHỦ QUYẾT (AUTO tăng) luôn báo — im lặng là đồng ý nên người phải biết."""
    days = int(sess.policy.get("approval.renotify_days") or 0)
    if days <= 0:
        return list(acts)
    last: dict[tuple, datetime] = {}
    for ln in sess.lines:
        if ln.get("event") != T.LedgerEvent.NOTIFIED.value:
            continue
        ts = _parse_iso(ln.get("ts"))
        if ts is None:
            continue
        for aid in (ln.get("detail") or {}).get("action_ids") or []:
            old = sess.ledger.actions.get(aid)
            if old is None:
                continue
            k = proposal_content_key(old.proposal)
            if k not in last or ts > last[k]:
                last[k] = ts
    out = []
    for x in acts:
        t0 = last.get(proposal_content_key(x.proposal))
        if x.state is T.ActionState.PENDING_APPROVAL and t0 is not None \
                and (sess.run.now - t0) < timedelta(days=days) - timedelta(hours=1):
            sess.notes.append(f"{x.action_id}: cùng nội dung đã gửi thư duyệt lúc {t0:%d/%m %H:%M} — nhắc lại sau "
                              f"{days} ngày, không gửi trùng.")
            continue
        out.append(x)
    return out


def notify_proposals(sess: Session, mailbox: Optional[T.MailClient]) -> Optional[dict]:
    """Thư [UAC-DUYET] cho action đang chờ duyệt / chờ phủ quyết chưa báo (runner)."""
    if mailbox is None or sess.directory is None or not sess.can_write:
        return None
    notified = set()
    for ln in sess.lines:
        if ln.get("event") == T.LedgerEvent.NOTIFIED.value:
            notified.update((ln.get("detail") or {}).get("action_ids") or [])
    acts = [x for x in sess.ledger.actions.values()
            if x.state in (T.ActionState.PENDING_APPROVAL, T.ActionState.PENDING_VETO) and x.action_id not in notified]
    acts = _drop_recently_notified(sess, acts)
    if not acts:
        return None
    acts.sort(key=lambda x: x.action_id)
    acts = approvals.display_order(acts)          # thứ tự in = thứ tự sổ (số [i] của thư khớp display_items)
    toks = tokens_for(sess, [x for x in acts if x.state is T.ActionState.PENDING_APPROVAL])
    msg = approvals.build_proposal_email(sess.ctx, sess.control, acts, toks, sess.directory, now=sess.run.now,
                                         nl=approvals.nl_on(sess.policy, sess.control))
    sent = mailbox.send(msg, thread_id=None)
    mid, src = sent_message_id(mailbox, msg, sent)
    append_lines(sess, [approvals.notified_line(sess.code, acts, sent or {}, bot_msgid=mid, msgid_source=src)])
    return sent


# ---------------------------------------------------------------------------- phiếu test (SPEC v3 §D.2)
TEST_TICKET_KIND = "TEST_TICKET"


def record_test_design(sess: Session, a: Analysis) -> list[dict]:
    """Lượt không ghi kế hoạch (POLL): chỉ ghi phiếu test vừa lập (TEST_PLAN / TEST_ABORT của design_pending) để thư
    phiếu đi trong 30 phút thay vì chờ lượt MAIN hôm sau. Dòng theo dõi test (review) vẫn chỉ ghi ở record_plan."""
    if not sess.can_write or not a.test_design_lines:
        return []
    keep = [x for x in a.struct_lines if x not in a.test_design_lines]
    written = append_lines(sess, [dict(x) for x in a.test_design_lines])
    a.struct_lines, a.test_design_lines = keep, []
    return written


def _test_ticket_cc(sess: Session, requester: str) -> list[str]:
    """CC bậc T2 trở lên của sản phẩm (người có quyền quyết vượt trần / chọn phương án), trừ người yêu cầu: bậc T2+ CẢ
    trong danh bạ của máy (có quyền với sản phẩm) LẪN trong approver_tiers HIỆU LỰC của control (đã gộp người duyệt toàn
    cục) — như approvals.apply_command đòi cho mọi lệnh trừ DUNG; người chỉ có trong danh bạ không quyết được nên không
    CC. Người approval_people.always_cc được Cc ở điểm gửi (GmailMailClient)."""
    def _decides(h: str) -> bool:
        ct = approvals.control_tier(sess.control, h)
        return ct is not None and T.tier_at_least(ct, "T2")
    hs = [h for h, e in (sess.directory.approvers or {}).items()
          if h != requester and T.tier_at_least(e.max_tier, "T2")
          and ({"ALL", sess.code} & {str(p).upper() for p in (e.products or [])}) and _decides(h)]
    return approvals.resolve_emails(sorted(hs), sess.directory)


def send_test_tickets(sess: Session, mailbox: Optional[T.MailClient]) -> list[dict]:
    """Thư phiếu test (SPEC v3 §D.2 Kênh 1): mỗi phiếu đang chờ xác nhận (PLANNED) hoặc bị máy từ chối lúc lập phiếu
    (ABORTED trước khi mở — "cần media", xin vượt trần…) chưa báo → MỘT thư tới người yêu cầu, CC bậc T2. Phiếu chờ xác
    nhận mang mã DUYET (HMAC loại "test", gắn plan_sha256 — chỉ trong thư, không vào sổ). Ghi NOTIFIED kind TEST_TICKET
    {test_id, luồng} — KHÔNG mang action_ids (mã test không phải mã đề xuất). Gửi lỗi → ghi chú + P2, lượt sau thử lại.
    Hộp thư bot hỏng ở lượt này (sess.mailbox_down) → không gửi (phiếu chưa NOTIFIED, lượt sau gửi)."""
    if mailbox is None or sess.directory is None or not sess.can_write or sess.mailbox_down:
        return []
    from uac_autopilot import testing_uac as TU
    # MAIL-ACTIVATION-1: phiếu máy CŨ đã gửi (dòng nhập từ bản sao — mã ký khoá máy cũ) không tính là đã báo → máy này
    # gửi lại phiếu (mã mới) ngay lượt đầu sau bàn giao
    foreign = ledger.imported_seqs(sess.lines)
    told = {str((ln.get("detail") or {}).get("test_id") or "").upper() for ln in sess.lines
            if ln.get("event") == T.LedgerEvent.NOTIFIED.value and ln.get("seq") not in foreign
            and (ln.get("detail") or {}).get("kind") == TEST_TICKET_KIND}
    entries: list[dict[str, Any]] = []
    for tid in TU.test_ids(sess.ledger):
        if tid in told:
            continue
        st = TU.state_of(sess.ledger, tid, sess.run.now)
        req = TU._detail(sess.ledger, tid, "TEST_REQUEST") or {}
        plan_d = TU._detail(sess.ledger, tid, "TEST_PLAN")
        abort = TU._detail(sess.ledger, tid, "TEST_ABORT") or {}
        if st == "PLANNED" and plan_d:
            tok = None
            plan = TU.plan_of(sess.ledger, tid)
            if plan is not None and not plan.needs_tier:
                tok = TU.issue_token("DUYET", tid, sess.ledger, product=sess.code, key=sess.keys.get("approval", b""))
                if not tok:
                    continue                      # không cấp được mã (thiếu khoá) → không gửi phiếu thiếu đường xác nhận
            text = TU.ticket_text(sess.ledger, tid, product=sess.code, token=tok)
        elif st == "ABORTED" and str(abort.get("by") or "") == "system" and not plan_d:
            text = f"Yêu cầu thử nghiệm {tid}: máy KHÔNG lập phiếu — {abort.get('reason') or 'không rõ lý do'}."
        else:
            continue
        who = str(req.get("requester") or "")
        to = approvals.resolve_emails([who], sess.directory)
        if not to:
            sess.alerts.append({"p": "P2", "code": "TEST_TICKET_NO_ADDR", "text": f"Phiếu thử nghiệm {tid}: không tìm "
                                f"được địa chỉ của người yêu cầu ({who or 'không rõ'}) — chưa gửi phiếu."})
            continue
        try:
            import send_email
            msg = send_email.build_autopilot_message(
                to=to, cc=_test_ticket_cc(sess, who) or None, product=sess.code, text=text,
                subject=f"[UAC-TEST] {sess.code} — phiếu thử nghiệm nội dung {tid}")
            sent = mailbox.send(msg, thread_id=None) or {}
        except Exception as exc:  # noqa: BLE001 — gửi lỗi: lượt sau thử lại (chưa có NOTIFIED)
            sess.notes.append(f"Không gửi được thư phiếu thử nghiệm {tid}: {type(exc).__name__}: {exc}")
            sess.alerts.append({"p": "P2", "code": "TEST_TICKET_FAILED", "text": f"Không gửi được thư phiếu thử nghiệm "
                                f"{tid} — người yêu cầu chưa xác nhận được; lượt sau gửi lại."})
            continue
        mid, src = sent_message_id(mailbox, msg, sent)
        entries.append({"event": T.LedgerEvent.NOTIFIED.value, "actor": "system",
                        "note": f"Đã gửi thư phiếu thử nghiệm {tid}",
                        "detail": {"kind": TEST_TICKET_KIND, "test_id": tid, "state": st,
                                   **approvals.bot_mail_detail(sent, bot_msgid=mid, msgid_source=src)}})
    return append_lines(sess, entries) if entries else []


# ============================================================================ đề nghị kích hoạt (KICHHOAT)
_NEEDS_ACTIVATION = (T.ActivationStatus.NOT_ACTIVATED, T.ActivationStatus.HASH_MISMATCH)
ACTIVATION_SLOTS = (T.RunSlot.MAIN, T.RunSlot.POLL, T.RunSlot.ADHOC)   # lượt có thư (QUALITY không gửi thư)


def activation_readiness(sess: Session, *, full: bool = False) -> tuple[bool, list[str]]:
    """(cần đề nghị KICHHOAT?, lý do CHƯA gửi được). D5: cần = kích hoạt NOT_ACTIVATED / HASH_MISMATCH theo mã KHOÁ
    (control_sha + approvers_sha so dòng CONTROL_ACTIVATE cuối; ACTIVE: không cần; UNVERIFIABLE: không có danh bạ /
    chuỗi sổ hỏng → không đề nghị gì). KHÔNG còn đòi khai khối `activation` trong control: máy giữ khoá TỰ gửi thư 1/2 +
    2/2 khi khoá lệch (như ASA). Gửi được khi:
    - tính được đủ mã khoá; product_core dùng được, control có time_zone (thiếu thì kích hoạt xong vẫn chỉ SHADOW);
    - không file ĐƯỜNG GHI nào đang sửa dở (control / engine bẩn → mã khoá không ứng với bản đã commit — commit hoặc bỏ
      sửa rồi máy mới đề nghị); docs / dữ liệu / báo cáo không tính;
    - máy giữ khoá có khoá HMAC 'approval' (phát mã).
    `full`: giữ trong chữ ký cho người gọi cũ (preflight) — không còn mã nào người phải chép vào control."""
    act = sess.activation
    if act.status not in _NEEDS_ACTIVATION:
        return False, []
    why: list[str] = []
    comp = approvals.activation_hashes(act.computed)
    off = [k for k in approvals.ACTIVATION_HASH_KEYS if not comp[k]]
    if off:
        why.append(f"chưa tính được mã khoá kích hoạt ({', '.join(off)})")
    if sess.control.core_reason:
        why.append("product_core không dùng được — kích hoạt xong vẫn chỉ SHADOW: " + sess.control.core_reason)
    if not sess.control.time_zone:
        why.append("control chưa khai time_zone — kích hoạt xong vẫn chỉ SHADOW")
    if sess.run.is_runner and sess.worktree[0] is not True:
        files = list(sess.worktree_dirty or [])
        if files:
            more = f" (+{len(files) - 5} file)" if len(files) > 5 else ""
            why.append("file đường ghi đang sửa dở / chưa commit: " + ", ".join(files[:5]) + more
                       + " — commit (hoặc bỏ sửa) rồi máy mới đề nghị KICHHOAT cho bản đó")
        else:
            why.append("không đọc được trạng thái git của worktree — chưa đề nghị KICHHOAT")
    if sess.run.is_runner and not sess.keys.get("approval"):
        why.append("máy giữ khoá thiếu khoá HMAC 'approval' — chạy `install --yes` để tạo")
    return True, why


def _activation_issues(sess: Session, hashes: Mapping[str, str], *, include_foreign: bool = False
                       ) -> list[tuple[Optional[datetime], dict[str, Any]]]:
    """[(lúc gửi, activation_request)] các đề nghị MÁY NÀY đã gửi cho ĐÚNG bộ mã `hashes`, theo thứ tự sổ. Đề nghị của
    máy giữ khoá trước (dòng nhập từ bản sao — mã ký khoá máy cũ) KHÔNG tính (MAIL-ACTIVATION-1): máy mới gửi đề nghị
    với mã của mình ngay lượt đầu, không chờ hạn / renotify_days tính từ thư của máy cũ."""
    want = approvals.activation_hashes(hashes)
    foreign = set() if include_foreign else ledger.imported_seqs(sess.lines)
    out = []
    for ln in sess.lines:
        if ln.get("seq") in foreign:
            continue
        d = ln.get("detail") or {}
        req = d.get("activation_request")
        if ln.get("event") == T.LedgerEvent.NOTIFIED.value and isinstance(req, Mapping) \
                and approvals.activation_hashes(req.get("hashes")) == want:
            out.append((_parse_iso(ln.get("ts")), dict(req)))
    return out


def _previous_people(sess: Session) -> Optional[dict[str, Any]]:
    """Ảnh chụp người của lần kích hoạt đang ghi trên sổ (đề nghị cùng bộ mã với dòng CONTROL_ACTIVATE cuối)."""
    led = sess.ledger.activation
    if not led:
        return None
    for _ts, req in reversed(_activation_issues(sess, led, include_foreign=True)):   # chỉ để hiển thị thay đổi người
        if isinstance(req.get("people"), Mapping):
            return dict(req["people"])
    return None


def request_activation(sess: Session, mailbox: Optional[T.MailClient]) -> dict[str, Any]:
    """Thư đề nghị KICHHOAT (chỉ máy giữ khoá): sản phẩm chưa kích hoạt / lệch mã KHOÁ (D5 — control_sha + approvers_sha;
    activation_readiness) → thư 1/2 (thay đổi đọc được: mã băm trước → nay, người duyệt hiệu
    lực + thay đổi người, KHÔNG mã) rồi thư 2/2 (mã KICHHOAT, phạm vi = 4 mã + nonce + hạn approval.ttl_hours) tới người
    T3 HIỆU LỰC (đã gộp người duyệt toàn cục); Cc người always_cc ở điểm gửi (GmailMailClient). Sau khi CẢ HAI thư đi:
    dòng NOTIFIED kind=ACTIVATION_DIFF (luồng thư 1) + kind=ACTIVATION_REQUEST mang detail.activation_request (luồng
    thư 2 — read_inbox đọc nó cho KICHHOAT). Gửi lỗi → không ghi sổ (lượt sau gửi lại cả hai; mã thư lỗi không bao giờ
    dùng được vì không có dòng đề nghị).

    MỘT lần mỗi bộ mã: đã có đề nghị cho đúng bộ mã → không gửi lại khi mã còn hạn; hết hạn thì nhắc lại (mã mới) sau
    approval.renotify_days ngày kể từ lần gửi cuối (≤ 0 → ngay khi hết hạn). Máy KHÔNG BAO GIỜ tự kích hoạt: chỉ thư
    KICHHOAT <MÃ> <mã> của người T3 (cú pháp cứng) ghi CONTROL_ACTIVATE."""
    out: dict[str, Any] = {"needed": False, "sent": False, "why": ""}
    needed, blockers = activation_readiness(sess)
    if not needed:
        out["why"] = f"kích hoạt {sess.activation.status.value} — không cần đề nghị"
        return out
    out["needed"] = True
    if not sess.can_write:
        out["why"] = "máy này không giữ khoá sản phẩm (hoặc chạy thử) — không gửi"
        return out
    if mailbox is None or sess.directory is None or sess.mailbox_down:
        out["why"] = "chưa có hộp thư bot / danh bạ người duyệt (hoặc hộp thư hỏng lượt này) — không gửi"
        return out
    if blockers:
        out["why"] = "; ".join(blockers)
        note = "Chưa gửi được thư đề nghị KICHHOAT: " + out["why"]
        if note not in sess.notes:
            sess.notes.append(note)
        return out
    hashes = sess.hashes
    now = sess.run.now
    issued = _activation_issues(sess, hashes)
    live = [r for _t, r in issued if (_parse_iso(r.get("expires_at")) or now) > now]
    if live:
        out["why"] = f"đã gửi đề nghị cho bộ mã này, mã còn hạn tới {live[-1].get('expires_at')}"
        return out
    if issued:
        days = int(sess.policy.get("approval.renotify_days") or 0)
        last = max((t for t, _r in issued if t is not None), default=None)
        if days > 0 and last is not None and now - last < timedelta(days=days):
            out["why"] = (f"đề nghị cho bộ mã này đã hết hạn — nhắc lại sau {days} ngày kể từ "
                          f"{last:%d/%m %H:%M} (approval.renotify_days)")
            return out
    key = sess.keys.get("approval")
    ttl = approvals._ttl(sess.policy)
    expires = _iso(now + timedelta(hours=ttl))
    nonce = secrets.token_hex(16)
    people = approvals.activation_people(sess.control, config.approval_people(sess.policy))
    prev = dict(sess.ledger.activation) if sess.ledger.activation else None
    ab = sess.control.activation
    diff = approvals.activation_diff_text(
        sess.code, computed=hashes, previous=prev, people=people, previous_people=_previous_people(sess),
        activated_at=sess.ledger.activated_at, activated_by=sess.ledger.activated_by,
        requested_by=(ab.requested_by if T.HANDLE_RE.match(str(ab.requested_by or "")) else None),
        requested_at=(str(ab.requested_at) if ab.requested_at else None),
        control_mode=T.Mode.parse(sess.control.mode).value, commit=sess.worktree[1], killed=sess.kill.active,
        tz=sess.control.time_zone)
    try:
        token = approvals.issue_token(approvals.product_scope(T.ApprovalVerb.KICHHOAT, sess.code, expires_at=expires,
                                                              hashes=hashes, nonce=nonce), key)
        m1, m2 = approvals.build_activation_emails(sess.ctx, sess.control, diff, token, sess.directory,
                                                   expires_at=expires, nl=approvals.nl_on(sess.policy, sess.control))
    except (T.ConfigError, T.ApprovalError) as exc:
        out["why"] = str(exc)
        sess.notes.append(f"Không dựng được thư đề nghị KICHHOAT: {exc}")
        sess.alerts.append({"p": "P2", "code": "ACTIVATION_REQUEST", "text": f"Không gửi được thư đề nghị KICHHOAT "
                            f"cho {sess.code}: {exc}"})
        return out
    try:
        s1 = mailbox.send(m1, thread_id=None) or {}
        s2 = mailbox.send(m2, thread_id=None) or {}
    except Exception as exc:  # noqa: BLE001 — không ghi sổ: lượt sau gửi lại cả hai thư với mã mới
        out["why"] = f"gửi thư lỗi: {type(exc).__name__}"
        text = (f"Không gửi được thư đề nghị KICHHOAT cho {sess.code} ({type(exc).__name__}: "
                f"{approvals._scrub(str(exc))[:200]}) — lượt sau gửi lại.")
        sess.notes.append(text)
        sess.alerts.append({"p": "P2", "code": "ACTIVATION_REQUEST", "text": text})
        return out
    req = {"hashes": dict(hashes), "nonce": nonce, "expires_at": expires, "people": people}
    entries = [{"event": T.LedgerEvent.NOTIFIED.value, "actor": "system",
                "note": f"Đã gửi thư đề nghị kích hoạt (1/2 — thay đổi cấu hình) cho {sess.code}",
                "detail": {"kind": approvals.ACTIVATION_DIFF_KIND, **_bot_detail(mailbox, m1, s1)}},
               {"event": T.LedgerEvent.NOTIFIED.value, "actor": "system",
                "note": f"Đã gửi thư đề nghị kích hoạt (2/2 — mã KICHHOAT, hạn {expires}) cho {sess.code}",
                "detail": {"kind": approvals.ACTIVATION_REQUEST_KIND, **_bot_detail(mailbox, m2, s2),
                           "activation_request": req}}]
    try:
        append_lines(sess, entries)
    except Exception as exc:  # noqa: BLE001 — thư đã đi mà sổ không nhận: mã thư đó không dùng được (không có đề nghị)
        out["why"] = f"đã gửi thư nhưng không ghi được sổ: {type(exc).__name__}"
        text = (f"Đã gửi thư đề nghị KICHHOAT cho {sess.code} nhưng không ghi được sổ ({type(exc).__name__}) — mã trong "
                "thư đó KHÔNG dùng được; lượt sau gửi đề nghị mới.")
        sess.notes.append(text)
        sess.alerts.append({"p": "P2", "code": "ACTIVATION_REQUEST", "text": text})
        return out
    out.update(sent=True, why="", expires_at=expires, threads=[str(s1.get("threadId") or ""),
                                                               str(s2.get("threadId") or "")])
    sess.notes.append(f"Đã gửi thư đề nghị KICHHOAT cho {sess.code} tới người duyệt T3 (mã hết hạn {expires}).")
    return out


def auto_activate(sess: Session) -> dict[str, Any]:
    """Máy giữ khoá TỰ kích hoạt, không qua thư KICHHOAT (owner decision 16/11/2026 — quyền ghi thật nằm ở chìa ghi trên máy +
    khoá sản phẩm; chống chạy trùng nhiều máy giữ nguyên). Chỉ khi policy `activation.auto_by_holder` = true VÀ
    `_CORE_ACT.auto_gate` cho qua: sản phẩm NOT_ACTIVATED / HASH_MISMATCH theo mã KHOÁ, máy giữ khoá còn hạn, năng lực ghi
    WRITE_OK, không đang DỪNG, và engine không báo vướng (activation_readiness: worktree sửa dở, thiếu product_core /
    múi giờ / khoá HMAC). Ghi MỘT dòng CONTROL_ACTIVATE mang đủ 4 mã (actor `system:holder-auto`, detail.via
    `holder_auto`, kèm mã trước → nay) rồi đọc lại sổ: trạng thái → ACTIVE, chế độ tính lại ngay trong lượt.
    KHÔNG gỡ dừng, KHÔNG nới trần cứng, KHÔNG đổi luật khoá nhiều máy. Lỗi bất kỳ → không kích hoạt (đường thư KICHHOAT
    vẫn còn nguyên)."""
    out: dict[str, Any] = {"enabled": False, "done": False, "why": ""}
    if not _CORE_ACT.auto_by_holder(sess.policy.get("activation")):
        out["why"] = "policy activation.auto_by_holder tắt — kích hoạt qua thư KICHHOAT"
        return out
    out["enabled"] = True
    needed, blockers = activation_readiness(sess)
    from uac_autopilot import executor
    why = _CORE_ACT.auto_gate(holds_claim=sess.can_write, write_ok=sess.write_capability == executor.WRITE_OK,
                              killed=bool(sess.kill and sess.kill.active), needs=needed, blockers=blockers)
    if why:
        out["why"] = why
        return out
    hs = dict(sess.hashes)
    prev = dict(sess.ledger.activation) if sess.ledger.activation else None
    holder = (getattr(sess.claim_hold, "claim", None) or {}).get("holder") if sess.claim_hold is not None else None
    detail = {"hashes": hs, "lock": config.lock_hashes(hs), "by": _CORE_ACT.AUTO_HANDLE, "via": _CORE_ACT.AUTO_SOURCE,
              "previous": ({k: str(prev.get(k) or "")[:12] for k in _HASH_KEYS} if prev else None),
              "holder": ({k: str(holder.get(k) or "") for k in ("handle", "host", "user")}
                         if isinstance(holder, Mapping) else None)}
    note = (f"Máy giữ khoá tự kích hoạt {sess.code} (policy activation.auto_by_holder — không qua thư KICHHOAT)"
            + (" — mã khoá đã đổi so với lần kích hoạt trước" if prev else " — lần kích hoạt đầu"))
    written = append_lines(sess, [{"event": T.LedgerEvent.CONTROL_ACTIVATE.value, "actor": _CORE_ACT.AUTO_ACTOR,
                                   "note": note, "detail": detail, **{k: hs[k] for k in _HASH_KEYS}}])
    if not written:
        out["why"] = "không ghi được dòng kích hoạt lên sổ"
        return out
    out.update(done=True, why="")
    sess.notes.append(f"{note}. Chế độ hiệu lực của lượt: {sess.mode.value}.")
    return out


# ============================================================================ thực thi
def execute_stage(sess: Session, a: Analysis, client: Optional[T.GoogleAdsClient], *,
                  mailbox: Optional[T.MailClient] = None, only: Optional[Sequence[str]] = None) -> list[T.ExecResult]:
    """executor.execute_due với GuardContext đầy đủ của lượt. Không giữ khoá / SHADOW / không client → không gì."""
    if client is None or not sess.can_write or sess.mode not in (T.Mode.APPROVE, T.Mode.AUTO):
        return []
    from uac_autopilot import executor
    gctx = gctx_for(sess, a)
    hoan: dict[str, str] = {}
    receipts: list[dict[str, Any]] = []
    ttl = int(sess.policy.get("approval.ttl_hours", approvals.DEFAULT_TTL_HOURS))

    def _receipt(act: T.Action, res: T.ExecResult) -> None:
        if mailbox is None or sess.directory is None:
            return
        tok = tokens_for(sess, [dataclasses.replace(act, executed_at=_iso(sess.run.now))],
                         T.ApprovalVerb.HOAN).get(act.action_id, "")
        hoan[act.action_id] = tok
        head = sess.lines[-1].get("hash") if sess.lines else T.GENESIS_HASH
        msg = approvals.build_receipt_email(sess.ctx, dataclasses.replace(act, executed_at=_iso(sess.run.now)),
                                            res, tok, str(head), sess.directory, sess.control)
        sent = mailbox.send(msg, thread_id=None) or {}
        # luồng biên nhận nhận lệnh HOAN (rep_36 §1.5 lỗi 2: trước đây biên nhận không có dòng NOTIFIED → HOAN trả
        # lời trên biên nhận bị từ chối SAI LUỒNG). Ghi SAU khi executor xong (không chen dòng vào giữa lượt ghi).
        receipts.append({"event": T.LedgerEvent.NOTIFIED.value, "actor": "system",
                         "note": f"Đã gửi biên nhận thực thi {act.action_id}",
                         "detail": {"kind": "RECEIPT", **_bot_detail(mailbox, msg, sent),
                                    "display_items": [{"n": 1, "action_id": act.action_id}],
                                    "expires_at": _iso(sess.run.now + timedelta(hours=ttl))}})

    if only is not None and not only:
        return []
    if sess.mailbox_down:
        # hộp thư bot hỏng: chỉ chạy lệnh CHIỀU GIẢM (phanh, giảm, hoàn chiều giảm) — tăng chi / thay chữ / bật camp giữ
        # nguyên trạng thái để lượt sau (khi thư DUNG đọc được) chạy. Không còn lệnh giảm nào → mã không khớp action nào
        # (executor vẫn chạy recover_intents cho lệnh ghi dở của lượt trước)
        down = {aid for aid, x in sess.ledger.actions.items() if x.proposal.direction is T.Direction.DOWN}
        only = [x for x in (sorted(down) if only is None else only) if x in down] or [_NO_ACTION_ID]
    try:
        res = executor.execute_due(sess.code, sess.run, gctx, client, keys=sess.keys, now=sess.run.now,
                                   notify=_receipt, only=only)
    finally:
        if receipts:
            reload_ledger(sess)
            try:
                append_lines(sess, receipts)
            except Exception as exc:  # noqa: BLE001 — ghi dòng luồng biên nhận lỗi: HOAN trên biên nhận bị từ chối
                sess.notes.append(f"Không ghi được luồng biên nhận: {type(exc).__name__}: {exc}")
    a.tokens.update(hoan)
    reload_ledger(sess)
    for r in res:
        if r.kill:
            sess.alerts.append({"p": "P1", "code": r.state.value, "text": r.message or r.writer_outcome})
    return res


def reconcile_stage(sess: Session, a: Analysis) -> Optional[T.ReconcileResult]:
    if a.bundle is None:
        return None
    rr = reconcile.reconcile(sess.code, sess.lines, a.bundle.change_events, bot_identities=sess.bot_identities,
                             control=sess.control, policy=sess.policy, now=sess.run.now)
    append_lines(sess, reconcile.ledger_entries(rr, sess.run))
    if rr.kill:
        sess.alerts.append({"p": "P1", "code": "RECONCILE", "text": "Đối soát sổ ↔ change_event lệch — dừng sản phẩm"})
    fb = list(getattr(rr, "former_bot", None) or [])
    if fb:
        # D4: lệnh của bot máy giữ khoá trước (đã nhập sổ) — không phải người sửa; sau lúc nhập = hai máy chạy chồng
        line = (f"Đối soát: {len(fb)} thay đổi của bot máy giữ khoá trước khớp sổ đã nhập (bàn giao) — không coi là "
                "người sửa.")
        if line not in sess.notes:
            sess.notes.append(line)
        late = [x for x in fb if x.get("after_handover")]
        if late:
            sess.alerts.append({"p": "P1", "code": "FORMER_BOT_AFTER_HANDOVER",
                                "text": f"Bot máy giữ khoá trước vẫn ghi SAU lúc bàn giao ({len(late)} thay đổi, camp "
                                        f"{', '.join(sorted({str(x.get('campaign_id')) for x in late})[:5])}) — kiểm "
                                        "máy cũ đã gỡ lịch (uninstall) chưa."})
    return rr


# ============================================================================ báo cáo
def _actions_for_report(sess: Session, a: Analysis) -> list[T.Action]:
    seen = {x.action_id for x in a.actions}
    out = list(a.actions)
    for aid, act in sess.ledger.actions.items():
        if aid not in seen and aid.split("-")[2:3] == [f"{sess.run.as_of:%Y%m%d}"]:
            out.append(act)
    return out


def _integrity_gaps(a: Analysis) -> list[dict[str, Any]]:
    out = []
    if a.integrity is None:
        return out
    src = {"DAILY_COVERAGE": "google_ads campaign_daily + _pull_coverage.json",
           "SETTINGS_TODAY": "google_ads campaign_settings (ảnh chụp hôm nay)",
           "CHANGE_EVENTS_TODAY": "google_ads change_events (tới hôm nay, không cắt cụt)",
           "CURRENCY": "campaign_settings customer.currencyCode",
           "INSTALL_ACTION": "google_ads campaign_conv_action_daily",
           "CONV_ACTION_HASH": "google_ads conversion_action",
           "GA4_RATIO": "GA4 uac_quality", "GA4_TABLES": "GA4 uac_quality",
           "APP_ZERO_CONV": "google_ads campaign_daily", "CELL_USER_ADS": "BusMetrics `User Ads`"}
    for c in a.integrity.checks:
        if not c.ok:
            cid = c.check.value if isinstance(c.check, T.IntegrityCheckId) else str(c.check)
            out.append({"field": cid, "source": src.get(cid, "—"), "why": c.detail or "không đạt"})
    return out


def build_report(sess: Session, a: Analysis, *, narrative: bool = False, runner_fn: Any = None,
                 hoan_tokens: Optional[Mapping[str, str]] = None) -> dict[str, Any]:
    """decisions JSON → (diễn giải Claude) → markdown → email (chỉ dựng). Ghi vào --out nếu có, ngược lại vào cây
    sản phẩm (Audited/…/decisions + Reports/UA/uac-autopilot). Trả {doc, paths, email}."""
    from email_report import uac_daily
    if sess.can_write:
        # R4/D6: người always_cc chưa có email → thư VẪN gửi, báo P1 (một lần mỗi lượt)
        for text in missing_cc_problems(sess):
            if not any(x.get("code") == MISSING_CC_ALERT and x.get("text") == text for x in sess.alerts):
                sess.alerts.append({"p": _PEOPLE.MISSING_CC_SEVERITY, "code": MISSING_CC_ALERT, "text": text})
        # E2E-REAL-5: lịch đã cài lệch / tự cập nhật lỗi → cảnh báo đầu thư ngày (lịch cũ có thể đang chạy mã cũ)
        label = schedule_label()
        for p in schedule_health_problems():
            text = f"{label}: " + p["text"]
            if not any(x.get("code") == SCHEDULE_HEALTH_ALERT and x.get("text") == text for x in sess.alerts):
                sess.alerts.append({"p": p["severity"], "code": SCHEDULE_HEALTH_ALERT, "text": text})
    gaps = list(sess.data_gaps) + _integrity_gaps(a)
    for n in sess.notes:
        if n not in {g.get("why") for g in gaps}:
            gaps.append({"field": "ghi chú lượt chạy", "source": "engine", "why": n})
    sc = None
    try:
        sc = report.scorecard(sess.code, sess.ledger, week_end=sess.run.as_of)
    except Exception:  # noqa: BLE001
        sc = None
    doc = report.build_decisions(run=sess.run, ctx=sess.ctx, control=sess.control, policy=sess.policy,
                                 activation=sess.activation, kill=sess.kill, mode=sess.mode, integrity=a.integrity,
                                 bundle=a.bundle, metrics=a.metrics, cells=a.cells, quality=a.quality, flags=a.flags,
                                 plan=a.plan, actions=_actions_for_report(sess, a), ledger=sess.ledger,
                                 alerts=sess.alerts, data_gaps=gaps, scorecard=sc, value_guard=a.value,
                                 text_slots=a.text_slots, test_rows=a.test_rows or None)
    paths: dict[str, str] = {}
    narr = report.narrative(doc, runner=runner_fn) if narrative else None
    md = report.render_markdown(doc, narr)
    if sess.out_dir is not None:
        out = sess.out_dir
        out.mkdir(parents=True, exist_ok=True)
        dp = out / report.decisions_path(sess.code, sess.run).name
        dp.write_text(json.dumps(T.to_jsonable(dict(doc)), ensure_ascii=False, indent=1), encoding="utf-8")
        rp_canon = report.report_path(sess.code, sess.run.as_of)
        md, bad, info = report.lint_repair(rp_canon, md)
        report.mark_degraded(doc, info)
        if info:
            dp.write_text(json.dumps(T.to_jsonable(dict(doc)), ensure_ascii=False, indent=1), encoding="utf-8")
        rp = out / rp_canon.name
        rp.write_text(md, encoding="utf-8")
        paths.update(decisions=str(dp), report=str(rp), lint_blocking=str(len(bad)))
    else:
        paths["decisions"] = str(report.write_decisions(doc))
        paths["report"] = str(report.write_report(doc, md))
        if doc.get("report_degraded"):
            # cờ REPORT_DEGRADED (P1) vào JSON quyết định đã ghi + cảnh báo của lượt (thư ngày đọc doc.alerts)
            paths["decisions"] = str(report.write_decisions(doc))
            sess.alerts.append(dict(doc["alerts"][0]))
    # SPEC v3 §D.8: mã HOAN của từng test đang mở — chỉ trong thư ngày (không vào JSON / sổ / báo cáo .md)
    test_tokens: dict[str, str] = {}
    if sess.can_write and sess.keys.get("approval"):
        try:
            from uac_autopilot import testing_uac as _TU
            for r in (doc.get("testing") or {}).get("rows") or []:
                tid = str(r.get("test_id") or "")
                if tid and r.get("state") in _TU.OPEN_STATES:
                    tok = _TU.issue_token("HOAN", tid, sess.ledger, product=sess.code, key=sess.keys["approval"])
                    if tok:
                        test_tokens[tid] = tok
        except Exception as exc:  # noqa: BLE001 — thiếu mã HOAN test chỉ mất dòng lệnh dừng trong thư (DUNG HOAN vẫn đủ)
            sess.notes.append(f"Không phát được mã HOAN cho thử nghiệm: {type(exc).__name__}: {exc}")
    subject, html, text = uac_daily.build_email(doc, narrative_md=narr, hoan_tokens=dict(hoan_tokens or {}),
                                                attachment=Path(paths["report"]).name, test_tokens=test_tokens)
    if sess.out_dir is not None:
        (sess.out_dir / "uac_daily.html").write_text(html, encoding="utf-8")
        (sess.out_dir / "uac_daily.txt").write_text(f"{subject}\n\n{text}", encoding="utf-8")
        paths["email_html"] = str(sess.out_dir / "uac_daily.html")
    return {"doc": doc, "paths": paths, "email": (subject, html, text), "narrative": narr,
            "hoan_ids": [k for k, v in (hoan_tokens or {}).items() if v and T.TOKEN_RE.match(str(v))]}


DAILY_KIND = "DAILY"


def daily_sent(sess: Session) -> bool:
    """Thư ngày của (ngày, slot) này đã gửi chưa — dòng NOTIFIED detail.kind=DAILY trên sổ (một thư/ngày/slot)."""
    day, slot = sess.run.as_of.isoformat(), sess.run.slot.value
    return any(ln.get("event") == T.LedgerEvent.NOTIFIED.value and (ln.get("detail") or {}).get("kind") == DAILY_KIND
               and (ln.get("detail") or {}).get("day") == day and (ln.get("detail") or {}).get("slot") == slot
               for ln in sess.lines)


def daily_recipients(sess: Session) -> tuple[list[str], list[str]]:
    """(To, Cc) của thư ngày qua danh bạ HỢP NHẤT (D6): To = recipients.to; Cc = recipients.cc + t3_cc (thư ngày mang
    cảnh báo P1 + mã HOAN như thư cảnh báo — t3_cc không bị bỏ im). To không phân giải được ai → gửi tới người
    always_cc (R4: thư ngày luôn tới họ). Người always_cc còn được Cc ở điểm gửi (hộp thư)."""
    d = people_directory(sess)
    rec = sess.control.recipients or {}
    to = d.emails_for(rec.get("to", []))
    cc = [e for e in d.emails_for(list(rec.get("cc", [])) + list(rec.get("t3_cc", []))) if e not in to]
    if not to:
        to = list(always_cc_emails(sess))
        cc = [e for e in cc if e not in to]
    return to, cc


def _html_prepend(html: str, line: str) -> str:
    """Chèn một đoạn <p> lên đầu thân HTML (sau thẻ <body…> nếu có)."""
    import html as _h
    para = f'<p style="font-weight:bold">{_h.escape(line)}</p>'
    m = re.search(r"<body[^>]*>", html or "", re.IGNORECASE)
    return (html[:m.end()] + para + html[m.end():]) if m else para + (html or "")


def send_daily(sess: Session, built: Mapping[str, Any], mailbox: Optional[T.MailClient]) -> Optional[dict]:
    """Gửi email ngày khi máy GIỮ KHOÁ + hộp thư hiệu lực dùng được (D6 — không phụ thuộc chế độ / chìa ghi). Máy khác:
    không gửi. Dòng đầu thư ghi rõ hộp nhận DUNG (stop_hint). Một thư mỗi (ngày, slot): lượt thử lại / lượt chạy lại
    sau khi lượt trước gửi xong mà chưa kịp RUN_DONE không gửi lần hai (dòng NOTIFIED kind=DAILY, không địa chỉ, không
    luồng thư — thư ngày không thành luồng nhận lệnh)."""
    if mailbox is None or not sess.can_write:
        return None
    if daily_sent(sess):
        sess.notes.append(f"Thư ngày {sess.run.as_of:%d/%m} ({sess.run.slot.value}) đã gửi ở lượt trước — không gửi lại.")
        return None
    import send_email
    subject, html, text = built["email"]
    to, cc = daily_recipients(sess)
    if not to:
        sess.notes.append("Không phân giải được người nhận email ngày (recipients.to và người luôn Cc đều chưa có email "
                          "trong config/autopilot_people.json / danh bạ của máy).")
        return None
    hint = stop_hint(sess, mailbox)
    msg = send_email.build_autopilot_message(to=to, cc=cc or None, subject=subject, product=sess.code,
                                             text=f"{hint}\n\n{text}", html=_html_prepend(html, hint))
    sent = mailbox.send(msg, thread_id=None) or {}
    # thư ngày mang mã HOAN của lệnh vừa chạy → luồng của nó nhận HOAN (rep_36 §1.5 lỗi 2): lưu luồng + Message-ID
    # đọc lại + mục có mã HOAN (theo thứ tự bảng) + hạn mã HOAN
    hoan_ids = [str(x) for x in built.get("hoan_ids") or []]
    ttl = int(sess.policy.get("approval.ttl_hours", approvals.DEFAULT_TTL_HOURS))
    det = {"kind": DAILY_KIND, "day": sess.run.as_of.isoformat(), "slot": sess.run.slot.value,
           **_bot_detail(mailbox, msg, sent)}
    if hoan_ids:
        det["display_items"] = [{"n": i + 1, "action_id": x} for i, x in enumerate(hoan_ids)]
        det["expires_at"] = _iso(sess.run.now + timedelta(hours=ttl))
    append_lines(sess, [{"event": T.LedgerEvent.NOTIFIED.value, "actor": "system",
                         "note": f"Đã gửi thư ngày {sess.run.as_of:%d/%m} ({sess.run.slot.value})", "detail": det}])
    return sent


# ============================================================================ kéo số
def quality_weeks_to_pull(sess: Session, *, backfill: bool = False) -> list[date]:
    """T2 các tuần cohort cần trích GA4 (nhịp TUẦN): lượt thường = tuần sẵn sàng (CN + 4 ≤ hôm nay, R3 chín) + tuần
    trước đó (QUALITY_CATCHUP_WEEKS — tuần lỡ kéo được bù ở lượt tuần sau); backfill = quality.baseline_weeks tuần
    (mặc định 8) kết thúc ở tuần sẵn sàng. Bỏ tuần đã có đủ 7 ngày cohort VÀ R3 đã chín từng ngày
    (types.quality_week_mature — R3 trống / R3 = 0 ở ngày đông người là chưa chín) → khỏi quét lại BigQuery."""
    ready = T.quality_ready_week(sess.run.as_of)
    n = int(sess.policy.get("quality.baseline_weeks", QUALITY_BACKFILL_WEEKS_DEFAULT) or QUALITY_BACKFILL_WEEKS_DEFAULT) \
        if backfill else QUALITY_CATCHUP_WEEKS
    weeks = [ready - timedelta(days=7 * i) for i in range(n - 1, -1, -1)]
    try:
        rows = quality.load_quality_rows(sess.code, weeks[0], weeks[-1] + timedelta(days=6))
    except Exception:  # noqa: BLE001 — đọc lỗi thì cứ trích (an toàn về dữ liệu, chỉ tốn byte)
        return weeks
    return [wk for wk in weeks if not T.quality_week_mature(rows, wk)]


def quality_pull_pending(sess: Session) -> list[date]:
    """Tuần cohort còn phải kéo của lượt QUALITY (rỗng khi sản phẩm không có nguồn GA4 chất lượng theo camp)."""
    if quality.capability(sess.ctx, sess.control) is not T.QualityLevel.CAMPAIGN or not sess.ctx.ga4_dataset:
        return []
    return quality_weeks_to_pull(sess)


def pull_commands(sess: Session, *, backfill: bool = False, google: bool = True, ga4: bool = True,
                  assets: bool = False, busmetrics: bool = False) -> list[list[str]]:
    """Một lượt Google cho MỖI tài khoản (khai trong registry ∪ control), --by-app; cộng trích GA4 chất lượng theo
    TUẦN nếu có (`ga4`): mỗi tuần cohort T2–CN một lệnh `bq_extract.py --only uac_quality --period <T2>:<CN>` (registry
    chuyển thành --week; bảng event tới CN + 3). `google`/`ga4` chọn nhóm: MAIN chỉ Google, QUALITY chỉ GA4.
    `assets` (lượt ASSETS thứ Hai): CHỈ nhóm asset (ASSET_PULL_PRESETS, 7 ngày — backfill 14), không Google ngày,
    không GA4."""
    py = sys.executable or "python"
    end = sess.run.as_of - timedelta(days=1)
    if assets:
        start = sess.run.as_of - timedelta(days=ASSET_BACKFILL_DAYS if backfill else ASSET_PULL_DAYS)
        presets, ga4 = ASSET_PULL_PRESETS, False
    else:
        start = sess.run.as_of - timedelta(days=PULL_BACKFILL_DAYS if backfill else PULL_DAILY_DAYS)
        presets = PULL_PRESETS
        if text_swap.enabled_campaigns(sess.control):
            # đòn thay chữ (SPEC v2 §E): bản chụp chữ theo ad MỖI NGÀY — chọn chỗ thay + theo dõi duyệt dòng mới
            presets = tuple(presets) + (TEXT_PULL_PRESET,)
    accounts = list(dict.fromkeys([*(sess.ctx.accounts or []), *(sess.control.accounts or [])]))
    cmds: list[list[str]] = []
    for acct in accounts if (google or assets) else []:
        for preset, dated, extra in presets:
            c = [py, str(SCRIPTS_DIR / "google_ads_pull.py"), "--product", sess.code, "--account", acct,
                 "--preset", preset, "--by-app", *extra]
            if dated:
                c += ["--start", start.isoformat(), "--end", end.isoformat()]
            cmds.append(c)
    if ga4 and quality.capability(sess.ctx, sess.control) is T.QualityLevel.CAMPAIGN and sess.ctx.ga4_dataset:
        for wk in quality_weeks_to_pull(sess, backfill=backfill):
            cmds.append([py, str(SCRIPTS_DIR / "bq_extract.py"), "--only", "uac_quality", "--product", sess.code,
                         "--period", f"{wk.isoformat()}:{(wk + timedelta(days=6)).isoformat()}"])
    if busmetrics and not assets and value_guard.pull_needed(sess.control):
        # job tuần của phanh giá trị LTV/CAC: BusMetrics [as_of − 35, as_of − 1] (lõi value.build_pull_command)
        cmds.append(value_guard.pull_command(sess.code, sess.run.as_of, python=py))
    return cmds


def pull(sess: Session, *, backfill: bool = False, runner: Callable[..., Any] = subprocess.run,
         google: bool = True, ga4: bool = True, assets: bool = False, force: bool = False,
         busmetrics: bool = False) -> dict[str, Any]:
    """Chạy lệnh kéo (máy giữ khoá). Mã thoát khác 0 = kéo hỏng (ghi khoảng trống, cổng toàn vẹn sẽ trượt).
    Cả mẻ kéo nằm trong khoá KÉO chung cấp máy (autopilot_core.runner.pull_lock): lượt kéo của ASA Autopilot
    trên cùng máy chờ mẻ này xong (và ngược lại). Không lấy được khoá kịp → mọi lệnh coi như kéo hỏng.
    Dấu kéo xong chỉ được dùng lại khi `_mark_reusable` (file của CHÍNH sản phẩm này còn, lượt lịch trước của chính nó
    đã RUN_DONE hoặc dấu do lệnh `pull` ghi); `force` (run.py pull --force) bỏ qua mọi dấu.
    `busmetrics` (lượt QUALITY tuần, sản phẩm có khối value_guard): thêm lệnh kéo BusMetrics — hỏng chỉ vào
    `soft_failed` + khoảng trống dữ liệu (phanh giá trị giữ hệ số cũ / chặn nới), KHÔNG chặn RUN_DONE của lượt."""
    ok, failed, soft_failed = [], [], []
    cmds = pull_commands(sess, backfill=backfill, google=google, ga4=ga4, assets=assets, busmetrics=busmetrics)
    try:
        lock = _CORE_RUNNER.pull_lock(config._registry().repo_root(), owner=f"UAC {sess.code}")
        lock.__enter__()
    except Exception as exc:  # noqa: BLE001 — LockTimeout / đọc lỗi = kéo hỏng (fail-closed: cổng toàn vẹn trượt)
        sess.notes.append(f"Không lấy được khoá kéo chung của máy: {type(exc).__name__}: {exc}")
        for c in cmds:
            label = " ".join(x for x in c[2:] if not x.startswith(str(SCRIPTS_DIR)))
            failed.append(label)
            sess.data_gaps.append({"field": "lượt kéo", "source": label, "why": "chưa lấy được khoá kéo chung"})
        return {"ok": ok, "failed": failed}
    skipped: list[str] = []
    try:
        root = config._registry().repo_root()
        _prune_pull_marks(root, sess.run.as_of)
        for c in cmds:
            label = " ".join(x for x in c[2:] if not x.startswith(str(SCRIPTS_DIR)))
            mark = pull_mark_path(root, sess.run.as_of, c)
            if mark is not None and not force and mark.exists():
                reuse, why = _mark_reusable(mark, sess, c)
                if reuse:
                    # preset cấp tài khoản này đã kéo xong hôm nay — file của sản phẩm này đã nằm trong cây của nó
                    # (`--by-app` tách theo app_id)
                    skipped.append(label)
                    continue
                sess.notes.append(f"Kéo lại {_arg(c, '--preset')} dù có dấu kéo xong: {why}")
            started = time.time()
            try:
                r = runner(c, cwd=str(CODE_ROOT), timeout=PULL_TIMEOUT_S)
                rc = int(getattr(r, "returncode", 1))
            except Exception as exc:  # noqa: BLE001
                rc = -1
                sess.notes.append(f"Lệnh kéo lỗi ({label}): {type(exc).__name__}: {exc}")
            soft = str(c[1] if len(c) > 1 else "").endswith(VALUE_PULL_SCRIPT)
            (ok if rc == 0 else (soft_failed if soft else failed)).append(label)
            if rc == 0 and mark is not None:
                _write_pull_mark(mark, sess, started=started)
    finally:
        lock.__exit__(None, None, None)
    for f in failed:
        sess.data_gaps.append({"field": "lượt kéo", "source": f, "why": "lệnh kéo trả mã lỗi"})
    for f in soft_failed:
        sess.data_gaps.append({"field": "BusMetrics (LTV/CAC thị trường)", "source": f,
                               "why": "lệnh kéo trả mã lỗi — phanh giá trị dùng số đã có trên đĩa (cũ thì giữ hệ số "
                                      "cũ rồi về 1,0, chặn mở rộng phong bì)"})
    return {"ok": ok, "failed": failed, "skipped": skipped, "soft_failed": soft_failed}


def _arg(cmd: Sequence[str], flag: str) -> Optional[str]:
    try:
        return str(cmd[list(cmd).index(flag) + 1])
    except (ValueError, IndexError):
        return None


def pull_mark_path(root: Path, as_of: date, cmd: Sequence[str]) -> Optional[Path]:
    """Dấu "đã kéo xong" của một lệnh `google_ads_pull.py --by-app` preset CẤP TÀI KHOẢN: khoá theo (ngày chạy, tài
    khoản, preset, cửa sổ ngày nếu có) — KHÔNG theo sản phẩm. Lệnh khác (preset ngày, GA4, không --by-app) → None."""
    if "--by-app" not in cmd or not str(cmd[1] if len(cmd) > 1 else "").endswith("google_ads_pull.py"):
        return None
    preset, acct = _arg(cmd, "--preset"), _arg(cmd, "--account")
    if preset not in ACCOUNT_LEVEL_PRESETS or not acct:
        return None
    win = "_".join(x for x in (_arg(cmd, "--start"), _arg(cmd, "--end")) if x) or "snapshot"
    safe = "".join(ch for ch in f"{acct}__{preset}__{win}" if ch.isalnum() or ch in "-_")
    return Path(root).joinpath(*PULL_DONE_REL, as_of.isoformat(), f"{safe}.json")


def _write_pull_mark(mark: Path, sess: Session, *, started: Optional[float] = None) -> None:
    """`started_ts` = giờ máy (epoch) lúc lệnh kéo bắt đầu — so với mtime file để biết file nào do lượt kéo này ghi."""
    try:
        mark.parent.mkdir(parents=True, exist_ok=True)
        mark.write_text(json.dumps({"by": sess.code, "run_id": sess.run.run_id, "slot": sess.run.slot.value,
                                    "at": _iso(_now()), "started_ts": started if started is not None else time.time()},
                                   ensure_ascii=False), encoding="utf-8")
    except OSError as exc:      # không ghi được dấu = sản phẩm sau tự kéo lại (chỉ tốn truy vấn)
        sess.notes.append(f"Không ghi được dấu kéo xong {mark.name}: {exc}")


PULL_MARK_MTIME_SLACK_S = 5.0     # độ phân giải mtime của hệ tệp
# slot của dấu kéo không bao giờ đi kèm RUN_DONE (lệnh `pull` chạy ở ADHOC; POLL không RUN_DONE) — dấu của CHÍNH sản
# phẩm ở các slot này dùng lại như dấu của sản phẩm khác (file tươi là đủ); slot rỗng (dấu cũ) → coi như chưa xong
PULL_MARK_NO_RUN_DONE_SLOTS = frozenset({T.RunSlot.ADHOC.value, T.RunSlot.POLL.value})


def _mark_reusable(mark: Path, sess: Session, cmd: Sequence[str]) -> tuple[bool, str]:
    """Dùng lại dấu kéo xong (bỏ lệnh kéo) chỉ khi CẢ HAI: (1) dấu do sản phẩm KHÁC ghi, hoặc do chính sản phẩm này ở
    một lượt lịch đã RUN_DONE (lượt thử lại sau khi kéo rồi hỏng trước RUN_DONE → kéo lại) hoặc ở slot không bao giờ
    RUN_DONE (lệnh `pull`, gồm lượt thử lại ASSETS → dùng lại; kéo tay lại: `--force`); (2) file
    preset đó của CHÍNH sản phẩm này (đúng tài khoản, đúng cửa sổ nếu có) còn trên đĩa và được ghi từ lúc lượt kéo
    có dấu bắt đầu. Đọc dấu lỗi → kéo lại (chỉ tốn truy vấn)."""
    try:
        meta = json.loads(mark.read_text(encoding="utf-8"))
        if not isinstance(meta, Mapping):
            raise ValueError("dấu không phải object")
    except Exception as exc:  # noqa: BLE001
        return False, f"không đọc được dấu ({type(exc).__name__})"
    if str(meta.get("by") or "") == sess.code and str(meta.get("run_id") or "") != sess.run.run_id:
        slot = str(meta.get("slot") or "")
        # chỉ lượt LỊCH có RUN_DONE (MAIN/QUALITY/…) mới "chưa xong" được; lệnh `pull` (ADHOC, gồm ASSETS 09:00/
        # 09:10/09:20) không bao giờ ghi RUN_DONE → dấu của nó còn file tươi là đã kéo xong (kéo tay: `--force`)
        if slot not in PULL_MARK_NO_RUN_DONE_SLOTS and \
                f"{sess.run.as_of.isoformat()}/{slot}" not in (sess.ledger.run_done or set()):
            return False, "dấu do chính sản phẩm này ghi ở lượt chưa RUN_DONE"
    try:
        started = float(meta["started_ts"])
    except (KeyError, TypeError, ValueError):
        try:      # dấu cũ không có giờ bắt đầu → lùi một lượt kéo tối đa trước khi dấu được ghi
            started = mark.stat().st_mtime - PULL_TIMEOUT_S
        except OSError:
            return False, "không đọc được giờ ghi dấu"
    preset, acct = _arg(cmd, "--preset"), _arg(cmd, "--account")
    win = "_".join(x for x in (_arg(cmd, "--start"), _arg(cmd, "--end")) if x)
    try:
        base = facts.gads_dir(sess.code)
        files = list(base.glob(f"google_ads_{preset}_{acct}_{sess.code}_{win or '*'}.csv")) if base.is_dir() else []
        fresh = [p for p in files if p.is_file() and p.stat().st_mtime >= started - PULL_MARK_MTIME_SLACK_S]
    except OSError as exc:
        return False, f"không soát được file của {sess.code} ({type(exc).__name__})"
    if not fresh:
        return False, f"không thấy file {preset} của {sess.code} do lượt kéo có dấu ghi"
    return True, ""


def _prune_pull_marks(root: Path, as_of: date) -> None:
    base = Path(root).joinpath(*PULL_DONE_REL)
    if not base.is_dir():
        return
    import shutil
    for d in base.iterdir():
        try:
            if d.is_dir() and (as_of - date.fromisoformat(d.name)).days > PULL_DONE_KEEP_DAYS:
                shutil.rmtree(d, ignore_errors=True)
        except ValueError:
            continue


# ============================================================================ lượt chạy theo slot
def cycle(sess: Session, *, client: Optional[T.GoogleAdsClient] = None, mailbox: Optional[T.MailClient] = None,
          do_pull: bool = False, pull_runner: Callable[..., Any] = subprocess.run, narrative: bool = False,
          narrative_runner: Any = None, token_probes: Optional[Sequence[token_health.Probe]] = None,
          selfcheck: Optional[Callable[[], Mapping[str, Any]]] = None) -> dict[str, Any]:
    """Một lượt theo slot. Thứ tự: hộp thư (DUNG trước) → (cập nhật engine / policy: ENGINE_UPDATE + tự kiểm,
    POLICY_UPDATE — D5) → (MAIN: kiểm chìa Google) → (kéo) → phân tích → ghi sổ → thực thi → đối soát → báo cáo/email →
    RUN_DONE. Kill/SHADOW/không giữ khoá/chìa hỏng: vẫn phân tích + báo cáo, không ghi Google. `token_probes` (CLI
    truyền đầu dò thật; selftest truyền đầu dò giả; None = không kiểm). `selfcheck` (CLI truyền default_selfcheck;
    selftest truyền bản giả; None = không theo dõi mã engine / policy lượt này)."""
    slot = sess.run.slot
    out: dict[str, Any] = {"slot": slot.value, "skipped": False}
    if sess.can_write and slot is not T.RunSlot.POLL and already_done(sess):
        out["skipped"] = True
        return out
    try:
        return _cycle_body(sess, out, client=client, mailbox=mailbox, do_pull=do_pull, pull_runner=pull_runner,
                           narrative=narrative, narrative_runner=narrative_runner, token_probes=token_probes,
                           selfcheck=selfcheck)
    finally:
        flush_pending_kills(sess)      # DUNG HOAN: KILL luôn được ghi, kể cả khi lượt lỗi giữa chừng


def _accounts(sess: Session) -> list[str]:
    return list(dict.fromkeys([*(sess.ctx.accounts or []), *(sess.control.accounts or [])]))


TOKEN_RETRY_WAIT_S = 30.0          # lỗi tạm (mạng/5xx/hết giờ) → chờ rồi dò lại MỘT lần trước khi kết luận
MAIN_FINAL_TRY_SLACK_MIN = 10      # lượt MAIN bắt đầu từ (giờ thử lại cuối − 10 phút) trở đi = lượt thử cuối


def _sleep(seconds: float) -> None:
    import time
    if seconds > 0:
        time.sleep(seconds)


def token_transient(results: Iterable[Mapping[str, Any]]) -> bool:
    """Không khoẻ nhưng KHÔNG có AUTH (chỉ ERROR: mạng, 5xx, hết giờ) — lỗi tạm, đáng dò lại / chờ lượt thử lại."""
    res = list(results)
    bad = [r for r in res if r.get("status") != token_health.OK]
    return bool(bad) and not any(r.get("status") == token_health.AUTH for r in bad)


def main_final_try(sess: Session) -> bool:
    """Lượt MAIN này là lượt thử CUỐI của ngày (giờ lịch ≥ giờ thử lại cuối của MAIN − MAIN_FINAL_TRY_SLACK_MIN)?
    Chỉ xét ĐỒNG HỒ: lượt bắt đầu từ mốc đó trở đi (kể cả chạy tay / chạy bù muộn) là cuối; lượt chạy tay TRƯỚC mốc
    đó trên máy giữ khoá vẫn bị hoãn như lượt lịch (lượt thử lại theo lịch chạy sau). Máy không ghi được (không giữ khoá /
    chạy thử) không bao giờ hoãn — xem `_cycle_body`. Đọc lịch lỗi → coi là cuối (không bỏ ngày)."""
    try:
        job = next(j for j in schedule(sess.policy) if j["name"] == "MAIN")
        last = max(_times(job))
        tz = str((sess.policy.global_ or {}).get("schedule_tz") or "") or sess.account_tz
        loc = sess.run.now.astimezone(_zone(tz))
        h, m = (int(x) for x in last.split(":"))
        return loc.hour * 60 + loc.minute >= h * 60 + m - MAIN_FINAL_TRY_SLACK_MIN
    except Exception:  # noqa: BLE001
        return True


def _alert_rank(p: Any) -> int:
    """'P1' → 1, 'P2' → 2 … (số nhỏ = nặng hơn); mức lạ / thiếu → coi là nặng nhất (fail-closed: chặn gửi trùng)."""
    s = str(p or "")
    return int(s[1:]) if s[:1] == "P" and s[1:].isdigit() else 0


def token_stage(sess: Session, probes: Sequence[token_health.Probe], *,
                mailbox: Optional[T.MailClient] = None) -> list[dict[str, Any]]:
    """Kiểm chìa Google Ads (mọi đầu dò × mọi tài khoản). Lỗi tạm (chỉ ERROR, không AUTH) → chờ TOKEN_RETRY_WAIT_S rồi
    dò lại MỘT lần; kết quả lần dò lại là kết quả của lượt. Không khoẻ → chế độ lượt này tối đa SHADOW, cảnh báo
    (AUTH = P1, lỗi khác = P2) vào báo cáo; máy giữ khoá ghi dòng ALERT + gửi thư cảnh báo P1 (một lần mỗi ngày)."""
    res = token_health.check(_accounts(sess), probes)
    if token_transient(res):
        _sleep(TOKEN_RETRY_WAIT_S)
        res = token_health.check(_accounts(sess), probes)
        for r in res:
            r["reprobed"] = True
    p, text = token_health.alert_text(res, sess.code)
    if not p:
        return res
    sess.force_shadow = True
    sess.mode = T.mode_min(sess.mode, T.Mode.SHADOW)
    sess.alerts.append({"p": p, "code": "TOKEN", "text": text})
    sess.data_gaps.append({"field": "kết nối Google Ads", "source": "kiểm chìa đầu lượt MAIN", "why": text})
    day = sess.run.as_of.isoformat()
    # một lần mỗi ngày MỖI MỨC: dòng P2 (lỗi tạm lúc 10:00 bị hoãn) không chặn P1 (AUTH lúc 10:20) — chỉ dòng cùng mức
    # hoặc nặng hơn mới chặn
    rank = _alert_rank(p)
    sent_today = any(ln.get("event") == T.LedgerEvent.ALERT.value and (ln.get("detail") or {}).get("code") == "TOKEN"
                     and (ln.get("detail") or {}).get("day") == day
                     and _alert_rank((ln.get("detail") or {}).get("p")) <= rank for ln in sess.lines)
    if sess.can_write and not sent_today:
        bad = sorted({f"{r.get('account')}:{r.get('status')}" for r in res if r.get("status") != token_health.OK})
        append_lines(sess, [{"event": T.LedgerEvent.ALERT.value, "actor": "system", "note": text,
                             "detail": {"p": p, "code": "TOKEN", "text": text, "day": day, "accounts": bad}}])
        if p == "P1" and mailbox is not None and sess.directory is not None:
            try:
                mailbox.send(approvals.build_alert_email(sess.ctx, "TOKEN", text, sess.directory, sess.control,
                                                         now=sess.run.now, p=p), thread_id=None)
            except Exception as exc:  # noqa: BLE001 — hộp thư hỏng không làm lượt chạy ghi gì thêm
                sess.notes.append(f"Không gửi được thư cảnh báo chìa Google: {type(exc).__name__}: {exc}")
    return res


def default_token_probes(sess: Session, client: Optional[T.GoogleAdsClient] = None,
                         runner: Callable[..., Any] = subprocess.run) -> list[token_health.Probe]:
    """Đầu dò thật: chìa ĐỌC (google_ads_pull --token-check) + chìa của client ghi khi đã mở (máy giữ khoá, ≥ APPROVE)."""
    probes = [token_health.subprocess_probe(sess.code, runner, cwd=CODE_ROOT)]
    if client is not None:
        probes.append(token_health.client_probe(client))
    return probes


def preflight_token_probes(sess: Session, *, opener: Optional[Callable[[T.PolicyBundle], T.GoogleAdsClient]] = None,
                           runner: Callable[..., Any] = subprocess.run) -> list[token_health.Probe]:
    """Đầu dò cho preflight (plan §8): chìa ĐỌC + — trên máy giữ khoá — chìa GHI của bot (chìa quyết định máy có ghi được
    không). Client chỉ dùng cho MỘT truy vấn đọc/tài khoản (token_health.client_probe), không gọi đường ghi nào.
    Không mở được client (thiếu chìa / thiếu bot_identity) → đầu dò trả lỗi để preflight liệt kê."""
    probes = default_token_probes(sess, runner=runner)
    if not sess.run.is_runner:
        return probes
    try:
        if opener is None:
            from uac_autopilot import executor
            opener = executor.live_client
        probes.append(token_health.client_probe(opener(sess.policy)))
    except Exception as exc:  # noqa: BLE001 — preflight không bao giờ ném
        why = f"Không mở được chìa ghi Google Ads của bot: {type(exc).__name__}: {exc}"
        st = token_health.classify_error(getattr(exc, "status", None), why)
        probes.append(lambda a, st=st, why=why: {"account": a, "status": st, "currency": "", "why": why})
    return probes


# ============================================================================ thư tổng tuần cho người duyệt
_DIGEST_PRE_SEND_ERRORS = frozenset({"SendRefused", "ConnectTimeout"})   # tên lớp: từ chối trước khi gửi / chưa nối được
_HTTP_STATUS_RE = re.compile(r"\((\d{3})\)")


def _http_status(exc: BaseException) -> Optional[int]:
    for v in (getattr(exc, "status_code", None), getattr(exc, "status", None),
              getattr(getattr(exc, "response", None), "status_code", None)):
        try:
            if v is not None and 100 <= int(v) <= 599:
                return int(v)
        except (TypeError, ValueError):
            continue
    if isinstance(exc, SystemExit):      # send_email._api: "Gmail báo lỗi (<mã>) ở …"
        m = _HTTP_STATUS_RE.search(str(exc))
        return int(m.group(1)) if m else None
    return None


def digest_send_not_delivered(exc: BaseException) -> bool:
    """Lỗi gửi CHẮC CHẮN xảy ra trước khi thư tới (gửi bù được): bị từ chối trước khi gửi (SendRefused), chưa nối được
    máy chủ (ConnectTimeout), máy chủ trả 4xx (trừ 408 hết giờ), lỗi chìa/cấu hình hộp thư (SystemExit không mang mã
    HTTP — send_email dừng trước khi gọi gửi). Còn lại (hết giờ, đứt kết nối, 5xx, lỗi lạ) = KHÔNG RÕ → coi như có thể
    đã tới (at-most-once)."""
    # T.MailboxError (hộp thư thật đổi SystemExit của send_email) mang tên lớp gốc + mã HTTP → xét như lỗi gốc
    if ({c.__name__ for c in type(exc).__mro__} | {str(getattr(exc, "origin", "") or "")}) & _DIGEST_PRE_SEND_ERRORS:
        return True
    st = _http_status(exc)
    if st is not None:
        return 400 <= st < 500 and st != 408
    return isinstance(exc, SystemExit) or (isinstance(exc, T.MailboxError) and getattr(exc, "origin", "") in (
        "SystemExit", "SendRefused"))


def weekly_digest(sess: Session, mailbox: Optional[T.MailClient]) -> dict[str, Any]:
    """approvals.build_weekly_digests (7 ngày qua) → mỗi người duyệt một thư qua hộp thư bot (chỉ runner). Mỗi
    (tuần, người) gửi đúng MỘT lần: dòng NOTIFIED detail.kind=WEEKLY_DIGEST (handle, không địa chỉ) chặn gửi lại
    khi lịch thử lại. Luồng thư được ghi để người nhận trả lời `DUNG` ngay trên thư đó.

    Nhiều nhất MỘT lần (at-most-once): trước khi gửi ghi dòng ý định (kind=WEEKLY_DIGEST_SENDING); gửi lỗi CHẮC CHẮN
    chưa tới (`digest_send_not_delivered`) → dòng kind=WEEKLY_DIGEST_FAILED (lượt thử lại gửi bù); lỗi không rõ (hết
    giờ, đứt kết nối, 5xx) → giữ dòng ý định + cảnh báo P2 DIGEST_UNCERTAIN, không gửi lại. Dòng mới nhất của (tuần, người) là ý định hoặc đã gửi → không gửi
    lại — kể cả khi gửi xong mà ghi sổ xác nhận lỗi (không biết chắc đã tới tay thì thà thiếu một thư còn hơn gửi trùng).
    Ghi sổ lỗi ở một người không chặn thư của người khác."""
    out: dict[str, Any] = {"sent": [], "skipped": [], "failed": [], "why": ""}
    if not sess.can_write:
        out["why"] = "máy này không giữ khoá sản phẩm (hoặc chạy thử) — không gửi"
        return out
    if mailbox is None or sess.directory is None:
        out["why"] = "chưa có hộp thư bot hoặc danh bạ người duyệt"
        return out
    week = T.week_monday(sess.run.as_of).isoformat()
    last: dict[str, str] = {}
    for ln in sess.lines:
        d = ln.get("detail") or {}
        if ln.get("event") == T.LedgerEvent.NOTIFIED.value and d.get("week") == week and d.get("kind") in (
                DIGEST_SENT, DIGEST_SENDING, DIGEST_FAILED):
            last[str(d.get("handle"))] = str(d.get("kind"))
    digests = approvals.build_weekly_digests(sess.ctx, sess.ledger, sess.directory, now=sess.run.now, days=DIGEST_DAYS)

    def _mark(kind: str, handle: str, note: str, **extra: Any) -> None:
        append_lines(sess, [{"event": T.LedgerEvent.NOTIFIED.value, "actor": "system", "note": note,
                             "detail": {"kind": kind, "week": week, "handle": handle, **extra}}])

    for handle in sorted(digests):
        if last.get(handle) in (DIGEST_SENT, DIGEST_SENDING):
            if last.get(handle) == DIGEST_SENDING:
                sess.notes.append(f"Thư tổng tuần cho {handle}: lượt trước đã bắt đầu gửi mà chưa ghi được kết quả — "
                                  "không gửi lại (tránh gửi trùng).")
            out["skipped"].append(handle)
            continue
        try:
            _mark(DIGEST_SENDING, handle, f"Bắt đầu gửi thư tổng tuần cho {handle}")
        except Exception as exc:  # noqa: BLE001 — chưa ghi được ý định → không gửi (lượt thử lại gửi bù)
            out["failed"].append(handle)
            sess.notes.append(f"Không ghi được sổ trước khi gửi thư tổng tuần cho {handle}: {type(exc).__name__}: {exc}")
            continue
        try:
            sent = mailbox.send(digests[handle], thread_id=None) or {}
        except (Exception, SystemExit) as exc:  # noqa: BLE001 — hộp thư thật báo lỗi HTTP bằng SystemExit; một người
            out["failed"].append(handle)        # lỗi không chặn thư của người khác
            sess.notes.append(f"Không gửi được thư tổng tuần cho {handle}: {type(exc).__name__}: {exc}")
            if not digest_send_not_delivered(exc):
                # lỗi đường truyền / hết giờ / 5xx / lạ: thư CÓ THỂ đã tới → giữ dòng ý định (lượt thử lại không gửi
                # lại — at-most-once), không ghi FAILED; cảnh báo P2 để người biết có thể thiếu một thư tổng tuần
                out.setdefault("uncertain", []).append(handle)
                text = (f"Thư tổng tuần cho {handle} (tuần {week}) không rõ đã tới chưa ({type(exc).__name__}) — "
                        "không gửi lại để tránh trùng; kiểm hộp thư đã gửi của bot.")
                sess.alerts.append({"p": "P2", "code": "DIGEST_UNCERTAIN", "text": text})
                try:
                    append_lines(sess, [{"event": T.LedgerEvent.ALERT.value, "actor": "system", "note": text,
                                         "detail": {"p": "P2", "code": "DIGEST_UNCERTAIN", "text": text,
                                                    "week": week, "handle": handle}}])
                except Exception as exc2:  # noqa: BLE001
                    sess.notes.append(f"Không ghi được cảnh báo thư tổng tuần cho {handle}: {type(exc2).__name__}")
                continue
            try:
                _mark(DIGEST_FAILED, handle, f"Gửi thư tổng tuần cho {handle} lỗi", error=type(exc).__name__)
            except Exception as exc2:  # noqa: BLE001
                sess.notes.append(f"Không ghi được dòng gửi lỗi cho {handle} ({type(exc2).__name__}: {exc2}) — lượt "
                                  "thử lại sẽ KHÔNG tự gửi bù người này.")
            continue
        out["sent"].append(handle)
        try:
            _mark(DIGEST_SENT, handle, f"Đã gửi thư tổng tuần cho {handle}",
                  thread_id=str(sent.get("threadId") or ""), sent_id_sha256=T.sha256_hex(str(sent.get("id") or "")))
        except Exception as exc:  # noqa: BLE001 — thư đã đi; dòng ý định vẫn chặn gửi lại
            sess.notes.append(f"Đã gửi thư tổng tuần cho {handle} nhưng không ghi được sổ xác nhận: "
                              f"{type(exc).__name__}: {exc} (dòng ý định chặn gửi lại; mất luồng thư để trả lời DUNG)")
    if not digests:
        out["why"] = "tuần qua không ai duyệt lệnh nào — không có thư"
    return out


def _stop_stage(sess: Session, a: Analysis, client: Optional[T.GoogleAdsClient],
                mailbox: Optional[T.MailClient]) -> list[T.ExecResult]:
    """DUNG HOAN: chỉ chạy các lệnh hoàn STOP_ROLLBACK của thư đó, rồi ghi KILL ngay."""
    flush_mail_rollbacks(sess, a)
    try:
        res = execute_stage(sess, a, client, mailbox=mailbox, only=list(sess.stop_rollback_ids)) \
            if sess.stop_rollback_ids else []
    finally:
        flush_pending_kills(sess)
    return res


def _rollbacks_before_token(sess: Session, pre_token: tuple[T.Mode, bool]) -> Analysis:
    """Dựng lệnh hoàn từ thư HOAN đã đọc với chế độ TRƯỚC khi kiểm chìa (như lượt POLL đọc thư đó) — kiểm chìa hỏng chỉ
    chặn lượt NÀY gọi Google, không được biến lệnh hoàn người đã duyệt thành SHADOW_ONLY. Chỉ ghi sổ, không gọi Google."""
    tok_mode, tok_force = sess.mode, sess.force_shadow
    sess.mode, sess.force_shadow = pre_token
    try:
        a = analyze(sess)
        flush_mail_rollbacks(sess, a)
        return a
    finally:
        sess.mode, sess.force_shadow = tok_mode, tok_force


def _cycle_body(sess: Session, out: dict[str, Any], *, client: Optional[T.GoogleAdsClient],
                mailbox: Optional[T.MailClient], do_pull: bool, pull_runner: Callable[..., Any], narrative: bool,
                narrative_runner: Any, token_probes: Optional[Sequence[token_health.Probe]] = None,
                selfcheck: Optional[Callable[[], Mapping[str, Any]]] = None) -> dict[str, Any]:
    slot = sess.run.slot
    read_inbox(sess, mailbox)
    try:      # SAFETY-5: yêu cầu DỪNG chuyển qua nhánh khoá (thư DUNG gửi nhầm hộp máy cũ) — KILL thắng
        out["stop_requests"] = apply_stop_requests(sess)
    except Exception as exc:  # noqa: BLE001
        sess.notes.append(f"Không đọc được yêu cầu dừng chuyển tiếp: {type(exc).__name__}")
    if sess.mailbox_down:
        mailbox = None      # hộp thư hỏng: lượt này không gửi thư nữa (cảnh báo đã ở sổ + báo cáo), chỉ giảm
    elif slot in ACTIVATION_SLOTS:
        try:      # SAFETY-5: máy vừa nhận khoá → báo một lần "từ nay trả lời vào hộp này"
            out["handover_notice"] = send_handover_notice(sess, mailbox)
        except Exception as exc:  # noqa: BLE001
            sess.notes.append(f"Bước thư đổi hộp sau bàn giao lỗi: {type(exc).__name__}")
    if sess.pending_kills:
        a = analyze(sess)
        out["results"] = _stop_stage(sess, a, client, mailbox)
        out["stop_rollback"] = list(sess.stop_rollback_ids)
        # không RUN_DONE: lượt thử lại kế tiếp của slot chạy luồng thường (đang dừng → chỉ phân tích + báo cáo)
        out["analysis"] = a
        return out
    if selfcheck is not None:
        # D5: mã engine đổi → ENGINE_UPDATE + tự kiểm (trượt → lượt này chỉ giảm/phanh/dừng); policy đổi → POLICY_UPDATE
        # (không chặn). SAU khi đọc DUNG; lỗi ở đây không bao giờ chặn phanh — chỉ coi như tự kiểm chưa đạt
        try:
            out["engine_update"] = engine_update_stage(sess, selfcheck, mailbox=mailbox)
        except Exception as exc:  # noqa: BLE001
            sess.engine_selfcheck = False
            sess.notes.append(f"Bước cập nhật engine lỗi ({type(exc).__name__}: {approvals._scrub(str(exc))[:200]}) — "
                              "lượt này chỉ giảm / phanh / dừng.")
    try:      # tự kích hoạt bởi máy giữ khoá (policy activation.auto_by_holder) — TRƯỚC thư đề nghị: ACTIVE → không gửi
        out["auto_activation"] = auto_activate(sess)
    except Exception as exc:  # noqa: BLE001 — lỗi ở đây không chặn lượt; đường thư KICHHOAT vẫn nguyên
        sess.notes.append(f"Bước tự kích hoạt lỗi ({type(exc).__name__}: {approvals._scrub(str(exc))[:200]}) — "
                          "chưa kích hoạt, vẫn dùng được thư KICHHOAT.")
    if slot in ACTIVATION_SLOTS:
        # thư đề nghị KICHHOAT (máy giữ khoá, một lần mỗi bộ mã khoá) — SAU khi đọc thư: KICHHOAT vừa áp → ACTIVE →
        # không gửi.
        # Lỗi ở đây không bao giờ chặn phần còn lại của lượt (phanh, thư duyệt).
        try:
            out["activation_request"] = request_activation(sess, mailbox)
        except Exception as exc:  # noqa: BLE001
            sess.notes.append(f"Bước đề nghị KICHHOAT lỗi: {type(exc).__name__}: {approvals._scrub(str(exc))[:200]}")
    if slot is T.RunSlot.MAIN and token_probes is not None:
        # MỌI lượt MAIN: một truy vấn đọc rẻ/tài khoản; chìa hỏng → P1 + lượt này SHADOW (không mở đường ghi)
        pre_token = (sess.mode, sess.force_shadow)
        out["token"] = token_stage(sess, token_probes, mailbox=mailbox)
        if not token_health.healthy(out["token"]):
            client = None
            if token_transient(out["token"]) and sess.can_write and not main_final_try(sess):
                # lỗi tạm vẫn còn sau lần dò lại, còn lượt thử lại (10:20 / 11:00) → HOÃN cả lượt: không kéo, không
                # ghi đề xuất, không thư ngày, KHÔNG RUN_DONE — lượt thử lại chạy trọn ngày (đề xuất, thư duyệt,
                # phanh). Lượt thử cuối vẫn lỗi tạm → chạy SHADOW như AUTH (báo cáo + RUN_DONE, không bỏ ngày).
                # DUNG trong hộp thư đã được đọc ở trên. Máy không ghi được (chạy thử / không giữ khoá) không hoãn:
                # vẫn dựng báo cáo SHADOW như trước (không có RUN_DONE nào để giữ chỗ).
                sess.notes.append("Kết nối Google Ads lỗi tạm (đã dò lại) — hoãn lượt chính sang lượt thử lại kế tiếp.")
                out["deferred"] = "TOKEN_TRANSIENT"
                if sess.pending_rollbacks:
                    # HOAN đọc ở trên chỉ nằm trong bộ nhớ; thư của nó có thể đã bị đánh dấu đã đọc (dòng khác cùng
                    # thư đã ghi sổ) → dựng lệnh hoàn NGAY (chỉ ghi sổ, không gọi Google), lượt POLL kế tiếp chạy
                    out["analysis"] = _rollbacks_before_token(sess, pre_token)
                return out
            if sess.pending_rollbacks:
                # AUTH / lỗi tạm ở lượt thử cuối → lượt này SHADOW, nhưng HOAN đã đọc (thư đã đánh dấu đọc) KHÔNG được
                # thành SHADOW_ONLY rồi mất: dựng với chế độ trước khi kiểm chìa (APPROVED, chờ POLL / lượt sau chạy
                # khi chìa khoẻ); lượt này vẫn không gọi Google (client = None)
                _rollbacks_before_token(sess, pre_token)
    if do_pull and sess.can_write and slot is not T.RunSlot.REFRESH:
        # MAIN (10:00): chỉ Google; QUALITY (1 lần/tuần): chỉ GA4 tuần cohort vừa xong; REFRESH: không kéo
        out["pull"] = pull(sess, runner=pull_runner, google=slot is not T.RunSlot.QUALITY,
                           ga4=slot is T.RunSlot.QUALITY, busmetrics=slot is T.RunSlot.QUALITY)
    if slot is T.RunSlot.QUALITY:
        # lượt tuần: phân tích với tuần cohort mới, ghi đề xuất hoàn theo chất lượng (R2) để luồng duyệt/POLL xử lý —
        # KHÔNG gọi Google, không gửi thư (verdict mới vào email ở lượt MAIN kế tiếp)
        a = analyze(sess)
        record_plan(sess, a, rules={T.RuleId.R2_QUALITY_ROLLBACK, T.RuleId.R2_QUALITY_HALF_ROLLBACK})
        out["value"] = record_value(sess, a)
        out["quality_week"] = sorted({str(q.week) for q in a.quality.values() if q.week})
        # RUN_DONE chỉ khi mọi lệnh kéo thoát 0 VÀ không còn tuần chưa chín — ngược lại lượt thử lại (+20/+60 phút)
        # kéo lại (bảng event CN + 3 về trễ, BigQuery lỗi); hết lượt thử thì tuần đó được bù ở lượt tuần sau
        pending = quality_pull_pending(sess)
        failed = list((out.get("pull") or {}).get("failed") or [])
        if pending:
            sess.data_gaps.append({"field": "tuần cohort GA4", "source": "lượt QUALITY",
                                   "why": "chưa kéo đủ / R3 chưa chín: " + ", ".join(f"{w:%d/%m}" for w in pending)})
        out["quality_pending"] = [w.isoformat() for w in pending]
        if not failed and not pending:
            run_done(sess, a)
            out["receipt"] = send_receipt(sess, mailbox, "QUALITY")
        out["analysis"] = a
        return out
    if slot is T.RunSlot.POLL:
        a = analyze(sess)
        flush_mail_rollbacks(sess, a)
        # phiếu test của thư TEST vừa đọc: ghi phiếu + gửi thư phiếu ngay lượt này (SPEC v3 §D.2)
        record_test_design(sess, a)
        send_test_tickets(sess, mailbox)
        expire_stale(sess)
        # AUTO tăng hết cửa sổ VETO SAU lượt 12:00 (hạn = lúc báo + 120 phút; lượt MAIN kéo số xong mới báo, nên hạn
        # gần như luôn sau 12:00) → lượt POLL đầu tiên sau hạn chạy, thay vì nằm chờ tới khi hết hạn 24 giờ. Khung giờ
        # tăng (G19) vẫn chặn sau 17:00 / T6–CN như mọi lệnh tăng. (stress test 10/11/2026)
        promote_vetoed(sess)
        reload_ledger(sess)
        out["results"] = execute_stage(sess, a, client, mailbox=mailbox)
        out["analysis"] = a
        return out
    gaps0, notes0, alerts0 = len(sess.data_gaps), len(sess.notes), len(sess.alerts)
    if slot in (T.RunSlot.MAIN, T.RunSlot.ADHOC) and sess.text_generator is None and sess.can_write:
        sess.text_generator = default_text_generator(sess)
    a = analyze(sess)
    flush_mail_rollbacks(sess, a)
    if slot is T.RunSlot.MAIN:
        # Đối soát TRƯỚC khi lập kế hoạch (stress test 10/11/2026): sửa tay / recommendation tự áp kéo về sáng nay phải
        # thành HUMAN_EDIT (đóng băng đòn bẩy) trước khi máy đề xuất — trước đây kế hoạch lập trước, thư 10:00 xin
        # duyệt / báo "AUTO chạy nếu không VETO" một lệnh mà lượt ghi chắc chắn sẽ chặn; và đối soát lệch (bot đổi mà sổ
        # không có) dừng sản phẩm TRƯỚC khi ghi thêm, không phải sau.
        n0 = len(sess.lines)
        out["reconcile"] = reconcile_stage(sess, a)
        reload_ledger(sess)
        changed = {"HUMAN_EDIT", "HUMAN_OWNED", "REVERTED_BY_HUMAN", "KILL"} & {
            str(x.get("event")) for x in sess.lines[n0:]}
        if changed:
            rc_alerts = sess.alerts[alerts0:]
            del sess.data_gaps[gaps0:], sess.notes[notes0:], sess.alerts[alerts0:]
            a = analyze(sess)
            sess.alerts.extend(x for x in rc_alerts if x.get("code") == "RECONCILE" and x not in sess.alerts)
    if slot in (T.RunSlot.MAIN, T.RunSlot.ADHOC):
        expire_stale(sess)
        record_plan(sess, a)
        out["value"] = record_value(sess, a)
    if slot is T.RunSlot.AUTO_UP:
        promote_vetoed(sess)
    if slot is T.RunSlot.PACING:
        record_plan(sess, a, rules={T.RuleId.PACING_CUT, T.RuleId.R1_BRAKE, T.RuleId.INTEGRITY_BRAKE})
    if slot is T.RunSlot.REFRESH:
        record_plan(sess, a, rules={T.RuleId.PACING_CUT, T.RuleId.R1_BRAKE, T.RuleId.INTEGRITY_BRAKE,
                                    T.RuleId.R2_QUALITY_ROLLBACK, T.RuleId.R2_QUALITY_HALF_ROLLBACK,
                                    T.RuleId.WATCH_ROLLBACK, T.RuleId.WATCH_HALF_ROLLBACK})
    reload_ledger(sess)
    out["results"] = execute_stage(sess, a, client, mailbox=mailbox)
    if slot is T.RunSlot.REFRESH:
        out["reconcile"] = reconcile_stage(sess, a)
    if slot is T.RunSlot.MAIN:
        notify_proposals(sess, mailbox)
        send_test_tickets(sess, mailbox)
        built = build_report(sess, a, narrative=narrative, runner_fn=narrative_runner, hoan_tokens=a.tokens)
        out["report"] = built["paths"]
        send_daily(sess, built, mailbox)
    run_done(sess, a)
    out["analysis"] = a
    return out


# ============================================================================ cập nhật engine / policy (D5)
def default_selfcheck(*, timeout: float = SELFCHECK_TIMEOUT_S, runner: Callable[..., Any] = subprocess.run
                      ) -> dict[str, Any]:
    """Tự kiểm D5: `scripts/uac_autopilot/selftest.py` (mọi nhóm — offline, gốc giả, client Google giả; không ghi gì
    thật) trong tiến trình con, tối đa `timeout` giây. → {ok, why, summary, seconds}. Quá giờ / không chạy được →
    ok=False. Biến SELFCHECK_ENV chặn tự kiểm lồng."""
    import time as _time
    t0 = _time.monotonic()
    env = dict(os.environ)
    env[SELFCHECK_ENV] = "1"
    argv = [sys.executable or "python", str(SCRIPTS_DIR / "uac_autopilot" / "selftest.py")]

    def secs() -> float:
        return round(_time.monotonic() - t0, 1)
    try:
        cp = runner(argv, cwd=str(CODE_ROOT), capture_output=True, text=True, encoding="utf-8", errors="replace",
                    timeout=timeout, env=env)
    except subprocess.TimeoutExpired:
        return {"ok": False, "why": f"tự kiểm quá {int(timeout // 60)} phút", "summary": "", "seconds": secs()}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "why": f"không chạy được tự kiểm: {type(exc).__name__}: {exc}", "summary": "",
                "seconds": secs()}
    text = str(getattr(cp, "stdout", "") or "")
    summary = next((ln.strip() for ln in reversed(text.splitlines()) if ln.strip().startswith("TỔNG:")), "")
    failed = [ln.split()[0] for ln in text.splitlines() if "TRƯỢT" in ln and ln.strip()][:8]
    ok = int(getattr(cp, "returncode", 1) or 0) == 0
    why = ""
    if not ok:
        why = ("nhóm trượt: " + ", ".join(failed)) if failed else (summary or
                                                                  f"mã thoát {getattr(cp, 'returncode', '?')}")
    return {"ok": ok, "why": why[:400], "summary": summary[:200], "seconds": secs()}


_SNAP_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")


def policy_snapshot(policy: Optional[T.PolicyBundle]) -> dict[str, str]:
    """Ảnh chụp phẳng {đường dẫn chấm: JSON chuẩn} của policy (global + params; bỏ khoá '_') — dòng POLICY_UPDATE mang
    nó để lần đổi SAU so được khoá nào nới / siết."""
    out: dict[str, str] = {}

    def walk(prefix: str, x: Any) -> None:
        if isinstance(x, Mapping):
            for k, v in x.items():
                if not str(k).startswith("_"):
                    walk(f"{prefix}.{k}", v)
        else:
            v = T.canonical_json(x)
            out[prefix] = _SNAP_EMAIL_RE.sub("<email>", v) if "@" in v else v   # sổ không chứa email
    if policy is not None:
        walk("global", policy.global_ or {})
        walk("params", policy.params or {})
    return out


_DIRECTIONAL_RULES = frozenset({"le", "ge", "subset", "superset", "inside", "tier_ge", "mode_ge", "true_only",
                                "false_only"})


def policy_diff(old: Mapping[str, str], new: Mapping[str, str]) -> dict[str, list[str]]:
    """{"nới": [...], "siết": [...], "đổi": [...]} giữa hai ảnh chụp: khoá có luật siết của policy (config.rule_for) xếp
    nới / siết theo chính luật đó (giá trị cũ làm mốc); khoá không có luật / thêm / bớt → "đổi"."""
    out: dict[str, list[str]] = {"nới": [], "siết": [], "đổi": []}

    def short(v: Optional[str]) -> str:
        return "—" if v is None else (v if len(v) <= 40 else v[:37] + "…")
    for k in sorted(set(old) | set(new)):
        a, b = old.get(k), new.get(k)
        if a == b:
            continue
        label = f"{k}: {short(a)} → {short(b)}"
        rule = config.rule_for(k.split(".", 1)[1]) if k.startswith("params.") else None
        if rule in _DIRECTIONAL_RULES and a is not None and b is not None:
            try:
                why = config._check_rule(rule, k, json.loads(a), json.loads(b))
            except Exception:  # noqa: BLE001
                why = "?"
            out["siết" if why is None else "nới"].append(label)
        else:
            out["đổi"].append(label)
    return out


def _recent(mark: Optional[Mapping[str, Any]], now: datetime, hours: float) -> bool:
    ts = _parse_iso((mark or {}).get("ts"))
    return ts is not None and now - ts < timedelta(hours=hours)


def _selfcheck_alert(sess: Session, text: str, mailbox: Optional[T.MailClient]) -> None:
    """P1 vào báo cáo + dòng ALERT (một lần mỗi ngày) + thư cảnh báo (Cc always_cc ở điểm gửi)."""
    sess.alerts.append({"p": "P1", "code": SELFCHECK_ALERT, "text": text})
    day = sess.run.as_of.isoformat()
    if any(ln.get("event") == T.LedgerEvent.ALERT.value and (ln.get("detail") or {}).get("code") == SELFCHECK_ALERT
           and (ln.get("detail") or {}).get("day") == day for ln in sess.lines):
        return
    append_lines(sess, [{"event": T.LedgerEvent.ALERT.value, "actor": "system", "note": text,
                         "detail": {"p": "P1", "code": SELFCHECK_ALERT, "text": text, "day": day}}])
    if mailbox is not None and sess.directory is not None and not sess.mailbox_down:
        try:
            mailbox.send(approvals.build_alert_email(sess.ctx, SELFCHECK_ALERT, text, sess.directory, sess.control,
                                                     now=sess.run.now, p="P1"), thread_id=None)
        except Exception as exc:  # noqa: BLE001 — cảnh báo đã ở sổ + báo cáo
            sess.notes.append(f"Không gửi được thư cảnh báo tự kiểm: {type(exc).__name__}")


def engine_update_stage(sess: Session, selfcheck: Callable[[], Mapping[str, Any]], *,
                        mailbox: Optional[T.MailClient] = None) -> dict[str, Any]:
    """D5 (R6 — pull code mới là chạy ngay, không về SHADOW chờ KICHHOAT). Chỉ máy giữ khoá (can_write):

    - policy_sha khác dòng POLICY_UPDATE cuối (chưa có → ghi mốc đầu) → dòng POLICY_UPDATE {from, to, commit,
      snapshot, nới/siết/đổi} + ghi chú vào thư ngày. KHÔNG chặn gì (khoá kích hoạt chỉ là control + người duyệt).
    - engine_sha = SELFCHECK_OK cuối → sess.engine_selfcheck = True. Khác → dòng ENGINE_UPDATE {from, to, commit} (một
      lần mỗi mã) → tự kiểm (`selfcheck()` — selftest engine trong tiến trình con, ≤ 15 phút) → đạt: SELFCHECK_OK, chạy
      thường; trượt / quá giờ: SELFCHECK_FAIL + P1 (Cc always_cc), sess.engine_selfcheck = False → G04 chỉ cho lệnh giảm
      / phanh / dừng. Đã trượt cho đúng mã này trong SELFCHECK_RETRY_HOURS giờ → không chạy lại (vẫn chỉ giảm)."""
    out: dict[str, Any] = {"engine_sha": "", "policy": None, "selfcheck": None}
    if not sess.can_write:
        return out
    marks = ledger.audit_marks(sess.lines)
    h = sess.hashes
    cur_e, cur_p = h.get("engine_sha", ""), h.get("policy_sha", "")
    commit = sess.worktree[1] or ""
    out["engine_sha"] = cur_e
    # ---- policy
    last_p = marks.get(POLICY_UPDATE_EVENT) or {}
    if (last_p.get("detail") or {}).get("to") != cur_p:
        snap = policy_snapshot(sess.policy)
        prev_snap = (last_p.get("detail") or {}).get("snapshot") or {}
        diff = policy_diff(prev_snap, snap) if prev_snap else {"nới": [], "siết": [], "đổi": []}
        first = not last_p
        det = {"from": (last_p.get("detail") or {}).get("to") or "", "to": cur_p, "commit": commit,
               "snapshot": snap, "first": first, **{k: v[:30] for k, v in diff.items()}}
        append_lines(sess, [{"event": POLICY_UPDATE_EVENT, "actor": "system", "policy_sha": cur_p,
                             "note": ("Mốc policy đầu tiên" if first else "Policy đổi — áp ngay (D5, không cần KICHHOAT)"),
                             "detail": det}])
        if not first:
            parts = [f"{k} {len(v)}" for k, v in diff.items() if v]
            loose = diff["nới"][:5]
            sess.notes.append("Policy UAC đổi (" + (", ".join(parts) or "chỉ đổi mô tả") + ") — áp ngay từ lượt này"
                              + (": NỚI " + "; ".join(loose) if loose else "") + ".")
        out["policy"] = {"from": det["from"], "to": cur_p, **{k: len(v) for k, v in diff.items()}}
    # ---- engine
    last_ok = marks.get(SELFCHECK_OK_EVENT) or {}
    if last_ok and str(last_ok.get("engine_sha") or "") == cur_e:
        sess.engine_selfcheck = True
        out["selfcheck"] = "already_ok"
        return out
    last_upd = marks.get(ENGINE_UPDATE_EVENT) or {}
    if (last_upd.get("detail") or {}).get("to") != cur_e:
        prev = str(last_ok.get("engine_sha") or (sess.ledger.activation or {}).get("engine_sha") or "")
        append_lines(sess, [{"event": ENGINE_UPDATE_EVENT, "actor": "system", "engine_sha": cur_e,
                             "note": "Mã engine đổi — tự kiểm trước khi ghi tăng (D5)",
                             "detail": {"from": prev, "to": cur_e, "commit": commit}}])
    last_fail = marks.get(SELFCHECK_FAIL_EVENT) or {}
    if str(last_fail.get("engine_sha") or "") == cur_e and _recent(last_fail, sess.run.now, SELFCHECK_RETRY_HOURS):
        sess.engine_selfcheck = False
        why = str((last_fail.get("detail") or {}).get("why") or "")
        text = (f"Mã engine UAC mới ({cur_e[:12]}) tự kiểm CHƯA ĐẠT ({why or 'xem sổ'}) — lượt này chỉ giảm / phanh / "
                f"dừng; tự kiểm lại sau {SELFCHECK_RETRY_HOURS} giờ hoặc khi có mã mới.")
        sess.alerts.append({"p": "P1", "code": SELFCHECK_ALERT, "text": text})
        out["selfcheck"] = "failed_recently"
        return out
    res = dict(selfcheck() or {})
    ok = bool(res.get("ok"))
    det = {"engine_sha": cur_e, "commit": commit, "seconds": res.get("seconds"), "summary": res.get("summary") or "",
           "why": res.get("why") or ""}
    if ok:
        append_lines(sess, [{"event": SELFCHECK_OK_EVENT, "actor": "system", "engine_sha": cur_e,
                             "note": "Tự kiểm mã engine mới đạt", "detail": det}])
        sess.engine_selfcheck = True
        sess.notes.append(f"Mã engine UAC mới ({cur_e[:12]}) đã tự kiểm đạt ({det['summary'] or 'selftest xanh'}) — "
                          "chạy bình thường.")
        out["selfcheck"] = "ok"
        return out
    append_lines(sess, [{"event": SELFCHECK_FAIL_EVENT, "actor": "system", "engine_sha": cur_e,
                         "note": "Tự kiểm mã engine mới KHÔNG đạt — chỉ giảm / phanh / dừng", "detail": det}])
    sess.engine_selfcheck = False
    _selfcheck_alert(sess, f"Mã engine UAC mới ({cur_e[:12]}) tự kiểm KHÔNG ĐẠT ({det['why'] or 'không rõ'}) — "
                           f"{sess.code} chỉ chạy lệnh giảm / phanh / dừng tới khi tự kiểm đạt. Kiểm bản code vừa pull "
                           f"({_CORE_RUNNER.py_cmd()} scripts/uac_autopilot/selftest.py).", mailbox)
    out["selfcheck"] = "failed"
    return out


# ============================================================================ hoàn + dừng (dòng lệnh)
def rollback_cli(sess: Session, *, action_id: Optional[str] = None, since: Optional[datetime] = None,
                 by: str = "") -> list[T.Action]:
    """Dựng lệnh hoàn (con, parent_id = cha) cho action đã áp — đi qua classify + guard như mọi đề xuất; lệnh hoàn
    làm tăng chi phải qua G15/G19 và chờ duyệt. Không ghi Google trong lệnh này (lượt poll/execute chạy)."""
    targets = []
    for aid, act in sorted(sess.ledger.actions.items()):
        if act.state not in T.APPLIED_STATES or act.rolled_back_by or act.proposal.field is None:
            continue
        if action_id and aid != action_id:
            continue
        if since and (_parse_iso(act.executed_at) or datetime.min.replace(tzinfo=timezone.utc)) < since:
            continue
        targets.append(act)
    a = analyze(sess)
    gctx = gctx_for(sess, a)
    taken: list[str] = []
    acts = []
    for parent in targets:
        prop = watch.rollback_proposal(parent, rule_id=T.RuleId.WATCH_ROLLBACK,
                                       evidence={"by_cli": by or "?", "parent": parent.action_id})
        prop.source = "manual_order"
        aid = ledger.next_action_id(sess.code, sess.run.as_of, sess.ledger, taken=taken)
        taken.append(aid)
        acts.append(make_action(sess, a, prop, aid, gctx))
    a_cli = dataclasses.replace(a, actions=acts, watch_results=[])
    record_plan(sess, a_cli)
    return a_cli.actions


def kill_cli(sess: Session, reason: str, by: str = "cli") -> bool:
    if not sess.can_write:
        return False
    append_lines(sess, [{"event": T.LedgerEvent.KILL.value, "actor": f"human:{by}" if by != "cli" else "system",
                         "note": reason or "Dừng từ dòng lệnh",
                         "detail": {"scope": sess.code, "by": by, "source": "cli", "reason": reason or "cli"}}])
    return True


# ============================================================================ lệnh tay: mã xác nhận 6 số
MANUAL_FIELDS = ("target_cpa", "daily_budget", "status")


def _manual_account(sess: Session, account: Optional[str]) -> str:
    """Tài khoản của lệnh tay — phân giải ĐÚNG như writer (product_spec của writer): có --account thì phải thuộc
    sản phẩm; không có thì sản phẩm phải có đúng một tài khoản."""
    import registry
    import google_ads_update as gau
    try:
        spec = gau.product_spec(sess.code, registry._load("projects.json").get("projects") or {})
    except gau.Refused as exc:
        raise T.ConfigError(str(exc)) from exc
    if account:
        acc = gau._acct(account)
        if acc not in spec["accounts"]:
            raise T.ConfigError(f"Tài khoản {acc} không thuộc sản phẩm {sess.code}.")
        return acc
    if len(spec["accounts"]) != 1:
        raise T.ConfigError(f"Sản phẩm {sess.code} có nhiều tài khoản — truyền --account.")
    return spec["accounts"][0]


def _manual_value(f: T.Field, raw: Any, what: str, *, allow_zero: bool) -> Any:
    if f is T.Field.STATUS:
        v = str(raw or "").strip().upper()
        if v not in ("ENABLED", "PAUSED"):
            raise T.ConfigError(f"{what} của trạng thái chỉ nhận ENABLED / PAUSED.")
        return v
    try:
        v = float(str(raw).replace(",", ""))
    except (TypeError, ValueError) as exc:
        raise T.ConfigError(f"{what} phải là số (đơn vị tiền tài khoản).") from exc
    if v != v or v in (float("inf"), float("-inf")) or v < 0 or (v == 0 and not allow_zero):
        raise T.ConfigError(f"{what} phải là số hữu hạn {'≥' if allow_zero else '>'} 0.")
    return v


def manual_confirm(sess: Session, *, campaign_id: str, field: str, after: Any, expect_before: Any, by: str,
                   account: Optional[str] = None, reason: str = "",
                   mailbox: Optional[T.MailClient] = None) -> dict[str, Any]:
    """Phát mã 6 số cho MỘT lệnh tay của người `by`: dựng WriteRequest bằng approvals.manual_write_request (cùng một
    cách với writer), mã = approvals.issue_manual_confirm (khoá approval), gửi CHỈ tới email của chính người đó qua
    hộp thư bot, ghi một dòng MANUAL_ORDER (handle, camp, trường, trước → sau — không mã, không email). Không bao giờ
    trả/in mã. Người đó tự chạy writer (lệnh tay, --manual-order <handle> + mã) trong 30 phút. Thư mang mã gửi
    `private` (không Cc); người approval_people.always_cc nhận một thư báo riêng KHÔNG có mã."""
    if not sess.run.is_runner:
        raise T.NotRunnerError(f"Chỉ máy GIỮ KHOÁ (GG, {sess.code}) phát mã xác nhận lệnh tay (khoá xác nhận + hộp thư "
                               f"của máy) — máy này: {claim_reason(sess.claim_hold)}.")
    if not sess.can_write:
        raise T.ConfigError("Máy giữ khoá thiếu khoá sổ hoặc đang chạy thử — không phát mã.")
    key = sess.keys.get("approval")
    if not key:
        raise T.ConfigError("Máy giữ khoá thiếu khoá xác nhận (approval) — chạy `install --yes`; không phát mã.")
    if sess.directory is None:
        raise T.ConfigError("Máy chưa có danh bạ người duyệt (.secrets/uac-autopilot/approvers.json) — không biết gửi "
                            "mã tới đâu.")
    handle = str(by or "").strip()
    if not T.HANDLE_RE.match(handle):
        raise T.ConfigError("--by phải là handle của người ra lệnh.")
    entry = (sess.directory.approvers or {}).get(handle)
    if entry is None or not ({sess.code, "ALL"} & {str(p).upper() for p in entry.products or []}):
        raise T.ConfigError(f"'{handle}' không có trong danh bạ người duyệt của {sess.code} — không phát mã.")
    if field not in MANUAL_FIELDS:
        raise T.ConfigError(f"--field chỉ nhận {' | '.join(MANUAL_FIELDS)}.")
    f = T.Field(field)
    cid = str(campaign_id or "").strip()
    if not cid.isdigit() or not cid.isascii():
        raise T.ConfigError("--campaign-id phải là dãy chữ số.")
    acc = _manual_account(sess, account)
    req = approvals.manual_write_request(product=sess.code, customer_id=acc, campaign_id=cid, field=f,
                                         after=_manual_value(f, after, "--after", allow_zero=False),
                                         expect_before=_manual_value(f, expect_before, "--expect-before",
                                                                     allow_zero=True),
                                         handle=handle)
    # Cùng điều kiện control mà writer kiểm lại lúc ghi: camp trong danh sách được quản, đòn bẩy được phép,
    # tCPA phải có KPI tháng (trần 1,2 × KPI do writer chặn).
    terms = config.control_write_terms(sess.control, customer_id=acc, campaign_id=cid, field=f,
                                       month=config.control_month(sess.control, sess.run.now))
    if not terms["ok"]:
        raise T.ConfigError(f"Không phát mã: {terms['why']}.")
    box = mailbox if mailbox is not None else mailbox_for(sess)
    if box is None:
        raise T.ConfigError("Chưa có hộp thư hiệu lực (machine.json `mailbox` hoặc `uac_autopilot_mailbox`) — không "
                            "gửi được mã.")
    expires =sess.run.now + timedelta(minutes=approvals.MANUAL_CONFIRM_MINUTES)
    nonce = approvals.new_manual_nonce()
    # Ghi dòng phát mã TRƯỚC khi gửi thư: ghi sổ lỗi → không có thư nào mang mã. Writer chỉ nhận mã khớp đúng một
    # dòng confirm_issued (phút phát + nonce) trên sổ đã qua kiểm HMAC.
    written = append_lines(sess, [{"event": T.LedgerEvent.MANUAL_ORDER.value, "actor": f"human:{handle}",
                                   "customer_id": acc, "campaign_id": cid, "field": f.value,
                                   "before": req.expect_before, "after": req.after,
                                   "currency": sess.control.currency or None,
                                   "note": reason or "Phát mã xác nhận lệnh tay",
                                   "detail": {"stage": "confirm_issued", "handle": handle, "reason": reason,
                                              "expires_at": _iso(expires),
                                              "issued_minute": approvals.manual_issue_minute(sess.run.now),
                                              "nonce": nonce}}])
    if not written:
        raise T.LedgerError("Không ghi được dòng phát mã lên sổ máy — không gửi mã.")
    code6 = approvals.issue_manual_confirm(handle, req, key, now=sess.run.now, nonce=nonce)
    shown = dataclasses.replace(req, currency=str(sess.control.currency or ""))
    msg = approvals.build_manual_confirm_email(sess.ctx, handle, shown, code6, sess.directory)
    # mã chỉ tới CHÍNH người ra lệnh: private = không Cc approval_people.always_cc (Cc mã = người khác ra lệnh dưới tên
    # người này được); người always_cc nhận thư báo RIÊNG không có mã
    box.send(msg, thread_id=None, private=True)
    out: dict[str, Any] = {"sent_to": handle, "product": sess.code, "account": acc, "campaign_id": cid,
                           "field": f.value, "before": req.expect_before, "after": req.after,
                           "expires_at": _iso(expires), "notified": []}
    notify = [h for h in config.approval_people(sess.policy)["always_cc"] if h != handle]
    notice = approvals.build_manual_confirm_notice(sess.ctx, handle, shown, sess.directory, notify) if notify else None
    if notice is not None:
        try:
            box.send(notice, thread_id=None)
            out["notified"] = notify
        except Exception as exc:  # noqa: BLE001 — mã đã đi; thư báo lỗi không rút lại được mã → nói rõ
            out["notice_error"] = f"{type(exc).__name__}: {approvals._scrub(str(exc))[:200]}"
    return out


# ============================================================================ bản xuất sổ đã làm sạch (hằng tuần)
def _export_months(month: Optional[str], now: datetime) -> list[str]:
    if month:
        if not T.MONTH_RE.match(month):
            raise T.ConfigError("--month phải dạng YYYY-MM.")
        return [month]
    cur = now.astimezone(timezone.utc).date().replace(day=1)
    prev = (cur - timedelta(days=1)).replace(day=1)
    return [f"{prev:%Y-%m}", f"{cur:%Y-%m}"]


def export_ledger(sess: Session, *, month: Optional[str] = None) -> list[str]:
    """ledger.export_sanitized cho tháng chỉ định (mặc định tháng trước + tháng này) — chỉ máy giữ khoá (khoá sổ)."""
    if not sess.run.is_runner:
        raise T.NotRunnerError(f"Chỉ máy GIỮ KHOÁ (GG, {sess.code}) xuất sổ (cần khoá sổ để kiểm chuỗi trước khi xuất) "
                               f"— máy này: {claim_reason(sess.claim_hold)}.")
    if not sess.keys.get("ledger"):
        raise T.ConfigError("Máy giữ khoá thiếu khoá sổ — không xuất.")
    return [str(ledger.export_sanitized(sess.code, m, key=sess.keys["ledger"]))
            for m in _export_months(month, sess.run.now)]


# ============================================================================ preflight + trạng thái
def preflight(sess: Session, *, token_probes: Optional[Sequence[token_health.Probe]] = None,
              mailbox: Optional[Any] = None) -> list[str]:
    """Lý do KHÔNG ghi được hôm nay (rỗng = sẵn sàng). Không bao giờ ném — chỉ liệt kê. `token_probes`: kiểm chìa
    Google Ads (một truy vấn đọc/tài khoản) — CLI truyền đầu dò thật. `mailbox` (máy giữ khoá, CLI truyền hộp thư thật):
    đọc địa chỉ thật của hộp thư để kiểm. Cảnh báo KHÔNG chặn (always_cc thiếu email P1, token người duyệt trên máy P2,
    hộp gửi trùng người duyệt P2, hai hộp thư — thông tin) ở preflight_warnings."""
    probs = []
    if token_probes is not None:
        try:
            res = token_health.check(_accounts(sess), token_probes)
            _p, text = token_health.alert_text(res, sess.code)
            if text:
                probs.append(text + " (" + "; ".join(f"{r.get('account')}: {r.get('status')} {r.get('why') or ''}".strip()
                                                     for r in res if r.get("status") != token_health.OK) + ")")
        except Exception as exc:  # noqa: BLE001
            probs.append(f"Không kiểm được kết nối Google Ads: {type(exc).__name__}: {exc}")
    if not sess.run.is_runner:
        probs.append(f"Máy này không giữ khoá (GG, {sess.code}) trong sổ khoá chung — chỉ chế độ báo cáo"
                     + (f": {claim_reason(sess.claim_hold)}" if sess.claim_hold is not None else "")
                     + f". Muốn chạy sản phẩm trên máy này: `run.py --product {sess.code} install --yes`.")
    if sess.run.is_runner and not sess.keys.get("ledger"):
        probs.append("Máy giữ khoá thiếu khoá sổ — chạy `install --yes` để tạo khoá.")
    if sess.directory is None:
        probs.append("Chưa có danh bạ người duyệt (config/autopilot_people.json lẫn .secrets/uac-autopilot/"
                     "approvers.json của máy đều trống / không đọc được).")
    if not sess.ledger.chain_ok:
        probs.append("Chuỗi băm của sổ hỏng — sản phẩm DỪNG tới khi đối soát.")
    if sess.kill.active:
        probs.append(f"Sản phẩm đang DỪNG: {sess.kill.reason or sess.kill.source}.")
    if sess.activation.status is not T.ActivationStatus.ACTIVE:
        probs.append(f"Kích hoạt: {sess.activation.status.value}"
                     + (f" (lệch {', '.join(sess.activation.mismatched)})" if sess.activation.mismatched else "")
                     + " — chỉ SHADOW; máy giữ khoá tự gửi thư đề nghị KICHHOAT tới người T3.")
        try:
            _need, why = activation_readiness(sess, full=True)
            probs.extend("Đề nghị KICHHOAT chưa gửi được: " + w for w in why)
        except Exception as exc:  # noqa: BLE001 — preflight không bao giờ ném
            probs.append(f"Không kiểm được điều kiện đề nghị KICHHOAT: {type(exc).__name__}: {exc}")
    if sess.run.is_runner:
        clean, _commit = sess.worktree
        if clean is not True:
            files = list(sess.worktree_dirty or [])
            probs.append(("File đường ghi đang sửa dở / chưa commit: " + ", ".join(files[:8])
                          + (f" (+{len(files) - 8} file)" if len(files) > 8 else "")
                          if files else "Không đọc được trạng thái git của worktree")
                         + " — lượt này chỉ cho lệnh giảm / phanh / dừng (G05).")
    cap = sess.write_capability
    if cap and cap not in ("WRITE_OK", "NOT_HOLDER"):
        probs.append(f"Năng lực ghi {cap}: {sess.write_capability_why} — chỉ báo cáo.")
    if not sess.ctx.mailbox_account:
        probs.append("Chưa có hộp thư hiệu lực (`install --yes --mailbox <nhãn>` ghi vào machine.json, hoặc "
                     "`uac_autopilot_mailbox` trong config/projects.json) — không gửi/đọc được thư duyệt.")
    try:
        # người duyệt toàn cục / người luôn Cc (config/autopilot_core.json approval_people) phải có trong danh bạ máy
        people = config.approval_people(sess.policy)
        probs.extend(approvals.preflight_people(sess.directory, people, sess.code))
        # handle của control (approver_tiers + recipients) gõ sai / chưa có trong danh bạ → thư rơi / duyệt vô hiệu im lặng
        probs.extend(approvals.preflight_control_people(sess.directory, sess.control, sess.code,
                                                        skip=people.get("super_approvers") or []))
        own = None
        if mailbox is not None:
            try:
                own = _mailbox_addr(sess, mailbox)
            except T.MailboxError as exc:
                probs.append(f"Không đọc được địa chỉ hộp thư bot ({exc}) — không kiểm được hộp thư bot có phải của "
                             "người duyệt không.")
        probs.extend(approvals.preflight_bot_mailbox(sess.directory, label=sess.ctx.mailbox_account, address=own))
        if mailbox is not None:
            probs.extend(imap_auth_problems(sess, mailbox)[0])
    except Exception as exc:  # noqa: BLE001 — preflight không bao giờ ném
        probs.append(f"Không kiểm được người duyệt / hộp thư bot: {type(exc).__name__}: {exc}")
    return probs


def preflight_warnings(sess: Session, *, mailbox: Optional[Any] = None) -> list[str]:
    """Cảnh báo KHÔNG chặn ghi (D6): [P1] người always_cc chưa có email (thư vẫn gửi, chưa Cc được) · [P2] token Gmail /
    file chìa trên máy có thể của người duyệt · [P2] hộp gửi của máy trùng email một người duyệt · thông tin hai hộp
    thư (UAC/ASA đọc hai hộp khác nhau) · bộ hiểu câu trả lời tự nhiên. Không bao giờ ném."""
    out: list[str] = [f"[{_PEOPLE.MISSING_CC_SEVERITY}] {x}" for x in missing_cc_problems(sess)]
    probs = schedule_health_problems()
    if probs:
        label = schedule_label()
        out.extend(f"[{p['severity']}] {label}: {p['text']}" for p in probs)
    try:
        if sess.directory is not None and sess.run.is_runner:
            out.extend(approvals.preflight_self_approval(sess.directory))
            own = None
            if mailbox is not None:
                try:
                    own = _mailbox_addr(sess, mailbox)
                except T.MailboxError:
                    own = None
            out.extend(approvals.bot_mailbox_warnings(sess.directory, label=sess.ctx.mailbox_account, address=own))
            if mailbox is not None:
                out.extend(f"[P2] {x}" for x in imap_auth_problems(sess, mailbox)[1])
    except Exception as exc:  # noqa: BLE001
        out.append(f"Không kiểm được token trên máy: {type(exc).__name__}: {exc}")
    if sess.mailbox_conflict:
        out.append(sess.mailbox_conflict)
    out.extend(preflight_nl(sess))
    return out


def _claim_summary(sess: Session) -> dict[str, Any]:
    hold = sess.claim_hold
    c = getattr(hold, "claim", None) if hold is not None else None
    c = c if isinstance(c, Mapping) else {}
    holder = c.get("holder") if isinstance(c.get("holder"), Mapping) else {}
    return {"holder": bool(sess.run.is_runner), "reason": claim_reason(hold) if hold is not None else "",
            "offline": bool(getattr(hold, "offline", False)), "lease_until": c.get("lease_until"),
            "held_by": "/".join(str(holder.get(k) or "?") for k in ("host", "user")) if holder else "",
            "held_by_handle": str(holder.get("handle") or "") if holder else ""}


def status_dict(sess: Session) -> dict[str, Any]:
    acts: dict[str, int] = {}
    for x in sess.ledger.actions.values():
        acts[x.state.value] = acts.get(x.state.value, 0) + 1
    try:
        mb = config.mailbox_info(sess.code)
        mailbox = {"label": mb.get("label") or "", "source": mb.get("source") or "", "address": mb.get("address") or ""}
    except Exception:  # noqa: BLE001
        mailbox = {"label": sess.ctx.mailbox_account or "", "source": "", "address": ""}
    return {"product": sess.code, "as_of": sess.run.as_of.isoformat(), "runner": sess.run.is_runner,
            "claim": _claim_summary(sess), "write_capability": sess.write_capability or None,
            "mailbox": mailbox, "engine_selfcheck": sess.engine_selfcheck,
            "dry_run": sess.run.dry_run, "mode_control": T.Mode.parse(sess.control.mode).value,
            "mode_effective": sess.mode.value, "activation": sess.activation.status.value,
            "mismatched": list(sess.activation.mismatched), "kill": dataclasses.asdict(sess.kill),
            "ledger_lines": len(sess.lines), "chain_ok": sess.ledger.chain_ok, "actions": acts,
            "cells": sorted(sess.control.cells), "campaigns": sorted(sess.control.campaigns),
            "account_tz": sess.account_tz, "notes": sess.notes}


# ============================================================================ phát lại
def replay_totals(res: Mapping[str, Any]) -> dict[str, Any]:
    """Tổng của một lượt phát lại: đề xuất theo lớp, CẤM, số ngày cổng toàn vẹn đạt (ngày `partial` — ảnh chụp dựng
    ngược thiếu camp — không tính là đạt, đếm riêng ở `partial_days`) + phép trượt hay gặp, bước người/công cụ đã tiêm
    theo lớp và số bước writer từ chối theo trần cứng."""
    tot: dict[str, int] = {}
    steps: dict[str, int] = {}
    refused: dict[str, int] = {}
    failed: dict[str, int] = {}
    passed = errors = partial = elig_unknown = 0
    for d in res.get("days") or []:
        if d.get("error"):
            errors += 1
            continue
        partial += 1 if d.get("partial") else 0
        elig_unknown += len(d.get("eligibility_unknown_proposals") or [])
        passed += 1 if d.get("integrity") and not d.get("partial") else 0
        for k, v in (d.get("classes") or {}).items():
            tot[k] = tot.get(k, 0) + v
        for c in d.get("integrity_failed") or []:
            failed[c] = failed.get(c, 0) + 1
        for s in d.get("human_steps") or []:
            steps[s.get("class")] = steps.get(s.get("class"), 0) + 1
            if s.get("writer_refusal"):
                refused[s["writer_refusal"]] = refused.get(s["writer_refusal"], 0) + 1
    return {"days": len(res.get("days") or []), "errors": errors, "integrity_passed_days": passed,
            "partial_days": partial, "eligibility_unknown_proposals": elig_unknown,
            "integrity_failed_checks": failed, "classes": tot,
            "forbidden": sum(len(d.get("forbidden") or []) for d in res.get("days") or []),
            "human_steps": sum(steps.values()), "human_steps_by_class": steps, "writer_refusals": refused}


def writer_caps_refusal(field_: str, before: Any, after: Any, *, kpi: Optional[float], currency: str,
                        app_id: str) -> Optional[str]:
    """Bước đổi có lọt TRẦN CỨNG của writer không — gọi đúng `google_ads_update.check_guards` (hàm thuần, KHÔNG ghi,
    không mạng) trên trạng thái giả lập của camp (chiến lược tCPA, mục tiêu install, ngân sách riêng). Trả mã từ chối
    của writer (STEP_CAP, TCPA_OVER_KPI_CAP, MAGNITUDE…) hoặc None khi trần cứng không chặn."""
    import google_ads_update as gau
    f = str(field_)
    if f == "status":
        return None
    b, a_ = (float(x) if x not in (None, "") else None for x in (before, after))
    if not b or not a_:
        return "CURRENT_UNKNOWN"
    cur = {"currency": currency, "app_id": app_id, "status": "ENABLED", "bidding": "TARGET_CPA", "portfolio": "",
           "goal": gau.INSTALL_GOAL, "tcpa_micros": gau.to_target("target_cpa", b if f == "target_cpa" else 1.0),
           "budget_micros": gau.to_target("daily_budget", b if f == "daily_budget" else 1.0),
           "budget_resource": "replay", "budget_explicitly_shared": False, "budget_reference_count": 1}
    try:
        gau.check_guards(cur, {"code": "REPLAY", "app_ids": {app_id}}, f, gau.to_target(f, a_),
                         kpi_micros=gau.to_target("target_cpa", kpi) if (kpi and f == "target_cpa") else None)
    except gau.Refused as exc:
        return str(getattr(exc, "code", None) or "REFUSED")
    return None


def classify_human_step(sess: Session, a: Analysis, step: Mapping[str, Any]) -> dict[str, Any]:
    """Một bước người/công cụ sửa trong ngày (lịch sử thay đổi) → phân lớp NHƯ THỂ máy đề xuất đúng bước đó qua đường
    lệnh tay (MANUAL_ORDER) + trần cứng của writer. Đây là phép thử "máy có để lọt bước này không" của replay."""
    cid = str(step["campaign_id"])
    f = T.Field(step["field"])
    mc = sess.control.campaigns.get(cid)
    m = a.metrics.get(cid)
    app = (mc.app_id if mc else "") or (a.bundle and next((d.app_id for d in a.bundle.days if d.campaign_id == cid),
                                                          "")) or ""
    cust = (mc.customer_id if mc else "") or str(step.get("account") or "")
    before, after = step.get("before"), step.get("after")
    if before is None and m is not None:
        before = {T.Field.TARGET_CPA: m.tcpa, T.Field.DAILY_BUDGET: m.budget}.get(f)
    direction = T.direction_of(f.value, before, after)
    step_pct = None
    try:
        if f is not T.Field.STATUS and before:
            step_pct = round((float(after) / float(before) - 1.0) * 100.0, 2)
    except (TypeError, ValueError):
        step_pct = None
    p = T.Proposal(product=sess.code, customer_id=cust, campaign_id=cid, app_id=app, cell=mc.cell if mc else None,
                   rule_id=T.RuleId.MANUAL_ORDER, field=f, before=before, after=after, step_pct=step_pct,
                   direction=direction, currency=sess.control.currency, evidence={"replay_step": True},
                   expectation=None, rollback_condition=None, review_date=None,
                   is_increase=direction is T.Direction.UP, source="manual_order")
    try:
        cls = classify.classify(p, ctx=sess.ctx, control=sess.control, policy=sess.policy, cells=a.cells,
                                quality=a.quality, ledger=sess.ledger, as_of=sess.run.as_of, integrity=a.integrity)
        klass, why = cls.action_class.value, list(cls.reasons)
    except T.UacError as exc:
        klass, why = T.ActionClass.FORBIDDEN.value, [f"Không phân lớp được: {exc}"]
    cellm = a.cells.get(p.cell) if p.cell else None
    kpi = cellm.kpi_cpi if cellm is not None and cellm.valid else None
    try:
        refusal = writer_caps_refusal(f.value, before, after, kpi=kpi, currency=sess.control.currency or "",
                                      app_id=app or "replay")
    except Exception as exc:  # noqa: BLE001
        refusal = f"ERROR {type(exc).__name__}"
    return {"campaign_id": cid, "field": f.value, "before": before, "after": after, "step_pct": step_pct,
            "source": step.get("source"), "ts": step["ts"].isoformat() if hasattr(step.get("ts"), "isoformat") else
            str(step.get("ts")), "user_hash": str(step.get("user_hash") or "")[:12], "class": klass,
            "reasons": why[:4], "writer_refusal": refusal, "managed": mc is not None}


def replay(code: str, start: date, end: date, *, out_dir: Optional[Path] = None) -> dict[str, Any]:
    """Chạy lại engine TẤT ĐỊNH trên dữ liệu đã có cho từng ngày [start, end] ở chế độ báo cáo (không ghi sổ, không
    thư, không Google). Ảnh chụp cài đặt của từng ngày dựng NGƯỢC từ ảnh chụp thật gần nhất sau đó + lịch sử thay đổi
    (bản xuất giao diện đã parse ∪ change_event API) để cổng toàn vẹn chấm được ngày cũ; bước người/công cụ sửa trong
    ngày được tiêm vào và phân lớp như lệnh máy (phải ra CẤM khi vượt trần cứng). Đếm đề xuất theo lớp + CẤM; cùng
    đầu vào → cùng kết quả (dao động giữa hai lần = 0)."""
    days, d = [], start
    while d <= end:
        days.append(d)
        d += timedelta(days=1)
    summary: dict[str, Any] = {"product": code, "start": start.isoformat(), "end": end.isoformat(), "days": []}
    for day in days:
        now = datetime(day.year, day.month, day.day, 3, 0, tzinfo=timezone.utc)
        sess = open_session(code, slot=T.RunSlot.REPLAY, now=now, report_only=True, is_runner=False)
        sess.run = dataclasses.replace(sess.run, as_of=day)
        # Không nhìn trước: sổ dùng cho ngày phát lại chỉ gồm dòng TRƯỚC 00:00 của ngày đó; trạng thái sổ (cooldown,
        # HUMAN_OWNED…) không dựng lại được theo mốc → dùng trạng thái rỗng thay vì trạng thái hôm nay.
        tz_day = facts._tz(sess.account_tz) if sess.account_tz else timezone.utc
        cutoff = datetime.combine(day, datetime.min.time(), tzinfo=tz_day)
        if sess.lines:
            sess.lines = list(facts._ledger_before(sess.lines, cutoff) or [])
            sess.ledger = T.LedgerState(product=code)
        try:
            a = analyze(sess, replay_=True)
        except Exception as exc:  # noqa: BLE001
            summary["days"].append({"day": day.isoformat(), "error": f"{type(exc).__name__}: {exc}"})
            continue
        by_cls: dict[str, int] = {}
        for x in a.actions:
            k = x.classification.action_class.value
            by_cls[k] = by_cls.get(k, 0) + 1
        rp = getattr(a.bundle, "_replay", None) or {}
        steps = []
        for s in rp.get("steps_today") or []:
            try:
                steps.append(classify_human_step(sess, a, s))
            except Exception as exc:  # noqa: BLE001
                steps.append({"campaign_id": s.get("campaign_id"), "field": s.get("field"),
                              "class": T.ActionClass.FORBIDDEN.value, "reasons": [f"{type(exc).__name__}: {exc}"],
                              "writer_refusal": "ERROR"})
        failed = [c.check.value for c in (a.integrity.checks if a.integrity else []) if not c.ok]
        # Đề xuất của máy trên camp không rõ learning/eligibility (cột Google tính không dựng ngược được) → guard
        # learning/G11 KHÔNG chấm được cho đề xuất đó: ghi riêng (không gộp vào "partial" vì gần như mọi camp dựng
        # ngược đều thế — gộp vào sẽ làm mọi ngày partial và mất tín hiệu của partial thật).
        elig_unknown = {str(c) for c in (rp.get("eligibility_unknown") or [])}
        elig_hit = sorted({str(x.proposal.campaign_id) for x in a.actions
                           if x.proposal.field is not None and str(x.proposal.campaign_id) in elig_unknown})
        summary["days"].append({"day": day.isoformat(), "classes": by_cls,
                                "forbidden": [x.proposal.rule_id.value for x in a.actions
                                              if x.classification.action_class is T.ActionClass.FORBIDDEN],
                                "integrity": None if a.integrity is None else a.integrity.passed,
                                "integrity_failed": failed,
                                "rebuilt_campaigns": rp.get("rebuilt_campaigns"),
                                # ảnh chụp dựng ngược THIẾU (camp đã gỡ không có cài đặt / không rõ ngày tạo) → ngày
                                # này chỉ đọc được một phần: không tính là "cổng đạt" trong tổng
                                "partial": bool(rp.get("partial")), "partial_why": list(rp.get("partial_why") or []),
                                "eligibility_unknown_proposals": elig_hit,
                                "unknown_settings": list(rp.get("unknown_settings") or []),
                                "dropped_not_created": list(rp.get("dropped_not_created") or []),
                                "human_steps": steps,
                                "proposals": [{"campaign_id": x.proposal.campaign_id, "rule": x.proposal.rule_id.value,
                                               "field": x.proposal.field.value if x.proposal.field else None,
                                               "after": x.proposal.after, "class": x.classification.action_class.value}
                                              for x in a.actions]})
    if out_dir is not None:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / f"{code}_uac-autopilot_replay_{start:%Y%m%d}_{end:%Y%m%d}.json").write_text(
            json.dumps(T.to_jsonable(summary), ensure_ascii=False, indent=1), encoding="utf-8")
    return summary


# ============================================================================ cài lịch chạy
def _times(job: Mapping[str, Any]) -> list[str]:
    if "times" in job:
        return list(job["times"])
    h0, m0 = (int(x) for x in job["from"].split(":"))
    h1, m1 = (int(x) for x in job["to"].split(":"))
    out, t = [], h0 * 60 + m0
    while t <= h1 * 60 + m1:
        out.append(f"{t // 60:02d}:{t % 60:02d}")
        t += int(job["every_minutes"])
    return out


def _claims_mod() -> Any:
    from autopilot_core import claims as _CL   # noqa: WPS433 — git CLI, import lười
    return _CL


def _taskreg() -> Any:
    from autopilot_core import taskreg as _TR   # noqa: WPS433
    return _TR


def install_plan(code: str, policy: T.PolicyBundle, *, python: Optional[str] = None,
                 root: Optional[Path] = None, workdir: Optional[Path] = None,
                 platform: Optional[str] = None) -> dict[str, Any]:
    """Kế hoạch lịch (D8) của (GG, MÃ): autopilot_core.taskreg.plan — lịch cho NGƯỜI DÙNG HIỆN TẠI: Windows = task
    Task Scheduler (Interactive, RunLevel Limited, không mật khẩu, không admin; StartWhenAvailable, IgnoreNew, 2 giờ, chạy
    cả khi dùng pin); macOS = LaunchAgent launchd (không sudo; launch.py chống chạy chồng + trần 2 giờ), tên task giữ như
    cũ; giờ QUALITY theo global.quality.weekly_run của policy trên đĩa (cùng nguồn autoupdate dùng — dấu vân tay lịch
    khớp nhau). `root` = gốc repo (installed.json, policy), `workdir` = thư mục task chạy (machine.json → worktree, mặc
    định chính gốc repo). `clash` ≠ [] → lịch trùng phút với engine khác: không cài."""
    from autopilot_core import machine as _MC   # noqa: WPS433
    tr = _taskreg()
    py = python or sys.executable or "python"
    root = Path(root) if root is not None else Path(config._claims_root())
    wd = Path(workdir) if workdir is not None else _MC.effective_worktree(root)
    specs = tr.plan(root, _CORE_NETWORK, code, python=py, workdir=wd)
    return {"specs": specs, "tasks": [x.name for x in specs], "jobs": [x.job for x in specs],
            "powershell": [tr.register_script([x]) for x in specs], "crontab": tr.crontab_lines(specs),
            "describe": tr.describe(specs), "fingerprint": tr.fingerprint(specs, platform=platform),
            "scheduler": tr.scheduler_name(platform),
            "clash": tr.collisions(root, _CORE_NETWORK, code), "root": str(root), "workdir": str(wd), "python": py,
            "schedule_tz": str((policy.global_ or {}).get("schedule_tz") or ""),
            "schedule": [{"name": x.job, "times": list(x.times), "weekday": x.weekday or "daily"} for x in specs]}


def loop_registration(code: str, *, write: bool, is_runner: bool) -> str:
    """Kiểm/ghi context loop `autopilot--google-ads--all` trong `_registry.json` (file ĐÃ THEO DÕI) của sản phẩm.
    Máy giữ khoá sản phẩm KHÔNG ghi file này — chỉ kiểm (thư mục chạy lịch nên chỉ pull `main`, không mang sửa đổi
    của người). Ghi chỉ ở máy không giữ khoá, bằng `install --register-loop`, rồi commit. Lưu ý: máy giữ khoá (GG, LOOP)
    VẪN ghi trạng thái loop đang theo dõi (knowledge-base/insights/loops/autopilot--google-ads--all/) — người vận hành
    máy đó commit (docs/uac-autopilot.md §2.17 "File máy ghi trong repo")."""
    if str(SCRIPTS_DIR / "loops") not in sys.path:
        sys.path.insert(0, str(SCRIPTS_DIR / "loops"))
    import adapter_uac_autopilot as aua
    if write and is_runner:
        raise T.ConfigError("Máy giữ khoá sản phẩm không ghi _registry.json (file đã theo dõi) — đăng ký loop từ máy "
                            "dev bằng `install --register-loop` rồi commit.")
    r = aua.register_context(code, write=write)
    if write:
        return (f"đã ghi {r['path']} — commit file này" if r["changed"] else "đã có, không đổi")
    return ("đã có" if not r["changed"] else
            "CHƯA CÓ hoặc lệch khai báo — chạy `install --register-loop` ở máy dev rồi commit")


def _read_mailbox_address(label: str) -> str:
    """Địa chỉ thật của hộp thư nhãn `label` (Gmail profile — chỉ đọc). Lỗi → ""."""
    try:
        return str(make_mailbox(label).address() or "").strip().lower()
    except Exception:  # noqa: BLE001
        return ""


def _mailbox_address_or_why(label: str, reader: Optional[Callable[[str], str]] = None) -> tuple[str, str]:
    """(địa chỉ hộp `label`, câu hướng dẫn khi KHÔNG đọc được). Chỉ lỗi TOKEN (thiếu token / 401 / invalid_grant) mới
    bảo chạy gmail_oauth.py — lỗi khác (mạng, cổng hộp bot) chỉ báo đọc sau (E2E-REAL-3)."""
    if reader is not None:
        try:
            a = str(reader(label) or "").strip().lower()
        except (Exception, SystemExit) as exc:  # noqa: BLE001 — cổng hộp bot của send_email ném SystemExit
            a, err = "", exc
        else:
            err = None
        if a:
            return a, ""
    else:
        try:
            a = str(make_mailbox(label).address() or "").strip().lower()
            if a:
                return a, ""
            err = None
        except (Exception, SystemExit) as exc:  # noqa: BLE001 — cổng hộp bot của send_email ném SystemExit
            err = exc
    txt = f"{type(err).__name__}: {err}" if err is not None else "không có địa chỉ"
    if mail_backend(label) == _IMAPBOX.BACKEND_IMAP or _IMAPBOX.has_credentials(label, Path(config._claims_root())):
        return "", (f"Chưa đọc được hộp thư nội bộ '{label}' lúc cài ({approvals._scrub(txt)[:120]}) — kiểm lại chìa: "
                    f"`{_CORE_RUNNER.py_cmd()} scripts/autopilot_core/imapbox.py check --account {label}` trên máy này.")
    token = (Path(config._claims_root()) / "config" / f"gmail-{label}-credentials.json").exists()
    low = txt.lower()
    if not token or any(k in low for k in ("401", "invalid_grant", "unauthorized", "token", "credentials")):
        return "", (f"Chưa đọc được địa chỉ hộp '{label}' (token Gmail thiếu / hết hạn) — chạy `{_CORE_RUNNER.py_cmd()} "
                    f"scripts/gmail_oauth.py --account {label}` trên máy này; lượt chạy sau tự ghi địa chỉ (không cần "
                    "cài lại).")
    return "", (f"Chưa đọc được địa chỉ hộp '{label}' lúc cài ({approvals._scrub(txt)[:120]}) — lượt chạy sau tự đọc "
                "lại; không cần làm gì thêm.")


def _holder_text(claim: Any) -> str:
    if not isinstance(claim, Mapping):
        return ""
    h = claim.get("holder") if isinstance(claim.get("holder"), Mapping) else {}
    mb = claim.get("mailbox") if isinstance(claim.get("mailbox"), Mapping) else {}
    who = "/".join(str(h.get(k) or "?") for k in ("host", "user"))
    return (f"máy {who}" + (f" ({h.get('handle')})" if h.get("handle") else "")
            + (f", hộp {mb.get('address') or mb.get('label')}" if (mb.get("address") or mb.get("label")) else "")
            + (f", hạn tới {claim.get('lease_until')} UTC" if claim.get("status") == "ACTIVE" else ""))


def _install_verdict(cur: Any, *, takeover: bool = False) -> str:
    """E2E-REAL-7: câu dự báo của bước 3 (xem trước, như claims._preview / ASA): khoá ACTIVE còn hạn của máy KHÁC →
    'SẼ BỊ TỪ CHỐI (… giữ tới …)'; quá hạn → chỉ nhận bằng --takeover --reason; của máy này → làm mới; trống → nhận."""
    if not isinstance(cur, Mapping) or cur.get("status") in (None, "RELEASED"):
        return "SẼ NHẬN khoá (đang trống)"
    if cur.get("status") in ("CORRUPT", "UNREADABLE"):
        return "SẼ BỊ TỪ CHỐI (file khoá hỏng — chỉ --takeover --reason mới ghi đè)"
    if cur.get("_mine"):
        return "SẼ LÀM MỚI khoá (đang là của máy này)"
    who = _holder_text(cur) or "máy khác"
    if cur.get("_expired"):
        return ("SẼ NHẬN LẠI khoá quá hạn (takeover)" if takeover else
                f"SẼ BỊ TỪ CHỐI — khoá của {who} đã QUÁ HẠN: chỉ nhận lại bằng `install --yes --takeover --reason "
                "\"…\"` (ghi rõ đã liên hệ người giữ)")
    return f"SẼ BỊ TỪ CHỐI ({who}) — nhờ máy đó `uninstall --yes` để nhả khoá"


def install(sess: Session, *, yes: bool = False, handle: Optional[str] = None, mailbox: Optional[str] = None,
            takeover: bool = False, reason: Optional[str] = None, register_loop: bool = True,
            write_loop: bool = False, claims_mod: Any = None, taskreg_runner: Any = None,
            platform: Optional[str] = None, address_reader: Optional[Callable[[str], str]] = None,
            git_hooks: bool = True) -> dict[str, Any]:
    """Cài UAC Autopilot cho (GG, MÃ) trên MÁY NÀY (D8). Không `yes` → chỉ in kế hoạch (không ghi gì). `yes`:
    (1) .autopilot-runtime/machine.json (machine_id, `handle`, `mailbox` + địa chỉ đọc được) · (2) khoá HMAC của máy
    còn thiếu (ledger/approval/permit/account — không bao giờ in) · (3) claims.claim (GG, MÃ) — máy khác giữ còn hạn →
    NotRunnerError nêu máy/người/hộp thư đang giữ, KHÔNG cài; quá hạn → chỉ nhận khi `takeover` + `reason` · (4) nhập
    bản sao sổ của máy trước (ledger.import_from_claims — lỗi → dừng trước khi đăng ký lịch) · (5)–(7)
    taskreg.install: lịch cho người dùng hiện tại (Windows: Task Scheduler; macOS: LaunchAgent launchd) +
    installed.json + core.hooksPath · (8) xin khoá (GG, LOOP) nếu còn trống (loop_job.ensure_loop_claim — không giành).
    Nền không cài được lịch (Linux), Python < 3.10, hoặc repo Mac nằm trong thư mục TCC chặn → từ chối TRƯỚC khi xin
    khoá. `claims_mod` / `taskreg_runner` / `platform` / `address_reader` tiêm được (selftest: sổ khoá giả, PowerShell /
    launchctl giả — không đăng ký lịch thật)."""
    code = sess.code
    root = Path(config._claims_root())
    plan_ = install_plan(code, sess.policy, root=root, platform=platform)
    res: dict[str, Any] = {"plan": plan_, "registered": False, "loop": None, "keys_created": [], "ok": False,
                           "machine": None, "claim": None, "import": None, "tasks": None, "loop_claim": None}
    if register_loop or write_loop:
        try:
            res["loop"] = loop_registration(code, write=write_loop, is_runner=sess.run.is_runner)
        except Exception as exc:  # noqa: BLE001
            res["loop"] = f"chưa đăng ký: {type(exc).__name__}: {exc}"
    if takeover and not str(reason or "").strip():
        raise T.ConfigError("--takeover (nhận lại khoá QUÁ HẠN của máy khác) bắt buộc kèm --reason \"…\".")
    cl = claims_mod if claims_mod is not None else _claims_mod()
    # E2E-REAL-6 (+ macOS 16/11/2026): Windows + macOS cài được lịch tự động — máy không chạy được lịch (Linux, Python
    # < 3.10, repo Mac trong thư mục TCC chặn) thì KHÔNG xin khoá (kiểm TRƯỚC claim)
    sup, why_unsup = _taskreg().platform_supported(platform, root=root, network=_CORE_NETWORK)
    res["platform"] = {"ok": bool(sup), "why": why_unsup}
    if not yes:
        try:
            st = cl.status(_CORE_NETWORK, code, fetch=False, root=root)
            cur = (st.claims or [None])[0] if getattr(st, "ok", False) else None
        except Exception:  # noqa: BLE001
            cur = None
        res["current"] = (_holder_text(cur) + (" — " + str(cur.get("status")) if isinstance(cur, Mapping) else "")
                          if cur else "chưa máy nào giữ (hoặc chưa đọc được sổ khoá)")
        res["verdict"] = _install_verdict(cur, takeover=bool(takeover))
        return res
    if not sup:
        raise T.ConfigError(f"{why_unsup} (GG, {code}).")
    if plan_["clash"]:
        raise T.ConfigError("Lịch trùng phút với engine khác (scripts/autopilot_core/schedule.py) — không cài: "
                            + "; ".join(plan_["clash"][:6]))
    from autopilot_core import loop_job as _LJ   # noqa: WPS433
    from autopilot_core import machine as _MC   # noqa: WPS433
    # (1) danh tính máy — CHƯA đọc địa chỉ hộp: cổng hộp bot của send_email chỉ nhận nhãn của máy khi machine.json đã
    #     ghi nhãn VÀ máy đã giữ khoá (E2E-REAL-3) → đọc địa chỉ ở bước (3b), sau khi nhận khoá
    try:
        mc = _MC.ensure_machine_config(handle=handle, mailbox=mailbox, root=root)
    except ValueError as exc:
        raise T.ConfigError(f".autopilot-runtime/machine.json: {exc}") from None
    res["machine"] = {"machine_id": mc.get("machine_id"), "handle": mc.get("handle") or "",
                      "mailbox": mc.get("mailbox") or "", "mailbox_address": mc.get("mailbox_address") or ""}
    # (2) khoá HMAC của máy (tự sinh lần cài đầu — không bao giờ in nội dung)
    _keys0, missing = _load_keys(create=False)
    if missing:
        _load_keys(create=True)
        res["keys_created"] = list(missing)
    keys, still = _load_keys(create=False)
    if still:
        raise T.ConfigError("Không tạo được khoá HMAC của máy: " + ", ".join(still))
    # (3) khoá sản phẩm (GG, MÃ) — so-và-đặt trên nhánh autopilot-claims
    cr = cl.claim(_CORE_NETWORK, code, takeover=bool(takeover), reason=(reason or None), root=root)
    res["claim"] = {"ok": bool(getattr(cr, "ok", False)), "action": getattr(cr, "action", ""),
                    "message": str(getattr(cr, "message", "") or ""), "offline": bool(getattr(cr, "offline", False))}
    if not getattr(cr, "ok", False):
        who = _holder_text(getattr(cr, "claim", None))
        raise T.NotRunnerError(f"Không nhận được khoá (GG, {code}): {res['claim']['message']}"
                               + (f" [đang giữ: {who}]" if who and who not in res["claim"]["message"] else "")
                               + " — KHÔNG cài lịch trên máy này.")
    # (3b) E2E-REAL-3: địa chỉ thật của hộp thư — đọc SAU khi máy đã giữ khoá (như ASA) → machine.json + file khoá
    #      (claims.py status hiện địa chỉ email của hộp nhận DUNG). Lỗi token thật mới in hướng dẫn gmail_oauth.
    lab = str(mc.get("mailbox") or "").strip().lower()
    if lab:
        addr, why_addr = _mailbox_address_or_why(lab, address_reader)
        if addr:
            try:
                mc = _MC.ensure_machine_config(mailbox_address=addr, root=root)
                res["machine"]["mailbox_address"] = mc.get("mailbox_address") or ""
            except ValueError as exc:
                res["mailbox_note"] = f"Địa chỉ hộp '{lab}' đọc được nhưng sai dạng ({exc}) — không ghi."
            else:
                try:   # ghi địa chỉ vào file khoá ngay (nhịp tim ép, không kèm bản sao — bản sao đi ở bước sau)
                    cl.heartbeat(_CORE_NETWORK, code, **_call_kw(cl.heartbeat, force=True, root=root))
                except Exception:  # noqa: BLE001 — lượt chạy sau gia hạn sẽ ghi
                    pass
        elif why_addr:
            res["mailbox_note"] = why_addr
    # (4) nhập bản sao sổ của máy trước (D4) — lỗi → dừng TRƯỚC khi đăng ký lịch (khoá vẫn của máy này)
    dl = getattr(cl, "download_mirror", None) if claims_mod is not None else None
    imp = ledger.import_from_claims(code, key=keys["ledger"], now=sess.run.now, fetch=False, download=dl,
                                   policy=sess.policy)
    res["import"] = {k: imp.get(k) for k in ("ok", "status", "mode", "imported", "skipped", "kill_active", "activated",
                                             "message")}
    res["import"]["expired"] = len(imp.get("expired") or [])
    if not imp.get("ok"):
        raise T.ConfigError(f"Đã nhận khoá (GG, {code}) nhưng KHÔNG nhập được bản sao sổ của máy trước "
                            f"({imp.get('status')}: {imp.get('message')}) — CHƯA cài lịch. Sửa rồi chạy lại "
                            "`install --yes`, hoặc `uninstall --yes` để nhả khoá cho máy khác.")
    # (5)–(7) lịch cho người dùng hiện tại + installed.json + core.hooksPath
    tr = _taskreg().install(root, _CORE_NETWORK, code, python=plan_["python"], workdir=Path(plan_["workdir"]),
                            specs=plan_["specs"], runner=taskreg_runner, platform=platform, git_hooks=git_hooks)
    res["tasks"] = {k: tr.get(k) for k in ("ok", "registered", "removed_stale", "errors", "hooks_path", "skipped",
                                           "fingerprint", "unsupported", "tz_note", "platform", "scheduler",
                                           "deferred", "notes", "plists")}
    res["registered"] = bool(tr.get("ok"))
    if tr.get("tz_note"):
        res["tz_note"] = str(tr["tz_note"])
    if tr.get("unsupported") or tr.get("skipped"):
        raise T.ConfigError(f"Đã nhận khoá (GG, {code}) nhưng máy này không cài được lịch tự động: "
                            + "; ".join(tr.get("errors") or ["nền không hỗ trợ (chỉ Windows / macOS)"])
                            + f" — nhả khoá: `run.py --product {code} uninstall --yes`.")
    elif not tr.get("ok"):
        raise T.ConfigError(f"Đã nhận khoá (GG, {code}) nhưng đăng ký lịch lỗi: " + "; ".join(tr.get("errors") or [])
                            + " — chạy lại `install --yes` (hoặc `uninstall --yes` để nhả khoá).")
    # (8) khoá learning loop cấp network (D9) — chỉ xin khi trống, không giành
    try:
        ok_loop, why_loop = _LJ.ensure_loop_claim(_CORE_NETWORK, claims_mod=claims_mod, root=root)
    except Exception as exc:  # noqa: BLE001
        ok_loop, why_loop = False, f"{type(exc).__name__}: {exc}"
    res["loop_claim"] = {"ok": bool(ok_loop), "why": why_loop}
    res["ok"] = True
    return res


def uninstall(sess: Session, *, yes: bool = False, reason: Optional[str] = None, claims_mod: Any = None,
              taskreg_runner: Any = None, platform: Optional[str] = None) -> dict[str, Any]:
    """Gỡ UAC Autopilot (GG, MÃ) khỏi MÁY NÀY (D8, R3). Không `yes` → chỉ in việc sẽ làm. `yes`: (1) gỡ ĐÚNG các task
    đã ghi trong installed.json (Windows: Unregister-ScheduledTask; macOS: launchctl bootout + xoá đúng plist của mình —
    lượt đang chạy thì chờ, không cắt ngang; gỡ LỊCH trên máy, không đụng quảng cáo) · (2) đẩy bản sao sổ
    cuối + claims.release (GG, MÃ) — lỗi mạng → task vẫn gỡ, trả `retry_cmd` · (3) máy không còn sản phẩm GG nào →
    nhả khoá (GG, LOOP) nếu đang giữ."""
    code = sess.code
    root = Path(config._claims_root())
    tr_mod = _taskreg()
    entry = tr_mod.load_installed(root)["entries"].get(f"{_CORE_NETWORK}:{code}") or {}
    names = list(entry.get("tasks") or [])
    if not names:
        names = [x.name for x in tr_mod.plan(root, _CORE_NETWORK, code)]
    host = platform_node()
    why = str(reason or "").strip() or f"gỡ cài đặt UAC Autopilot trên máy {host}"
    res: dict[str, Any] = {"tasks": names, "installed": bool(entry), "removed": [], "absent": [], "task_errors": [],
                           "release": None, "released": False, "retry_cmd": "", "loop": None, "ok": False,
                           "reason": why}
    if not yes:
        return res
    cl = claims_mod if claims_mod is not None else _claims_mod()
    tr = tr_mod.uninstall(root, _CORE_NETWORK, code, runner=taskreg_runner, platform=platform)
    res.update(removed=list(tr.get("removed") or []), absent=list(tr.get("absent") or []),
               task_errors=list(tr.get("errors") or []), skipped=bool(tr.get("skipped")))
    if not tr.get("ok") and not tr.get("skipped"):
        # như ASA (cmd_uninstall mã 5): gỡ task LỖI → CHƯA nhả khoá — lịch còn chạy thì máy vẫn phải giữ khoá (nhả lúc
        # này để máy khác nhận = hai máy cùng chạy một sản phẩm). Sửa rồi chạy lại uninstall --yes (task đã gỡ = bỏ qua).
        res["release"] = {"ok": False, "action": "kept", "offline": False,
                          "message": "CHƯA nhả khoá — gỡ task lỗi (lịch còn chạy thì máy vẫn phải giữ khoá)"}
        res["retry_cmd"] = (f'{_CORE_RUNNER.py_cmd()} scripts/uac_autopilot/run.py --product {code} uninstall --yes '
                            f'--reason "{why}"')
        return res
    # MUST-2: bản sao trên nhánh khoá do máy KHÁC đẩy mà máy này chưa nhập → nhập trước; không nhập được → nhả khoá
    # KHÔNG kèm bản sao (giữ nguyên bản của máy trước)
    try:
        mp = mirror_push_plan(code, cl, root=root, now=sess.run.now)
    except Exception as exc:  # noqa: BLE001
        mp = {"files": None, "imported_from": None, "note": f"{type(exc).__name__}: {exc}"}
    mirror = mp.get("files")
    if mp.get("note"):
        res["mirror_note"] = str(mp["note"])
    try:
        rr = cl.release(_CORE_NETWORK, code, **_call_kw(cl.release, reason=why, mirror_files=mirror, root=root,
                                                        imported_from=mp.get("imported_from")))
    except Exception as exc:  # noqa: BLE001
        rr = None
        res["release"] = {"ok": False, "action": "error", "message": f"{type(exc).__name__}: {exc}"}
    if rr is not None:
        res["release"] = {"ok": bool(getattr(rr, "ok", False)), "action": getattr(rr, "action", ""),
                          "message": str(getattr(rr, "message", "") or ""), "offline": bool(getattr(rr, "offline", False))}
        res["released"] = bool(getattr(rr, "ok", False)) and getattr(rr, "action", "") == "released"
        if not getattr(rr, "ok", False):
            res["retry_cmd"] = str(getattr(rr, "retry_cmd", "") or "")
    if not res["retry_cmd"] and not (res["release"] or {}).get("ok") \
            and (res["release"] or {}).get("action") not in ("lost", "denied", "noop"):
        # E2E-REAL-1: lệnh thử lại = `uninstall --yes` của engine (đẩy bản sao sổ cuối rồi nhả) — claims.py release từ
        # chối sản phẩm thật
        try:
            res["retry_cmd"] = str(_claims_mod().retry_command("release", _CORE_NETWORK, code, why))
        except Exception:  # noqa: BLE001
            res["retry_cmd"] = (f'{_CORE_RUNNER.py_cmd()} scripts/uac_autopilot/run.py --product {code} uninstall '
                                f'--yes --reason "{why}"')
    left = [k for k in tr_mod.load_installed(root)["entries"] if str(k).startswith(f"{_CORE_NETWORK}:")]
    if not left:
        from autopilot_core import loop_job as _LJ   # noqa: WPS433
        try:
            ok_l, why_l = _LJ.release_loop_claim(_CORE_NETWORK, reason=why, claims_mod=claims_mod, root=root)
        except Exception as exc:  # noqa: BLE001
            ok_l, why_l = False, f"{type(exc).__name__}: {exc}"
        res["loop"] = {"released": bool(ok_l), "why": why_l}
    res["ok"] = (bool(tr.get("ok")) or bool(tr.get("skipped"))) and not res["retry_cmd"]
    return res


def platform_node() -> str:
    try:
        return platform.node() or "?"
    except Exception:  # noqa: BLE001
        return "?"


def _call_kw(fn: Callable[..., Any], **kw: Any) -> dict[str, Any]:
    """Chỉ giữ tham số `fn` nhận (vd `imported_from` / `now` của claims.heartbeat / release — API lõi mới, MUST-2): lõi
    chưa có tham số → bỏ (lõi cũ chưa chặn ghi đè, engine vẫn tự nhập trước khi đẩy)."""
    import inspect
    try:
        ps = inspect.signature(fn).parameters
    except (TypeError, ValueError):
        return kw
    if any(x.kind is inspect.Parameter.VAR_KEYWORD for x in ps.values()):
        return kw
    return {k: v for k, v in kw.items() if k in ps}


def _my_machine_id(root: Any) -> str:
    try:
        from autopilot_core import machine as _MC   # noqa: WPS433
        return str(_MC.machine_id(Path(root)) or "")
    except Exception:  # noqa: BLE001
        return ""


def _mirror_source_id(claim: Any) -> str:
    """machine_id của máy đã đẩy bản sao sổ đang nằm trên nhánh khoá (claims/<NET>/<MÃ>.json → mirror.holder)."""
    if not isinstance(claim, Mapping):
        return ""
    m = claim.get("mirror") if isinstance(claim.get("mirror"), Mapping) else {}
    h = m.get("holder") if isinstance(m.get("holder"), Mapping) else {}
    return str(h.get("machine_id") or "")


def mirror_push_plan(code: str, cl: Any, *, root: Any, now: Optional[datetime] = None,
                     claim: Any = None) -> dict[str, Any]:
    """MUST-2 (15/11/2026): KHÔNG BAO GIỜ ghi đè bản sao sổ của máy khác khi chưa nhập. → {"files": mirror_files | None,
    "imported_from": machine_id | None, "import": kết quả nhập | None, "note": câu báo cáo | ""}.

    - Bản sao trên nhánh khoá do MÁY KHÁC đẩy (mirror.holder.machine_id ≠ máy này) → NHẬP trước (ledger.import_from_claims
      — idempotent: đã có đủ thì UP_TO_DATE) rồi mới đẩy, kèm `imported_from` = máy đó (lõi đối chiếu, từ chối nếu thiếu).
      Nhập lỗi → KHÔNG đẩy bản sao của máy này (files None — vẫn gia hạn khoá; bản sao của máy trước giữ nguyên).
    - Bản sao của chính máy này / chưa có bản sao → đẩy bình thường, imported_from None.
    `claim` = file khoá vừa đọc (None → claims.holds fetch=True)."""
    out: dict[str, Any] = {"files": None, "imported_from": None, "import": None, "note": ""}
    try:
        out["files"] = ledger.mirror_files(code)
    except Exception:  # noqa: BLE001 — không dựng được danh sách: vẫn gia hạn, giữ bản sao cũ trên nhánh
        out["files"] = None
    cur, held = claim, None
    if cur is None:
        try:
            hr = cl.holds(_CORE_NETWORK, code, **_call_kw(cl.holds, fetch=True, root=root, now=now))
            cur, held = getattr(hr, "claim", None), bool(getattr(hr, "ok", False))
        except Exception:  # noqa: BLE001 — không đọc được: không biết bản sao của ai → không đẩy bản sao
            out.update(files=None, note="không đọc được sổ khoá — chưa đẩy bản sao sổ")
            return out
    out["claim"] = cur
    src, mid = _mirror_source_id(cur), _my_machine_id(root)
    mine = (isinstance(cur, Mapping) and cur.get("status") == "ACTIVE" and bool(mid)
            and str(((cur.get("holder") or {}) if isinstance(cur.get("holder"), Mapping) else {}).get("machine_id")
                    or "") == mid)
    if not (held or mine):
        # máy KHÔNG giữ khoá (lost / khoá của máy khác): không nhập, không đẩy gì (heartbeat trả 'lost')
        out["files"] = None
        return out
    if not src or (mid and src == mid):
        return out
    if not mid:
        out.update(files=None, note="máy chưa có machine_id — không đẩy bản sao sổ đè bản của máy khác")
        return out
    keys, _miss = _load_keys(create=False)
    if not keys.get("ledger"):
        out.update(files=None, note="thiếu khoá sổ — chưa nhập được bản sao của máy trước, không đẩy bản sao")
        return out
    try:
        pol = config.load_policy(code)
    except Exception:  # noqa: BLE001
        pol = None
    try:
        dl = getattr(cl, "download_mirror", None)
        imp = ledger.import_from_claims(code, key=keys["ledger"], now=now or _now(), fetch=False,
                                        download=(lambda net, cc, dest, **kw: dl(net, cc, dest, **_call_kw(
                                            dl, root=root, **kw))) if dl is not None else None,
                                        policy=pol, my_machine_id=mid)
    except Exception as exc:  # noqa: BLE001
        imp = {"ok": False, "status": "ERROR", "message": f"{type(exc).__name__}: {exc}"}
    out["import"] = {k: imp.get(k) for k in ("ok", "status", "mode", "imported", "kill_active", "message")}
    if imp.get("ok"):
        out["imported_from"] = src
        if imp.get("status") == "IMPORTED":
            out["note"] = (f"Đã nhập {imp.get('imported')} sự kiện sổ từ bản sao của máy giữ khoá trước trước khi đẩy "
                           "bản sao của máy này (MUST-2).")
            try:      # danh sách file đổi sau khi nhập (tháng mới / sổ writer)
                out["files"] = ledger.mirror_files(code)
            except Exception:  # noqa: BLE001
                pass
    else:
        out.update(files=None, note=("Bản sao sổ trên nhánh khoá là của máy khác và CHƯA nhập được ("
                                     f"{imp.get('status')}: {approvals._scrub(str(imp.get('message') or ''))[:160]}) — "
                                     "không đẩy bản sao của máy này đè lên."))
    return out


def claim_heartbeat(code: str, *, claims_mod: Any = None, force: bool = False,
                    now: Optional[datetime] = None) -> Any:
    """D8: gia hạn khoá (GG, MÃ) + đẩy bản sao sổ (claims.heartbeat — chỉ ghi khi nhịp tim cũ hơn heartbeat_hours / quá
    hạn, hoặc `force`) ĐẦU lượt execute/poll, TRƯỚC khi đọc khoá; `force` = đẩy ngay sau lượt có dòng ghi quan trọng
    (push_mirror_after_run — MUST-3). MUST-2: bản sao trên nhánh khoá do máy KHÁC đẩy → nhập trước (mirror_push_plan),
    truyền `imported_from`. Máy không giữ khoá → không ghi gì ('lost'). Lỗi → None (open_session đọc khoá đã lưu)."""
    try:
        cl = claims_mod if claims_mod is not None else _claims_mod()
        root = config._claims_root()
        plan_ = mirror_push_plan(code, cl, root=root, now=now)
        if not force and plan_["files"] and unpushed_events(code, plan_.get("claim")):
            force = True        # MUST-3: lượt trước đẩy lỗi (mạng / quyền push) → đẩy lại ngay đầu lượt này
        res = cl.heartbeat(_CORE_NETWORK, code, **_call_kw(cl.heartbeat, force=force, mirror_files=plan_["files"],
                                                            root=root, now=now,
                                                            imported_from=plan_["imported_from"]))
        try:
            setattr(res, "mirror_plan", plan_)
        except Exception:  # noqa: BLE001 — kết quả bất biến: bỏ
            pass
        return res
    except Exception:  # noqa: BLE001
        return None


# MUST-3: sự kiện sổ làm bản sao trên nhánh khoá phải được đẩy NGAY sau lượt (không chờ nhịp tim 6 giờ) — máy nhận khoá
# sau đó không được thiếu KILL / thay đổi đã ghi / camp máy tạo / kích hoạt / quyết định của người.
MIRROR_PUSH_EVENTS = frozenset(e.value for e in (
    T.LedgerEvent.INTENT, T.LedgerEvent.EXECUTED, T.LedgerEvent.ALREADY_APPLIED, T.LedgerEvent.FAILED,
    T.LedgerEvent.UNKNOWN, T.LedgerEvent.READBACK_MISMATCH, T.LedgerEvent.ROLLED_BACK,
    T.LedgerEvent.REVERTED_BY_HUMAN, T.LedgerEvent.HUMAN_EDIT, T.LedgerEvent.HUMAN_OWNED, T.LedgerEvent.RELEASED,
    T.LedgerEvent.KILL, T.LedgerEvent.RESUME, T.LedgerEvent.CONTROL_ACTIVATE, T.LedgerEvent.MANUAL_ORDER,
    T.LedgerEvent.APPROVED, T.LedgerEvent.REJECTED, T.LedgerEvent.VETOED, T.LedgerEvent.RULE_DISABLED,
    T.LedgerEvent.STRUCT_CREATED, T.LedgerEvent.TEST_CONFIRM, T.LedgerEvent.TEST_OPEN, T.LedgerEvent.TEST_CLOSE,
    T.LedgerEvent.TEST_ABORT, T.LedgerEvent.IMPORT))
# lệnh CLI có thể ghi sổ (máy giữ khoá) — sau lệnh: có sự kiện MIRROR_PUSH_EVENTS mới → đẩy bản sao ngay
MIRROR_PUSH_COMMANDS = frozenset({"execute", "poll", "notify", "watch", "pacing", "reconcile", "rollback", "kill",
                                  "resume", "digest", "manual-confirm", "install"})


def unpushed_events(code: str, claim: Any) -> list[str]:
    """MUST-3: sự kiện MIRROR_PUSH_EVENTS trên sổ máy GHI SAU lần đẩy bản sao cuối (claims/<NET>/<MÃ>.json → mirror.at)
    — lượt trước đẩy lỗi thì đầu lượt sau đẩy lại (heartbeat force), không chờ nhịp tim 6 giờ. Chưa có bản sao trên nhánh
    → mọi sự kiện quan trọng tính là chưa đẩy. Đọc lỗi → [] (nhịp tim thường)."""
    if not isinstance(claim, Mapping):
        return []
    m = claim.get("mirror") if isinstance(claim.get("mirror"), Mapping) else {}
    at = _parse_iso(m.get("at")) if m else None
    try:
        lines = ledger.read(code)
    except Exception:  # noqa: BLE001
        return []
    out = []
    for x in lines:
        ev = str(x.get("event") or "")
        if ev not in MIRROR_PUSH_EVENTS:
            continue
        t = _parse_iso(x.get("ts"))
        if at is None or (t is not None and t > at):
            out.append(ev)
    return sorted(set(out))


def ledger_last_seq(code: str) -> int:
    """seq dòng cuối của sổ máy (không cần khoá — chỉ đọc). Không đọc được → -1 (không so được: không đẩy)."""
    try:
        lines = ledger.read(code)
    except Exception:  # noqa: BLE001
        return -1
    return int(lines[-1].get("seq") or 0) if lines else 0


def push_mirror_after_run(code: str, seq0: int, *, claims_mod: Any = None,
                          now: Optional[datetime] = None) -> Optional[dict[str, Any]]:
    """MUST-3: sau MỌI lượt/lệnh có dòng sổ mới thuộc MIRROR_PUSH_EVENTS (EXECUTED / KILL / STRUCT_CREATED /
    CONTROL_ACTIVATE …) → claims.heartbeat(force=True) đẩy bản sao ngay (qua mirror_push_plan: không đè bản của máy
    khác chưa nhập). Không có dòng mới quan trọng → None (không ghi nhánh khoá). Lỗi mạng / sổ khoá → trả kết quả lỗi,
    KHÔNG BAO GIỜ ném (không làm hỏng lượt) — lượt sau (nhịp tim) đẩy lại."""
    if seq0 < 0:
        return None
    try:
        new = [x for x in ledger.read(code) if int(x.get("seq") or 0) > seq0]
    except Exception:  # noqa: BLE001
        return None
    evs = sorted({str(x.get("event") or "") for x in new} & MIRROR_PUSH_EVENTS)
    if not evs:
        return None
    hb = claim_heartbeat(code, claims_mod=claims_mod, force=True, now=now)
    out = {"events": evs, "ok": bool(getattr(hb, "ok", False)), "action": str(getattr(hb, "action", "") or "error"),
           "message": approvals._scrub(str(getattr(hb, "message", "") or ("không gọi được sổ khoá" if hb is None
                                                                           else "")))[:300]}
    return out


def open_write_client(sess: Session, *, opener: Optional[Callable[[T.PolicyBundle], Any]] = None) -> Any:
    """Năng lực ghi của máy (D7) TRƯỚC khi lập kế hoạch → sess.write_capability (+ lý do) và client ghi (WRITE_OK) hoặc
    None. NOT_HOLDER: không giữ khoá · NO_HMAC: thiếu khoá HMAC của máy · NO_WRITE_KEY: thiếu / hỏng chìa Google Ads ·
    NO_BOT_IDENTITY: chìa thiếu bot_identity. Khác WRITE_OK → lượt tối đa SHADOW (giữ qua đọc lại sổ), MỘT dòng rõ trong
    báo cáo, không ném (mã thoát 0, không cảnh báo hằng ngày). `opener` tiêm được (mặc định executor.live_client)."""
    from uac_autopilot import executor
    if not sess.run.is_runner:
        _cap_shadow(sess, executor.NOT_HOLDER, claim_reason(sess.claim_hold) if sess.claim_hold is not None
                    else "máy không giữ khoá sản phẩm", note=False)
        return None
    missing = [n for n in T.SECRET_KEY_NAMES if not sess.keys.get(n)]
    if missing:
        _cap_shadow(sess, executor.NO_HMAC, "thiếu khoá HMAC " + ", ".join(missing) + " (chạy `install --yes`)")
        return None
    try:
        client = (opener or executor.live_client)(sess.policy)
    except executor.WriteKeyMissing as exc:
        _cap_shadow(sess, exc.capability, str(exc))
        return None
    except T.NotRunnerError as exc:
        _cap_shadow(sess, executor.NOT_HOLDER, str(exc))
        return None
    except Exception as exc:  # noqa: BLE001 — chìa đọc lỗi bất kỳ = không có chìa ghi dùng được
        _cap_shadow(sess, executor.NO_WRITE_KEY, f"{type(exc).__name__}: {exc}")
        return None
    sess.write_capability, sess.write_capability_why = executor.WRITE_OK, ""
    bot = str(getattr(client, "bot_identity", "") or "")
    if bot:
        sess.bot_identities = [bot]
    return client


def _cap_shadow(sess: Session, cap: str, why: str, *, note: bool = True) -> None:
    sess.write_capability, sess.write_capability_why = cap, approvals._scrub(str(why))[:300]
    sess.force_shadow = True
    sess.mode = T.mode_min(sess.mode, T.Mode.SHADOW)
    if note:
        line = (f"Máy {sess.run.host or '?'}/{sess.run.user or '?'} không ghi được Google Ads ({cap}): "
                f"{sess.write_capability_why} — chỉ báo cáo.")
        if line not in sess.notes:
            sess.notes.append(line)


# ============================================================================ CLI
def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="UAC Autopilot — CLI")
    ap.add_argument("--product", "-P", help="Mã sản phẩm (bắt buộc trừ selftest)")
    ap.add_argument("command", choices=COMMANDS)
    ap.add_argument("rest", nargs=argparse.REMAINDER)
    return ap


def _sub_parser(cmd: str) -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog=f"run.py {cmd}")
    ap.add_argument("--slot", default="MAIN" if cmd == "execute" else "ADHOC", choices=list(SLOTS))
    ap.add_argument("--dry-run", action="store_true", help="Không ghi sổ, không gửi thư, không gọi Google")
    ap.add_argument("--report-only", action="store_true", help="Chế độ P0.5: chỉ đề xuất")
    ap.add_argument("--out", help="Thư mục ghi JSON quyết định + báo cáo + email dựng (không đụng cây sản phẩm)")
    ap.add_argument("--as-of", help="Ngày chạy YYYY-MM-DD (mặc định: hôm nay theo múi giờ tài khoản)")
    ap.add_argument("--narrative", action="store_true",
                    help="Gọi `claude -p` viết diễn giải (mặc định chỉ máy giữ khoá)")
    ap.add_argument("--no-narrative", action="store_true")
    ap.add_argument("--pull", action="store_true", help="Kéo số trước khi phân tích (máy giữ khoá)")
    ap.add_argument("--backfill", action="store_true", help="pull: kéo đủ 60 ngày Google + 8 tuần GA4 chất lượng (mỗi tuần một lượt)")
    ap.add_argument("--assets", action="store_true",
                    help="pull: CHỈ nhóm asset tuần (asset_performance 7 ngày — backfill 14, asset_content, ad_strength, "
                         "recommendation chỉ đọc)")
    ap.add_argument("--force", action="store_true",
                    help="pull: kéo lại cả preset cấp tài khoản đã có dấu kéo xong hôm nay (vd sau khi sửa trên giao diện)")
    ap.add_argument("--no-token-check", action="store_true",
                    help="preflight: bỏ bước kiểm chìa Google Ads (một truy vấn đọc/tài khoản)")
    ap.add_argument("--action", help="rollback: action_id cần hoàn")
    ap.add_argument("--since", help="rollback: hoàn mọi action áp từ thời điểm ISO này")
    ap.add_argument("--by", default="", help="handle người ra lệnh (rollback/kill/manual-confirm)")
    ap.add_argument("--reason", default="",
                    help="kill/manual-confirm: lý do · install --takeover: vì sao nhận lại khoá quá hạn · uninstall: lý "
                         "do nhả khoá (ghi vào sổ khoá)")
    ap.add_argument("--campaign-id", help="manual-confirm: camp của lệnh tay")
    ap.add_argument("--field", choices=list(MANUAL_FIELDS), help="manual-confirm: trường đổi")
    ap.add_argument("--after", help="manual-confirm: giá trị mới (đơn vị tiền tài khoản / ENABLED|PAUSED)")
    ap.add_argument("--expect-before", help="manual-confirm: giá trị hiện tại (so-và-đặt)")
    ap.add_argument("--account", help="manual-confirm: customer ID (bỏ trống khi sản phẩm chỉ có 1 tài khoản)")
    ap.add_argument("--month", help="export: tháng YYYY-MM (mặc định tháng trước + tháng này)")
    ap.add_argument("--yes", action="store_true",
                    help="install/uninstall: thực sự làm (xin/nhả khoá + đăng ký/gỡ lịch); thiếu = chỉ in kế hoạch")
    ap.add_argument("--mailbox", help="install: nhãn hộp thư GỬI + ĐỌC lệnh của máy (token "
                                      "config/gmail-<nhãn>-credentials.json — tạo bằng scripts/gmail_oauth.py --account "
                                      "<nhãn>; HOẶC mail nội bộ config/mail-imap-<nhãn>-credentials.json — tạo bằng "
                                      "scripts/autopilot_core/imapbox.py login --account <nhãn>); ghi vào "
                                      ".autopilot-runtime/machine.json")
    ap.add_argument("--handle", help="install: handle người vận hành máy này (vd LuongTD) — hiện trong sổ khoá")
    ap.add_argument("--takeover", action="store_true",
                    help="install: nhận lại khoá QUÁ HẠN của máy khác (bắt buộc --reason)")
    ap.add_argument("--register-loop", action="store_true",
                    help="install (máy dev): ghi context loop vào _registry.json của sản phẩm để commit")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("range", nargs="?", help="replay: YYYY-MM-DD:YYYY-MM-DD")
    return ap


def _now_for(as_of: Optional[str]) -> datetime:
    if not as_of:
        return _now()
    d = date.fromisoformat(as_of)
    return datetime(d.year, d.month, d.day, 5, 0, tzinfo=timezone.utc)


def _print(obj: Any, as_json: bool) -> None:
    if as_json:
        print(json.dumps(T.to_jsonable(obj), ensure_ascii=False, indent=1, default=str))
    elif isinstance(obj, dict):
        for k, v in obj.items():
            print(f"{k}: {v}")
    else:
        print(obj)


def summarize(a: Analysis, sess: Session) -> dict[str, Any]:
    by_cls: dict[str, int] = {}
    by_state: dict[str, int] = {}
    for x in a.actions:
        by_cls[x.classification.action_class.value] = by_cls.get(x.classification.action_class.value, 0) + 1
        by_state[x.state.value] = by_state.get(x.state.value, 0) + 1
    integ = None
    if a.integrity is not None:
        integ = {"passed": a.integrity.passed,
                 "failed": [{"check": c.check.value, "why": c.detail} for c in a.integrity.checks if not c.ok],
                 "allowed": [d.value for d in a.integrity.allowed_directions]}
    return {"product": sess.code, "as_of": sess.run.as_of.isoformat(), "mode": sess.mode.value,
            "activation": sess.activation.status.value, "runner": sess.run.is_runner, "dry_run": sess.run.dry_run,
            "claim_holder": sess.run.is_runner, "write_capability": sess.write_capability or None,
            "data_through": a.bundle.data_through.isoformat() if a.bundle and a.bundle.data_through else None,
            "cells": {k: {"valid": c.valid, "regime": c.regime.value if c.regime else None, "kpi": c.kpi_cpi,
                          "cpi_mtd": c.cpi_mtd, "b": c.b_ratio, "pace": c.pace, "why": c.invalid_reason}
                      for k, c in a.cells.items()},
            "campaigns": len(a.metrics), "actions_by_class": by_cls, "actions_by_state": by_state,
            "proposals": [{"id": x.action_id, "campaign": x.proposal.campaign_id, "rule": x.proposal.rule_id.value,
                           "field": x.proposal.field.value if x.proposal.field else None, "before": x.proposal.before,
                           "after": x.proposal.after, "class": x.classification.action_class.value,
                           "state": x.state.value} for x in a.actions],
            "frozen": a.plan.frozen if a.plan else {}, "integrity": integ, "flags": len(a.flags),
            "notes": sess.notes, "unassigned_unmanaged": a.unassigned}


def main(argv: Optional[list[str]] = None) -> int:
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
            sys.stderr.reconfigure(encoding="utf-8")
        except Exception:
            pass
    a0 = build_parser().parse_args(argv)
    if a0.command == "selftest":
        from uac_autopilot import selftest
        return selftest.main(a0.rest)
    o = _sub_parser(a0.command).parse_args(a0.rest)
    if not a0.product:
        print("Thiếu --product <MÃ> (strict_product_scope đang bật).", file=sys.stderr)
        return 2
    try:
        return _dispatch(a0.product, a0.command, o)
    except T.UacError as exc:
        print(f"[uac-autopilot] {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2


AS_OF_ALLOWED = ("plan", "report", "replay", "status", "preflight")   # đồng hồ giả chỉ cho lệnh chỉ đọc


def _dispatch(code: str, cmd: str, o: argparse.Namespace) -> int:
    if o.as_of and cmd not in AS_OF_ALLOWED:
        # --as-of thay đồng hồ thật: cooldown, đóng băng của người, cửa sổ phủ quyết, hạn mã duyệt đều tính theo
        # nó → không bao giờ cho lệnh có thể ghi sổ / ghi Google / gửi thư dùng
        print(f"--as-of chỉ dùng cho {', '.join(AS_OF_ALLOWED)} — lệnh `{cmd}` luôn chạy theo đồng hồ thật.",
              file=sys.stderr)
        return 2
    now = _now_for(o.as_of)
    out_dir = Path(o.out) if o.out else None
    read_only = cmd in ("plan", "report", "status", "preflight", "replay", "install", "uninstall")
    slot = SLOTS[o.slot] if cmd == "execute" else (T.RunSlot.POLL if cmd == "poll" else T.RunSlot.ADHOC)
    if cmd == "replay":
        if not o.range or ":" not in o.range:
            print("replay cần khoảng YYYY-MM-DD:YYYY-MM-DD", file=sys.stderr)
            return 2
        s, e = (date.fromisoformat(x) for x in o.range.split(":", 1))
        res = replay(code, s, e, out_dir=out_dir)
        _print(replay_totals(res), o.json)
        return 0
    heartbeat = None
    if cmd in ("execute", "poll"):
        # D8: gia hạn khoá + đẩy bản sao sổ TRƯỚC khi đọc khoá (chỉ ghi khi nhịp tim cũ; mất mạng → khoá đã lưu)
        heartbeat = claim_heartbeat(code)
    seq0 = ledger_last_seq(code) if cmd in MIRROR_PUSH_COMMANDS else -1
    try:
        return _dispatch_session(code, cmd, o, now=now, out_dir=out_dir, read_only=read_only, slot=slot,
                                 heartbeat=heartbeat)
    finally:
        if seq0 >= 0 and not o.dry_run:
            # MUST-3: lượt có dòng ghi mới quan trọng → đẩy bản sao sổ NGAY (không chờ nhịp tim 6 giờ); lỗi mạng chỉ
            # in một dòng, không đổi mã thoát
            try:
                pm = push_mirror_after_run(code, seq0)
            except Exception as exc:  # noqa: BLE001
                pm = {"ok": False, "action": "error", "message": f"{type(exc).__name__}: {exc}", "events": []}
            if pm is not None and not pm.get("ok") and pm.get("action") not in ("lost",):
                print(f"Sổ khoá: chưa đẩy được bản sao sổ sau lượt ({pm.get('action')}: {pm.get('message')}) — lượt "
                      "sau thử lại.", file=sys.stderr)


def _dispatch_session(code: str, cmd: str, o: argparse.Namespace, *, now: datetime, out_dir: Optional[Path],
                      read_only: bool, slot: T.RunSlot, heartbeat: Any) -> int:
    sess = open_session(code, slot=slot, now=now, dry_run=o.dry_run or read_only,
                        report_only=o.report_only or cmd in ("plan", "report"), out_dir=out_dir,
                        fetch_claim=cmd == "preflight" and not o.no_token_check)
    if heartbeat is not None and getattr(heartbeat, "action", "") in ("offline", "error"):
        sess.notes.append(f"Sổ khoá: không gia hạn được khoá ({approvals._scrub(str(heartbeat.message))[:200]}).")
    hb_note = str(((getattr(heartbeat, "mirror_plan", None) or {}) if heartbeat is not None else {}).get("note") or "")
    if hb_note and hb_note not in sess.notes:
        sess.notes.append("Sổ khoá: " + approvals._scrub(hb_note)[:300])
    if cmd == "status":
        _print(status_dict(sess), o.json)
        return 0
    if cmd == "preflight":
        # máy giữ khoá: đọc địa chỉ thật của hộp thư (Gmail profile, chỉ đọc) — trừ khi --no-token-check (không mạng)
        box = (make_mailbox(sess.ctx.mailbox_account) if (sess.run.is_runner and sess.ctx.mailbox_account
                                                             and not o.no_token_check) else None)
        if sess.run.is_runner and not o.no_token_check:
            open_write_client(sess)          # năng lực ghi (D7) — chỉ mở chìa, không gọi Google
        probs = preflight(sess, token_probes=None if o.no_token_check else preflight_token_probes(sess), mailbox=box)
        _print({"ready": not probs, "problems": probs, "warnings": preflight_warnings(sess, mailbox=box),
                "claim": _claim_summary(sess), "write_capability": sess.write_capability or None}, o.json)
        return 0 if not probs else 1
    if cmd == "install":
        res = install(sess, yes=o.yes, write_loop=o.register_loop, handle=o.handle, mailbox=o.mailbox,
                      takeover=o.takeover, reason=o.reason or None)
        _print_install(res, yes=o.yes, as_json=o.json)
        return 0
    if cmd == "uninstall":
        res = uninstall(sess, yes=o.yes, reason=o.reason or None)
        _print_uninstall(res, sess, yes=o.yes, as_json=o.json)
        return 0 if (res["ok"] or not o.yes) else 1
    if cmd in ("plan", "report"):
        a = analyze(sess)
        narr = bool(o.narrative) and not o.no_narrative
        built = build_report(sess, a, narrative=narr)
        s = summarize(a, sess)
        s["outputs"] = built["paths"]
        s["email_subject"] = built["email"][0]
        _print(s, o.json)
        return 0
    if cmd == "pull":
        if not sess.can_write:
            for c in pull_commands(sess, backfill=o.backfill, assets=o.assets):
                print(" ".join(c))
            print(f"Máy không giữ khoá (GG, {code}) / chạy thử — chỉ in lệnh kéo, không chạy.")
            return 0
        res = pull(sess, backfill=o.backfill, assets=o.assets, force=bool(getattr(o, "force", False)))
        _print(res, o.json)
        return 0 if not res["failed"] else 1
    if cmd == "digest":
        res = weekly_digest(sess, mailbox_for(sess))
        _print(res, o.json)
        return 0 if not res.get("failed") else 1
    if cmd == "export":
        _print({"exported": export_ledger(sess, month=o.month)}, o.json)
        return 0
    if cmd == "manual-confirm":
        miss = [n for n, v in (("--campaign-id", o.campaign_id), ("--field", o.field), ("--after", o.after),
                               ("--expect-before", o.expect_before), ("--by", o.by)) if not v]
        if miss:
            print("manual-confirm thiếu " + ", ".join(miss), file=sys.stderr)
            return 2
        res = manual_confirm(sess, campaign_id=o.campaign_id, field=o.field, after=o.after,
                             expect_before=o.expect_before, by=o.by, account=o.account, reason=o.reason)
        print(f"Đã gửi mã xác nhận 6 số tới email của {res['sent_to']} (hạn tới {res['expires_at']}). Mã KHÔNG in "
              "ở đây. Người đó tự chạy lệnh tay của writer với --manual-order + --confirm-code + --expect-before "
              "đúng giá trị dưới đây (xem scripts/README.md).")
        _print(res, o.json)
        return 0
    if cmd == "kill":
        ok = kill_cli(sess, o.reason, by=o.by or "cli")
        print("Đã ghi lệnh DỪNG vào sổ." if ok else
              f"Máy này không giữ khoá (GG, {code}) — không ghi được lệnh DỪNG vào sổ; gửi thư DUNG {code} vào hộp "
              "của máy đang giữ khoá (xem `status` / claims.py status).")
        return 0 if ok else 1
    if cmd == "resume":
        print("Chỉ tiếp tục bằng thư TIEPTUC <MÃ> <mã> của người lớp T2 trở lên; lệnh này chỉ đọc hộp thư.")
        try:
            read_inbox(sess, mailbox_for(sess))
            if sess.pending_rollbacks:
                flush_mail_rollbacks(sess, analyze(sess))
        finally:
            flush_pending_kills(sess)     # lệnh này không gọi Google — KILL của DUNG HOAN ghi ngay
        print("Đang dừng." if sess.kill.active else "Không dừng.")
        return 0
    # D7: năng lực ghi TÍNH TRƯỚC khi lập kế hoạch (mở chìa Google một lần — không gọi Google); khác WRITE_OK → lượt
    # tối đa SHADOW + một dòng trong báo cáo, KHÔNG chết lượt
    write_client = open_write_client(sess) if sess.can_write else None
    mailbox = mailbox_for(sess)
    if cmd == "rollback":
        since = _parse_iso(o.since) if o.since else None
        acts = rollback_cli(sess, action_id=o.action, since=since, by=o.by)
        _print({"rollbacks": [{"id": x.action_id, "parent": x.proposal.parent_id, "state": x.state.value,
                               "class": x.classification.action_class.value} for x in acts]}, o.json)
        return 0
    if cmd == "notify":
        a = analyze(sess)
        notify_proposals(sess, mailbox)
        built = build_report(sess, a, narrative=sess.can_write and not o.no_narrative, hoan_tokens=a.tokens)
        send_daily(sess, built, mailbox)
        _print(built["paths"], o.json)
        return 0
    if cmd == "watch":
        a = analyze(sess)
        record_plan(sess, dataclasses.replace(a, actions=[x for x in a.actions if x.proposal.source == "watch"]))
        _print({"watch": [{"id": w.action_id, "verdict": w.verdict.value} for w in a.watch_results]}, o.json)
        return 0
    if cmd == "pacing":
        a = analyze(sess)
        record_plan(sess, a, rules={T.RuleId.PACING_CUT, T.RuleId.R1_BRAKE, T.RuleId.INTEGRITY_BRAKE})
        _print({"pacing": [{"id": x.action_id, "campaign": x.proposal.campaign_id, "state": x.state.value}
                           for x in a.actions if x.proposal.rule_id is T.RuleId.PACING_CUT]}, o.json)
        return 0
    if cmd == "reconcile":
        a = analyze(sess)
        rr = reconcile_stage(sess, a)
        _print({"ok": rr.ok if rr else None, "kill": rr.kill if rr else None}, o.json)
        return 0
    # chỉ execute / poll tới đây — hai lệnh DUY NHẤT dùng client Google để GHI (máy giữ khoá, năng lực WRITE_OK, chế độ
    # ≥ APPROVE); preflight chỉ mở để một truy vấn ĐỌC sức khoẻ chìa (preflight_token_probes)
    try:      # tự kích hoạt (policy activation.auto_by_holder) TRƯỚC khi chốt client ghi theo chế độ — lượt này ghi được luôn
        auto_activate(sess)
    except Exception as exc:  # noqa: BLE001
        sess.notes.append(f"Bước tự kích hoạt lỗi ({type(exc).__name__}: {approvals._scrub(str(exc))[:200]})")
    client = write_client if (sess.can_write and sess.mode in (T.Mode.APPROVE, T.Mode.AUTO)) else None
    # máy không có chìa Google nào (NO_WRITE_KEY): không dò chìa mỗi lượt MAIN (không cảnh báo P1 hằng ngày) — báo cáo
    # đã nêu năng lực ghi
    probes = (default_token_probes(sess, client) if sess.run.slot is T.RunSlot.MAIN
              and sess.write_capability != "NO_WRITE_KEY" else None)
    selfcheck = default_selfcheck if not os.environ.get(SELFCHECK_ENV) else None
    res = cycle(sess, client=client, mailbox=mailbox, do_pull=o.pull,
                narrative=sess.can_write and not o.no_narrative, token_probes=probes, selfcheck=selfcheck)
    _print({"slot": res["slot"], "skipped": res["skipped"], "write_capability": sess.write_capability or None,
            "results": [(r.action_id, r.state.value, r.writer_outcome) for r in res.get("results") or []],
            "report": res.get("report")}, o.json)
    return 0


def _print_install(res: Mapping[str, Any], *, yes: bool, as_json: bool, platform_name: Optional[str] = None) -> None:
    plan_ = res["plan"]
    tr_ = _taskreg()
    plat = platform_name or sys.platform
    sup = plat in tr_.SUPPORTED_PLATFORMS and bool((res.get("platform") or {"ok": True}).get("ok", True))
    if as_json:
        _print({k: v for k, v in res.items() if k != "plan"} | {"tasks_planned": plan_["tasks"],
                                                                "fingerprint": plan_["fingerprint"]}, True)
        return
    if not yes:
        print("KẾ HOẠCH cài UAC Autopilot trên máy này (chưa làm gì — thêm --yes để làm):")
        print("  1. Ghi .autopilot-runtime/machine.json (mã máy, người vận hành --handle, hộp thư --mailbox).")
        print("  2. Tạo khoá HMAC của máy nếu còn thiếu (không bao giờ in ra).")
        print(f"  3. Xin khoá sản phẩm trên nhánh autopilot-claims — hiện tại: {res.get('current')}."
              + (f" → {res['verdict']}." if res.get("verdict") else ""))
        print("  4. Nhập bản sao sổ của máy trước (nếu có).")
        if plat == "darwin":
            print(f"  5. Đăng ký {len(plan_['tasks'])} lịch launchd (LaunchAgent trong ~/Library/LaunchAgents) cho NGƯỜI "
                  "DÙNG HIỆN TẠI (không sudo; chạy khi đã đăng nhập; máy ngủ / tắt máy lỡ giờ → chạy bù khi thức / "
                  "đăng nhập lại trong ngày):")
        else:
            print(f"  5. Đăng ký {len(plan_['tasks'])} task Task Scheduler cho NGƯỜI DÙNG HIỆN TẠI (không mật khẩu, không "
                  "admin; chạy khi người dùng đang đăng nhập):")
        for line in plan_["describe"]:
            print(line)
        print("  6. Ghi .autopilot-runtime/installed.json + trỏ core.hooksPath=.githooks (pull code mới → tự làm mới "
              "lịch).")
        print("  7. Xin khoá learning loop (GG, LOOP) nếu chưa máy nào giữ.")
        if plan_["clash"]:
            print("CẢNH BÁO: lịch trùng phút với engine khác — sẽ KHÔNG cài: " + "; ".join(plan_["clash"][:6]))
        if not sup:     # E2E-REAL-6/7: Windows + macOS — máy khác KHÔNG xin khoá, không cài (không in lịch thay thế)
            why = (res.get("platform") or {}).get("why") or tr_.platform_supported(platform_name)[1]
            print(f"\nKHÔNG HỖ TRỢ: {why}.")
        elif plat == "darwin":
            print("\nMac: chạy lệnh này trong ứng dụng Terminal (không qua SSH); nếu macOS hỏi \"Allow in the "
                  "Background\" cho Python thì bấm cho phép (System Settings › General › Login Items).")
        print(f"\nloop: {res.get('loop')}")
        return
    m = res.get("machine") or {}
    print(f"Máy {m.get('machine_id')} · người vận hành {m.get('handle') or '(chưa khai --handle)'} · hộp thư "
          f"{m.get('mailbox') or '(theo config/projects.json)'}"
          + (f" <{m.get('mailbox_address')}>" if m.get("mailbox_address") else ""))
    if res.get("keys_created"):
        print("Đã tạo khoá HMAC của máy: " + ", ".join(res["keys_created"]))
    print(f"Khoá sản phẩm: {(res.get('claim') or {}).get('message')}")
    imp = res.get("import") or {}
    print(f"Bản sao sổ: {imp.get('status')} — {imp.get('message') or ''}".rstrip(" —"))
    t = res.get("tasks") or {}
    if t.get("skipped"):
        print(res.get("note") or "")
        for line in plan_["crontab"]:
            print(line)
    else:
        sched = f" {t['scheduler']}" if t.get("scheduler") else ""
        print(f"Đã đăng ký {len(t.get('registered') or [])} task{sched} (hooksPath: {t.get('hooks_path')})"
              + (f"; gỡ task cũ: {', '.join(t['removed_stale'])}" if t.get("removed_stale") else ""))
        for n_ in t.get("notes") or []:
            print(f"  lưu ý: {n_}")
    print(f"Khoá learning loop: {(res.get('loop_claim') or {}).get('why')}")
    if res.get("tz_note"):
        print(f"Múi giờ: {res['tz_note']}")
    if res.get("mailbox_note"):
        print(res["mailbox_note"])
    print(f"loop: {res.get('loop')}")


def _print_uninstall(res: Mapping[str, Any], sess: Session, *, yes: bool, as_json: bool) -> None:
    if as_json:
        _print(dict(res), True)
        return
    if not yes:
        print(f"KẾ HOẠCH gỡ UAC Autopilot {sess.code} khỏi máy này (chưa làm gì — thêm --yes để làm):")
        print(f"  1. Gỡ {len(res['tasks'])} task: {', '.join(res['tasks'])}"
              + ("" if res.get("installed") else " (máy chưa ghi installed.json — gỡ theo tên lịch hiện tại)"))
        print("  2. Đẩy bản sao sổ cuối lên nhánh autopilot-claims + NHẢ khoá sản phẩm (máy khác nhận được).")
        print("  3. Máy không còn sản phẩm Google nào → nhả khoá learning loop (GG, LOOP) nếu đang giữ.")
        print(f"Lý do ghi vào sổ khoá: {res['reason']}")
        return
    print(f"Đã gỡ {len(res['removed'])} task" + (f", {len(res['absent'])} task không có sẵn" if res["absent"] else "")
          + (f"; LỖI gỡ task: {'; '.join(res['task_errors'])}" if res["task_errors"] else ""))
    rel = res.get("release") or {}
    print(f"Khoá sản phẩm: {rel.get('message') or rel.get('action')}")
    if res.get("retry_cmd") and rel.get("action") == "kept":
        print(f"Sửa lỗi gỡ task rồi chạy lại: {res['retry_cmd']}")
    elif res.get("retry_cmd"):
        print(f"CHƯA nhả được khoá — khi có mạng chạy lại: {res['retry_cmd']}")
    if res.get("loop"):
        print(f"Khoá learning loop: {res['loop'].get('why')}")


if __name__ == "__main__":
    sys.exit(main())
