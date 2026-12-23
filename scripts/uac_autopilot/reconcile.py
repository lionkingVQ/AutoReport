"""reconcile — đối soát sổ ↔ change_event; phát hiện người sửa và tự động hoá của Google. Chủ: approvals-exec.

Hợp đồng: contract.md §4.14. Thuần trên dòng sổ + change_event đã nạp (facts) hoặc đọc live (client).
Lệch = DỪNG TOÀN BỘ sản phẩm (kill=True):
- change_event của bot (user = bot_identity, client_type GOOGLE_ADS_API) không có dòng sổ EXECUTED/ALREADY_APPLIED;
- sổ EXECUTED mà sau global.reconcile_executed_grace_hours không có change_event tương ứng;
- thay đổi qua API bởi user KHÁC bot (→ P1).
client_type ∈ global.automation_client_types → cảnh báo + đóng băng camp đó (không KILL).

`mismatches` mang thêm mục không-dừng `reverted_by_human` (người sửa lại giá trị bot vừa đặt) với `kill: False`;
`ReconcileResult.kill` chỉ bật bởi mục có `kill: True`.

SPEC v3 §A.5.3-i (LuongTD 11/11/2026 — máy được tạo / tạm dừng, KHÔNG BAO GIỜ xoá):
- `control` là bản HIỆU LỰC (config.effective_control): phạm vi = camp được quản (kể cả camp máy tạo) + camp trên sổ
  + camp trong STRUCT_CREATED / resource_names của dòng tạo;
- ghép NHIỀU-MỘT: mọi change_event của bot có change_resource_name thuộc `detail.resource_names` của MỘT dòng tạo
  (EXECUTED / ALREADY_APPLIED / UNKNOWN / READBACK_MISMATCH), operation ∈ {CREATE, UPDATE}, trong cửa sổ thời gian →
  khớp CÙNG dòng đó; CREATE trên đúng thực thể đã đăng ký (STRUCT_CREATED) cũng khớp (thực thể "đăng ký" sau khi tìm
  thấy tên đích, I4);
- lệnh trạng thái ad group / ad khớp change_event AD_GROUP / AD_GROUP_AD của đúng thực thể; lệnh hạn khớp CAMPAIGN có
  `end_date`;
- change_event của bot có operation REMOVE → `bot_remove` → KILL + P1 (máy không bao giờ xoá). SAFETY-8: thao tác XOÁ
  qua API của danh tính KHÁC bot máy này (kể cả bot máy giữ khoá trước) cũng `bot_remove` — không bao giờ ghép
  former_bot.

D4 nhiều máy (14/11/2026): sau khi máy này NHẬP bản sao sổ của máy giữ khoá trước (dòng IMPORT), change_event qua API
của bot máy CŨ (danh tính khác bot máy này → trước đây `api_non_bot` → DỪNG) mà khớp một dòng ghi ĐÃ NHẬP (ts ≤ dòng
IMPORT mới nhất; cùng camp + đòn + giá trị + cửa sổ thời gian, hoặc resource_names của dòng tạo) → KHÔNG phải người sửa,
không DỪNG: ghép vào dòng đó (dòng EXECUTED đã nhập không bị coi là "thực thi mà không có change_event") + ghi vào
`ReconcileResult.former_bot` (báo cáo nêu). Không khớp dòng nào → vẫn `api_non_bot` (fail-closed: người kiểm chìa).
"""
from __future__ import annotations

import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402

API_CLIENT = "GOOGLE_ADS_API"
MATCH_BEFORE = timedelta(minutes=10)      # change_event có thể ghi giờ sớm hơn dòng kết thúc của sổ vài phút
MATCH_AFTER = timedelta(hours=2)
COVERAGE_DAYS = 29                        # cửa sổ change_event của facts (30 ngày)
AUTOMATION_FREEZE_DAYS = 14               # mặc định khi policy không khai cooldown_days.human_lever
_WROTE = frozenset({T.LedgerEvent.EXECUTED.value, T.LedgerEvent.ALREADY_APPLIED.value,
                    T.LedgerEvent.UNKNOWN.value, T.LedgerEvent.READBACK_MISMATCH.value})
_DEFAULT_AUTOMATION = ("RECOMMENDATIONS", "RECOMMENDATIONS_SUBSCRIPTION", "AUTOMATED_RULE", "SCRIPTS", "INTERNAL_TOOL")
_DEFAULT_HUMAN = ("GOOGLE_ADS_WEB_CLIENT", "GOOGLE_ADS_MOBILE_APP", "GOOGLE_ADS_EDITOR")
STRUCT_MATCH_OPS = frozenset({"CREATE", "UPDATE"})       # ghép nhiều-một của lệnh tạo
REMOVE_OP = "RE" + "MOVE"                                # operation xoá của change_event (ghép chuỗi — xem SPEC Luật chung)
_RN_RE = re.compile(r"^customers/\d+/([A-Za-z]+)/([0-9]+)(?:~([0-9]+))?$")
_CREATE_FIELDS = frozenset(f.value for f in T.CREATE_FIELDS)


def _g(policy: Optional[T.PolicyBundle], key: str, default: Any) -> Any:
    g = (policy.global_ if policy is not None else None) or {}
    v = g.get(key)
    return default if v is None else v


def _ids(bot_identities: Iterable[str]) -> set[str]:
    out = set()
    for b in bot_identities or []:
        b = str(b or "").strip().lower()
        if not b:
            continue
        out.add(b)
        if not T.SHA256_RE.match(b):
            out.add(T.sha256_hex(b))
    return out


def classify_actor(row: T.ChangeEventRow, *, bot_identities: Iterable[str], policy: T.PolicyBundle) -> str:
    """'bot' | 'human' | 'google_auto' | 'api_other' | 'unknown'.

    Danh tính bot chỉ hợp lệ qua API; danh tính bot dùng ở giao diện = có người cầm chìa bot → 'api_other' (DỪNG)."""
    ct = str(row.client_type or "").upper()
    auto = {str(x).upper() for x in _g(policy, "automation_client_types", _DEFAULT_AUTOMATION)}
    human = {str(x).upper() for x in _g(policy, "human_client_types", _DEFAULT_HUMAN)}
    is_bot = bool(row.is_bot) or (row.user_hash or "").lower() in _ids(bot_identities)
    if ct in auto:
        return "google_auto"
    if is_bot:
        return "bot" if ct == API_CLIENT else "api_other"
    if ct == API_CLIENT:
        return "api_other"
    if ct in human:
        return "human"
    return "unknown"


def lever_of(row: T.ChangeEventRow) -> str:
    rt = str(row.resource_type or "").upper()
    cf = str(row.changed_fields or "").lower()
    if rt == "CAMPAIGN_BUDGET":
        return T.Field.DAILY_BUDGET.value
    if rt == "CAMPAIGN":
        if "target_cpa" in cf or "targetcpa" in cf:
            return T.Field.TARGET_CPA.value
        if "end_date" in cf or "enddate" in cf:
            return T.Field.END_DATE.value
        if "status" in cf:
            return T.Field.STATUS.value
        return "other"
    if rt.startswith("AD_GROUP_AD") or "ASSET" in rt or rt == "AD":
        return "asset"
    if rt.startswith("AD_GROUP"):
        return "ad_group"
    return "other"


def _values(row: T.ChangeEventRow, lever: str) -> tuple[Any, Any]:
    if lever == T.Field.TARGET_CPA.value:
        return row.old_tcpa, row.new_tcpa
    if lever == T.Field.DAILY_BUDGET.value:
        return row.old_budget, row.new_budget
    return None, None


def _outside_band(lever: str, after: Any, row: T.ChangeEventRow, cell: Optional[T.Cell],
                  camp: T.ManagedCampaign, policy: T.PolicyBundle) -> bool:
    """Người đặt giá trị ngoài dải chính sách → HUMAN_OWNED. Không đọc được KPI/giá trị = coi như ngoài dải."""
    if lever not in (T.Field.TARGET_CPA.value, T.Field.DAILY_BUDGET.value):
        return False
    try:
        v = float(after)
    except (TypeError, ValueError):
        return True
    plan = cell.month_plan(row.ts.strftime("%Y-%m")) if cell else None
    if plan is None or not plan.kpi_cpi:
        return True
    kpi = float(plan.kpi_cpi)
    if lever == T.Field.TARGET_CPA.value:
        top = float(policy.get("tiers.t3_tcpa_max_x_kpi", 1.2)) * kpi
        floors = [float(policy.get("pressure.floor_x_kpi", 0.5)) * kpi]
        if cell.tcpa_floor:
            floors.append(float(cell.tcpa_floor))
        if cell.pre_autopilot_cpi:
            floors.append(float(policy.get("pressure.floor_x_pre_autopilot_cpi", 0.8)) * float(cell.pre_autopilot_cpi))
        return v > top + 1e-9 or v < max(floors) - 1e-9
    ceiling = plan.daily_budget_ceiling
    if ceiling is None and plan.monthly_budget:
        ceiling = float(plan.monthly_budget) / 28.0 * float(policy.get("regime.envelope_front_load_x", 1.10))
    return ceiling is not None and v > float(ceiling) + 1e-9


def human_edits(change_events: Sequence[T.ChangeEventRow], *, bot_identities: Iterable[str], control: T.ControlFile,
                policy: T.PolicyBundle) -> list[T.HumanEdit]:
    """Sửa của người trên camp được quản; outside_policy_band=True khi giá trị người đặt ngoài dải chính sách
    (tCPA > trần T3 hoặc < sàn; ngân sách vượt trần ngày) → HUMAN_OWNED."""
    out = []
    for r in sorted(change_events or [], key=lambda x: x.ts):
        camp = control.campaigns.get(str(r.campaign_id))
        if camp is None:
            continue
        if classify_actor(r, bot_identities=bot_identities, policy=policy) != "human":
            continue
        lever = lever_of(r)
        before, after = _values(r, lever)
        out.append(T.HumanEdit(ts=r.ts, campaign_id=str(r.campaign_id), lever=lever, before=before, after=after,
                               user_hash=r.user_hash, client_type=r.client_type,
                               outside_policy_band=_outside_band(lever, after, r, control.cells.get(camp.cell), camp,
                                                                 policy)))
    return out


def _ts(s: Any) -> Optional[datetime]:
    try:
        d = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def _close(a: Any, b: Any) -> bool:
    try:
        return abs(float(a) - float(b)) < 0.01 + 1e-9
    except (TypeError, ValueError):
        return a is None or b is None


def _rn(rn: Any) -> tuple[str, str, str]:
    """(loại tài nguyên, id, id phụ sau '~') của resource name Google; sai dạng → ("", "", "")."""
    m = _RN_RE.match(str(rn or "").strip())
    return (m.group(1), m.group(2), m.group(3) or "") if m else ("", "", "")


def _line_rns(ln: Mapping[str, Any]) -> set[str]:
    """resource_names writer trả cho một dòng TẠO (detail.resource_names) — rỗng với dòng khác."""
    if str(ln.get("field") or "") not in _CREATE_FIELDS:
        return set()
    d = ln.get("detail") if isinstance(ln.get("detail"), Mapping) else {}
    return {str(x) for x in (d.get("resource_names") or []) if x}


def _registry(lines: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Thực thể máy tạo đăng ký trên sổ (STRUCT_CREATED, network GG): camp (+ giờ đăng ký), ad group, ad."""
    camps: dict[str, Optional[datetime]] = {}
    ags: set[str] = set()
    ads: set[str] = set()
    for ln in lines:
        if ln.get("event") != T.LedgerEvent.STRUCT_CREATED.value:
            continue
        d = ln.get("detail") if isinstance(ln.get("detail"), Mapping) else {}
        if str(d.get("network") or "") != "GG":
            continue
        if d.get("kind") in ("campaign_clone", "campaign_create") and d.get("campaign_id"):
            camps[str(d["campaign_id"])] = _ts(ln.get("ts"))
        ags.update(str(x) for x in d.get("ad_group_ids") or [] if x)
        ads.update(str(x) for x in d.get("ad_ids") or [] if x)
    return {"camps": camps, "ad_groups": ags, "ads": ads}


def _registered_create(r: T.ChangeEventRow, reg: Mapping[str, Any]) -> bool:
    """CREATE của bot trên đúng thực thể máy đã đăng ký (id trùng), hoặc trong camp máy tạo không muộn hơn lúc đăng ký
    (camp "đăng ký" sau khi tìm thấy tên đích — sự kiện tạo có trước dòng STRUCT_CREATED)."""
    kind, rid, sub = _rn(r.resource_name)
    if kind == "campaigns" and rid in reg["camps"]:
        return True
    if kind == "adGroups" and rid in reg["ad_groups"]:
        return True
    if kind == "adGroupAds" and (rid in reg["ad_groups"] or sub in reg["ads"]):
        return True
    t = reg["camps"].get(str(r.campaign_id)) if str(r.campaign_id) in reg["camps"] else None
    return t is not None and r.ts <= t + MATCH_BEFORE


def handover_at(lines: Sequence[Mapping[str, Any]]) -> Optional[datetime]:
    """Thời điểm dòng IMPORT (bàn giao sổ — D4) mới nhất trên sổ; chưa nhập lần nào → None."""
    ts = [_ts(ln.get("ts")) for ln in lines or [] if str(ln.get("event") or "") == "IMPORT"]
    ts = [t for t in ts if t is not None]
    return max(ts) if ts else None


def _match_write(r: T.ChangeEventRow, lever: str, wrote: Sequence[Mapping[str, Any]], rns: Sequence[set[str]],
                 used: set[int], reg: Mapping[str, Any], *,
                 only: Optional[set[int]] = None) -> tuple[str, Optional[int]]:
    """Ghép change_event (của bot) với dòng ghi trên sổ → ("line", idx) | ("registered", None) | ("", None).
    `only` = chỉ xét các dòng có chỉ số trong tập (dòng đã nhập từ bản sao — D4)."""
    cid = str(r.campaign_id)
    op = str(r.operation or "").strip().upper()
    if op in STRUCT_MATCH_OPS and r.resource_name:
        # ghép NHIỀU-MỘT: change_event thuộc resource_names của một dòng tạo → khớp cùng dòng đó
        for i, ln in enumerate(wrote):
            if only is not None and i not in only:
                continue
            t = _ts(ln.get("ts"))
            if r.resource_name in rns[i] and t is not None and t - MATCH_AFTER <= r.ts <= t + MATCH_BEFORE:
                return "line", i
        if op == "CREATE" and _registered_create(r, reg):
            return "registered", None
    _, new = _values(r, lever)
    for i, ln in enumerate(wrote):
        if i in used or (only is not None and i not in only) or str(ln.get("campaign_id")) != cid:
            continue
        if not _same_lever(ln, r, lever):
            continue
        t = _ts(ln.get("ts"))
        if t is None or not (t - MATCH_AFTER <= r.ts <= t + MATCH_BEFORE):
            continue
        if lever in (T.Field.TARGET_CPA.value, T.Field.DAILY_BUDGET.value) and not _close(new, ln.get("after")):
            continue
        return "line", i
    return "", None


def _same_lever(ln: Mapping[str, Any], r: T.ChangeEventRow, lever: str) -> bool:
    """Dòng sổ một-một khớp change_event: cùng đòn; chữ ↔ AD; trạng thái ad group / ad ↔ đúng thực thể."""
    f = str(ln.get("field") or "")
    if f == lever:
        return True
    if f == T.Field.TEXT_ASSETS.value:
        return lever == "asset"     # lệnh thay chữ (field text_assets) sinh change_event loại AD (SPEC v2 §E)
    if f in (T.Field.AD_GROUP_STATUS.value, T.Field.AD_STATUS.value):
        v = ln.get("after") if isinstance(ln.get("after"), Mapping) else {}
        kind, rid, sub = _rn(r.resource_name)
        rt = str(r.resource_type or "").upper()
        if f == T.Field.AD_GROUP_STATUS.value:
            return rt == "AD_GROUP" and kind == "adGroups" and rid == str(v.get("ad_group_id") or "")
        return rt == "AD_GROUP_AD" and kind == "adGroupAds" and sub == str(v.get("ad_id") or "")
    return False


def reconcile(code: str, ledger_lines: Sequence[T.LedgerLine], change_events: Sequence[T.ChangeEventRow], *,
              bot_identities: Iterable[str], control: T.ControlFile, policy: T.PolicyBundle,
              now: datetime) -> T.ReconcileResult:
    grace = timedelta(hours=float(_g(policy, "reconcile_executed_grace_hours", 24)))
    lines = [ln for ln in ledger_lines or [] if ln.get("product") in (None, code)]
    managed = {str(c) for c in control.campaigns}
    ledger_camps = {str(ln.get("campaign_id")) for ln in lines if ln.get("campaign_id")}
    reg = _registry(lines)
    wrote = [ln for ln in lines if ln.get("event") in _WROTE and ln.get("campaign_id")]
    rns = [_line_rns(ln) for ln in wrote]
    created_camps = {_rn(x)[1] for s in rns for x in s if _rn(x)[0] == "campaigns"}
    scope = managed | ledger_camps | set(reg["camps"]) | created_camps
    used: set[int] = set()
    mismatches: list[dict[str, Any]] = []
    hits: list[dict[str, Any]] = []
    freeze: list[str] = []
    events = sorted(change_events or [], key=lambda r: r.ts)
    handover = handover_at(lines)
    imported_idx: set[int] = set()
    if handover is not None:
        for i, ln in enumerate(wrote):
            t = _ts(ln.get("ts"))
            if t is not None and t <= handover:
                imported_idx.add(i)
    former: list[dict[str, Any]] = []
    # change_event đã ghi sổ (HUMAN_EDIT) ở lượt trước — cửa sổ kéo 30 ngày nên cùng một lần sửa tay / tự áp được đọc
    # lại mỗi ngày; ghi lại thì cảnh báo P1 lặp hằng ngày và đóng băng bị gia hạn mỗi ngày (14 ngày thành ~44 ngày).
    # Stress test 10/11/2026.
    seen = {(str(ln.get("campaign_id") or ""), str((ln.get("detail") or {}).get("lever") or ln.get("field") or ""),
             str((ln.get("detail") or {}).get("ts") or "")) for ln in lines
            if ln.get("event") == T.LedgerEvent.HUMAN_EDIT.value}
    freeze_until =(now + timedelta(days=float(policy.get("cooldown_days.human_lever", AUTOMATION_FREEZE_DAYS)
                                               if policy is not None else AUTOMATION_FREEZE_DAYS))
                    ).astimezone(timezone.utc).isoformat(timespec="seconds")
    for r in events:
        kind = classify_actor(r, bot_identities=bot_identities, policy=policy)
        cid = str(r.campaign_id)
        lever = lever_of(r)
        base = {"ts": r.ts.isoformat(timespec="seconds"), "campaign_id": cid, "lever": lever,
                "client_type": r.client_type, "user_hash": r.user_hash, "change_event": r.change_event}
        op = str(r.operation or "").strip().upper()
        if op == REMOVE_OP and (kind == "bot" or (kind == "api_other" and bool(r.is_bot))):
            # máy KHÔNG BAO GIỜ xoá (LuongTD 11/11/2026): thao tác xoá bằng danh tính bot ở bất kỳ camp nào → dừng + P1
            mismatches.append({**base, "kind": "bot_remove", "kill": True, "p": "P1", "resource_name": r.resource_name,
                               "text": f"Danh tính bot XOÁ {r.resource_type or 'tài nguyên'} "
                                       f"{r.resource_name or ''} (camp {cid}) lúc {base['ts']} — máy không bao giờ "
                                       "xoá; dừng sản phẩm, người kiểm chìa bot."})
            continue
        if kind == "bot":
            if cid not in scope:
                continue        # tài khoản dùng chung: bot ghi cho sản phẩm khác
            how, idx = _match_write(r, lever, wrote, rns, used, reg)
            if how == "registered":
                continue
            if idx is None:
                mismatches.append({**base, "kind": "bot_change_without_ledger", "kill": True, "p": "P1",
                                   "text": f"Bot đổi {lever} camp {cid} lúc {base['ts']} mà sổ không có dòng thực thi."})
            else:
                used.add(idx)
        elif kind == "api_other" and op == REMOVE_OP:
            # SAFETY-8 (15/11/2026): thao tác XOÁ qua API mà không phải bot máy này (có thể là chìa bot của máy giữ khoá
            # TRƯỚC) — KHÔNG BAO GIỜ ghép với dòng ghi đã nhập (máy không có đường xoá nào): luôn DỪNG + P1
            mismatches.append({**base, "kind": "bot_remove", "kill": True, "p": "P1", "resource_name": r.resource_name,
                               "operation": op,
                               "text": f"Thao tác XOÁ {r.resource_type or 'tài nguyên'} {r.resource_name or ''} qua API "
                                       f"(camp {cid}) lúc {base['ts']} không do bot máy này — kể cả chìa bot của máy "
                                       "giữ khoá trước: máy không bao giờ xoá; dừng sản phẩm, người kiểm chìa."})
            continue
        elif kind == "api_other":
            # D4: bot của máy giữ khoá TRƯỚC (đổi máy) — chỉ khi khớp dòng ghi ĐÃ NHẬP từ bản sao sổ (ts ≤ IMPORT)
            how, idx = "", None
            if (imported_idx and handover is not None and not r.is_bot
                    and str(r.client_type or "").upper() == API_CLIENT and r.ts <= handover + MATCH_AFTER):
                how, idx = _match_write(r, lever, wrote, rns, used, reg, only=imported_idx)
            if how:
                if idx is not None:
                    used.add(idx)
                former.append({**base, "kind": "former_bot", "operation": op or None,
                               "action_id": wrote[idx].get("action_id") if idx is not None else None,
                               "after_handover": bool(handover is not None and r.ts > handover),
                               "text": f"Bot máy giữ khoá trước đổi {lever} camp {cid} lúc {base['ts']} — khớp dòng "
                                       "sổ đã nhập (bàn giao), không phải người sửa."})
                continue
            mismatches.append({**base, "kind": "api_non_bot", "kill": True, "p": "P1",
                               "text": f"Thay đổi qua API (hoặc chìa bot ngoài API) trên camp {cid} không do bot ghi."})
        elif kind in ("google_auto", "unknown") and (cid, lever, base["ts"]) in seen:
            continue                                    # đã cảnh báo + đóng băng ở lượt trước
        elif kind == "google_auto":
            if cid in managed:
                hits.append({**base, "kind": "google_automation", "p": "P1", "freeze_until": freeze_until,
                             "text": f"Google tự động hoá ({r.client_type}) đổi {lever} camp {cid} — đóng băng camp."})
                if cid not in freeze:
                    freeze.append(cid)
        elif kind == "unknown" and cid in managed:
            hits.append({**base, "kind": "unknown_client", "p": "P2", "freeze_until": freeze_until,
                         "text": f"Nguồn thay đổi lạ ({r.client_type or 'trống'}) trên camp {cid} — đóng băng camp."})
            if cid not in freeze:
                freeze.append(cid)
    # sổ EXECUTED mà không có change_event sau thời gian chờ
    oldest = now - timedelta(days=COVERAGE_DAYS)
    for i, ln in enumerate(wrote):
        if ln.get("event") != T.LedgerEvent.EXECUTED.value or i in used:
            continue
        t = _ts(ln.get("ts"))
        if t is None or t < oldest or now - t < grace:
            continue
        mismatches.append({"kind": "executed_without_change", "kill": True, "p": "P1",
                           "action_id": ln.get("action_id"), "campaign_id": ln.get("campaign_id"),
                           "lever": ln.get("field"), "ts": ln.get("ts"),
                           "text": f"Sổ ghi đã thực thi {ln.get('action_id')} nhưng sau {grace.total_seconds() / 3600:.0f}"
                                   " giờ Google không có change_event tương ứng."})
    hum = human_edits(events, bot_identities=bot_identities, control=control, policy=policy)
    # người sửa lại giá trị bot vừa đặt (không dừng — đóng băng đòn bẩy qua HUMAN_EDIT)
    latest_bot: dict[tuple[str, str], Mapping[str, Any]] = {}
    for ln in lines:
        if ln.get("event") in (T.LedgerEvent.EXECUTED.value, T.LedgerEvent.ALREADY_APPLIED.value):
            latest_bot[(str(ln.get("campaign_id")), str(ln.get("field")))] = ln
        elif ln.get("event") in (T.LedgerEvent.ROLLED_BACK.value, T.LedgerEvent.REVERTED_BY_HUMAN.value):
            for k, v in list(latest_bot.items()):
                if v.get("action_id") == ln.get("action_id"):
                    latest_bot.pop(k, None)
    for h in hum:
        ln = latest_bot.get((h.campaign_id, h.lever))
        t = _ts(ln.get("ts")) if ln else None
        if ln and t and h.ts > t and not _close(h.after, ln.get("after")):
            mismatches.append({"kind": "reverted_by_human", "kill": False, "p": "P2", "action_id": ln.get("action_id"),
                               "campaign_id": h.campaign_id, "lever": h.lever, "ts": h.ts.isoformat(timespec="seconds"),
                               "after": h.after, "text": f"Người sửa {h.lever} camp {h.campaign_id} sau lệnh "
                                                         f"{ln.get('action_id')} của bot — không bao giờ sửa ngược."})
    kill = any(m.get("kill") for m in mismatches)
    new_hum = [h for h in hum if (h.campaign_id, h.lever, h.ts.isoformat(timespec="seconds")) not in seen]
    return T.ReconcileResult(ok=not kill and not hits, kill=kill, mismatches=mismatches, automation_hits=hits,
                             human_edits=new_hum, freeze_campaigns=freeze, former_bot=former)


def ledger_entries(result: T.ReconcileResult, run: T.RunContext) -> list[dict]:
    """Dòng sổ RECONCILE (+ KILL, HUMAN_EDIT, HUMAN_OWNED, REVERTED_BY_HUMAN, ALERT) suy từ kết quả."""
    code = run.product
    base = {"product": code, "run_id": run.run_id, "actor": "system"}
    out: list[dict] = [{**base, "event": T.LedgerEvent.RECONCILE.value,
                        "note": "Đối soát sổ ↔ change_event: " + ("khớp" if result.ok else "LỆCH"),
                        "detail": {"ok": result.ok, "kill": result.kill,
                                   "mismatches": T.to_jsonable(result.mismatches),
                                   "automation_hits": T.to_jsonable(result.automation_hits),
                                   "freeze_campaigns": list(result.freeze_campaigns),
                                   "human_edits": len(result.human_edits),
                                   "former_bot": len(getattr(result, "former_bot", None) or [])}}]
    killers = [m for m in result.mismatches if m.get("kill")]
    if result.kill:
        reason = "Đối soát lệch: " + "; ".join(m.get("text", m.get("kind", "")) for m in killers[:3])
        out.append({**base, "event": T.LedgerEvent.KILL.value, "note": reason,
                    "detail": {"scope": code, "by": "auto", "reason": reason, "source": "reconcile"}})
        for m in killers:
            out.append({**base, "event": T.LedgerEvent.ALERT.value, "campaign_id": m.get("campaign_id"),
                        "action_id": m.get("action_id"), "note": m.get("text", ""),
                        "detail": {"p": m.get("p", "P1"), "code": str(m.get("kind", "")).upper(),
                                   "text": m.get("text", "")}})
    for h in result.automation_hits:
        cid = h.get("campaign_id")
        until = h.get("freeze_until") or (run.now + timedelta(days=AUTOMATION_FREEZE_DAYS)).astimezone(
            timezone.utc).isoformat(timespec="seconds")
        out.append({**base, "event": T.LedgerEvent.ALERT.value, "campaign_id": cid,
                    "note": h.get("text", ""),
                    "detail": {"p": h.get("p", "P1"), "code": str(h.get("kind", "")).upper(), "text": h.get("text", ""),
                               "client_type": h.get("client_type"), "freeze_campaign": cid,
                               "frozen_until": {f"{cid}|{f.value}": until for f in T.Field}}})
        lever = h.get("lever")
        out.append({**base, "event": T.LedgerEvent.HUMAN_EDIT.value, "campaign_id": cid,
                    "field": lever if lever in {f.value for f in T.Field} else None,
                    "note": "Thay đổi do tự động hoá Google / nguồn lạ — đóng băng camp",
                    "detail": {"lever": lever, "client_type": h.get("client_type"), "user_hash": h.get("user_hash"),
                               "ts": h.get("ts"), "actor_kind": "google_auto", "outside_policy_band": False}})
    for e in result.human_edits:
        field = e.lever if e.lever in {f.value for f in T.Field} else None
        out.append({**base, "event": T.LedgerEvent.HUMAN_EDIT.value, "campaign_id": e.campaign_id, "field": field,
                    "before": e.before, "after": e.after, "note": f"Người sửa {e.lever}",
                    "detail": {"lever": e.lever, "user_hash": e.user_hash, "client_type": e.client_type,
                               "ts": e.ts.isoformat(timespec="seconds"),
                               "outside_policy_band": e.outside_policy_band}})
        if e.outside_policy_band and field:
            out.append({**base, "event": T.LedgerEvent.HUMAN_OWNED.value, "campaign_id": e.campaign_id,
                        "field": field, "after": e.after,
                        "note": f"Người đặt {e.lever} ngoài dải chính sách — bot không đụng tới khi có nhãn claude-release",
                        "detail": {"since": e.ts.isoformat(timespec="seconds"), "user_hash": e.user_hash}})
    for m in result.mismatches:
        if m.get("kind") == "reverted_by_human" and m.get("action_id"):
            out.append({**base, "event": T.LedgerEvent.REVERTED_BY_HUMAN.value, "action_id": m["action_id"],
                        "campaign_id": m.get("campaign_id"), "state": T.ActionState.REVERTED_BY_HUMAN.value,
                        "note": m.get("text", ""), "detail": {"after": m.get("after"), "ts": m.get("ts")}})
    return out
