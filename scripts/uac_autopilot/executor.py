"""executor — trình tự ghi §8 của plan; CHỈ file này được gọi writer ở chế độ ghi thật. Chủ: approvals-exec.

Hợp đồng: contract.md §4.12. Mọi lệnh ghi đi qua `google_ads_update.execute(ns, transport=client.transport,
sleep=client.sleep, projects=<registry projects>, creds=client.creds, env={}, now=…)` với argv dựng từ
types.WriteRequest (KHÔNG từ chữ tự do): --product --account --campaign-id --<trường> <giá trị>
--expect-before <trước> --currency <tiền tệ control> [--kpi <KPI ô> khi target_cpa] --reason "<rule> <action_id>"
--action-id <id> --actor uac-autopilot@<host> --json, thêm cờ ghi thật của writer CHỈ ở bước 5, kèm `--permit`
= HMAC(khoá `permit`, google_ads_update.permit_message(...)) và nguồn uỷ quyền (khoá + sổ của executor) để writer
tự đối chiếu: action có dòng APPROVED + INTENT trên sổ, chuỗi HMAC còn nguyên, không đang DỪNG.
Trình tự: (1) ghi INTENT vào sổ · (2) kiểm kill · (3) đọc live + so-và-đặt (G18) + chạy lại EXECUTE_GUARDS ·
(4) validate_only (G23) · (5) ghi một lệnh · (6) writer tự đọc lại 10 s/60 s; lệch → READBACK_MISMATCH → KILL sản
phẩm, P1, KHÔNG ghi sửa · (7) thành công → sổ + account_state + biên nhận.
Chỉ chạy trên máy GIỮ KHOÁ (GG, sản phẩm) trong sổ khoá chung (config.holds_claim — D3, không còn runner cố định)
và khi effective_mode cho phép; selftest dùng fakes.FakeGoogleAdsClient.

Chốt cứng trong module (không cờ nào bỏ qua):
- chế độ hiệu lực (mode_min của gctx.effective_mode và mode của camp) < APPROVE → KHÔNG gọi writer, kể cả validate;
  lớp AUTO cần chế độ AUTO;
- máy không giữ khoá sản phẩm / lượt dry_run → không gọi writer;
- trước INTENT: đọc lại sổ trên đĩa + kiểm chuỗi HMAC (sổ bị sửa → KILL) + action_id chưa có dòng INTENT/kết thúc
  (chạy lại idempotent);
- sau UNKNOWN / READBACK_MISMATCH / CRASH: KILL sản phẩm, KHÔNG BAO GIỜ gửi lệnh thứ hai.

SPEC v3 (LuongTD cấp quyền 11/11/2026 — máy được TẠO / TẠM DỪNG / BẬT LẠI camp, ad group, ad; KHÔNG BAO GIỜ xoá),
§A.5.3-g. Executor KHÔNG dựng payload ghi (I2): lệnh cấu trúc chỉ thành TỆP SPEC JSON (dữ liệu) + cờ của writer:
`--clone-campaign` / `--create-ad-group --spec-file F`, `--ad-group-id G --ad-group-status S`, `--ad-id A --ad-status S`,
`--end-date YYYY-MM-DD` (luôn kèm `--campaign-id`). Camp tra trong bản control HIỆU LỰC (config.effective_control).
argv băm trên dòng INTENT dùng chỗ giữ chỗ tệp spec; spec_sha256 + intent_key nằm trong `after` (chép từ APPROVED).
Giấy phép lệnh tạo = HMAC(khoá `permit`, structops.struct_permit_message(...)) — writer kiểm bằng CHÍNH hàm lõi đó.
Đọc live: lệnh tạo → camp nguồn / chứa + tìm tên đích ("đã áp" = thấy đúng tên đích); lệnh trạng thái → đọc ad group /
ad. Sau EXECUTED của lệnh tạo: detail.tree_sha256 + resource_names, rồi dòng STRUCT_CREATED (đủ
structops.STRUCT_CREATED_FIELDS, trong `detail`). Executor KHÔNG sinh lệnh hoàn (HOAN / DUNG HOAN ở approvals).
"""
from __future__ import annotations

import contextlib
import dataclasses
import io
import json
import platform
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402

MICROS = 1_000_000
REAL_FLAG = "--apply"               # cờ ghi thật của writer — chỉ writer_argv(real=True) thêm vào
API_OPS_PER_WRITE = 8               # đọc + validate + ghi + đọc lại (ước lượng giữ chỗ quota)
API_OPS_PER_STRUCT_WRITE = 15       # lệnh cấu trúc: đọc cây (5) + tìm tên + validate + ghi + đọc lại (§A.5.1)
SPEC_FILE_PLACEHOLDER = "<spec-file>"   # argv băm dòng INTENT (đường dẫn tệp spec tạm khác mỗi lần chạy)
END_DATE_NONE = "NONE"              # --expect-before của lệnh hạn khi camp chưa có hạn (= writer END_DATE_NONE)
STRUCT_NETWORK = "GG"
CHANGE_LOOKBACK_DAYS = 14           # change_event live cho G12
_DONE_EVENTS = frozenset({
    T.LedgerEvent.INTENT, T.LedgerEvent.EXECUTED, T.LedgerEvent.ALREADY_APPLIED, T.LedgerEvent.ABORTED,
    T.LedgerEvent.REFUSED, T.LedgerEvent.FAILED, T.LedgerEvent.UNKNOWN, T.LedgerEvent.READBACK_MISMATCH,
})
_TERMINAL_AFTER_INTENT = frozenset(_DONE_EVENTS - {T.LedgerEvent.INTENT})
_WRITE_MODES = frozenset({T.Mode.APPROVE, T.Mode.AUTO})
# Mã từ chối của writer (P0b) cho thấy sổ/giấy phép bị đụng sau INTENT → KILL sản phẩm.
_LEDGER_TAMPER_REFUSALS = frozenset({"LEDGER_UNVERIFIED", "LEDGER_MISMATCH", "NOT_APPROVED_IN_LEDGER", "BAD_PERMIT",
                                     "PERMIT_USED", "ROOT_REDIRECTED"})


def _gau():
    import google_ads_update  # noqa: WPS433 — writer, chỉ executor nạp
    return google_ads_update


def _ledger():
    from uac_autopilot import ledger
    return ledger


# ----------------------------------------------------------------------------- client thật (máy giữ khoá)
class _LiveClient:
    """Google Ads thật — transport/creds của writer. Không có phương thức ghi."""

    REAL_GOOGLE = True      # writer: transport tới Google thật → từ chối ghi khi gốc repo bị đổi (CLAUDE_PROJECT_DIR)

    def __init__(self, creds: dict[str, Any], bot_identity: str):
        gau = _gau()
        self.creds = creds
        self.bot_identity = bot_identity
        self._transport = gau.requests_transport

    def transport(self, url, *, headers=None, json_body=None, data=None, timeout=60):
        return self._transport(url, headers=headers, json_body=json_body, data=data, timeout=timeout)

    def sleep(self, seconds: float) -> None:
        time.sleep(seconds)

    def _api(self, account: str):
        import registry
        gau = _gau()
        projects = registry._load("projects.json").get("projects") or {}
        return gau.Api(self.creds, account, gau.direct_access_accounts(projects), transport=self.transport,
                       sleep=self.sleep)

    def read_campaign(self, account: str, campaign_id: str) -> dict[str, Any]:
        return _gau().read_campaign(self._api(account), campaign_id)

    def read_ad(self, account: str, ad_id: str) -> dict[str, Any]:
        """Chữ + trạng thái LIVE của một ad (đúng dict của google_ads_update.read_ad) — đòn thay chữ (SPEC v2 §E)."""
        return _gau().read_ad(self._api(account), ad_id)

    def search(self, account: str, query: str) -> list[dict[str, Any]]:
        """Một truy vấn GAQL CHỈ ĐỌC (tìm tên đích, đọc ad group / cây của lệnh cấu trúc)."""
        return self._api(account).search(query)

    def read_campaign_labels(self, account: str, campaign_id: str) -> list[str]:
        """Nhãn LIVE của camp (truy vấn đọc campaign_label) — G01 pha thực thi chặn khi có claude-hold."""
        rows = self._api(account).search(
            f"SELECT campaign.id, label.name FROM campaign_label WHERE campaign.id = {int(campaign_id)}")
        return [str((r.get("label") or {}).get("name") or "") for r in rows if (r.get("label") or {}).get("name")]

    def read_change_events(self, account: str, campaign_id: Optional[str], since: datetime) -> list[dict[str, Any]]:
        import google_ads_pull as gp
        api = self._api(account)
        cond = f" AND campaign.id = {int(campaign_id)}" if campaign_id else ""
        q = (f"SELECT {', '.join(gp._CHANGE_FIELDS)} FROM change_event "
             f"WHERE change_event.change_date_time >= '{since.astimezone(timezone.utc):%Y-%m-%d %H:%M:%S}'{cond} "
             f"ORDER BY change_event.change_date_time DESC LIMIT {gp.CHANGE_LIMIT}")
        return [gp.build_change_row(x) for x in api.search(q)]


# Năng lực ghi của máy (D7) — engine tính TRƯỚC khi lập kế hoạch; khác WRITE_OK → lượt đó tối đa SHADOW, chỉ báo cáo,
# mã thoát 0 (không chết lượt, không cảnh báo hằng ngày). Google không có vai trò chìa đọc/ghi đo được mà không gửi lệnh
# ghi thật, nên READ_ONLY_KEY / KEY_ORG_UNSEEN (ASA) không áp cho UAC; NO_BOT_IDENTITY là trạng thái riêng của Google.
WRITE_OK = "WRITE_OK"
NOT_HOLDER = "NOT_HOLDER"
NO_HMAC = "NO_HMAC"
NO_WRITE_KEY = "NO_WRITE_KEY"
NO_BOT_IDENTITY = "NO_BOT_IDENTITY"
WRITE_CAPABILITIES = (WRITE_OK, NOT_HOLDER, NO_HMAC, NO_WRITE_KEY, NO_BOT_IDENTITY)


class WriteKeyMissing(T.ConfigError):
    """Máy giữ khoá sản phẩm nhưng không mở được chìa GHI Google Ads (`capability` = NO_WRITE_KEY | NO_BOT_IDENTITY).
    Là ConfigError (UacError) để CLI cũ vẫn bắt được; run.py bắt riêng → chế độ báo cáo, không chết lượt."""

    def __init__(self, capability: str, msg: str):
        super().__init__(msg)
        self.capability = capability


def _py_cmd() -> str:
    """Lệnh python để in trong hướng dẫn (Mac: python3) — autopilot_core.runner.py_cmd."""
    from autopilot_core.runner import py_cmd   # noqa: WPS433
    return py_cmd()


def live_client(policy: T.PolicyBundle) -> T.GoogleAdsClient:
    """Client thật (transport = google_ads_update.requests_transport, creds = load_creds()). Máy không giữ khoá
    (GG, sản phẩm) → NotRunnerError (tên lớp cũ). Thiếu / hỏng chìa Google Ads → WriteKeyMissing(NO_WRITE_KEY); chìa
    thiếu `bot_identity` → WriteKeyMissing(NO_BOT_IDENTITY) — google_ads_oauth.py tự ghi khi đăng nhập. Không bao giờ
    được gọi trong selftest."""
    from uac_autopilot import config
    if not config.is_runner(policy):
        raise T.NotRunnerError(f"Máy này không giữ khoá (GG, {getattr(policy, 'product', '?')}) trong sổ khoá "
                               "autopilot-claims — không mở client ghi Google Ads.")
    try:
        creds = _gau().load_creds()
    except Exception as exc:  # noqa: BLE001 — Refused(NO_CREDENTIALS) của writer / đọc lỗi
        code = str(getattr(exc, "code", "") or type(exc).__name__)
        raise WriteKeyMissing(NO_WRITE_KEY, f"Máy này chưa có chìa Google Ads dùng được ({code}): {exc}") from None
    bot = str(creds.get("bot_identity") or creds.get("user_email") or "").strip()
    if not bot:
        raise WriteKeyMissing(NO_BOT_IDENTITY,
                              "Chìa Google Ads của máy này chưa có `bot_identity` (email tài khoản đã đăng nhập) — "
                              f"không đối soát được change_event nên không ghi. Chạy lại `{_py_cmd()} "
                              "scripts/google_ads_oauth.py` trên máy này (tự ghi bot_identity); tới lúc đó chỉ báo cáo.")
    return _LiveClient(creds, bot)


# ----------------------------------------------------------------------------- dựng lệnh ghi
def _month_of(action: T.Action) -> str:
    m = T.ACTION_ID_RE.match(action.action_id or "")
    if not m:
        raise T.ConfigError(f"action_id '{action.action_id}' sai dạng.")
    d = m.group(2)
    return f"{d[:4]}-{d[4:6]}"


def to_write_request(action: T.Action, ctx: T.ProductCtx, control: T.ControlFile, *, actor: str,
                     month: Optional[str] = None) -> T.WriteRequest:
    """Action → WriteRequest (kpi = KPI tháng của ô cho target_cpa; currency = control.currency). `control` là bản
    HIỆU LỰC (config.effective_control): camp máy tạo đăng ký qua STRUCT_CREATED tra được như camp control khai.
    Lệnh cấu trúc: after / expect_before giữ nguyên giá trị theo hợp đồng sổ I5 (dict spec / dict thực thể / ngày)."""
    p = action.proposal
    if p.field is None:
        raise T.ConfigError(f"{action.action_id}: đề xuất MANUAL/phong bì không có trường ghi.")
    if p.product != ctx.code or control.product != ctx.code:
        raise T.ConfigError(f"{action.action_id}: sản phẩm của đề xuất/control không khớp {ctx.code}.")
    camp = control.campaigns.get(str(p.campaign_id))
    if camp is None or camp.customer_id != p.customer_id or camp.app_id != p.app_id:
        raise T.ConfigError(f"{action.action_id}: bộ ba (tài khoản, camp, app) không có trong control (bản hiệu lực).")
    if p.field not in camp.allowed_levers:
        raise T.ConfigError(f"{action.action_id}: đòn bẩy {p.field.value} không được phép trên camp {p.campaign_id}.")
    if not control.currency or (p.currency and p.currency.upper() != control.currency.upper()):
        raise T.ConfigError(f"{action.action_id}: tiền tệ đề xuất ({p.currency}) khác control ({control.currency}).")
    if T.is_struct_field(p.field):
        errs = T.validate_struct_values(p.field, p.before, p.after, campaign_id=str(p.campaign_id))
        if errs:
            raise T.ConfigError(f"{action.action_id}: lệnh cấu trúc sai hợp đồng sổ — " + "; ".join(errs[:3]))
        return T.WriteRequest(product=ctx.code, customer_id=p.customer_id, campaign_id=str(p.campaign_id),
                              field=p.field, after=T.money_or_status(p.field, p.after),
                              expect_before=T.money_or_status(p.field, p.before), currency=control.currency.upper(),
                              kpi=None, reason=f"{p.rule_id.value} {action.action_id}", action_id=action.action_id,
                              actor=actor)
    kpi = None
    text = None
    if p.field is T.Field.TEXT_ASSETS:
        b = p.before if isinstance(p.before, Mapping) else {}
        af = p.after if isinstance(p.after, Mapping) else {}
        tb, ta = b.get("texts"), af.get("texts")
        if not (isinstance(tb, list) and isinstance(ta, list) and b.get("ad_id") and b.get("ad_id") == af.get("ad_id")
                and b.get("field_type") == af.get("field_type")):
            raise T.ConfigError(f"{action.action_id}: lệnh thay chữ sai dạng (ad/loại/danh sách).")
        text = {"ad_id": str(b["ad_id"]), "field_type": str(b["field_type"]).upper(), "before": list(tb),
                "after": list(ta), "restore": p.rule_id in T.ROLLBACK_RULES}
    if p.field is T.Field.TARGET_CPA:
        cell = control.cells.get(p.cell or "")
        plan = cell.month_plan(month or _month_of(action)) if cell else None
        if plan is None or not plan.kpi_cpi or plan.kpi_cpi <= 0:
            raise T.ConfigError(f"{action.action_id}: ô {p.cell} thiếu KPI tháng — không ghi tCPA.")
        kpi = float(plan.kpi_cpi)
    return T.WriteRequest(product=ctx.code, customer_id=p.customer_id, campaign_id=str(p.campaign_id), field=p.field,
                          after=T.money_or_status(p.field, p.after), expect_before=T.money_or_status(p.field, p.before),
                          currency=control.currency.upper(), kpi=kpi, reason=f"{p.rule_id.value} {action.action_id}",
                          action_id=action.action_id, actor=actor, text=text)


def _num(v: Any) -> str:
    s = f"{float(v):.6f}".rstrip("0").rstrip(".")
    return s or "0"


TEXT_FILE_PLACEHOLDER = "<text-file>"      # argv dùng để băm dòng INTENT (đường dẫn tệp tạm khác mỗi lần chạy)


def _tail(argv: list[str], req: T.WriteRequest, real: bool) -> list[str]:
    argv += ["--currency", req.currency, "--reason", req.reason]
    argv += ["--action-id", req.action_id] if req.action_id else ["--manual-order", str(req.manual_order)]
    argv += ["--actor", req.actor or "unknown", "--json"]
    if real:
        argv.append(REAL_FLAG)
    return argv


def _struct_argv(req: T.WriteRequest, f: T.Field, *, real: bool, spec_file: Optional[str]) -> list[str]:
    """Cờ của writer cho lệnh cấu trúc (§A.5.1) — luôn kèm --campaign-id (camp nguồn / camp chứa / camp của thực thể).
    Executor chỉ đưa DỮ LIỆU (tệp spec, id, trạng thái, ngày), không có tên operation hay đường dẫn ghi (I2)."""
    argv = ["--product", req.product, "--account", req.customer_id, "--campaign-id", str(req.campaign_id)]
    if f in T.CREATE_FIELDS:
        argv += ["--clone-campaign" if f is T.Field.CAMPAIGN_CLONE else "--create-ad-group",
                 "--spec-file", spec_file or SPEC_FILE_PLACEHOLDER]
    elif f in T.ENTITY_STATUS_FIELDS:
        af = req.after if isinstance(req.after, Mapping) else {}
        bf = req.expect_before if isinstance(req.expect_before, Mapping) else {}
        if not af.get("ad_group_id") or (f is T.Field.AD_STATUS and not af.get("ad_id")):
            raise T.ConfigError("Lệnh trạng thái ad group / ad thiếu id thực thể.")
        argv += ["--ad-group-id", str(af["ad_group_id"])]
        if f is T.Field.AD_STATUS:
            argv += ["--ad-id", str(af["ad_id"]), "--ad-status", str(af.get("status") or "").upper()]
        else:
            argv += ["--ad-group-status", str(af.get("status") or "").upper()]
        argv += ["--expect-before", str(bf.get("status") or "").upper()]
    elif f is T.Field.END_DATE:
        argv += ["--end-date", str(req.after)[:10],
                 "--expect-before", str(req.expect_before)[:10] if req.expect_before else END_DATE_NONE]
    else:
        raise T.ConfigError(f"{f.value} không phải đòn cấu trúc.")
    return _tail(argv, req, real)


def writer_argv(req: T.WriteRequest, *, real: bool, text_file: Optional[str] = None,
                spec_file: Optional[str] = None) -> list[str]:
    """argv cho google_ads_update.build_parser(); real=False → không có cờ ghi thật (writer chỉ validateOnly).
    Lệnh thay chữ: `--text-swap --ad-id --field-type --text-file <json {before, after}>` (chữ KHÔNG đi qua dòng lệnh);
    `text_file=None` → đường dẫn giữ chỗ (chỉ để băm). Lệnh cấu trúc (SPEC v3): xem _struct_argv; `spec_file=None` →
    chỗ giữ chỗ SPEC_FILE_PLACEHOLDER (dòng INTENT băm argv này)."""
    f = T.Field(req.field)
    if bool(req.action_id) == bool(req.manual_order):
        raise T.ConfigError("WriteRequest phải có đúng MỘT trong action_id / manual_order.")
    if T.is_struct_field(f):
        return _struct_argv(req, f, real=real, spec_file=spec_file)
    argv = ["--product", req.product, "--account", req.customer_id, "--campaign-id", str(req.campaign_id)]
    if f is T.Field.TEXT_ASSETS:
        t = req.text or {}
        if not t.get("ad_id") or t.get("field_type") not in T.TEXT_FIELD_TYPES:
            raise T.ConfigError("Lệnh thay chữ thiếu ad_id / field_type.")
        argv += ["--text-swap", "--ad-id", str(t["ad_id"]), "--field-type", str(t["field_type"]),
                 "--text-file", text_file or TEXT_FILE_PLACEHOLDER]
        if t.get("restore"):
            argv.append("--text-restore")
        argv += ["--currency", req.currency, "--reason", req.reason]
        argv += ["--action-id", req.action_id] if req.action_id else ["--manual-order", str(req.manual_order)]
        argv += ["--actor", req.actor or "unknown", "--json"]
        if real:
            argv.append(REAL_FLAG)
        return argv
    if f is T.Field.STATUS:
        argv += ["--status", str(req.after).upper(), "--expect-before", str(req.expect_before).upper()]
    else:
        argv += [f"--{f.value.replace('_', '-')}", _num(req.after), "--expect-before", _num(req.expect_before)]
    argv += ["--currency", req.currency]
    if f is T.Field.TARGET_CPA:
        if req.kpi is None:
            raise T.ConfigError("Ghi tCPA bắt buộc có KPI (writer chặn tCPA > 1,2 × KPI).")
        argv += ["--kpi", _num(req.kpi)]
    argv += ["--reason", req.reason]
    argv += ["--action-id", req.action_id] if req.action_id else ["--manual-order", str(req.manual_order)]
    argv += ["--actor", req.actor or "unknown", "--json"]
    if real:
        argv.append(REAL_FLAG)
    return argv


def permit_for(argv: Sequence[str], key: bytes) -> str:
    """Giấy phép ghi thật = HMAC-SHA256(khoá `permit`, google_ads_update.permit_message(argv chưa có --permit)).
    Một cách chuẩn hoá duy nhất: writer kiểm lại bằng CHÍNH permit_message."""
    if not key:
        raise T.ConfigError("Thiếu khoá 'permit' — không cấp giấy phép ghi thật.")
    gau = _gau()
    return T.hmac_hex(key, gau.permit_message(gau.build_parser().parse_args(list(argv))))


def struct_permit_for(req: T.WriteRequest, key: bytes) -> str:
    """Giấy phép lệnh TẠO (I5) = HMAC(khoá `permit`, autopilot_core.structops.struct_permit_message({product,
    customer_id, campaign_id, field, spec_sha256, intent_key, action_id})) — writer kiểm bằng CHÍNH hàm lõi đó
    (hợp đồng types.struct_permit_fields). Thiếu trường → ConfigError (không cấp giấy phép)."""
    if not key:
        raise T.ConfigError("Thiếu khoá 'permit' — không cấp giấy phép ghi thật.")
    from autopilot_core import structops as S
    af = req.after if isinstance(req.after, Mapping) else {}
    line = {"field": T.Field(req.field).value, "after": af, "product": req.product, "customer_id": req.customer_id,
            "campaign_id": str(req.campaign_id), "action_id": req.action_id}
    try:
        msg = S.struct_permit_message(**T.struct_permit_fields(line))
    except ValueError as e:
        raise T.ConfigError(f"Không dựng được giấy phép lệnh tạo: {e}") from e
    return T.hmac_hex(key, msg)


NOT_CLAIM_HOLDER_OUTCOME = "NOT_CLAIM_HOLDER"


def claim_lost_now(code: str, gctx: Any) -> str:
    """SAFETY-6: "" khi máy VẪN giữ khoá (GG, MÃ) theo giờ thật (config.claim_hold fetch=False — ref đã fetch, không
    mạng); khác "" = lý do mất khoá. gctx.claim_hold None (selftest tiêm is_runner, không sổ khoá) → "" (không kiểm)."""
    if getattr(gctx, "claim_hold", None) is None:
        return ""
    from uac_autopilot import config
    try:
        r = config.claim_hold(code, fetch=False)
    except Exception as exc:  # noqa: BLE001 — đọc lỗi = không giữ
        return f"không đọc được sổ khoá ({type(exc).__name__})"
    if r is None or not getattr(r, "ok", False):
        return str(getattr(r, "reason", "") or "sổ khoá cho biết máy này không giữ khoá")[:300]
    return ""


def _writer_authz(keys: Mapping[str, bytes], *, is_runner: bool = False, control: Optional[T.ControlFile] = None,
                  month: Optional[str] = None, policy: Optional[T.PolicyBundle] = None,
                  hold: Any = None) -> dict[str, Callable[..., Any]]:
    """Nguồn uỷ quyền cho writer trong tiến trình = đúng khoá + sổ + control executor đang dùng (gốc giả của
    selftest cũng đi qua đây). Thiếu khoá → KeyError → writer từ chối. `is_runner` = gctx.run.is_runner = máy GIỮ
    KHOÁ (GG, sản phẩm) (executor đã kiểm ở _precheck; writer đọc qua `holds_claim`, tên cũ `is_runner`); `month` =
    tháng của action (cùng tháng KPI mà to_write_request dùng). `hold` = gctx.claim_hold (khoá đọc từ sổ khoá lúc mở
    phiên): có → writer hỏi LẠI config.holds_claim(fetch=False) theo GIỜ THẬT ngay trước MỖI lệnh ghi (SAFETY-6 — D3
    "kiểm claims.holds trước MỌI lệnh ghi"), không dùng bool chụp lúc mở phiên; None = selftest tiêm is_runner.

    SPEC v3 (I19): `control` là bản HIỆU LỰC (config.effective_control trên phần sổ đã kiểm HMAC) — writer tra camp
    máy tạo như camp control khai; kết quả control_terms mang `registered` / `struct_record` để writer kiểm I20 / I21.
    Hàm đổi khung (`cell_terms`, `ad_group_copy`, `copy_gate_v3`) uỷ cho hàm *_from_control của chính writer (khuôn
    `_RunnerAuthz`) trên đúng bản control này; writer chưa có hàm đó → LookupError → writer từ chối (đọc lỗi = từ chối)."""
    led = _ledger()

    def load_key(name: str) -> bytes:
        k = keys.get(name) if keys else None
        if not k:
            raise KeyError(name)
        return k

    def runner(code: str) -> bool:
        if not is_runner:               # = máy giữ khoá (GG, sản phẩm) lúc mở phiên — executor đã kiểm ở _precheck
            return False
        if hold is None:                # selftest tiêm is_runner (không có sổ khoá)
            return True
        from uac_autopilot import config
        # SAFETY-6: hỏi lại theo giờ thật mỗi lệnh ghi; SAFETY-4: ref sổ khoá cục bộ cũ hơn 15 phút (lượt MAIN kéo số
        # 20–45 phút) → lõi fetch lại một lần trước lệnh ghi (lỗi mạng → bản đã lưu)
        return bool(config.holds_claim(code, fetch=False, max_age_s=900))

    def _ctl(code: str) -> T.ControlFile:
        if control is None or control.product != code:
            raise T.ConfigError("executor không truyền control file của sản phẩm cho writer")
        return control

    def control_terms(code: str, account: str, campaign_id: str, field: str, now: datetime) -> dict[str, Any]:
        from uac_autopilot import config
        ctl = _ctl(code)
        return config.control_write_terms(ctl, customer_id=account, campaign_id=campaign_id, field=field,
                                          month=month or config.control_month(ctl, now))

    def _writer_fn(name: str) -> Callable[..., Any]:
        fn = getattr(_gau(), name, None)
        if not callable(fn):
            raise LookupError(f"writer chưa có hàm {name}")
        return fn

    def cell_terms(code: str, account: str, campaign_id: str, now: datetime) -> Any:
        return _writer_fn("cell_terms_from_control")(_ctl(code), account, campaign_id, now)

    def ad_group_copy(code: str, account: str, campaign_id: str, k: Any, lang: Any, headlines: Any,
                      descriptions: Any, terms: Any) -> Any:
        # chữ ký writer (gói U1): không nhận policy — sàn số dòng kiểm ở writer (AD_TEXT_COUNT); tích hợp Z 13/11/2026
        return _writer_fn("ad_group_copy_from_control")(_ctl(code), account, campaign_id, k=k, lang=lang,
                                                        headlines=headlines, descriptions=descriptions, terms=terms)

    def copy_gate_v3(code: str, account: str, campaign_id: str, field_type: str, before: list, after: list,
                     ad_group_id: Any, ad_group_scope_before: Any) -> list[str]:
        return _copy_gate_fn(control, policy)(code, account, campaign_id, field_type, before, after,
                                              ad_group_id=ad_group_id, ad_group_scope_before=ad_group_scope_before)

    return {"load_key": load_key, "read_ledger": led.read_consistent, "verify_chain": led.verify_chain,
            "is_runner": runner, "holds_claim": runner, "control_terms": control_terms,
            "copy_gate": _copy_gate_fn(control),
            "cell_terms": cell_terms, "ad_group_copy": ad_group_copy, "copy_gate_v3": copy_gate_v3}


def _copy_gate_fn(control: Optional[T.ControlFile], policy: Optional[T.PolicyBundle] = None
                  ) -> Callable[..., list[str]]:
    """Bộ kiểm chữ cho writer (lượt kiểm THỨ HAI của copy_gate, rep_35 §2) trên ĐÚNG control executor đang dùng.
    SPEC v3 §C.4.1 mục 6: writer truyền thêm (kw) `ad_group_id` + `ad_group_scope_before` (chữ đang chạy của cả ad
    group) → độ phủ key content theo ad group (copy_gate.writer_check)."""
    def copy_gate(code: str, account: str, campaign_id: str, field_type: str, before: list, after: list,
                  **kw: Any) -> list[str]:
        from uac_autopilot import copy_gate as CG
        if control is None or control.product != code:
            return ["executor không truyền control file của sản phẩm cho bộ kiểm chữ"]
        camp = (control.campaigns or {}).get(str(campaign_id))
        if camp is None or str(camp.customer_id) != str(account):
            return [f"camp {campaign_id} không thuộc tài khoản {account} trong control"]
        extra = {k: kw[k] for k in ("ad_group_id", "ad_group_scope_before") if kw.get(k) is not None}
        if policy is not None:
            extra["policy"] = policy
        return CG.writer_check(control, campaign_id=str(campaign_id), field_type=field_type, before=before, after=after,
                               **extra)
    return copy_gate


def _run_writer(req: T.WriteRequest, client: T.GoogleAdsClient, *, real: bool, now: datetime,
                keys: Optional[Mapping[str, bytes]] = None, is_runner: bool = False,
                control: Optional[T.ControlFile] = None, month: Optional[str] = None,
                policy: Optional[T.PolicyBundle] = None, hold: Any = None) -> tuple[int, dict[str, Any]]:
    """Một lượt writer (in-process). Lỗi ngoài dự kiến của chính lời gọi → outcome CRASH. Ghi thật: kèm --permit
    ký bằng khoá `permit` + nguồn uỷ quyền (khoá/sổ của executor) để writer đối chiếu sổ trước khi ghi. Lệnh cấu trúc
    chạy thử cũng nhận nguồn uỷ quyền trong tiến trình (control hiệu lực, cổng chữ, ô) — không lùi về nguồn thật."""
    import registry
    import shutil
    import tempfile
    gau = _gau()
    out, err = io.StringIO(), io.StringIO()
    tmpdir = None
    try:
        text_file = None
        spec_file = None
        f = T.Field(req.field)
        if f is T.Field.TEXT_ASSETS:
            # chữ đi qua TỆP tạm (không qua dòng lệnh); giấy phép băm danh sách chữ đọc từ chính tệp này
            tmpdir = tempfile.mkdtemp(prefix="uac_text_")
            text_file = str(Path(tmpdir) / "text.json")
            Path(text_file).write_text(json.dumps({"before": (req.text or {}).get("before"),
                                                   "after": (req.text or {}).get("after")}, ensure_ascii=False),
                                       encoding="utf-8")
        elif f in T.CREATE_FIELDS:
            # spec của lệnh tạo đi qua TỆP tạm (chỉ dữ liệu — I2); writer từ chối khoá lạ và băm lại spec
            spec = (req.after or {}).get("spec") if isinstance(req.after, Mapping) else None
            if not isinstance(spec, Mapping):
                raise T.ConfigError("Lệnh tạo không có spec.")
            tmpdir = tempfile.mkdtemp(prefix="uac_spec_")
            spec_file = str(Path(tmpdir) / "spec.json")
            Path(spec_file).write_text(json.dumps(dict(spec), ensure_ascii=False, sort_keys=True), encoding="utf-8")
        argv = writer_argv(req, real=real, text_file=text_file, spec_file=spec_file)
        authz = {"copy_gate": _copy_gate_fn(control)} if text_file else None
        if T.is_struct_field(f):
            authz = _writer_authz(keys or {}, is_runner=is_runner, control=control, month=month, policy=policy,
                                  hold=hold)
        if real:
            key = (keys or {}).get("permit", b"")
            permit = struct_permit_for(req, key) if f in T.CREATE_FIELDS else permit_for(argv, key)
            argv = argv + ["--permit", permit]
            authz = _writer_authz(keys or {}, is_runner=is_runner, control=control, month=month, policy=policy,
                                  hold=hold)
        ns = gau.build_parser().parse_args(argv)
        projects = registry._load("projects.json").get("projects") or {}
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code, rec = gau.execute(ns, transport=client.transport, sleep=client.sleep, projects=projects,
                                    creds=client.creds, env={}, now=now, out=out, err=err, authz=authz)
        return int(code), dict(rec or {})
    except (Exception, SystemExit) as exc:  # noqa: BLE001 — kể cả SystemExit của argparse
        return 4, {"outcome": "CRASH", "error": f"{type(exc).__name__}: {exc}", "request_ids": []}
    finally:
        if tmpdir is not None:
            shutil.rmtree(tmpdir, ignore_errors=True)


# ----------------------------------------------------------------------------- sổ
def _actor(gctx_or_run: Any) -> str:
    run = getattr(gctx_or_run, "run", gctx_or_run)
    return T.BOT_ACTOR_PREFIX + (getattr(run, "host", "") or platform.node() or "unknown-host")


def _hashes(gctx: Optional[T.GuardContext], action: Optional[T.Action] = None) -> dict[str, str]:
    comp = dict(getattr(getattr(gctx, "activation", None), "computed", None) or {})
    if action is not None:
        comp.setdefault("policy_sha", action.policy_sha)
        comp.setdefault("control_sha", action.control_sha)
    for k in ("control_sha", "policy_sha", "engine_sha", "approvers_sha"):
        comp.setdefault(k, "")
    return comp


def _append(code: str, entry: Mapping[str, Any], keys: Mapping[str, bytes], now: datetime) -> Any:
    key = keys.get("ledger") if keys else None
    if not key:
        raise T.LedgerError("Thiếu khoá 'ledger' — không ghi sổ, không thực thi.")
    return _ledger().append(code, entry, key=key, now=now)


def _entry(event: T.LedgerEvent, action: T.Action, run: T.RunContext, hashes: Mapping[str, str], *, actor: str,
           state: T.ActionState, **extra: Any) -> dict[str, Any]:
    e = _ledger().action_entry(event, action, run, hashes, actor=actor, **extra)
    e = dict(e)
    e["event"] = event.value
    e["state"] = state.value
    return e


def _read_lines(code: str) -> list[Mapping[str, Any]]:
    return list(_ledger().read(code))


def _verify(lines: list, keys: Mapping[str, bytes]) -> tuple[bool, str]:
    key = keys.get("ledger") if keys else None
    if not key:
        return False, "thiếu khoá 'ledger'"
    ok, seq, why = _ledger().verify_chain(lines, key)
    return bool(ok), (f"dòng {seq}: {why}" if not ok else "")


def _kill_on_disk(lines: Sequence[Mapping[str, Any]], code: str) -> Optional[str]:
    """Lệnh dừng còn hiệu lực theo sổ trên đĩa (KILL cuối chưa có RESUME sau nó)."""
    active = None
    for ln in lines:
        ev = ln.get("event")
        scope = str((ln.get("detail") or {}).get("scope") or ln.get("product") or "")
        if scope not in (code, "ALL") and ln.get("product") != code:
            continue
        if ev == T.LedgerEvent.KILL.value:
            active = ln.get("note") or (ln.get("detail") or {}).get("reason") or "KILL"
        elif ev == T.LedgerEvent.RESUME.value:
            active = None
    return active


def _events_for(lines: Sequence[Mapping[str, Any]], action_id: str) -> list[str]:
    return [str(ln.get("event")) for ln in lines if ln.get("action_id") == action_id]


# ----------------------------------------------------------------------------- kill + cảnh báo
def kill_product(code: str, reason: str, run: T.RunContext, *, key: bytes, by: str = "auto") -> None:
    """Ghi KILL (không cần điều kiện nào khác — dừng là chiều an toàn)."""
    actor = "system" if by == "auto" else f"human:{by}"
    _ledger().append(code, {"event": T.LedgerEvent.KILL.value, "product": code, "run_id": run.run_id,
                            "actor": actor, "note": reason,
                            "detail": {"scope": code, "by": by, "reason": reason, "source": "executor"}},
                     key=key, now=run.now)


def _alert(code: str, run: T.RunContext, keys: Mapping[str, bytes], now: datetime, alert: str, text: str, *,
           action_id: Optional[str] = None, p: str = "P1") -> None:
    try:
        _append(code, {"event": T.LedgerEvent.ALERT.value, "product": code, "run_id": run.run_id,
                       "action_id": action_id, "actor": "system", "note": text,
                       "detail": {"p": p, "code": alert, "text": text}}, keys, now)
    except Exception:  # noqa: BLE001 — cảnh báo hỏng không được làm hỏng chiều dừng
        pass


def kill_struct_entities(control: T.ControlFile, tree: Optional[T.LiveTree]) -> list[dict[str, Any]]:
    """Thực thể MÁY TẠO (đăng ký qua STRUCT_CREATED, control hiệu lực) còn có thể chi tiền theo cây live: camp
    ENABLED; ad group ENABLED trong camp ENABLED. Không có cây / không thấy trong cây → trạng thái "?" (vẫn liệt kê —
    đọc lỗi thì báo người, I8). Kèm ngày nền tảng tự dừng (end_date) khi có."""
    out: list[dict[str, Any]] = []
    camps = (tree.campaigns if tree is not None else {}) or {}
    for cid in sorted(control.campaigns or {}):
        mc = control.campaigns[cid]
        node = camps.get(cid)
        rec = mc.struct_record if isinstance(mc.struct_record, Mapping) else {}
        end = (node.end_date if node is not None else None) or rec.get("end_date")
        camp_st = str(node.status).upper() if node is not None and node.status else None
        if mc.registered and camp_st in (None, "ENABLED"):
            out.append({"kind": "camp", "id": cid, "campaign_id": cid, "status": camp_st or "?",
                        "name": (node.name if node is not None else None) or rec.get("name") or mc.name_hint or "",
                        "end_date": end})
        for ag in mc.ad_groups or ():
            if not ag.registered or camp_st not in (None, "ENABLED"):
                continue
            g = node.ad_groups.get(ag.ad_group_id) if node is not None else None
            st = str(g.status).upper() if g is not None and g.status else None
            if st in (None, "ENABLED"):
                out.append({"kind": "ad group", "id": ag.ad_group_id, "campaign_id": cid, "status": st or "?",
                            "name": (g.name if g is not None else None) or ag.name_hint or "", "end_date": end})
    return out


def _dmy(d: Any) -> str:
    try:
        return datetime.strptime(str(d)[:10], "%Y-%m-%d").strftime("%d/%m/%Y")
    except ValueError:
        return str(d)


def kill_struct_alert(control: T.ControlFile, tree: Optional[T.LiveTree], kill: Any,
                      extra: Iterable[Mapping[str, Any]] = ()) -> Optional[dict[str, Any]]:
    """I8 / §A.10: sản phẩm đang KILL mà còn thực thể máy tạo ENABLED → cảnh báo P1 (run.py gắn MỖI lượt): từng thực
    thể + ngày nền tảng tự dừng + việc tay. `extra` = thực thể máy tạo ENABLED KHÔNG còn trong control hiệu lực (run.py
    `orphan_machine_entities`, cùng khuôn kind/id/campaign_id/status/name/end_date) — vẫn phải có trong danh sách KILL.
    None khi không KILL hoặc không còn thực thể nào có thể chi."""
    if not getattr(kill, "active", False):
        return None
    ents = kill_struct_entities(control, tree)
    have = {(e["kind"], e["id"]) for e in ents}
    ents += [dict(e) for e in extra or () if (e.get("kind"), e.get("id")) not in have]
    if not ents:
        return None
    items = "; ".join(f"{e['kind']} {e['id']}" + (f" «{e['name']}»" if e["name"] else "")
                      + (f" (camp {e['campaign_id']})" if e["kind"] != "camp" else "")
                      + f" — trạng thái {e['status']}, "
                      + (f"nền tảng tự dừng ngày {_dmy(e['end_date'])}" if e["end_date"] else "không có ngày tự dừng")
                      for e in ents)
    orph = [e for e in ents if e.get("orphan")]
    text = (f"Sản phẩm đang DỪNG ({getattr(kill, 'reason', None) or 'KILL'}) nhưng còn {len(ents)} thực thể máy tạo có "
            f"thể đang chi tiền: {items}. Khi đang dừng máy không ghi được gì, kể cả tạm dừng — việc tay: tắt trên "
            "giao diện Google Ads" + (", hoặc gỡ dừng (TIEPTUC) để máy tự xử lý" if len(orph) < len(ents) else "")
            + ".")
    if orph:
        text += (f" Riêng {', '.join(str(e['kind']) + ' ' + str(e['id']) for e in orph)} không còn trong control hiệu "
                 "lực: chỉ tắt được bằng tay trên giao diện — gỡ dừng không giúp gì (máy vẫn không được phanh thực thể "
                 "ngoài control).")
    return {"p": "P1", "code": "KILL_MACHINE_ENTITIES", "text": text, "entities": [dict(e) for e in ents]}


# ----------------------------------------------------------------------------- live
def _live_units(cur: Mapping[str, Any], f: T.Field) -> Any:
    if f is T.Field.STATUS:
        return str(cur.get("status") or "").upper()
    micros = cur.get("tcpa_micros") if f is T.Field.TARGET_CPA else cur.get("budget_micros")
    return None if micros in (None, "") else int(micros) / MICROS


def _text_list(v: Any) -> Optional[list[str]]:
    if isinstance(v, Mapping):
        v = v.get("texts")
    return list(v) if isinstance(v, list) and all(isinstance(x, str) for x in v) else None


def _same(f: T.Field, a: Any, b: Any) -> bool:
    """Giá trị live `a` có bằng giá trị `b` (trước / đích của đề xuất) không — cùng luật so với writer.

    Lệnh cấu trúc (SPEC v3 §A.5.3-g): lệnh TẠO — live = {"found": id thực thể mang tên đích | None}; "đã áp" (so với
    after {spec…}) khi tìm thấy đúng tên đích, "còn như trước" (so với before {…, absent}) khi chưa có. Lệnh trạng thái
    ad group / ad — so id thực thể + trạng thái. Hạn camp — so ngày (None = không có hạn)."""
    if f in T.CREATE_FIELDS:
        found = (a or {}).get("found") if isinstance(a, Mapping) else None
        if isinstance(b, Mapping) and "absent" in b:
            return not found
        return bool(found)
    if f is T.Field.END_DATE:
        return str(a or "")[:10] == str(b or "")[:10]
    if f in T.ENTITY_STATUS_FIELDS:
        if not isinstance(a, Mapping) or not isinstance(b, Mapping):
            return False
        for k in ("ad_group_id", "ad_id"):
            if b.get(k) and str(a.get(k) or "") != str(b.get(k)):
                return False
        return str(a.get("status") or "").upper() == str(b.get("status") or "").upper()
    if a is None or b is None:
        return False
    if f is T.Field.TEXT_ASSETS:
        # so theo TẬP dòng sau chuẩn hoá (Google có thể đổi thứ tự khi trả về) — cùng luật với writer
        from uac_autopilot import copy_gate as CG
        la, lb = _text_list(a), _text_list(b)
        return la is not None and lb is not None and sorted(CG.key(x) for x in la) == sorted(CG.key(x) for x in lb)
    if f is T.Field.STATUS:
        return str(a).upper() == str(b).upper()
    return abs(float(a) - float(b)) * MICROS < 10_000      # cùng dung sai với writer (MONEY_TOLERANCE_MICROS)


def _search(client: T.GoogleAdsClient, account: str, query: str) -> list[dict[str, Any]]:
    """Một truy vấn GAQL CHỈ ĐỌC qua client (client thật: `search`; client giả không có `search` → đi đúng lớp Api
    của writer trên transport của client, như read_campaign của client giả). Lỗi → ném (đọc lỗi = từ chối)."""
    fn = getattr(client, "search", None)
    if callable(fn):
        return [dict(x) for x in fn(account, query)]
    gau = _gau()
    api = gau.Api(client.creds, account, set(getattr(client, "direct_accounts", None) or ()),
                  transport=client.transport, sleep=client.sleep)
    return [dict(x) for x in api.search(query)]


def _gaql_str(s: str) -> str:
    """Chuỗi trong nháy đơn của GAQL (tên do Python dựng — vẫn thoát \\ và ')."""
    return "'" + str(s).replace("\\", "\\\\").replace("'", "\\'") + "'"


def find_target(client: T.GoogleAdsClient, p: T.Proposal) -> Optional[str]:
    """Id thực thể đã mang TÊN ĐÍCH của lệnh tạo (I4): camp tìm trong cả tài khoản, ad group tìm trong camp chứa.
    None = chưa có. Đọc lỗi → ném."""
    f = T.Field(p.field)
    spec = (p.after or {}).get("spec") if isinstance(p.after, Mapping) else None
    name = T.spec_target_name(f, spec or {})
    if not name:
        raise T.ConfigError("lệnh tạo không có tên đích trong spec")
    if f is T.Field.CAMPAIGN_CLONE:
        rows = _search(client, p.customer_id,
                       "SELECT campaign.id, campaign.name, campaign.status FROM campaign "
                       f"WHERE campaign.name = {_gaql_str(name)}")
        ids = [str((r.get("campaign") or {}).get("id") or "") for r in rows
               if str((r.get("campaign") or {}).get("name") or "") == name]
    else:
        rows = _search(client, p.customer_id,
                       "SELECT ad_group.id, ad_group.name, ad_group.status, campaign.id FROM ad_group "
                       f"WHERE campaign.id = {int(p.campaign_id)} AND ad_group.name = {_gaql_str(name)}")
        ids = [str((r.get("adGroup") or {}).get("id") or "") for r in rows
               if str((r.get("adGroup") or {}).get("name") or "") == name]
    ids = [x for x in ids if x]
    return ids[0] if ids else None


def read_entity(client: T.GoogleAdsClient, p: T.Proposal) -> dict[str, Any]:
    """Trạng thái LIVE của ad group / ad đích của lệnh trạng thái: {"ad_group_id", ["ad_id"], "campaign_id",
    "status"}. Không thấy → ném (đọc lỗi = từ chối)."""
    f = T.Field(p.field)
    v = p.after if isinstance(p.after, Mapping) else {}
    ag = str(v.get("ad_group_id") or "")
    if f is T.Field.AD_GROUP_STATUS:
        rows = _search(client, p.customer_id,
                       "SELECT ad_group.id, ad_group.name, ad_group.status, campaign.id FROM ad_group "
                       f"WHERE ad_group.id = {int(ag)}")
        row = next((r for r in rows if str((r.get("adGroup") or {}).get("id") or "") == ag), None)
        if row is None:
            raise T.DataError(f"không thấy ad group {ag} trên live")
        return {"ad_group_id": ag, "campaign_id": str((row.get("campaign") or {}).get("id") or ""),
                "status": str((row.get("adGroup") or {}).get("status") or "").upper()}
    ad = str(v.get("ad_id") or "")
    rows = _search(client, p.customer_id,
                   "SELECT ad_group_ad.ad.id, ad_group_ad.status, ad_group.id, campaign.id FROM ad_group_ad "
                   f"WHERE ad_group_ad.ad.id = {int(ad)}")
    row = next((r for r in rows if str(((r.get("adGroupAd") or {}).get("ad") or {}).get("id") or "") == ad), None)
    if row is None:
        raise T.DataError(f"không thấy ad {ad} trên live")
    return {"ad_group_id": str((row.get("adGroup") or {}).get("id") or ""), "ad_id": ad,
            "campaign_id": str((row.get("campaign") or {}).get("id") or ""),
            "status": str((row.get("adGroupAd") or {}).get("status") or "").upper()}


def _read_live(action: T.Action, client: T.GoogleAdsClient) -> tuple[dict[str, Any], Any]:
    """(bản đọc live của camp [+ "ad" với lệnh chữ], giá trị live của trường). Lệnh chữ: giá trị = danh sách dòng
    live của đúng loại (HEADLINE/DESCRIPTION) của ad.

    Lệnh cấu trúc (SPEC v3 §A.5.3-g): camp = camp NGUỒN / CHỨA / của thực thể; lệnh tạo → thêm `target_found` (id
    thực thể đã mang tên đích hoặc None), giá trị = {"found": …}; lệnh trạng thái → thêm "ad_group" / "ad" (dict của
    read_entity), giá trị = {ad_group_id[, ad_id], status}; hạn camp → giá trị = "YYYY-MM-DD" | None."""
    p = action.proposal
    f = T.Field(p.field)
    cur = dict(client.read_campaign(p.customer_id, p.campaign_id))
    if f in T.CREATE_FIELDS:
        cur["target_found"] = find_target(client, p)
        return cur, {"found": cur["target_found"]}
    if f in T.ENTITY_STATUS_FIELDS:
        ent = read_entity(client, p)
        if ent["campaign_id"] != str(p.campaign_id):
            raise T.DataError(f"thực thể live thuộc camp {ent['campaign_id']!r}, không phải {p.campaign_id}")
        cur["ad_group" if f is T.Field.AD_GROUP_STATUS else "ad"] = ent
        val = {"ad_group_id": ent["ad_group_id"], "status": ent["status"]}
        if f is T.Field.AD_STATUS:
            val["ad_id"] = ent["ad_id"]
        return cur, val
    if f is T.Field.END_DATE:
        if "end_date" not in cur:
            raise T.DataError("bản đọc live của camp không có hạn (end_date_time)")
        return cur, (str(cur.get("end_date"))[:10] if cur.get("end_date") else None)
    if f is not T.Field.TEXT_ASSETS:
        return cur, _live_units(cur, f)
    b = p.before if isinstance(p.before, Mapping) else {}
    ad = dict(client.read_ad(p.customer_id, str(b.get("ad_id") or "")))
    cur["ad"] = ad
    key = "headlines" if str(b.get("field_type") or "").upper() == "HEADLINE" else "descriptions"
    live = ad.get(key)
    return cur, (list(live) if isinstance(live, list) else None)


def _change_rows(raw: Sequence[Mapping[str, Any]], customer_id: str, bot_identity: str) -> list[T.ChangeEventRow]:
    out = []
    bot = (bot_identity or "").strip().lower()

    def money(v):
        try:
            return None if v in (None, "") else float(v)
        except (TypeError, ValueError):
            return None

    for r in raw or []:
        try:
            ts = datetime.strptime(str(r.get("change_date_time") or "")[:19], "%Y-%m-%d %H:%M:%S").replace(
                tzinfo=timezone.utc)
        except ValueError:
            continue
        user = str(r.get("user_email") or "").strip().lower()
        out.append(T.ChangeEventRow(ts=ts, customer_id=customer_id, campaign_id=str(r.get("campaign.id") or ""),
                                    resource_type=str(r.get("change_resource_type") or ""),
                                    operation=str(r.get("resource_change_operation") or ""),
                                    client_type=str(r.get("client_type") or ""), user_hash=T.sha256_hex(user),
                                    is_bot=bool(bot) and user == bot, changed_fields=str(r.get("changed_fields") or ""),
                                    old_tcpa=money(r.get("old_tcpa")), new_tcpa=money(r.get("new_tcpa")),
                                    old_budget=money(r.get("old_budget")), new_budget=money(r.get("new_budget")),
                                    change_event=str(r.get("change_event") or ""),
                                    resource_name=str(r.get("change_resource_name") or "")))
    return out


# ----------------------------------------------------------------------------- kết quả
def _result(action: T.Action, state: T.ActionState, outcome: str, code: int = -1, *, rec: Optional[dict] = None,
            before_live: Any = None, after_live: Any = None, kill: bool = False, message: str = "") -> T.ExecResult:
    rec = rec or {}
    return T.ExecResult(action_id=action.action_id, state=state, writer_outcome=outcome, exit_code=code,
                        refusal=rec.get("refusal"), before_live=before_live, after_live=after_live,
                        request_ids=list(rec.get("request_ids") or []), writer_record=rec, kill=kill, message=message)


def _state_for(rec: Mapping[str, Any]) -> T.ActionState:
    outcome = str(rec.get("outcome") or "CRASH")
    if outcome == "REFUSED" and rec.get("refusal") == "CAS_MISMATCH":
        return T.ActionState.ABORTED
    return T.WRITER_OUTCOME_TO_STATE.get(outcome, T.ActionState.UNKNOWN)


_RN_CAMPAIGN = re.compile(r"^customers/\d+/campaigns/(\d+)$")
_RN_AD_GROUP = re.compile(r"^customers/\d+/adGroups/(\d+)$")
_RN_AD = re.compile(r"^customers/\d+/adGroupAds/(\d+)~(\d+)$")
_HEX64 = re.compile(r"^[0-9a-f]{64}$")


def created_ids(resource_names: Sequence[Any]) -> dict[str, list[str]]:
    """Id camp / ad group / ad mới từ resource name writer trả (mutateOperationResponses) — định dạng của Google."""
    out: dict[str, list[str]] = {"campaigns": [], "ad_groups": [], "ads": []}
    for rn in resource_names or []:
        s = str(rn or "")
        for key, rx, grp in (("campaigns", _RN_CAMPAIGN, 1), ("ad_groups", _RN_AD_GROUP, 1), ("ads", _RN_AD, 2)):
            m = rx.match(s)
            if m and m.group(grp) not in out[key]:
                out[key].append(m.group(grp))
    return out


def struct_created_detail(action: T.Action, control: T.ControlFile, rec: Mapping[str, Any], *,
                          found: Optional[str] = None, container_status: Optional[str] = None) -> dict[str, Any]:
    """`detail` của dòng STRUCT_CREATED (đủ structops.STRUCT_CREATED_FIELDS, §A.7) cho một lệnh tạo đã áp. Id lấy từ
    `resource_names` writer trả (hoặc `found` = id thực thể đã mang tên đích khi lệnh "đã áp" vì tìm thấy tên).
    Thiếu / thừa id thực thể đỉnh → ValueError (không đăng ký mơ hồ)."""
    from autopilot_core import structops as S
    p = action.proposal
    f = T.Field(p.field)
    after = p.after if isinstance(p.after, Mapping) else {}
    spec = dict(after.get("spec") or {})
    ev = p.evidence or {}
    rns = [str(x) for x in (rec.get("resource_names") or []) if x]
    ids = created_ids(rns)
    created = rec.get("created") if isinstance(rec.get("created"), Mapping) else {}
    ags_spec = [x for x in (spec.get("ad_groups") or []) if isinstance(x, Mapping)]
    kc: list[str] = []
    for ag in ags_spec:
        for k in ag.get("key_content") or []:
            if str(k) not in kc:
                kc.append(str(k))
    langs = {str(ag.get("language") or "").strip().lower() for ag in ags_spec if ag.get("language")}
    decl = (control.campaigns or {}).get(str(p.campaign_id))
    if f is T.Field.CAMPAIGN_CLONE:
        camps = ids["campaigns"] or [str(x) for x in [created.get("campaign_id"), found] if x][:1]
        if len(camps) != 1:
            raise ValueError(f"lệnh nhân bản phải sinh đúng một camp (thấy {camps})")
        campaign_id, source, cell = camps[0], str(spec.get("source_campaign_id") or p.campaign_id), \
            str(spec.get("cell") or p.cell or "")
        daily = spec.get("daily_budget")
        end = spec.get("end_date")
        status = "PAUSED"
        ag_ids = ids["ad_groups"]
    else:
        ag_ids = ids["ad_groups"] or [str(x) for x in (created.get("ad_group_ids") or [])] or ([str(found)] if found
                                                                                               else [])
        if len(ag_ids) != 1:
            raise ValueError(f"lệnh tạo ad group phải sinh đúng một ad group (thấy {ag_ids})")
        campaign_id, source = str(p.campaign_id), None
        cell = (decl.cell if decl is not None else None) or str(p.cell or "")
        daily, end = None, None
        status = "ENABLED" if str(container_status or "").upper() == "PAUSED" else "PAUSED"
    gen = ev.get("generation") or spec.get("generation") or (ev.get("intent") or {}).get("generation") or 1
    purpose = str(spec.get("purpose") or ("thematic" if f is T.Field.CAMPAIGN_CLONE else "key_content"))
    tree = rec.get("tree_sha256")
    d = {"action_id": action.action_id, "intent_key": str(after.get("intent_key") or ""), "network": STRUCT_NETWORK,
         "kind": f.value, "account": str(p.customer_id), "campaign_id": campaign_id, "ad_group_ids": list(ag_ids),
         "ad_ids": list(ids["ads"]), "keyword_ids": [], "resource_names": rns, "source_campaign_id": source,
         "cell": cell or None, "purpose": purpose, "test_id": (str(spec["test_id"]).upper() if spec.get("test_id")
                                                                 else None),
         "key_content": kc, "language": (langs.pop() if len(langs) == 1 else None),
         "name": T.spec_target_name(f, spec) or "", "created_status": status,
         "daily_budget": float(daily) if daily is not None else None,
         "end_date": str(end)[:10] if end else None,
         "app_id": str(((spec.get("expect_source") or {}).get("app_id")) or (decl.app_id if decl else p.app_id)),
         "tree_sha256": tree if isinstance(tree, str) and _HEX64.match(tree) else None,
         "generation": int(gen), "allowed_levers": [str(x) for x in (ev.get("allowed_levers") or [])]}
    errs = S.validate_struct_record(d)
    if errs:
        raise ValueError("bản ghi STRUCT_CREATED sai hợp đồng: " + "; ".join(errs[:3]))
    return d


def _finish(code: str, action: T.Action, gctx: T.GuardContext, keys: Mapping[str, bytes], now: datetime,
            state: T.ActionState, outcome: str, exit_code: int, *, rec: Optional[dict] = None, note: str = "",
            before_live: Any = None, after_live: Any = None, readback_ok: Optional[bool] = None,
            validate: Optional[str] = None, guards: Optional[list[T.GuardResult]] = None,
            force_kill: bool = False, struct_ctx: Optional[Mapping[str, Any]] = None) -> T.ExecResult:
    """Đúng MỘT dòng kết thúc sau INTENT (+ KILL/ALERT khi cần, + ROLLED_BACK trên cha, + account_state).

    Lệnh TẠO đã áp (EXECUTED / ALREADY_APPLIED): dòng kết thúc mang detail.tree_sha256 + detail.resource_names (writer
    trả — chỉ lưu vết, I5), rồi MỘT dòng STRUCT_CREATED (detail đủ §A.7). `struct_ctx` = {"found": id thực thể đã mang
    tên đích, "container_status": trạng thái live của camp chứa}. Không dựng được bản ghi → cảnh báo P1 (thực thể tạo
    ở trạng thái không chi tiền, máy không quản / không bật được nó tới khi người đối soát); ghi sổ lỗi → KILL."""
    rec = rec or {}
    run = gctx.run
    event = T.LedgerEvent(state.value) if state.value in T.LedgerEvent.__members__ else T.LedgerEvent.FAILED
    extra: dict[str, Any] = {
        "google": {"request_ids": list(rec.get("request_ids") or []), "validate": validate or rec.get("validate"),
                   "outcome": outcome, "exit_code": exit_code, "refusal": rec.get("refusal")},
        "readback": {"ok": readback_ok, "value": after_live},
        "note": note or str(rec.get("error") or ""),
        "detail": {"before_live": before_live, "writer_error": rec.get("error"),
                   "attempt_retries": rec.get("attempt_retries")},
    }
    is_create = action.proposal.field is not None and T.Field(action.proposal.field) in T.CREATE_FIELDS
    applied = state in (T.ActionState.EXECUTED, T.ActionState.ALREADY_APPLIED)
    if is_create and (applied or rec.get("resource_names")):
        extra["detail"]["tree_sha256"] = rec.get("tree_sha256")
        extra["detail"]["resource_names"] = [str(x) for x in (rec.get("resource_names") or []) if x]
    if guards is not None:
        extra["guards"] = [T.to_jsonable(g) for g in guards]
    kill = state in T.KILL_ON_STATES or force_kill
    try:
        _append(code, _entry(event, action, run, _hashes(gctx, action), actor=_actor(gctx), state=state, **extra),
                keys, now)
    except Exception as exc:  # noqa: BLE001 — không ghi được dòng kết thúc = trạng thái không rõ → dừng
        kill = True
        note = f"{note} | không ghi được dòng kết thúc: {type(exc).__name__}: {exc}"
    if is_create and applied and not kill:
        sc = dict(struct_ctx or {})
        try:
            det = struct_created_detail(action, gctx.control, rec, found=sc.get("found"),
                                        container_status=sc.get("container_status"))
        except Exception as exc:  # noqa: BLE001 — thực thể ở trạng thái không chi tiền: báo người, không đăng ký mơ hồ
            det = None
            _alert(code, run, keys, now, "STRUCT_CREATED_MISSING",
                   f"{action.action_id}: đã tạo nhưng không dựng được bản ghi đăng ký ({exc}) — thực thể ở trạng thái "
                   "không chi tiền, máy không quản nó; người đối soát.", action_id=action.action_id)
        if det is not None:
            try:
                _append(code, {"event": T.LedgerEvent.STRUCT_CREATED.value, "product": code, "run_id": run.run_id,
                               "campaign_id": det["campaign_id"], "actor": _actor(gctx),
                               "note": f"Máy tạo {det['kind']} '{det['name']}' ({action.action_id})", "detail": det},
                        keys, now)
            except Exception as exc:  # noqa: BLE001 — không ghi được bản đăng ký = sổ không rõ → dừng
                kill = True
                note = f"{note} | không ghi được dòng STRUCT_CREATED: {type(exc).__name__}: {exc}"
    if state in (T.ActionState.EXECUTED, T.ActionState.ALREADY_APPLIED):
        p = action.proposal
        if p.parent_id and p.rule_id in T.ROLLBACK_RULES:
            parent = gctx.ledger.actions.get(p.parent_id)
            if parent is not None and T.can_transition(parent.state, T.ActionState.ROLLED_BACK):
                try:
                    _append(code, _entry(T.LedgerEvent.ROLLED_BACK, parent, run, _hashes(gctx, parent),
                                         actor=_actor(gctx), state=T.ActionState.ROLLED_BACK,
                                         note=f"Đã hoàn bằng {action.action_id}",
                                         detail={"by": action.action_id}), keys, now)
                except Exception:  # noqa: BLE001
                    pass
        if state is T.ActionState.EXECUTED and keys.get("account"):
            try:
                from uac_autopilot import account_state
                account_state.record_change(p.customer_id, code, action.action_id, now, key=keys["account"])
            except Exception as exc:  # noqa: BLE001 — bộ đếm hỏng: báo, không đảo kết quả đã ghi
                _alert(code, run, keys, now, "ACCOUNT_STATE", f"Không ghi được bộ đếm cấp tài khoản: {exc}",
                       action_id=action.action_id, p="P2")
    if kill:
        why = (f"{action.action_id}: {state.value} ({outcome}) — dừng sản phẩm, KHÔNG ghi sửa; người đối soát "
               "rồi TIEPTUC.")
        try:
            kill_product(code, why, run, key=keys.get("ledger", b""))
        except Exception:  # noqa: BLE001
            pass
        _alert(code, run, keys, now, state.value, why, action_id=action.action_id)
    return _result(action, state, outcome, exit_code, rec=rec, before_live=before_live, after_live=after_live,
                   kill=kill, message=note)


# ----------------------------------------------------------------------------- validate / thực thi
def validate_action(action: T.Action, gctx: T.GuardContext, client: T.GoogleAdsClient) -> T.ExecResult:
    """Chạy writer KHÔNG có cờ ghi thật (Google validateOnly) — dùng cho G23 và cho P1 shadow 'validate mọi đề xuất'."""
    now = gctx.run.now
    try:
        req = to_write_request(action, gctx.ctx, gctx.control, actor=_actor(gctx), month=gctx.run.as_of.strftime("%Y-%m"))
    except T.UacError as exc:
        return _result(action, T.ActionState.REFUSED, "REFUSED", 2, message=str(exc))
    code, rec = _run_writer(req, client, real=False, now=now, control=gctx.control, policy=gctx.policy)
    outcome = str(rec.get("outcome") or "CRASH")
    if outcome == "DRY_RUN_OK":
        return _result(action, action.state, outcome, code, rec=rec, before_live=rec.get("before"),
                       message="validateOnly đạt")
    return _result(action, _state_for(rec), outcome, code, rec=rec, before_live=rec.get("before"),
                   message=str(rec.get("error") or ""))


def _effective(action: T.Action, gctx: T.GuardContext) -> T.Mode:
    camp = gctx.control.campaigns.get(str(action.proposal.campaign_id))
    return T.mode_min(gctx.effective_mode, gctx.control.mode, camp.mode if camp else T.Mode.OFF)


def _approve_mode_auto_ok(action: T.Action) -> bool:
    """Ở chế độ APPROVE, lớp AUTO được chạy khi: chiều an toàn (phanh / hoàn chiều giảm / PACING_CUT — khớp G02 và
    classify.initial_state) HOẶC người đã DUYET/HOAN (bản ghi duyệt gắn trên action)."""
    try:
        from uac_autopilot import guards
        if guards._is_safety_down(action.proposal):
            return True
    except Exception:  # noqa: BLE001 — đọc lỗi = không miễn
        return False
    for r in action.approvals or []:
        try:
            if T.ApprovalVerb(r.verb) in (T.ApprovalVerb.DUYET, T.ApprovalVerb.HOAN):
                return True
        except (ValueError, TypeError):
            continue
    return False


# Thuộc tính gắn thêm của GuardContext (không phải trường dataclass) mà run.py điền và guard đọc — _carry giữ chúng
GCTX_EXTRAS = ("settings", "tree", "claim_hold", "worktree_dirty", "account_holders", "api_holders", "engine_selfcheck",
               "account_changes_live")


API_CLIENT_TYPE = "GOOGLE_ADS_API"


def account_api_writes_today(client: Any, account: str, gctx: T.GuardContext) -> Optional[int]:
    """SAFETY-7 (15/11/2026): số lần GHI qua API trên CẢ tài khoản trong ngày tài khoản hiện tại — đọc LIVE lịch sử thay
    đổi của Google (change_event, mọi chiến dịch, client GOOGLE_ADS_API: chìa bot của MỌI máy + công cụ API khác — chiều
    thận trọng). Một lần ghi = một (người dùng, chiến dịch, giây). Nguồn CHUNG cho trần caps.per_account_day: máy vào sau
    trong ngày / máy vừa bàn giao / máy còn lại khi máy kia rời đi đều thấy phần các máy khác đã dùng (bộ đếm cục bộ của
    máy chỉ đếm lệnh của chính nó). Đọc lỗi → None (G16 giữ trần chia theo số máy như trước)."""
    try:
        from uac_autopilot import guards as _G
        tz = _G._account_tz(gctx)
        day = gctx.run.as_of
        start = datetime(day.year, day.month, day.day, tzinfo=tz).astimezone(timezone.utc)
        raw = client.read_change_events(str(account), None, start)
    except Exception:  # noqa: BLE001
        return None
    seen: set[tuple[str, str, str]] = set()
    for r in raw or []:
        if str(r.get("client_type") or "").upper() != API_CLIENT_TYPE:
            continue
        ts = str(r.get("change_date_time") or "")[:19]
        if not ts:
            continue
        seen.add((str(r.get("user_email") or "").strip().lower(), str(r.get("campaign.id") or ""), ts))
    return len(seen)


def _carry(gctx: T.GuardContext, **kw: Any) -> T.GuardContext:
    """dataclasses.replace giữ cả thuộc tính gắn thêm (GCTX_EXTRAS): `settings` (ảnh chụp cài đặt camp mà guard đọc),
    `tree` (cây live camp → ad group → ad của SPEC v3, G28 / classify đọc) và các thuộc tính nhiều máy của D3/D5/D7
    (`claim_hold` G03, `worktree_dirty` G05, `account_holders` G16, `api_holders` G24, `engine_selfcheck` G04)."""
    g = dataclasses.replace(gctx, **kw)
    for extra in GCTX_EXTRAS:
        if hasattr(gctx, extra):
            setattr(g, extra, getattr(gctx, extra))
    return g


def _precheck(action: T.Action, gctx: T.GuardContext, keys: Mapping[str, bytes]) -> Optional[str]:
    """Lý do KHÔNG đụng Google (không ghi sổ) — None = được đi tiếp."""
    p = action.proposal
    code = gctx.ctx.code
    if p.product != code or gctx.control.product != code:
        return "đề xuất không thuộc sản phẩm đang chạy"
    mode = _effective(action, gctx)
    if mode not in _WRITE_MODES:
        return f"chế độ hiệu lực {mode.value} — không ghi (SHADOW/OFF không bao giờ gọi writer)"
    if action.classification.action_class is T.ActionClass.AUTO and mode is not T.Mode.AUTO \
            and not (mode is T.Mode.APPROVE and _approve_mode_auto_ok(action)):
        return ("hành động AUTO ở chế độ APPROVE chỉ chạy khi là phanh/hoàn chiều giảm/cắt nhịp hoặc đã có "
                "DUYET/HOAN của người")
    if action.classification.action_class in (T.ActionClass.MANUAL, T.ActionClass.FORBIDDEN):
        return f"lớp {action.classification.action_class.value} không bao giờ được ghi"
    if not gctx.run.is_runner or gctx.run.dry_run:
        return "máy không giữ khoá sản phẩm (sổ khoá autopilot-claims) / lượt chạy thử — không ghi"
    if p.field is None:
        return "đề xuất không có trường ghi"
    if not keys or not keys.get("ledger"):
        return "thiếu khoá 'ledger'"
    if not keys.get("permit"):
        return "thiếu khoá 'permit' — writer không nhận lệnh ghi thật không có giấy phép"
    return None


def execute_action(action: T.Action, gctx: T.GuardContext, client: T.GoogleAdsClient, *,
                   keys: Mapping[str, bytes], now: datetime,
                   notify: Optional[Callable[[T.Action, T.ExecResult], None]] = None) -> T.ExecResult:
    """Trọn trình tự (1)–(7). Map outcome writer bằng types.WRITER_OUTCOME_TO_STATE (refusal CAS_MISMATCH → ABORTED).
    Trạng thái trong types.KILL_ON_STATES → ghi KILL sản phẩm + ALERT. Không bao giờ thử ghi lần hai sau UNKNOWN.

    `notify(action, result)` (tuỳ chọn): gửi biên nhận sau khi đã ghi sổ — lỗi của nó không đổi kết quả."""
    code = gctx.ctx.code
    run = gctx.run
    why = _precheck(action, gctx, keys)
    if why:
        return _result(action, action.state, "NOT_EXECUTED", -1, message=why)
    if action.state is T.ActionState.INTENT:
        return _recover_one(code, action, gctx, client, keys=keys, now=now)
    if action.state is not T.ActionState.APPROVED:
        return _result(action, action.state, "SKIPPED", -1, message=f"trạng thái {action.state.value} — không chạy")
    if not gctx.ledger.chain_ok:
        _safe_kill(code, "Chuỗi băm sổ hỏng — dừng sản phẩm", run, keys)
        return _result(action, action.state, "LEDGER_BROKEN", -1, kill=True, message="chuỗi sổ hỏng")
    # (0) sổ trên đĩa: chuỗi HMAC + idempotent
    try:
        lines = _read_lines(code)
        ok, why = _verify(lines, keys)
    except Exception as exc:  # noqa: BLE001 — đọc lỗi = từ chối
        ok, why, lines = False, f"{type(exc).__name__}: {exc}", []
    if not ok:
        _safe_kill(code, f"Sổ máy không qua kiểm chuỗi HMAC ({why}) — dừng sản phẩm", run, keys)
        return _result(action, action.state, "LEDGER_BROKEN", -1, kill=True, message=why)
    # Dòng kết thúc theo CẢ event lẫn state (VETO/TUCHOI/hết hạn của người có thể vừa vào sổ sau khi lượt này nạp
    # sổ) — cùng tập với writer, để executor không ghi INTENT cho action writer chắc chắn sẽ từ chối.
    terminal = {e.value for e in _DONE_EVENTS} | set(_gau().LEDGER_TERMINAL_EVENTS)
    done = {str(ln.get(k) or "") for ln in lines if ln.get("action_id") == action.action_id
            for k in ("event", "state")} & terminal
    if done:
        return _result(action, action.state, "SKIPPED", -1,
                       message=f"{action.action_id} đã có dòng {', '.join(sorted(done))} — không chạy lại")
    kill_why = _kill_on_disk(lines, code)
    if kill_why or gctx.ledger.kill.active:
        return _result(action, action.state, "KILLED", -1, message=f"sản phẩm đang dừng: {kill_why or gctx.ledger.kill.reason}")
    # G19 (khung giờ) trước INTENT: hoãn thì để nguyên APPROVED cho lượt sau
    deferred = _time_guard(action, gctx)
    if deferred is not None and deferred.outcome is not T.GuardOutcome.PASS:
        return _result(action, action.state, "DEFERRED", -1, message=deferred.reason)
    try:
        req = to_write_request(action, gctx.ctx, gctx.control, actor=_actor(gctx), month=run.as_of.strftime("%Y-%m"))
    except T.UacError as exc:
        return _result(action, action.state, "NOT_EXECUTED", -1, message=str(exc))
    # (1) INTENT
    try:
        _append(code, _entry(T.LedgerEvent.INTENT, action, run, _hashes(gctx, action), actor=_actor(gctx),
                             state=T.ActionState.INTENT, note=req.reason,
                             detail={"argv_sha256": T.sha256_hex(T.canonical_json(writer_argv(req, real=True)))}),
                keys, now)
    except Exception as exc:  # noqa: BLE001 — không có WAL thì không ghi
        return _result(action, action.state, "NO_INTENT", -1, message=f"không ghi được dòng ý định: {exc}")
    f = action.proposal.field
    # (2) kill
    lines = _safe_read(code)
    kill_why = _kill_on_disk(lines, code) if lines is not None else "không đọc lại được sổ"
    if kill_why or _global_kill(gctx):
        return _finish(code, action, gctx, keys, now, T.ActionState.ABORTED, "KILLED", -1,
                       note=f"Dừng trước khi ghi: {kill_why or 'công tắc dừng toàn cục'}")
    # (3) live + so-và-đặt + guard
    try:
        cur, live = _read_live(action, client)
        # nhãn camp đọc LIVE (người gắn claude-hold sau lượt kéo số vẫn phải chặn được lệnh này — G01)
        cur["labels"] = list(client.read_campaign_labels(action.proposal.customer_id, action.proposal.campaign_id))
    except Exception as exc:  # noqa: BLE001
        return _finish(code, action, gctx, keys, now, T.ActionState.ABORTED, "READ_FAILED", -1,
                       note=f"Không đọc được giá trị/nhãn live ({type(exc).__name__}) — đọc lỗi = từ chối")
    # lệnh tạo: tên đích + trạng thái camp chứa (STRUCT_CREATED ghi created_status của ad group mới)
    sctx = {"found": (live or {}).get("found") if isinstance(live, Mapping) else None,
            "container_status": cur.get("status")}
    if _same(f, live, action.proposal.after):
        return _finish(code, action, gctx, keys, now, T.ActionState.ALREADY_APPLIED, "ALREADY_APPLIED", 0,
                       note=("Tên đích đã có trên live — đăng ký thực thể, không tạo lần hai (I4)"
                             if f in T.CREATE_FIELDS else "Giá trị live đã bằng giá trị đích — không gửi lệnh ghi"),
                       before_live=live, after_live=live, readback_ok=True, struct_ctx=sctx)
    if not _same(f, live, action.proposal.before):
        return _finish(code, action, gctx, keys, now, T.ActionState.ABORTED, "CAS_MISMATCH", 2,
                       note=f"G18: live {live} khác giá trị trước đã lên kế hoạch {action.proposal.before} — huỷ, "
                            "lập lại kế hoạch", before_live=live)
    try:
        since = now - timedelta(days=CHANGE_LOOKBACK_DAYS)
        ce = _change_rows(client.read_change_events(action.proposal.customer_id, action.proposal.campaign_id, since),
                          action.proposal.customer_id, client.bot_identity)
    except Exception as exc:  # noqa: BLE001
        return _finish(code, action, gctx, keys, now, T.ActionState.ABORTED, "READ_FAILED", -1,
                       note=f"Không đọc được change_event live ({type(exc).__name__}) — đọc lỗi = từ chối",
                       before_live=live)
    # (4) validate_only
    code_v, rec_v = _run_writer(req, client, real=False, now=now, keys=keys, is_runner=gctx.run.is_runner,
                                control=gctx.control, month=_month_of(action), policy=gctx.policy,
                                hold=getattr(gctx, "claim_hold", None))
    outcome_v = str(rec_v.get("outcome") or "CRASH")
    if outcome_v != "DRY_RUN_OK":
        st = _state_for(rec_v)
        if st in (T.ActionState.UNKNOWN, T.ActionState.READBACK_MISMATCH):
            st = T.ActionState.FAILED          # validateOnly không bao giờ đổi giá trị
        return _finish(code, action, gctx, keys, now, st, outcome_v, code_v, rec=rec_v, before_live=live,
                       validate=str(rec_v.get("validate")), note=f"validateOnly không đạt: {rec_v.get('error') or outcome_v}")
    vres = _result(action, action.state, outcome_v, code_v, rec=rec_v, before_live=live)
    gx = _carry(gctx, live=dict(cur), live_change_events=ce, validate_result=vres, validated_at=now)
    # SAFETY-7: bộ đếm CHUNG cấp tài khoản (lịch sử thay đổi live — mọi máy) cho G16 pha EXECUTE
    acct_live = account_api_writes_today(client, action.proposal.customer_id, gctx)
    gx.account_changes_live = ({str(action.proposal.customer_id): acct_live}   # type: ignore[attr-defined]
                               if acct_live is not None else None)
    gx.ledger = _with_state(gctx.ledger, action.action_id, T.ActionState.INTENT)
    # chạy lại TOÀN BỘ guard pha EXECUTE (không dừng sớm)
    try:
        from uac_autopilot import guards
        results = list(guards.evaluate(action, gx, T.Phase.EXECUTE))
    except Exception as exc:  # noqa: BLE001 — guard lỗi = chặn
        results = [T.GuardResult(T.GuardId.G24, T.GuardOutcome.BLOCK, f"guard lỗi: {type(exc).__name__}: {exc}",
                                 phase=T.Phase.EXECUTE)]
    summ = T.summarize_guards(results)
    if not summ.passed:
        bad = summ.blocked + summ.deferred
        return _finish(code, action, gctx, keys, now, T.ActionState.ABORTED, "GUARD_BLOCKED", 2,
                       note="Guard pha thực thi chặn: " + "; ".join(f"{g.guard_id.value} {g.reason}" for g in bad),
                       before_live=live, guards=results, validate="OK")
    # quota API (phần an toàn chỉ cho chiều giảm)
    quota = _reserve(action, gctx, keys, now)
    if quota:
        return _finish(code, action, gctx, keys, now, T.ActionState.ABORTED, "NO_QUOTA", -1, note=quota,
                       before_live=live, guards=results, validate="OK")
    # kiểm dừng lần cuối ngay trước lệnh ghi: sổ trên đĩa + công tắc dừng CHUNG đọc LẠI từ đĩa (không dùng bản chụp
    # policy lúc mở phiên — kill_switch / kill_networks vừa tới máy vẫn chặn lệnh còn lại của lượt)
    lines = _safe_read(code)
    kill_why = _kill_on_disk(lines, code) if lines is not None else "không đọc lại được sổ"
    if not kill_why:
        kill_why = _core_kill_now()
    if kill_why:
        return _finish(code, action, gctx, keys, now, T.ActionState.ABORTED, "KILLED", -1,
                       note=f"Dừng ngay trước khi ghi: {kill_why}", before_live=live, validate="OK")
    # SAFETY-6: khoá sản phẩm hỏi LẠI theo giờ thật ngay trước lệnh ghi (lượt dài mở khi khoá còn vài phút; máy khác
    # takeover sau khi khoá hết hạn) — không dựa vào bool chụp lúc mở phiên
    lost = claim_lost_now(code, gctx)
    if lost:
        return _finish(code, action, gctx, keys, now, T.ActionState.ABORTED, NOT_CLAIM_HOLDER_OUTCOME, -1,
                       note=f"Không còn giữ khoá sản phẩm ngay trước khi ghi: {lost}", before_live=live, validate="OK")
    # (5)–(6) một lệnh ghi; writer tự đọc lại
    code_r, rec_r = _run_writer(req, client, real=True, now=now, keys=keys, is_runner=gctx.run.is_runner,
                                control=gctx.control, month=_month_of(action), policy=gctx.policy,
                                hold=getattr(gctx, "claim_hold", None))
    outcome = str(rec_r.get("outcome") or "CRASH")
    st = _state_for(rec_r)
    after_live = rec_r.get("readback")
    note = ""
    if outcome == "CRASH" or st not in T.ALLOWED_TRANSITIONS[T.ActionState.INTENT]:
        st, after_live, note = _reconcile_after_crash(action, client, rec_r)
    elif st is T.ActionState.FAILED and outcome == "API_ERROR":
        note = "Google từ chối lệnh ghi; giá trị live không đổi"
    # writer thấy sổ/giấy phép không khớp ngay trước lệnh ghi = sổ bị đụng giữa chừng → dừng sản phẩm
    tampered = outcome == "REFUSED" and rec_r.get("refusal") in _LEDGER_TAMPER_REFUSALS
    if tampered and rec_r.get("refusal") == "NOT_APPROVED_IN_LEDGER" and _human_closed_after_intent(code, action, keys):
        # người vừa VETO/TUCHOI (hoặc máy vừa cho hết hạn) bằng dòng sổ HỢP LỆ chen vào sau INTENT: đây là thắng
        # đua hợp lệ, không phải sổ bị đụng → huỷ lệnh này, KHÔNG dừng cả sản phẩm.
        tampered = False
        st = T.ActionState.ABORTED
        note = "Người duyệt vừa chặn/từ chối (hoặc đề xuất vừa hết hạn) ngay trước lệnh ghi — huỷ, không ghi"
    if tampered:
        note = f"Writer từ chối ({rec_r.get('refusal')}): sổ máy/giấy phép không khớp ngay trước lệnh ghi — dừng"
    res = _finish(code, action, gctx, keys, now, st, outcome, code_r, rec=rec_r, before_live=live,
                  after_live=after_live, readback_ok=(st in (T.ActionState.EXECUTED, T.ActionState.ALREADY_APPLIED)),
                  validate="OK", guards=results, note=note, force_kill=tampered,
                  struct_ctx={"container_status": cur.get("status"),
                              "found": (rec_r.get("found") or rec_r.get("target_found"))})
    if notify is not None and res.state in (T.ActionState.EXECUTED, T.ActionState.ALREADY_APPLIED):
        try:
            notify(action, res)
        except Exception as exc:  # noqa: BLE001
            _alert(code, run, keys, now, "RECEIPT_FAILED", f"Không gửi được biên nhận {action.action_id}: {exc}",
                   action_id=action.action_id, p="P2")
    return res


_HUMAN_CLOSE_EVENTS = frozenset({"VETOED", "REJECTED", "EXPIRED", "STALE", "SUPERSEDED"})


def _human_closed_after_intent(code: str, action: T.Action, keys: Mapping[str, bytes]) -> bool:
    """Sổ trên đĩa qua kiểm chuỗi HMAC VÀ sau dòng INTENT cuối của action có dòng đóng hợp lệ (VETO/TUCHOI/hết hạn/
    cũ/bị thay). Đọc lỗi hoặc chuỗi hỏng → False (xử như sổ bị đụng)."""
    try:
        lines = _read_lines(code)
        ok, _why = _verify(lines, keys)
    except Exception:  # noqa: BLE001 — đọc lỗi = coi như bị đụng
        return False
    if not ok:
        return False
    mine = [ln for ln in lines if ln.get("action_id") == action.action_id]
    last_intent = max((i for i, ln in enumerate(mine) if ln.get("event") == T.LedgerEvent.INTENT.value), default=-1)
    if last_intent < 0:
        return False
    return any(str(ln.get("event") or "") in _HUMAN_CLOSE_EVENTS for ln in mine[last_intent + 1:])


def _reconcile_after_crash(action: T.Action, client: T.GoogleAdsClient, rec: Mapping[str, Any]
                           ) -> tuple[T.ActionState, Any, str]:
    """Writer CRASH/kết quả lạ sau INTENT: KHÔNG gửi lại; đọc live một lần để ghi bằng chứng — vẫn UNKNOWN + KILL
    trừ khi live còn nguyên giá trị trước VÀ writer báo chưa gửi (CRASH trước bước ghi)."""
    f = action.proposal.field
    try:
        live = _read_live(action, client)[1]
    except Exception:  # noqa: BLE001
        return T.ActionState.UNKNOWN, None, "Writer lỗi và không đọc lại được live — trạng thái chưa rõ, dừng"
    if rec.get("applied") is False and _same(f, live, action.proposal.before):
        return T.ActionState.FAILED, live, "Writer lỗi trước khi gửi; live còn nguyên giá trị trước"
    return T.ActionState.UNKNOWN, live, f"Writer lỗi ({rec.get('error')}); live = {live} — chưa rõ, dừng để đối soát"


def _with_state(state: T.LedgerState, action_id: str, st: T.ActionState) -> T.LedgerState:
    acts = dict(state.actions)
    if action_id in acts:
        acts[action_id] = dataclasses.replace(acts[action_id], state=st)
    return dataclasses.replace(state, actions=acts)


def _time_guard(action: T.Action, gctx: T.GuardContext) -> Optional[T.GuardResult]:
    try:
        import inspect
        from uac_autopilot import guards
        fn = guards.GUARDS[T.GuardId.G19]
        try:
            n_params = len(inspect.signature(fn).parameters)
        except (TypeError, ValueError):
            n_params = 3
        return fn(action, gctx, T.Phase.EXECUTE) if n_params >= 3 else fn(action, gctx)
    except Exception as exc:  # noqa: BLE001 — đọc lỗi = từ chối (hoãn)
        return T.GuardResult(T.GuardId.G19, T.GuardOutcome.DEFER, f"không kiểm được khung giờ: {type(exc).__name__}",
                             phase=T.Phase.EXECUTE)


def _reserve(action: T.Action, gctx: T.GuardContext, keys: Mapping[str, bytes], now: datetime) -> Optional[str]:
    p = action.proposal
    text_fwd = p.field is not None and T.is_text_field(p.field) and p.rule_id not in T.ROLLBACK_RULES
    create = p.field is not None and T.Field(p.field) in T.CREATE_FIELDS
    purpose = "normal" if (p.is_increase or text_fwd or create) else "safety"
    ops = API_OPS_PER_STRUCT_WRITE if (p.field is not None and T.is_struct_field(p.field)) else API_OPS_PER_WRITE
    try:
        from uac_autopilot import account_state
        ok = account_state.reserve_api_ops(ops, day=gctx.run.as_of, purpose=purpose,
                                           policy=gctx.policy, key=keys.get("account", b""))
    except Exception as exc:  # noqa: BLE001
        return f"G24: không giữ chỗ được quota API ({type(exc).__name__}) — đọc lỗi = từ chối"
    return None if ok else "G24: hết quota API trong ngày"


def _global_kill(gctx: T.GuardContext) -> bool:
    return bool((gctx.policy.global_ or {}).get("kill_switch")) or gctx.control.mode is T.Mode.OFF


CORE_NETWORK = "GG"   # mã network của engine này (autopilot_core.networks)


def _core_kill_now() -> Optional[str]:
    """Công tắc dừng chung config/autopilot_core.json đọc lại NGAY (đọc lỗi = dừng). None = không dừng."""
    try:
        from autopilot_core import settings as CS
        from uac_autopilot import config
        killed, why = CS.network_killed(config._registry().repo_root(), CORE_NETWORK)
    except Exception as exc:  # noqa: BLE001 — đọc lỗi = coi như dừng
        return f"không đọc được công tắc dừng chung: {type(exc).__name__}: {exc}"
    return (why or "công tắc dừng chung") if killed else None


def _safe_read(code: str) -> Optional[list]:
    try:
        return _read_lines(code)
    except Exception:  # noqa: BLE001
        return None


def _safe_kill(code: str, reason: str, run: T.RunContext, keys: Mapping[str, bytes]) -> None:
    try:
        kill_product(code, reason, run, key=keys.get("ledger", b""))
    except Exception:  # noqa: BLE001 — sổ hỏng có thể không nhận dòng; người gọi vẫn thấy kill=True
        pass


# ----------------------------------------------------------------------------- khôi phục WAL
def _recover_one(code: str, action: T.Action, gctx: T.GuardContext, client: T.GoogleAdsClient, *,
                 keys: Mapping[str, bytes], now: datetime) -> T.ExecResult:
    lines = _safe_read(code)
    if lines is not None:
        evs = set(_events_for(lines, action.action_id))
        if evs & {e.value for e in _TERMINAL_AFTER_INTENT}:
            return _result(action, action.state, "SKIPPED", -1, message="đã có dòng kết thúc")
    f = action.proposal.field
    try:
        live = _read_live(action, client)[1]
    except Exception as exc:  # noqa: BLE001
        return _finish(code, action, gctx, keys, now, T.ActionState.UNKNOWN, "RECOVER_READ_FAILED", 4,
                       note=f"Khôi phục WAL: không đọc được live ({type(exc).__name__})")
    if _same(f, live, action.proposal.after):
        return _finish(code, action, gctx, keys, now, T.ActionState.ALREADY_APPLIED, "RECOVERED_APPLIED", 0,
                       note="Khôi phục WAL: live = giá trị đích", before_live=live, after_live=live, readback_ok=True,
                       struct_ctx={"found": (live or {}).get("found") if isinstance(live, Mapping) else None})
    if _same(f, live, action.proposal.before):
        return _finish(code, action, gctx, keys, now, T.ActionState.FAILED, "RECOVERED_NOT_SENT", 0,
                       note="Khôi phục WAL: live còn giá trị trước — coi như chưa gửi", before_live=live,
                       after_live=live)
    return _finish(code, action, gctx, keys, now, T.ActionState.UNKNOWN, "RECOVER_MISMATCH", 4,
                   note=f"Khôi phục WAL: live = {live}, khác cả trước lẫn đích — dừng để đối soát",
                   before_live=live, after_live=live)


def recover_intents(code: str, ledger: T.LedgerState, client: T.GoogleAdsClient, *, keys: Mapping[str, bytes],
                    now: datetime, run: T.RunContext, gctx: Optional[T.GuardContext] = None) -> list[T.ExecResult]:
    """Khôi phục WAL: action ở INTENT mà không có dòng kết thúc → đọc live: = after → ALREADY_APPLIED;
    = before → FAILED (chưa gửi); khác cả hai → UNKNOWN + KILL. Không bao giờ gửi lệnh ghi."""
    out = []
    for aid in sorted(ledger.actions):
        a = ledger.actions[aid]
        if a.state is not T.ActionState.INTENT or a.proposal.product != code or a.proposal.field is None:
            continue
        g = gctx or _min_gctx(code, ledger, run)
        out.append(_recover_one(code, a, _carry(g, run=run, ledger=ledger), client, keys=keys, now=now))
    return out


def _min_gctx(code: str, ledger: T.LedgerState, run: T.RunContext) -> T.GuardContext:
    """GuardContext tối thiểu cho khôi phục (chỉ dùng run/ledger/activation để ghi sổ)."""
    ctx = T.ProductCtx(code=code, name=code, accounts=[], app_ids={})
    ctrl = T.ControlFile(product=code, mode=T.Mode.OFF, currency="", time_zone=None, accounts=[], cells={},
                         campaigns={}, approver_tiers={}, recipients={})
    act = T.Activation(status=T.ActivationStatus.UNVERIFIABLE, computed={}, declared={}, ledger=None)
    pol = T.PolicyBundle(product=code, global_={}, params={}, sha="")
    return T.GuardContext(run=run, ctx=ctx, control=ctrl, policy=pol, activation=act, ledger=ledger, integrity=None,
                          metrics={}, cells={}, quality={}, freeze_windows=[], account_changes_today={},
                          api_ops_left=None, effective_mode=T.Mode.OFF)


def advance_context(g: T.GuardContext, action: T.Action, res: T.ExecResult, now: datetime) -> T.GuardContext:
    """GuardContext sau một lệnh đã áp trong CÙNG lượt — để G15/G16 của lệnh kế tiếp đếm nó (sổ, bộ đếm tài khoản,
    ngân sách/tCPA của camp, dự phóng tháng của ô). Chỉ cộng THÊM (phía chặt); đọc lỗi → giữ phần đã cập nhật."""
    p = action.proposal
    g = _carry(g)
    # (1) sổ: action này đã ghi (đếm vào _bot_writes với mốc executed_at = now)
    acts = dict(g.ledger.actions)
    acts[action.action_id] = dataclasses.replace(action, state=res.state, executed_at=now.isoformat(timespec="seconds"),
                                                 executed_after=p.after)
    g.ledger = dataclasses.replace(g.ledger, actions=acts)
    # (2) bộ đếm cấp tài khoản hôm nay
    if res.state is not T.ActionState.ALREADY_APPLIED:
        counts = dict(g.account_changes_today or {})
        counts[p.customer_id] = int(counts.get(p.customer_id, 0)) + 1
        g.account_changes_today = counts
    cid = str(p.campaign_id)
    m = (g.metrics or {}).get(cid)
    delta = None
    if m is not None or (p.field is not None and (T.is_struct_field(p.field) or p.rule_id in T.STRUCT_RULES)):
        # lệnh đổi khung (bật camp / ad group máy tạo): Δ chi lấy evidence.delta_spend_day — camp máy tạo có thể chưa có
        # chỉ số camp nào
        try:
            from uac_autopilot import guards
            delta = guards.spend_delta_day(p, m)
        except Exception:  # noqa: BLE001
            delta = None
    if m is not None:
        mets = dict(g.metrics)
        if p.field is T.Field.DAILY_BUDGET:
            mets[cid] = dataclasses.replace(m, budget=float(p.after))
        elif p.field is T.Field.TARGET_CPA:
            mets[cid] = dataclasses.replace(m, tcpa=float(p.after))
        g.metrics = mets
    # (3) dự phóng tháng của ô: chỉ cộng phần TĂNG chi (giảm không nới trần cho lệnh sau)
    cm = (g.cells or {}).get(p.cell) if p.cell else None
    used = 0.0
    if cm is not None and delta is not None and delta > 0 and p.field is not None \
            and (T.is_struct_field(p.field) or p.rule_id in T.STRUCT_RULES):
        # money F3: bật camp test — phần giữ chỗ đã nằm trong dự phóng ô; chỉ cộng phần vượt, giữ chỗ đó coi như đã dùng
        used = T.test_reserve_offset(p, cm)
    ext_used = T.extend_offset(p, cm, m) if cm is not None and delta is not None and delta > 0 else 0.0
    if cm is not None and delta is not None and (delta > 0 or used > 0):
        add = max(0.0, delta - used - ext_used)     # T_EXTEND: chi camp test đang chạy đã có trong dự phóng (vòng chốt)
        remaining = max(0, int(cm.days_in_month or 0) - int(cm.days_elapsed or 0))
        proj = cm.projected_month_spend
        if proj is None:
            proj = float(cm.spend_mtd or 0.0) + remaining * float(cm.expected_spend_day or 0.0)
        cells = dict(g.cells)
        new = dataclasses.replace(cm, projected_month_spend=float(proj) + remaining * add,
                                  expected_spend_day=float(cm.expected_spend_day or 0.0) + add)
        for k in ("test_reserved_daily", "test_reserve_unspent_daily"):       # thuộc tính giữ chỗ (stats.apply_test_reserve)
            if hasattr(cm, k):
                setattr(new, k, getattr(cm, k))
        if used > 0:                                                            # giữ chỗ đã dùng — lệnh sau không dùng lại
            left = getattr(cm, "test_reserve_unspent_daily", None)
            new.test_reserve_unspent_daily = max(0.0, float(left if left is not None else  # type: ignore[attr-defined]
                                                            getattr(cm, "test_reserved_daily", 0.0) or 0.0) - used)
        cells[p.cell] = new
        g.cells = cells
    return g


def execute_due(code: str, run: T.RunContext, gctx_base: T.GuardContext, client: T.GoogleAdsClient, *,
                keys: Mapping[str, bytes], now: datetime, only: Optional[Sequence[str]] = None,
                notify: Optional[Callable[[T.Action, T.ExecResult], None]] = None) -> list[T.ExecResult]:
    """Chạy mọi action APPROVED tới lượt (G19 DEFER thì để lượt sau), lần lượt, mỗi camp ≤ 1; giữ ledger.run_lock.

    Cặp R8: lệnh CỘNG (parent_id = lệnh CẮT) chỉ chạy khi lệnh cắt đã EXECUTED/ALREADY_APPLIED."""
    out: list[T.ExecResult] = []
    try:
        lock = _ledger().run_lock(code)
        lock.__enter__()
    except Exception as exc:  # noqa: BLE001 — khoá đang bị giữ / lỗi = không chạy
        return [T.ExecResult(action_id=None, state=T.ActionState.ABORTED, writer_outcome="LOCKED", exit_code=-1,
                             message=f"G03: không giữ được khoá độc quyền ({exc})")]
    try:
        g = _carry(gctx_base, lock_held=True, run=run)
        rec = recover_intents(code, g.ledger, client, keys=keys, now=now, run=run, gctx=g)
        out.extend(rec)
        if any(r.kill for r in rec):
            return out
        touched: set[str] = set()
        done_ok: set[str] = {aid for aid, a in g.ledger.actions.items() if a.state in T.APPLIED_STATES}
        for aid in sorted(g.ledger.actions):
            a = g.ledger.actions[aid]
            if a.state is not T.ActionState.APPROVED or (only and aid not in only):
                continue
            cid = str(a.proposal.campaign_id)
            if cid in touched:
                continue
            if a.proposal.rule_id is T.RuleId.R8_REALLOC_ADD and (not a.proposal.parent_id
                                                                  or a.proposal.parent_id not in done_ok):
                continue
            r = execute_action(a, g, client, keys=keys, now=now, notify=notify)
            out.append(r)
            if r.writer_outcome not in ("DEFERRED", "SKIPPED", "NOT_EXECUTED", "KILLED"):
                touched.add(cid)
            if r.state in T.APPLIED_STATES:
                done_ok.add(aid)
            if r.state in T.APPLIED_STATES or r.state is T.ActionState.INTENT:
                # lệnh đã áp phải được G15/G16 của lệnh KẾ TIẾP trong cùng lượt nhìn thấy
                g = advance_context(g, a, r, now)
            if r.kill or r.writer_outcome in ("KILLED", "LEDGER_BROKEN"):
                break
    finally:
        try:
            lock.__exit__(None, None, None)
        except Exception:  # noqa: BLE001
            pass
    return out
