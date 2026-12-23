"""facts — bảng sự kiện camp × ngày + dòng thời gian cài đặt + cổng toàn vẹn. Chủ: facts-stats.

Hợp đồng: contract.md §4.4 + §3.6 (cột = types.FACT_COLUMNS). CSV-first, CHỈ ĐỌC file của google_ads_pull.py:
  product.raw_dir("UA", "Paid Ads", "Google Ads", code=code) / google_ads_<preset>_<account>_<MÃ>_<range>.csv
  (bỏ thư mục con `_adhoc/`); sổ độ phủ: product.raw_dir("UA", "Paid Ads", code=code) / "_pull_coverage.json"
  khoá ledger[<MÃ>]["google_ads:<preset>"] và ["google_ads:change_events@<account>"].
BẪY: cột `metrics.costMicros`, `campaign.targetCpa.targetCpaMicros`, `campaignBudget.amountMicros` trong CSV
ĐÃ là đơn vị tiền (pull chia 1.000.000 lúc flatten) — KHÔNG chia lần nữa.
Lọc chặt app_id ∈ ctx.app_ids (cột app_id của --by-app, hoặc campaign.appCampaignSetting.appId của snapshot);
không bao giờ đọc thư mục sản phẩm khác (KHÔNG MƯỢN). Không kéo dữ liệu (Extractor/runner lo pull).

Nhiều file cùng preset chồng khoảng ngày (mỗi lượt kéo một file): mỗi NGÀY lấy từ đúng một file — file có ngày
cuối mới nhất phủ ngày đó (hoà thì file rộng hơn, rồi file sửa sau) — không cộng trùng.
Ngày dữ liệu = ngày theo múi giờ tài khoản (cột segments.date / change_date_time của Google đã theo múi giờ
tài khoản); dòng sổ (UTC) đổi về múi giờ tài khoản trước khi gán ngày.
"""
from __future__ import annotations

import csv
import json
import re
import statistics
import sys
from collections import defaultdict
from datetime import date, datetime, time, timedelta, timezone, tzinfo
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402

PRESETS_READ = ("campaign_daily", "campaign_network_daily", "adgroup_network_daily", "campaign_conv_action_daily",
                "campaign_settings", "change_events", "geo_daily", "conversion_action")

INSTALL_CATEGORY = "DOWNLOAD"                       # segments.conversionActionCategory của action install
DEFAULT_HUMAN_CLIENT_TYPES = ("GOOGLE_ADS_WEB_CLIENT", "GOOGLE_ADS_MOBILE_APP", "GOOGLE_ADS_EDITOR")
DEFAULT_AUTOMATION_CLIENT_TYPES = ("RECOMMENDATIONS", "RECOMMENDATIONS_SUBSCRIPTION", "AUTOMATED_RULE", "SCRIPTS",
                                   "INTERNAL_TOOL")
API_CLIENT_TYPE = "GOOGLE_ADS_API"
APPLIED_LEDGER_EVENTS = ("EXECUTED", "ALREADY_APPLIED")
GA4_RATIO_MIN_INSTALLS_DEFAULT = 100                # dưới mức này tỉ lệ GA4/Google quá nhiễu để chấm theo camp
GA4_RATIO_COLLAPSE_X_DEFAULT = 0.5                  # = _default.integrity.ga4_ratio_collapse_x (chế độ tương quan)
GA4_RATIO_BASELINE_WEEKS = 4                        # nền GA4_RATIO tương quan: trung vị ≤ 4 tuần đủ ngày liền trước
GA4_TABLES_PREV_WEEKS = 4                           # GA4_TABLES: so Σn tuần chấm với TB ≤ 4 tuần đủ ngày liền trước
CONV_CHANGE_BLOCK_DAYS_DEFAULT = 14                 # plan §3.1: conversion_action đổi → chặn tăng + ép giá 14 ngày
# Phiên bản cách băm conversion_action (tiền tố của mã băm). Đổi cách băm = đổi phiên bản: mốc băm khác phiên bản
# KHÔNG được so (không coi là "cấu hình đổi" — tránh 14 ngày chặn + 14 ngày T2 chỉ vì code đổi cách băm).
# v2: chỉ action có thể vào CPI (category DOWNLOAD hoặc được camp ĐƯỢC QUẢN chọn trong selectiveOptimization) +
#     bộ action được chọn của camp được quản (camp người quản / camp mới nhân bản không làm đổi băm).
CONV_HASH_VERSION = "v2"
_CONV_RES_RE = re.compile(r"customers/(\d+)/conversionActions/(\d+)")
ASSET_DAYS_DEFAULT = 14                            # D12: 14 ngày gần nhất có số asset
ASSET_REPLACE_SHARE = {"HEADLINE": 0.4, "DESCRIPTION": 0.4}   # R9: thay ≤ 2/5 chữ; ảnh/video ≤ 30%
ASSET_REPLACE_SHARE_MEDIA = 0.3
TEXT_FIELD_TYPES = ("HEADLINE", "DESCRIPTION")                 # chữ asset giữ nguyên văn (product_core, SPEC v2 §A)
UI_HISTORY_PRESET = "ui_change_history"             # gads_change_history_ingest.py (bản xuất giao diện, đã tách SP)
UI_CLIENT_TYPE = "GOOGLE_ADS_WEB_CLIENT"            # bản xuất giao diện không tách người/công cụ → coi là người
_RES_CAMP_RE = re.compile(r"customers/(\d+)/campaigns/(\d+)")
_RANGE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})(?:_(\d{4}-\d{2}-\d{2}))?$")
_SNAPSHOT_FIELDS = {   # field dòng thời gian → cột snapshot
    "target_cpa": ("campaign.targetCpa.targetCpaMicros", "campaign.maximizeConversions.targetCpaMicros"),
    "daily_budget": ("campaignBudget.amountMicros",),
    "status": ("campaign.status",),
    "labels": ("label_names",),
    "goal_type": ("campaign.appCampaignSetting.biddingStrategyGoalType",),
    "bidding_strategy_type": ("campaign.biddingStrategyType",),
}
_MONEY_FIELDS = ("target_cpa", "daily_budget")


# ============================================================================ tiện ích
_CTRL_RE = re.compile(r"[\x00-\x1f\x7f  ]+")
NAME_MAX = 200


def display_name(x: Any) -> str:
    """Tên camp từ Google chỉ để HIỂN THỊ: gộp ký tự điều khiển / xuống dòng thành một dấu cách, cắt ≤ 200 ký tự.
    Tên do bất kỳ ai có quyền sửa camp đặt — xuống dòng trong tên làm vỡ bảng báo cáo và dựng được một dòng trông như
    lệnh duyệt (`DUYET …` / `DUNG …`) đứng đầu dòng trong thư (stress test 10/11/2026). Không đổi chữ in thường/hoa."""
    s = " ".join(_CTRL_RE.sub(" ", str(x or "")).split())
    return s[:NAME_MAX]


def _f(x: Any) -> float:
    if x in (None, ""):
        return 0.0
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def _fo(x: Any) -> Optional[float]:
    if x in (None, ""):
        return None
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _bool(x: Any) -> Optional[bool]:
    if x in (None, ""):
        return None
    return str(x).strip().lower() in ("true", "1", "yes")


def _d(s: Any) -> Optional[date]:
    try:
        return date.fromisoformat(str(s)[:10])
    except (TypeError, ValueError):
        return None


def _split(v: Any) -> list[str]:
    return [x for x in str(v or "").split("|") if x]


def _tz(name: Optional[str]) -> tzinfo:
    """Múi giờ tài khoản. zoneinfo (cần tzdata trên Windows); `Etc/GMT±N` tự giải; không giải được → UTC."""
    if not name:
        return timezone.utc
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo(name)
    except Exception:  # noqa: BLE001
        pass
    m = re.fullmatch(r"Etc/GMT([+-])(\d{1,2})", name)
    if m:  # quy ước POSIX: Etc/GMT-7 = UTC+7
        hours = int(m.group(2)) * (-1 if m.group(1) == "+" else 1)
        return timezone(timedelta(hours=hours))
    return timezone.utc


def _user_hash(email: Any) -> str:
    e = str(email or "").strip().lower()
    return T.sha256_hex(e) if e else ""


def _rel(p: Path) -> str:
    try:
        import registry
        return p.resolve().relative_to(registry.repo_root()).as_posix()
    except Exception:  # noqa: BLE001
        return p.as_posix()


def _camp_of(row: Mapping[str, Any], default_account: str) -> tuple[str, str]:
    """(customer_id, campaign_id) — campaign.id, nếu thiếu thì tách từ campaign.resourceName."""
    cid = str(row.get("campaign.id") or "").strip()
    cust = default_account
    m = _RES_CAMP_RE.search(str(row.get("campaign.resourceName") or row.get("change_resource_name") or ""))
    if m:
        cust = m.group(1)
        cid = cid or m.group(2)
    return cust, cid


# ============================================================================ đường dẫn + file
def gads_dir(code: str) -> Path:
    """products/<MÃ>/Raw Data/UA/Paid Ads/Google Ads (qua product.raw_dir, code tường minh)."""
    import product
    return product.raw_dir("UA", "Paid Ads", "Google Ads", code=code)


def coverage_path(code: str) -> Path:
    import product
    return product.raw_dir("UA", "Paid Ads", code=code) / "_pull_coverage.json"


def _parse_range(rng: str) -> tuple[Optional[date], Optional[date]]:
    m = _RANGE_RE.match(rng)
    if not m:
        return None, None
    a = _d(m.group(1))
    b = _d(m.group(2)) if m.group(2) else a
    return a, b


def _file_meta(path: Path, preset: str, account: str, code: str) -> Optional[dict[str, Any]]:
    m = re.fullmatch(rf"google_ads_{re.escape(preset)}_{re.escape(account)}_{re.escape(code)}_(.+)\.csv", path.name)
    if not m:
        return None
    start, end = _parse_range(m.group(1))
    return {"path": path, "account": account, "range": m.group(1), "start": start, "end": end,
            "mtime": path.stat().st_mtime if path.exists() else 0.0}


def find_files(code: str, preset: str, accounts: Iterable[str]) -> list[Path]:
    """File của preset cho các tài khoản của sản phẩm, mới nhất trước; bỏ `_adhoc/`; tên phải mang đúng <MÃ>."""
    return [m["path"] for m in _find_meta(code, preset, accounts)]


def _find_meta(code: str, preset: str, accounts: Iterable[str]) -> list[dict[str, Any]]:
    import product
    base = gads_dir(code)
    out = []
    if not base.is_dir():
        return out
    for acct in sorted({str(a) for a in accounts if a}):
        for p in base.glob(f"google_ads_{preset}_{acct}_{code}_*.csv"):   # một cấp: _adhoc/ không lọt
            if not p.is_file():
                continue
            meta = _file_meta(p, preset, acct, code)
            if meta is None:
                continue
            try:
                product.assert_owner(p, code)
            except Exception:  # noqa: BLE001  — tên mang mã sản phẩm khác → bỏ, không mượn
                continue
            out.append(meta)
    far = date.min
    # end mới nhất trước; cùng end → file ghi sau (số mới hơn) trước; rồi file rộng hơn trước
    out.sort(key=lambda m: (m["end"] or far, m["mtime"], ((m["end"] or far) - (m["start"] or far)).days),
             reverse=True)
    return out


def _read_csv(path: Path) -> list[dict[str, str]]:
    """Đọc CSV (UTF-8, có / không BOM). File hỏng byte / sai định dạng CSV → T.DataError (AGN-INT-2: lỗi giải mã không
    được làm sập cả lượt bằng ngoại lệ lạ — người gọi biết đây là lỗi dữ liệu: file bắt buộc → dừng có báo, file phụ →
    bỏ file + cảnh báo + cổng liên quan trượt)."""
    try:
        with open(path, encoding="utf-8-sig", newline="") as fh:
            return list(csv.DictReader(fh))
    except (UnicodeDecodeError, csv.Error) as exc:
        raise T.DataError(f"File dữ liệu hỏng, không đọc được: {_rel(path)} ({type(exc).__name__}: {exc}) — kéo lại "
                          "preset này.") from exc


def _read_by_day(metas: list[dict[str, Any]], start: date, end: date, sources: list[str],
                 date_col: str = "segments.date", bad: Optional[list[dict[str, Any]]] = None
                 ) -> list[tuple[dict[str, str], str]]:
    """Mỗi ngày trong [start, end] lấy từ ĐÚNG MỘT file (file đứng trước trong `metas` phủ ngày đó).

    AGN-INT-2 (vòng chốt): `bad` (danh sách) → file hỏng KHÔNG làm sập lượt: bỏ file đó, ghi {meta, why} vào `bad`
    (người gọi cảnh báo + cho cổng liên quan trượt). Không truyền `bad` → T.DataError như cũ (file bắt buộc)."""
    owner: dict[date, int] = {}
    for i, m in enumerate(metas):
        if m["start"] is None or m["end"] is None:
            continue
        d = max(m["start"], start)
        while d <= min(m["end"], end):
            owner.setdefault(d, i)
            d += timedelta(days=1)
    s_iso, e_iso = start.isoformat(), end.isoformat()
    used = set(owner.values())
    out: list[tuple[dict[str, str], str]] = []
    for i, m in enumerate(metas):
        if i not in used:
            continue
        try:
            rows = _read_csv(m["path"])
        except T.DataError as exc:
            if bad is None:
                raise
            bad.append({"meta": m, "why": str(exc)})
            continue
        sources.append(_rel(m["path"]))
        for r in rows:
            ds = str(r.get(date_col) or "")[:10]
            if not (s_iso <= ds <= e_iso):
                continue
            if owner.get(_d(ds)) == i:
                out.append((r, m["account"]))
    return out


def _load_coverage(code: str) -> dict[str, Any]:
    p = coverage_path(code)
    if not p.exists():
        return {}
    try:
        data = json.loads(p.read_text(encoding="utf-8-sig"))
    except Exception:  # noqa: BLE001
        return {}
    blk = data.get(code) if isinstance(data, dict) else None
    return blk if isinstance(blk, dict) else {}


# ============================================================================ lineage
def lineage(control: T.ControlFile) -> dict[str, str]:
    """campaign_id → gốc chuỗi `replaces` (để nền 8 tuần / CPI28 nối qua camp thay thế).

    Mọi camp trong control và mọi camp cũ nó thay đều có mặt; camp không thay ai map về chính nó.
    Vòng lặp (A thay B, B thay A) → ConfigError. Một camp cũ bị hai camp thay → ConfigError."""
    parent: dict[str, str] = {}
    for cid, mc in control.campaigns.items():
        for old in (mc.replaces or []):
            old = str(old)
            if old in parent and parent[old] != cid:
                raise T.ConfigError(f"Camp {old} được khai là bị thay bởi cả {parent[old]} và {cid} trong control "
                                    "(`replaces` phải là chuỗi, không rẽ nhánh).")
            parent[old] = cid
    children: dict[str, list[str]] = defaultdict(list)
    for old, new in parent.items():
        children[new].append(old)

    def walk(start: str, step) -> str:
        cur, seen = start, {start}
        while True:
            nxt = step(cur)
            if nxt is None:
                return cur
            if nxt in seen:
                raise T.ConfigError(f"Chuỗi `replaces` trong control có vòng lặp quanh camp {start}.")
            seen.add(nxt)
            cur = nxt

    out: dict[str, str] = {}
    for cid in sorted(set(control.campaigns) | set(parent)):
        newest = walk(cid, lambda c: parent.get(c))                                   # đi xuôi tới camp mới nhất
        out[cid] = walk(newest, lambda c: sorted(children[c])[0] if children.get(c) else None)  # rồi về gốc
    return out


# ============================================================================ dòng thời gian cài đặt
def _actor_kind(client_type: str, email: str, bots: set[str], human_types: Iterable[str],
                auto_types: Iterable[str]) -> str:
    ct = str(client_type or "").upper()
    if email and email.strip().lower() in bots:
        return "bot"
    if ct in {x.upper() for x in human_types}:
        return "human"
    if ct in {x.upper() for x in auto_types}:
        return "google_auto"
    if ct == API_CLIENT_TYPE:
        return "api_other"
    return "unknown"


def _ce_status(row: T.ChangeEventRow, raw: Optional[Mapping[str, Any]]) -> tuple[Any, Any]:
    if raw is None:
        return None, None
    def st(js: Any) -> Any:
        try:
            d = json.loads(js) if isinstance(js, str) and js else (js or {})
        except Exception:  # noqa: BLE001
            return None
        return d.get("status") if isinstance(d, dict) else None
    return st(raw.get("old_resource")), st(raw.get("new_resource"))


def _snapshot_value(row: Mapping[str, Any], field: str) -> Any:
    cols = _SNAPSHOT_FIELDS[field]
    for c in cols:
        v = row.get(c)
        if v not in (None, ""):
            if field in _MONEY_FIELDS:
                return _fo(v)
            if field == "labels":
                return sorted(_split(v))
            return str(v)
    return [] if field == "labels" else None


def settings_timeline(snapshots: Mapping[date, list[dict[str, Any]]], change_events: list[T.ChangeEventRow],
                      ledger_lines: Optional[list[T.LedgerLine]], bot_identities: Iterable[str], *,
                      account_tz: Optional[str] = None,
                      human_client_types: Iterable[str] = DEFAULT_HUMAN_CLIENT_TYPES,
                      automation_client_types: Iterable[str] = DEFAULT_AUTOMATION_CLIENT_TYPES,
                      raw_change_rows: Optional[Mapping[str, Mapping[str, Any]]] = None) -> list[T.SettingChange]:
    """Dòng thời gian tCPA/ngân sách/trạng thái/nhãn/goal/chiến lược bid theo camp, sắp theo thời điểm.

    Ba nguồn: change_event (thời điểm chính xác + actor), sổ (EXECUTED/ALREADY_APPLIED = bot; bỏ nếu đã có
    change_event của bot cùng camp/trường/giá trị trong ±1 giờ), snapshot ngày (chỉ khi giữa hai snapshot
    liền nhau giá trị đổi mà KHÔNG có change_event/sổ nào giải thích → actor "unknown", ts = 00:00 ngày
    snapshot sau). Giá trị của NGÀY d (CampaignDay.tcpa/budget/status) do `value_on_day` suy ra.
    Tham số từ khoá (thêm so với stub, đều tuỳ chọn): account_tz, danh sách client_type từ policy.global_,
    raw_change_rows (change_event → dòng gốc, để đọc trạng thái cũ/mới)."""
    tz = _tz(account_tz)
    bots = {b.strip().lower() for b in bot_identities if b}
    out: list[T.SettingChange] = []
    for ev in change_events:
        kind = "bot" if ev.is_bot else None
        raw = (raw_change_rows or {}).get(ev.change_event)
        email = str(raw.get("user_email") or "") if raw else ""
        kind = kind or _actor_kind(ev.client_type, email, bots, human_client_types, automation_client_types)
        base = dict(ts=ev.ts, campaign_id=ev.campaign_id, source="change_event", actor_kind=kind,
                    client_type=ev.client_type, user_hash=ev.user_hash, resource_type=ev.resource_type)
        fields = (ev.changed_fields or "").lower()
        if ev.resource_type == "CAMPAIGN_BUDGET" and (ev.old_budget is not None or ev.new_budget is not None):
            out.append(T.SettingChange(field="daily_budget", before=ev.old_budget, after=ev.new_budget, **base))
        if ev.resource_type == "CAMPAIGN" and (ev.old_tcpa is not None or ev.new_tcpa is not None):
            out.append(T.SettingChange(field="target_cpa", before=ev.old_tcpa, after=ev.new_tcpa, **base))
        if ev.resource_type == "CAMPAIGN" and "status" in fields:
            ob, nb = _ce_status(ev, raw)
            if ob is not None or nb is not None:
                out.append(T.SettingChange(field="status", before=ob, after=nb, **base))
        if ev.resource_type == "CAMPAIGN_LABEL" or "label" in fields:
            out.append(T.SettingChange(field="labels", before=None, after=None, **base))
    for ln in ledger_lines or []:
        if str(ln.get("event")) not in APPLIED_LEDGER_EVENTS or not ln.get("field") or not ln.get("campaign_id"):
            continue
        try:
            ts = datetime.fromisoformat(str(ln.get("ts")))
        except (TypeError, ValueError):
            continue
        if ts.tzinfo is None:
            ts = ts.replace(tzinfo=timezone.utc)
        ts = ts.astimezone(tz)
        fld, after = str(ln["field"]), ln.get("after")
        dup = any(sc.campaign_id == str(ln["campaign_id"]) and sc.field == fld and sc.actor_kind == "bot"
                  and sc.source == "change_event" and abs((sc.ts - ts).total_seconds()) <= 3600
                  and T.money_or_status(fld, sc.after) == T.money_or_status(fld, after)
                  for sc in out if fld in ("target_cpa", "daily_budget", "status"))
        if dup:
            continue
        out.append(T.SettingChange(ts=ts, campaign_id=str(ln["campaign_id"]), field=fld, before=ln.get("before"),
                                   after=after, source="ledger", actor_kind="bot", client_type=API_CLIENT_TYPE,
                                   user_hash=None, resource_type=None))
    # snapshot: chênh lệch không ai giải thích
    explained = [(sc.campaign_id, sc.field, sc.ts) for sc in out]
    days = sorted(snapshots)
    for prev_d, cur_d in zip(days, days[1:]):
        prev_rows = {str(r.get("campaign.id")): r for r in snapshots[prev_d]}
        t0 = datetime.combine(prev_d, time.min, tzinfo=tz)
        t1 = datetime.combine(cur_d, time.min, tzinfo=tz)
        for r in snapshots[cur_d]:
            cid = str(r.get("campaign.id"))
            pr = prev_rows.get(cid)
            if pr is None:
                continue
            for fld in _SNAPSHOT_FIELDS:
                a, b = _snapshot_value(pr, fld), _snapshot_value(r, fld)
                if a == b:
                    continue
                if any(c == cid and f == fld and t0 <= ts < t1 + timedelta(hours=12) for c, f, ts in explained):
                    continue
                out.append(T.SettingChange(ts=t1, campaign_id=cid, field=fld, before=a, after=b, source="snapshot",
                                           actor_kind="unknown"))
    out.sort(key=lambda sc: (sc.ts, sc.campaign_id, sc.field))
    return out


def value_on_day(field: str, cid: str, day: date, snapshots: Mapping[date, list[dict[str, Any]]],
                 timeline: list[T.SettingChange], tz: tzinfo, *, snap_index: Optional[dict] = None) -> Any:
    """Giá trị trường lúc CUỐI ngày `day` (ngân sách đổi giữa ngày áp cho cả ngày đó ở Google).

    Điểm mốc: snapshot ngày S (coi như trạng thái lúc 00:00 ngày S) + mốc của dòng thời gian. Lấy mốc mới nhất
    ≤ cuối ngày; không có → mốc sớm nhất sau đó (change → giá trị `before`, snapshot → giá trị của nó)."""
    end = datetime.combine(day + timedelta(days=1), time.min, tzinfo=tz)
    points: list[tuple[datetime, Any, Any]] = []   # (ts, before, after)
    idx = snap_index if snap_index is not None else _snap_index(snapshots)
    for s_day, row in idx.get(cid, []):
        v = _snapshot_value(row, field)
        points.append((datetime.combine(s_day, time.min, tzinfo=tz), v, v))
    for sc in timeline:
        if sc.campaign_id == cid and sc.field == field and sc.source != "snapshot" and sc.after is not None:
            points.append((sc.ts, sc.before, sc.after))
    if not points:
        return None
    points.sort(key=lambda p: p[0])
    past = [p for p in points if p[0] < end]
    if past:
        return past[-1][2]
    return points[0][1]


def _snap_index(snapshots: Mapping[date, list[dict[str, Any]]]) -> dict[str, list[tuple[date, dict]]]:
    idx: dict[str, list[tuple[date, dict]]] = defaultdict(list)
    for d in sorted(snapshots):
        for r in snapshots[d]:
            idx[str(r.get("campaign.id"))].append((d, r))
    return idx


def _snapshot_for_day(idx: Mapping[str, list[tuple[date, dict]]], cid: str, day: date) -> Optional[dict]:
    """Snapshot đại diện NGÀY d: snapshot ngày d+1 (trạng thái cuối ngày d) → gần nhất trước → gần nhất sau."""
    rows = idx.get(cid) or []
    if not rows:
        return None
    for s, r in rows:
        if s == day + timedelta(days=1):
            return r
    before = [r for s, r in rows if s <= day + timedelta(days=1)]
    if before:
        return before[-1]
    return rows[0][1]


# ============================================================================ nạp
def load_facts(ctx: T.ProductCtx, control: T.ControlFile, policy: T.PolicyBundle, *, as_of: date,
               days: Optional[int] = None, ledger_lines: Optional[list[T.LedgerLine]] = None,
               bot_identities: Iterable[str] = (), replay: bool = False, with_tree: bool = False) -> T.FactsBundle:
    """Dựng FactsBundle: days (CampaignDay, ghép installs từ conv_action — action category DOWNLOAD), network,
    conv_actions, settings_latest, timeline, change_events (email → user_hash, is_bot theo bot_identities),
    lineage (`replaces`), coverage, sources. Cửa sổ = [as_of − days, as_of − 1], days = windows.facts_days.

    SPEC v3 (I19): `control` nên là bản `config.effective_control` — camp máy tạo (STRUCT_CREATED) khi đó là camp
    được quản (managed, cell của nó), ngày của nó vào month_days của ô. `with_tree=True` → bundle.tree = load_tree(…)
    (cây camp → ad group → ad từ preset ad_groups / ad_group_ad_media; đọc lỗi → cảnh báo, tree vẫn có).

    Bắt buộc: campaign_daily (không có → DataError). Thiếu snapshot cài đặt / conv_action / change_events →
    vẫn dựng (ghi warnings) và cổng toàn vẹn trượt — chế độ chỉ đề xuất vẫn có số để báo cáo.
    Lọc chặt: camp có app_id ∉ ctx.app_ids bị bỏ; camp cùng app không khai control = managed False, cell None;
    camp khai control nhưng dữ liệu báo app/tài khoản khác khai báo → bỏ + cảnh báo (không đoán)."""
    code = ctx.code
    n_days = int(days if days is not None else policy.get("windows.facts_days", 60))
    start, end = as_of - timedelta(days=n_days), as_of - timedelta(days=1)
    accounts = list(dict.fromkeys([*(ctx.accounts or []), *(control.accounts or [])]))
    warnings: list[str] = []
    # AGN-INT-2 (vòng chốt): file PHỤ hỏng (ảnh chụp cài đặt, change_events, conv_action_daily, network) → bỏ file +
    # cảnh báo + ghi vào đây; integrity() cho cổng liên quan trượt (chỉ chiều giảm). Chỉ campaign_daily trong cửa sổ
    # còn làm dừng lượt (T.DataError).
    corrupt: dict[str, list[str]] = {}
    sources: dict[str, list[str]] = {}
    bots = {b.strip().lower() for b in bot_identities if b}
    g = policy.global_ or {}
    human_types = g.get("human_client_types") or DEFAULT_HUMAN_CLIENT_TYPES
    auto_types = g.get("automation_client_types") or DEFAULT_AUTOMATION_CLIENT_TYPES

    # ---------- campaign_settings (mỗi ngày một file)
    snapshots: dict[date, list[dict[str, Any]]] = {}
    app_of: dict[str, str] = {}
    sources["campaign_settings"] = []
    seen_snap: set[tuple[str, date]] = set()
    for m in _find_meta(code, "campaign_settings", accounts):
        sd = m["start"] if m["start"] == m["end"] else None
        if sd is None or sd < start - timedelta(days=1) or sd > as_of:
            continue
        if (m["account"], sd) in seen_snap:
            continue   # đã có file mới hơn cho tài khoản + ngày đó
        try:
            rows = _read_csv(m["path"])
        except T.DataError as exc:
            # AGN-INT-2 (vòng chốt): ảnh chụp cài đặt hỏng → bỏ file + cảnh báo; ngày đó không có ảnh chụp → cổng
            # SETTINGS_TODAY trượt (chỉ chiều giảm), lượt vẫn chạy để phanh / giảm
            warnings.append(f"{exc} Bỏ ảnh chụp cài đặt này (cổng SETTINGS_TODAY trượt nếu là ảnh chụp hôm nay).")
            corrupt.setdefault("campaign_settings", []).append(_rel(m["path"]))
            continue
        seen_snap.add((m["account"], sd))
        sources["campaign_settings"].append(_rel(m["path"]))
        keep = []
        for r in rows:
            app = str(r.get("campaign.appCampaignSetting.appId") or r.get("app_id") or "")
            cid = str(r.get("campaign.id") or "")
            if app:
                app_of.setdefault(cid, app)
            if app and app in ctx.app_ids:
                keep.append(r)
        snapshots.setdefault(sd, []).extend(keep)
    snap_date = max(snapshots) if snapshots else None
    if not snapshots:
        warnings.append("Chưa có ảnh chụp cài đặt camp (campaign_settings) trong cửa sổ — tCPA/ngân sách theo ngày "
                        "không dựng được.")

    # ---------- campaign_daily (bắt buộc)
    daily_meta = _find_meta(code, "campaign_daily", accounts)
    if not daily_meta:
        raise T.DataError(f"Thiếu file campaign_daily của sản phẩm {code} trong {_rel(gads_dir(code))} "
                          f"(tài khoản {', '.join(accounts) or '—'}) — chạy Extractor/runner kéo Google Ads --by-app.")
    sources["campaign_daily"] = []
    daily_rows = _read_by_day(daily_meta, start, end, sources["campaign_daily"])
    for r, _acct in daily_rows:
        cid = _camp_of(r, _acct)[1]
        if r.get("app_id"):
            app_of.setdefault(cid, str(r["app_id"]))

    # ---------- tập camp của sản phẩm (lọc app)
    allowed: set[str] = set()
    excluded: dict[str, str] = {}
    all_cids = {_camp_of(r, a)[1] for r, a in daily_rows} | {str(r.get("campaign.id")) for rs in snapshots.values()
                                                              for r in rs}
    for cid in sorted(all_cids | set(app_of)):
        app = app_of.get(cid)
        mc = control.campaigns.get(cid)
        if app is None and mc is not None and mc.app_id in ctx.app_ids:
            app = mc.app_id
        if app is None:
            excluded[cid] = "không xác định được app_id"
            continue
        if app not in ctx.app_ids:
            excluded[cid] = f"app {app} không thuộc sản phẩm"
            continue
        if mc is not None and mc.app_id != app:
            excluded[cid] = f"control khai app {mc.app_id} nhưng dữ liệu là {app}"
            warnings.append(f"Camp {cid}: control khai app {mc.app_id} nhưng dữ liệu Google là {app} — bỏ camp.")
            continue
        allowed.add(cid)
    unknown_app = sorted(c for c, why in excluded.items() if why.startswith("không xác định"))
    if unknown_app:
        warnings.append(f"{len(unknown_app)} camp không xác định được app_id (thiếu cột app_id và snapshot) — đã bỏ: "
                        + ", ".join(unknown_app[:10]))

    lin = lineage(control)

    # ---------- conv_action (install chỉ DOWNLOAD)
    sources["campaign_conv_action_daily"] = []
    conv_meta = _find_meta(code, "campaign_conv_action_daily", accounts)
    conv_actions: list[T.ConvActionDay] = []
    inst_by: dict[tuple[date, str], float] = defaultdict(float)
    conv_cover: set[date] = set()
    for m in conv_meta:
        if m["start"] and m["end"]:
            d = max(m["start"], start)
            while d <= min(m["end"], end):
                conv_cover.add(d)
                d += timedelta(days=1)
    bad_conv: list[dict[str, Any]] = []
    conv_rows = _read_by_day(conv_meta, start, end, sources["campaign_conv_action_daily"], bad=bad_conv)
    for b in bad_conv:
        # AGN-INT-2: file conv_action hỏng → ngày của nó coi như CHƯA kéo conv_action (install_share None → cổng
        # INSTALL_ACTION trượt, chỉ chiều giảm), không làm sập lượt
        warnings.append(f"{b['why']} Bỏ file conv_action này (cổng INSTALL_ACTION trượt).")
        corrupt.setdefault("campaign_conv_action_daily", []).append(_rel(b["meta"]["path"]))
        bm = b["meta"]
        if bm["start"] and bm["end"]:
            d = max(bm["start"], start)
            while d <= min(bm["end"], end):
                conv_cover.discard(d)
                d += timedelta(days=1)
    for r, acct in conv_rows:
        cust, cid = _camp_of(r, acct)
        if cid not in allowed:
            continue
        d = _d(r.get("segments.date"))
        cat = str(r.get("segments.conversionActionCategory") or "")
        ca = T.ConvActionDay(date=d, campaign_id=cid, conversion_action=str(r.get("segments.conversionAction") or ""),
                             action_name=str(r.get("segments.conversionActionName") or ""), category=cat,
                             network=str(r.get("segments.adNetworkType") or ""),
                             conversions=_f(r.get("metrics.conversions")),
                             all_conversions=_f(r.get("metrics.allConversions")))
        conv_actions.append(ca)
        if cat.upper() == INSTALL_CATEGORY:
            inst_by[(d, cid)] += ca.conversions
    if not conv_meta:
        warnings.append("Chưa có campaign_conv_action_daily — CPI tạm tính trên mọi conversion (không chỉ install); "
                        "cổng toàn vẹn INSTALL_ACTION trượt.")

    # ---------- change_events
    sources["change_events"] = []
    ce_rows: list[T.ChangeEventRow] = []
    raw_ce: dict[str, dict[str, Any]] = {}
    tz_name = control.time_zone
    if not tz_name and snap_date:
        tz_name = next((r.get("customer.timeZone") for r in snapshots[snap_date] if r.get("customer.timeZone")), None)
    tz = _tz(tz_name)
    seen_ce: set[tuple[str, str, str]] = set()
    for m in _find_meta(code, "change_events", accounts):
        if m["end"] is not None and m["end"] < start:
            continue
        try:
            ce_file = _read_csv(m["path"])
        except T.DataError as exc:
            # AGN-INT-2: change_events hỏng → bỏ file + cảnh báo; cổng CHANGE_EVENTS_TODAY trượt (chỉ chiều giảm)
            warnings.append(f"{exc} Bỏ file change_events này (cổng CHANGE_EVENTS_TODAY trượt).")
            corrupt.setdefault("change_events", []).append(_rel(m["path"]))
            continue
        sources["change_events"].append(_rel(m["path"]))
        for r in ce_file:
            cust, cid = _camp_of(r, m["account"])
            app = str(r.get("app_id") or "")
            if cid not in allowed and not (app and app in ctx.app_ids and cid):
                continue
            key = (str(r.get("change_event") or ""), str(r.get("changed_fields") or ""), cid)
            if key in seen_ce:
                continue
            seen_ce.add(key)
            try:
                ts = datetime.strptime(str(r.get("change_date_time") or "")[:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=tz)
            except ValueError:
                continue
            email = str(r.get("user_email") or "")
            ev = T.ChangeEventRow(ts=ts, customer_id=cust, campaign_id=cid,
                                  resource_type=str(r.get("change_resource_type") or ""),
                                  operation=str(r.get("resource_change_operation") or ""),
                                  client_type=str(r.get("client_type") or ""), user_hash=_user_hash(email),
                                  is_bot=bool(email) and email.strip().lower() in bots,
                                  changed_fields=str(r.get("changed_fields") or ""),
                                  old_tcpa=_fo(r.get("old_tcpa")), new_tcpa=_fo(r.get("new_tcpa")),
                                  old_budget=_fo(r.get("old_budget")), new_budget=_fo(r.get("new_budget")),
                                  change_event=str(r.get("change_event") or ""),
                                  resource_name=str(r.get("change_resource_name") or ""))
            ce_rows.append(ev)
            raw_ce[ev.change_event] = {"user_email": email, "old_resource": r.get("old_resource"),
                                       "new_resource": r.get("new_resource")}
    ce_rows.sort(key=lambda e: (e.ts, e.campaign_id))

    replay_info: Optional[dict[str, Any]] = None
    if replay:
        ce_rows, replay_info, tz_name = _replay_inputs(ctx, accounts, as_of, daily_rows, allowed, snapshots, ce_rows,
                                                       raw_ce, tz_name=tz_name, bots=bots, warnings=warnings,
                                                       app_of=app_of, managed=set(control.campaigns))
        tz = _tz(tz_name)
        # sổ máy: chỉ dòng TRƯỚC 00:00 ngày phát lại (không nhìn trước tương lai)
        ledger_lines = _ledger_before(ledger_lines, datetime.combine(as_of, time.min, tzinfo=tz))
        snap_date = max(snapshots) if snapshots else None

    timeline = settings_timeline(snapshots, ce_rows, ledger_lines, bots, account_tz=tz_name,
                                 human_client_types=human_types, automation_client_types=auto_types,
                                 raw_change_rows=raw_ce)
    # khoá raw: không giữ email trong bundle
    raw_ce.clear()

    human_days: set[tuple[str, date]] = set()
    bot_days: set[tuple[str, date]] = set()
    for ev in ce_rows:
        kind = "bot" if ev.is_bot else _actor_kind(ev.client_type, "", bots, human_types, auto_types)
        (bot_days if kind == "bot" else human_days if kind == "human" else set()).add((ev.campaign_id, ev.ts.date()))
    for sc in timeline:
        if sc.source == "ledger":
            bot_days.add((sc.campaign_id, sc.ts.date()))

    # ---------- dựng CampaignDay
    idx = _snap_index(snapshots)
    currency_snap = None
    if snap_date:
        currency_snap = next((r.get("customer.currencyCode") for r in snapshots[snap_date]
                              if r.get("customer.currencyCode")), None)
    by_key: dict[tuple[date, str], dict[str, Any]] = {}
    for r, acct in daily_rows:
        cust, cid = _camp_of(r, acct)
        if cid not in allowed:
            continue
        d = _d(r.get("segments.date"))
        k = (d, cid)
        cur = by_key.setdefault(k, {"cust": cust, "name": display_name(r.get("campaign.name")), "cost": 0.0,
                                    "impr": 0.0, "clicks": 0.0, "conv": 0.0, "status": r.get("campaign.status")})
        cur["cost"] += _f(r.get("metrics.costMicros"))          # ĐÃ là tiền — không chia 1e6
        cur["impr"] += _f(r.get("metrics.impressions"))
        cur["clicks"] += _f(r.get("metrics.clicks"))
        cur["conv"] += _f(r.get("metrics.conversions"))
    lag_and = int(policy.get("windows.settle_lag_days", 2))
    lag_ios = int(policy.get("windows.settle_lag_days_ios", 4))
    chain = {c for c, r in lin.items() if c != r} | {r for c, r in lin.items() if c != r}
    facts: list[T.CampaignDay] = []
    for (d, cid), v in sorted(by_key.items()):
        app = app_of.get(cid) or (control.campaigns[cid].app_id if cid in control.campaigns else "")
        plat = ctx.app_ids.get(app)
        mc = control.campaigns.get(cid)
        managed = bool(mc is not None and str(mc.customer_id) == str(v["cust"]))
        if mc is not None and not managed:
            warnings.append(f"Camp {cid}: control khai tài khoản {mc.customer_id} nhưng dữ liệu ở {v['cust']} — "
                            "coi như camp không quản.")
        lag = lag_ios if plat in (T.Platform.IOS, None) else lag_and   # nền tảng không rõ → trễ dài (an toàn)
        snap = _snapshot_for_day(idx, cid, d)
        if d in conv_cover:
            installs = inst_by.get((d, cid), 0.0)
            share = (installs / v["conv"]) if v["conv"] else None
        else:
            installs, share = v["conv"], None
        facts.append(T.CampaignDay(
            date=d, customer_id=v["cust"], campaign_id=cid, campaign_name=v["name"], app_id=app, platform=plat,
            cell=(mc.cell if managed else None), managed=managed, cost=v["cost"], impressions=v["impr"],
            clicks=v["clicks"], conversions=v["conv"], installs=installs, install_share=share,
            status=value_on_day("status", cid, d, snapshots, timeline, tz, snap_index=idx) or v["status"],
            primary_status=(snap or {}).get("campaign.primaryStatus") or None,
            primary_status_reasons=(snap or {}).get("campaign.primaryStatusReasons") or None,
            bidding_strategy_type=value_on_day("bidding_strategy_type", cid, d, snapshots, timeline, tz,
                                               snap_index=idx),
            bidding_system_status=(snap or {}).get("campaign.biddingStrategySystemStatus") or None,
            goal_type=value_on_day("goal_type", cid, d, snapshots, timeline, tz, snap_index=idx),
            tcpa=value_on_day("target_cpa", cid, d, snapshots, timeline, tz, snap_index=idx),
            budget=value_on_day("daily_budget", cid, d, snapshots, timeline, tz, snap_index=idx),
            budget_shared=_bool((snap or {}).get("campaignBudget.explicitlyShared")),
            labels=_split((snap or {}).get("label_names")),
            currency=(snap or {}).get("customer.currencyCode") or currency_snap or control.currency,
            settled=d <= as_of - timedelta(days=lag),
            human_change=(cid, d) in human_days, bot_change=(cid, d) in bot_days,
            lineage_root=lin.get(cid) if cid in chain else None))

    # ---------- network (campaign + ad group)
    network: list[T.NetworkDay] = []
    inst_net: dict[tuple[date, str, str], float] = defaultdict(float)
    allc_net: dict[tuple[date, str, str], float] = defaultdict(float)
    for ca in conv_actions:
        if ca.category.upper() == INSTALL_CATEGORY:
            inst_net[(ca.date, ca.campaign_id, ca.network)] += ca.conversions
        allc_net[(ca.date, ca.campaign_id, ca.network)] += ca.all_conversions
    for preset, level in (("campaign_network_daily", "campaign"), ("adgroup_network_daily", "ad_group")):
        sources[preset] = []
        bad_net: list[dict[str, Any]] = []
        net_rows = _read_by_day(_find_meta(code, preset, accounts), start, end, sources[preset], bad=bad_net)
        for b in bad_net:
            # AGN-INT-2: file network hỏng → bỏ file + cảnh báo; cổng DAILY_COVERAGE trượt (chỉ chiều giảm)
            warnings.append(f"{b['why']} Bỏ file {preset} này (cổng DAILY_COVERAGE trượt).")
            corrupt.setdefault(preset, []).append(_rel(b["meta"]["path"]))
        for r, acct in net_rows:
            cust, cid = _camp_of(r, acct)
            if cid not in allowed:
                continue
            d = _d(r.get("segments.date"))
            net = str(r.get("segments.adNetworkType") or "")
            k = (d, cid, net)
            network.append(T.NetworkDay(
                date=d, campaign_id=cid, network=net, cost=_f(r.get("metrics.costMicros")),
                impressions=_f(r.get("metrics.impressions")), clicks=_f(r.get("metrics.clicks")),
                conversions=_f(r.get("metrics.conversions")),
                installs=(inst_net.get(k) if level == "campaign" and d in conv_cover else None),
                all_conversions=(allc_net.get(k) if level == "campaign" and d in conv_cover else None),
                ad_group_id=(str(r.get("adGroup.id") or "") or None) if level == "ad_group" else None))

    # ---------- conversion_action (cấu hình — để băm)
    # Một file mỗi tài khoản: bản chụp CÓ NGÀY (`--by-app`) mới nhất ≤ as_of — không nhìn trước tương lai (phát lại),
    # bỏ bản "snapshot" không ngày. Ngày của từng file ghi lại để cổng CONV_ACTION_HASH đòi bản của chính ngày as_of
    # (kéo hỏng / gán app hỏng → không có bản hôm nay → phép trượt, không âm thầm băm bản cũ).
    sources["conversion_action"] = []
    ca_cfg: list[dict[str, str]] = []
    ca_dates: dict[str, date] = {}
    for m in _latest_dated(code, "conversion_action", accounts, as_of):
        try:
            rows_ca = _read_csv(m["path"])
        except T.DataError as exc:
            # AGN-INT-2: bản chụp cấu hình conversion_action hỏng → bỏ file, KHÔNG ghi ngày của tài khoản → cổng
            # CONV_ACTION_HASH trượt (chỉ cho chiều giảm); lượt vẫn chạy để phanh / giảm chạy được
            warnings.append(f"{exc} Cổng conversion_action trượt (chỉ cho chiều giảm).")
            continue
        ca_dates[m["account"]] = m["start"]
        sources["conversion_action"].append(_rel(m["path"]))
        ca_cfg.extend({**r, "_account": m["account"]} for r in rows_ca)

    settings_latest: dict[str, dict[str, Any]] = {}
    if snap_date:
        for r in snapshots[snap_date]:
            cid = str(r.get("campaign.id"))
            if cid in allowed:
                settings_latest[cid] = dict(r)
    data_through = max((f.date for f in facts), default=None)
    bundle = T.FactsBundle(product=code, as_of=as_of, data_through=data_through, account_tz=tz_name,
                           currency=currency_snap or None, days=facts, network=network, conv_actions=conv_actions,
                           settings_latest=settings_latest, settings_snapshot_date=snap_date, timeline=timeline,
                           change_events=ce_rows, lineage=lin, coverage=_load_coverage(code), sources=sources,
                           warnings=warnings)
    # phụ trợ KHÔNG thuộc trường hợp đồng (không vào JSON): cấu hình conversion_action, ngày có conv_action
    bundle._conv_action_config = ca_cfg          # type: ignore[attr-defined]
    bundle._conv_action_dates = ca_dates         # type: ignore[attr-defined]
    bundle._managed_ids = set(control.campaigns)  # type: ignore[attr-defined]
    # camp máy tạo (effective_control, registered) — băm conversion_action chỉ đổi khi chúng mang action MỚI (SPEC v3)
    bundle._registered_ids = {str(c) for c, m in control.campaigns.items()  # type: ignore[attr-defined]
                              if getattr(m, "registered", False)}
    bundle._excluded = excluded                 # type: ignore[attr-defined]
    bundle._corrupt_files = corrupt             # type: ignore[attr-defined]  # AGN-INT-2: file phụ hỏng đã bỏ
    # BUD-1: chuỗi ngày DÀI (trước cửa sổ facts) cho cổng tiền lệ CPI biên + điểm bão hoà — 60 ngày chỉ đo được lần
    # tăng cách as_of 17…46 ngày; phát lại không dựng (tránh nhìn trước tương lai qua bước đổi sau ngày phát lại)
    bundle._history = []                         # type: ignore[attr-defined]
    if not replay:
        try:
            bundle._history, hw = precedent_history(  # type: ignore[attr-defined]
                ctx, control, policy, as_of=as_of, before=start, accounts=accounts, daily_meta=daily_meta,
                conv_meta=conv_meta, allowed=allowed, ce_rows=ce_rows, snapshots=snapshots, tz_name=tz_name,
                bots=bots, sources=sources)
            bundle.warnings.extend(hw)
        except (OSError, ValueError, csv.Error, UnicodeDecodeError, T.DataError) as e:
            # AGN-INT-2 (vòng chốt): file chỉ nằm trong chuỗi DÀI (ngoài cửa sổ facts) hỏng → chỉ cảnh báo như trước
            # vá, lượt vẫn chạy (không có bundle = mất cả phanh / giảm)
            bundle.warnings.append(f"Không dựng được lịch sử dài cho cổng tiền lệ CPI biên: {type(e).__name__}: {e}")
    if replay_info is not None:
        bundle._replay = replay_info             # type: ignore[attr-defined]
    if with_tree:
        try:
            bundle.tree = load_tree(ctx, control, as_of=as_of)
        except Exception as e:  # noqa: BLE001 — cây hỏng không làm hỏng bảng sự kiện; luật cấu trúc tự từ chối
            bundle.warnings.append(f"Không dựng được cây ad group / ad: {type(e).__name__}: {e}")
            bundle.tree = None
    return bundle


def precedent_history_days(policy: T.PolicyBundle) -> int:
    """Số ngày chuỗi dài cho cổng tiền lệ CPI biên (§B.3.2b): precedent_window_days + eval_window_days (cửa sổ trước của
    lần tăng xa nhất) + 1. Policy không khai → 0 (không dựng)."""
    try:
        w = int(policy.get("scale_v3.precedent_window_days", 0) or 0)
        ev = int(policy.get("scale_v3.eval_window_days", 14) or 14)
    except (TypeError, ValueError):
        return 0
    return w + ev + 1 if w > 0 else 0


def precedent_history(ctx: T.ProductCtx, control: T.ControlFile, policy: T.PolicyBundle, *, as_of: date,
                      before: date, accounts: Sequence[str], daily_meta: list[dict[str, Any]],
                      conv_meta: list[dict[str, Any]], allowed: set[str], ce_rows: Sequence[T.ChangeEventRow],
                      snapshots: Mapping[date, list[dict[str, Any]]], tz_name: Optional[str], bots: Iterable[str],
                      sources: dict[str, list[str]]) -> tuple[list[T.CampaignDay], list[str]]:
    """BUD-1 — chuỗi ngày DÀI [as_of − precedent_history_days, as_of − 1] của camp ĐƯỢC QUẢN cho cổng tiền lệ CPI biên
    và điểm bão hoà (stats.precedent_events / saturation_seed): chi + install (action DOWNLOAD khi có conv_action, còn
    lại mọi conversion — như load_facts) + ngân sách ngày dựng từ MỘT nguồn thống nhất (bản xuất lịch sử giao diện
    `ui_change_history` ∪ change_event API ∪ ảnh chụp cài đặt; cùng thuật toán value_on_day). Chỉ khi chuỗi dài hơn
    cửa sổ facts (`before` = ngày đầu cửa sổ facts). Thiếu lịch sử thay đổi dài → ngân sách phẳng (không có lần tăng
    nào để đo — cổng không chặn, như trước) + cảnh báo. Trả (ngày, cảnh báo)."""
    n = precedent_history_days(policy)
    h_start, h_end = as_of - timedelta(days=n), as_of - timedelta(days=1)
    if n <= 0 or h_start >= before:
        return [], []
    managed = {cid: mc for cid, mc in (control.campaigns or {}).items() if cid in allowed}
    if not managed:
        return [], []
    src = sources.setdefault("precedent_history", [])
    agg: dict[tuple[date, str], dict[str, Any]] = {}
    names: dict[str, str] = {}
    for r, acct in _read_by_day(daily_meta, h_start, h_end, src):
        cust, cid = _camp_of(r, acct)
        names.setdefault(str(r.get("campaign.name") or ""), cid)
        mc = managed.get(cid)
        d = _d(r.get("segments.date"))
        if mc is None or d is None or str(mc.customer_id) != str(cust):
            continue
        v = agg.setdefault((d, cid), {"cust": cust, "name": display_name(r.get("campaign.name")), "cost": 0.0,
                                      "conv": 0.0})
        v["cost"] += _f(r.get("metrics.costMicros"))
        v["conv"] += _f(r.get("metrics.conversions"))
    if not agg:
        return [], []
    cover: set[date] = set()
    for m in conv_meta:
        if m["start"] and m["end"]:
            d = max(m["start"], h_start)
            while d <= min(m["end"], h_end):
                cover.add(d)
                d += timedelta(days=1)
    inst: dict[tuple[date, str], float] = defaultdict(float)
    for r, acct in _read_by_day(conv_meta, h_start, h_end, []):
        _cust, cid = _camp_of(r, acct)
        if cid in managed and str(r.get("segments.conversionActionCategory") or "").upper() == INSTALL_CATEGORY:
            inst[(_d(r.get("segments.date")), cid)] += _f(r.get("metrics.conversions"))
    names.pop("", None)
    warns: list[str] = []
    ui_steps, ui_cover, w = load_ui_changes(ctx, accounts, names, tz_name=tz_name, bots=bots)
    warns.extend(w)
    if not ui_cover:
        warns.append("Chưa có bản xuất lịch sử thay đổi giao diện (ui_change_history) — cổng tiền lệ CPI biên chỉ thấy "
                     "các lần đổi ngân sách trong cửa sổ change_event (khoảng 30 ngày).")
    tz = _tz(tz_name)
    pts: dict[str, list[tuple[datetime, Any, Any]]] = defaultdict(list)
    for cid, rows in _snap_index(snapshots).items():
        for s_day, row in rows:
            v = _snapshot_value(row, "daily_budget")
            pts[cid].append((datetime.combine(s_day, time.min, tzinfo=tz), v, v))
    for s in merge_steps(_api_steps(ce_rows, {}), ui_steps):
        if s["field"] == "daily_budget" and s["campaign_id"] in managed and s.get("after") is not None:
            pts[s["campaign_id"]].append((s["ts"], s.get("before"), s["after"]))
    for cid in pts:
        pts[cid].sort(key=lambda p: p[0])
    lag_and = int(policy.get("windows.settle_lag_days", 2))
    lag_ios = int(policy.get("windows.settle_lag_days_ios", 4))
    out: list[T.CampaignDay] = []
    for (d, cid), v in sorted(agg.items()):
        end_dt = datetime.combine(d + timedelta(days=1), time.min, tzinfo=tz)
        pp = pts.get(cid) or []
        past = [p for p in pp if p[0] < end_dt]
        b = past[-1][2] if past else (pp[0][1] if pp else None)
        mc = managed[cid]
        plat = ctx.app_ids.get(mc.app_id)
        out.append(T.CampaignDay(
            date=d, customer_id=v["cust"], campaign_id=cid, campaign_name=v["name"], app_id=mc.app_id,
            platform=plat, cell=mc.cell, managed=True, cost=v["cost"], impressions=0.0,
            clicks=0.0, conversions=v["conv"], installs=(inst.get((d, cid), 0.0) if d in cover else v["conv"]),
            install_share=None, budget=_fo(b),
            settled=d <= as_of - timedelta(days=lag_ios if plat in (T.Platform.IOS, None) else lag_and)))
    return out, warns


def _ledger_before(lines: Optional[list[T.LedgerLine]], cutoff: datetime) -> Optional[list[T.LedgerLine]]:
    """Dòng sổ máy có `ts` TRƯỚC `cutoff` (phát lại: không nhìn trước tương lai); `ts` không đọc được → bỏ."""
    if not lines:
        return lines
    out = []
    for ln in lines:
        try:
            ts = datetime.fromisoformat(str(ln.get("ts")))
        except (TypeError, ValueError):
            continue
        if ts.tzinfo is None:
            ts = ts.replace(tzinfo=timezone.utc)
        if ts < cutoff:
            out.append(ln)
    return out


def _span_covering(spans: Iterable[tuple[date, date]], day: date) -> tuple[Optional[date], Optional[date]]:
    """Hợp nhất các khoảng [đầu, cuối] (liền kề/chồng nhau) → (cuối, đầu) của khoảng hợp nhất chứa `day`; không chứa →
    (None, đầu sớm nhất) để báo "lịch sử bắt đầu sau ngày này"."""
    merged: list[list[date]] = []
    for s, e in sorted(spans):
        if merged and s <= merged[-1][1] + timedelta(days=1):
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    for s, e in merged:
        if s <= day <= e:
            return e, s
    return None, (merged[0][0] if merged else None)


def _replay_inputs(ctx: T.ProductCtx, accounts: list[str], as_of: date, daily_rows: list, allowed: set[str],
                   snapshots: dict[date, list[dict[str, Any]]], ce_rows: list[T.ChangeEventRow],
                   raw_ce: dict[str, dict[str, Any]], *, tz_name: Optional[str], bots: set[str],
                   warnings: list[str], app_of: dict[str, str],
                   managed: Iterable[str] = ()) -> tuple[list[T.ChangeEventRow], dict[str, Any],
                                                                      Optional[str]]:
    """PHÁT LẠI ngày `as_of` như thể máy chạy lúc 00:00 ngày đó: ảnh chụp cài đặt dựng NGƯỢC từ ảnh chụp thật gần nhất
    SAU ngày đó (tài khoản chưa có → ảnh chụp thật của chính ngày đó, cũng kéo sau 00:00 nên cũng dựng ngược; không
    có cả hai → không có ảnh chụp ngày này, SETTINGS_TODAY trượt), lùi qua mọi bước đổi (lịch sử giao diện đã parse ∪ change_event API, gộp trùng); dòng thời gian chỉ
    giữ bước TRƯỚC 00:00 (không nhìn trước tương lai), bước của người trong ngày trả riêng (`steps_today`) để
    run.replay chấm. Sửa `snapshots` tại chỗ (thêm ngày as_of); trả (change_event đã lọc + bước người, info, tz)."""
    code = ctx.code
    future: dict[str, tuple[date, Path]] = {}
    same_day: dict[str, tuple[date, Path]] = {}
    for m in _find_meta(code, "campaign_settings", accounts):
        sd = m["start"] if m["start"] == m["end"] else None
        if sd is None or sd < as_of:
            continue
        if sd == as_of:
            # ảnh chụp thật CỦA CHÍNH ngày phát lại được kéo SAU 00:00 → cũng phải dựng ngược (lùi bước trong ngày),
            # không dùng thẳng; chỉ dùng khi tài khoản chưa có ảnh chụp nào sau ngày này
            same_day.setdefault(m["account"], (sd, m["path"]))
            continue
        cur = future.get(m["account"])
        if cur is None or sd < cur[0]:
            future[m["account"]] = (sd, m["path"])
    for a, v in same_day.items():
        future.setdefault(a, v)
    names: dict[str, str] = {}
    fut_rows: list[tuple[str, date, list[dict[str, Any]]]] = []
    for acct, (sd, path) in sorted(future.items()):
        rows = [r for r in _read_csv(path) if str(r.get("campaign.appCampaignSetting.appId") or "") in ctx.app_ids]
        for r in rows:
            names.setdefault(str(r.get("campaign.name") or ""), str(r.get("campaign.id") or ""))
            app_of.setdefault(str(r.get("campaign.id") or ""), str(r.get("campaign.appCampaignSetting.appId")))
            if not tz_name and r.get("customer.timeZone"):
                tz_name = str(r["customer.timeZone"])
        fut_rows.append((acct, sd, rows))
    for r, acct in daily_rows:
        names.setdefault(str(r.get("campaign.name") or ""), _camp_of(r, acct)[1])
    names.pop("", None)
    tz = _tz(tz_name)
    cutoff = datetime.combine(as_of, time.min, tzinfo=tz)
    ui_steps, _ui_end, w = load_ui_changes(ctx, accounts, names, tz_name=tz_name, bots=bots)
    warnings.extend(w)
    # Độ phủ lịch sử thay đổi theo KHOẢNG [đầu, cuối] (bản xuất giao diện theo tên file ∪ cửa sổ change_event API đủ):
    # phủ của ngày phát lại = cuối của khoảng hợp nhất CHỨA ngày đó; ngày nằm trước mọi khoảng → không phủ (None), không
    # lấy "cuối" của một khoảng bắt đầu sau ngày đó (bước đổi trước đầu khoảng sẽ không được tháo ngược).
    spans: dict[str, list[tuple[date, date]]] = defaultdict(list)
    for m in _find_meta(code, UI_HISTORY_PRESET, accounts):
        if m["start"] is not None and m["end"] is not None:
            spans[m["account"]].append((m["start"], m["end"]))
    cov = _load_coverage(code)
    for a in accounts:
        blk = cov.get(f"google_ads:change_events@{a}") or {}
        s, e = _d((blk.get("window") or {}).get("start")), _d((blk.get("window") or {}).get("end"))
        if s is not None and e is not None and blk.get("complete") is True:
            spans[a].append((s, e))
    cover: dict[str, Optional[date]] = {}
    cover_from: dict[str, Optional[date]] = {}
    for a, sp in spans.items():
        cover[a], cover_from[a] = _span_covering(sp, as_of)
    steps = [s for s in merge_steps(_api_steps(ce_rows, raw_ce), ui_steps) if s["campaign_id"] in allowed]
    # ngày tạo / gỡ camp (change_event CREATE/REMOVE, bước trạng thái → REMOVED) + ngày chi đầu/cuối (campaign_daily):
    # ảnh chụp thật dùng để dựng ngược bỏ camp REMOVED và có cả camp tạo SAU ngày phát lại (replay_existence)
    created_at: dict[str, datetime] = {}
    removed_at: dict[str, datetime] = {}
    for e in ce_rows:
        if e.resource_type != "CAMPAIGN" or e.campaign_id not in allowed:
            continue
        op = str(e.operation or "").upper()
        if op == "CREATE" and (e.campaign_id not in created_at or e.ts < created_at[e.campaign_id]):
            created_at[e.campaign_id] = e.ts
        if op == "REMOVE" and (e.campaign_id not in removed_at or e.ts < removed_at[e.campaign_id]):
            removed_at[e.campaign_id] = e.ts
    for s in steps:
        if s["field"] == "status" and str(s.get("after") or "").upper() == "REMOVED":
            cid = str(s["campaign_id"])
            if cid not in removed_at or s["ts"] < removed_at[cid]:
                removed_at[cid] = s["ts"]
    first_spend: dict[str, date] = {}
    last_spend: dict[str, date] = {}
    known: set[str] = {str(s["campaign_id"]) for s in steps}
    for r, acct in daily_rows:
        cid = _camp_of(r, acct)[1]
        d = _d(r.get("segments.date"))
        if cid not in allowed or d is None:
            continue
        known.add(cid)
        if _f(r.get("metrics.costMicros")) > 0:
            first_spend[cid] = min(first_spend.get(cid, d), d)
            last_spend[cid] = max(last_spend.get(cid, d), d)
    rebuilt: list[dict[str, Any]] = []
    unrev: list[tuple[str, str]] = []
    pull_unknown: list[tuple[str, str]] = []
    snap_from: dict[str, date] = {}
    exist: dict[str, Any] = {"dropped": [], "creation_unknown": [], "unknown_settings": [], "partial_why": []}
    in_any: set[str] = set()
    for acct, sd, rows in fut_rows:
        mine = [r for r in rows if str(r.get("campaign.id")) in allowed]
        if mine:
            snap_from[acct] = sd                      # tài khoản có camp của sản phẩm trong ảnh chụp dựng ngược
        in_any.update(str(r.get("campaign.id")) for r in mine)
        until = datetime.combine(sd, time.min, tzinfo=tz)
        # giờ kéo ảnh chụp trong ngày `sd` không ghi trong file → camp gỡ trong ngày đó vẫn tính là gỡ trước ảnh chụp
        ex = replay_existence(mine, cutoff=cutoff, until=until + timedelta(days=1), tz=tz, created_at=created_at,
                              first_spend=first_spend, last_spend=last_spend, removed_at=removed_at, known=())
        for k in ("dropped", "creation_unknown"):
            exist[k].extend(ex[k])
        rebuilt.extend(reconstruct_snapshot(ex["rows"], steps, at=cutoff, until=until, day=as_of, unknown=unrev,
                                            pull_unknown=pull_unknown))
    if fut_rows:
        last_until = datetime.combine(max(sd for _, sd, _ in fut_rows), time.min, tzinfo=tz) + timedelta(days=1)
        gone = replay_existence([], cutoff=cutoff, until=last_until, tz=tz, created_at=created_at,
                                first_spend=first_spend, last_spend=last_spend, removed_at=removed_at,
                                known=known - in_any)
        exist["unknown_settings"] = gone["unknown_settings"]
    if exist["unknown_settings"]:
        exist["partial_why"].append(f"{len(exist['unknown_settings'])} camp tồn tại ngày này nhưng đã bị gỡ trước ảnh "
                                    "chụp thật (không dựng được cài đặt): " + ", ".join(exist["unknown_settings"][:8]))
    if exist["creation_unknown"]:
        exist["partial_why"].append(f"{len(exist['creation_unknown'])} camp không rõ ngày tạo (không ngày bắt đầu, "
                                    "không chi, không dòng tạo): " + ", ".join(sorted(exist["creation_unknown"])[:8]))
    unrev_l = sorted(set(unrev))
    if unrev_l:
        exist["partial_why"].append(f"{len(unrev_l)} trường không dựng ngược được (bước đổi sớm nhất không có giá trị "
                                    "trước): " + ", ".join(f"{c}:{f}" for c, f in unrev_l[:8]))
    pull_l = sorted(set(pull_unknown))
    if pull_l:
        exist["partial_why"].append(f"{len(pull_l)} trường có bước đổi trong NGÀY chụp ảnh thật mà giá trị ảnh chụp không "
                                    "khớp chuỗi bước đó (giờ kéo ảnh chụp không ghi) — không dựng ngược: "
                                    + ", ".join(f"{c}:{f}" for c, f in pull_l[:8]))
    mset = {str(x) for x in managed}
    elig_unknown = sorted({str(r.get("campaign.id")) for r in rebuilt
                           if str(r.get("campaign.id")) in mset and not r.get("campaign.primaryStatus")})
    # Điều kiện camp (G11) chỉ CẦN khi có bước phải chấm trên camp đó: bước người/công cụ trong ngày (chấm ở đây) —
    # đề xuất của máy trên các camp này do run.replay đối chiếu với `eligibility_unknown`.
    day_end = cutoff + timedelta(days=1)
    need_elig = sorted({str(s["campaign_id"]) for s in steps if cutoff <= s["ts"] < day_end}
                       & set(elig_unknown))
    if need_elig:
        exist["partial_why"].append(f"{len(need_elig)} camp được quản có bước đổi trong ngày nhưng không dựng ngược "
                                    "được primary_status / trạng thái chiến lược giá (Google không lưu lịch sử) — "
                                    "điều kiện camp (G11) không chấm được: " + ", ".join(need_elig[:8]))
    if exist["dropped"]:
        warnings.append(f"Phát lại {as_of:%d/%m}: bỏ {len(exist['dropped'])} camp tạo SAU ngày này khỏi ảnh chụp dựng "
                        "ngược.")
    if rebuilt:
        snapshots[as_of] = rebuilt
    else:
        # không dựng được → KHÔNG dùng thẳng ảnh chụp thật của chính ngày này (kéo sau 00:00 = nhìn trước tương lai):
        # bỏ nó để SETTINGS_TODAY trượt
        snapshots.pop(as_of, None)
        warnings.append("Phát lại: chưa có ảnh chụp cài đặt thật nào từ ngày này trở đi để dựng ngược.")
    past = [e for e in ce_rows if e.ts < cutoff]
    for s in steps:
        if s["source"] == "ui_history" and s["ts"] < cutoff:
            ev = _step_to_event(s)
            past.append(ev)
            if s["field"] == "status":
                raw_ce[ev.change_event] = {"user_email": "", "old_resource": json.dumps({"status": s["before"]}),
                                           "new_resource": json.dumps({"status": s["after"]})}
    past.sort(key=lambda e: (e.ts, e.campaign_id))
    today = [s for s in steps if cutoff <= s["ts"] < cutoff + timedelta(days=1)]
    info = {"cover": cover, "cover_from": cover_from, "steps_today": today,
            "snapshot_from": snap_from, "pull_time_unknown": [f"{c}:{f}" for c, f in pull_l],
            "ui_steps": len(ui_steps), "steps": len(steps), "rebuilt_campaigns": len(rebuilt),
            "dropped_not_created": sorted(set(exist["dropped"])),
            "creation_unknown": sorted(set(exist["creation_unknown"])),
            "unknown_settings": list(exist["unknown_settings"]),
            "unreversed": [f"{c}:{f}" for c, f in unrev_l], "eligibility_unknown": elig_unknown,
            "partial": bool(exist["partial_why"]), "partial_why": list(exist["partial_why"])}
    return past, info, tz_name


# ============================================================================ truy vấn bundle
def campaign_days(bundle: T.FactsBundle, campaign_id: str, *, settled_only: bool = True,
                  follow_lineage: bool = True) -> list[T.CampaignDay]:
    """Dòng ngày của một camp, sắp theo ngày. follow_lineage: gộp cả camp cũ cùng chuỗi `replaces` (tổ tiên)
    thành MỘT dòng/ngày mang campaign_id của camp đang hỏi (số cộng, cài đặt ưu tiên dòng của chính camp)."""
    cid = str(campaign_id)
    members = {cid}
    if follow_lineage and bundle.lineage:
        root = bundle.lineage.get(cid)
        if root is not None:
            # Cùng gốc = cả chuỗi. Camp MỚI hơn cid trong chuỗi luôn là camp có trong control (được quản) →
            # loại các camp được quản khác cid; phần còn lại là tổ tiên đã bị thay.
            managed_ids = {d.campaign_id for d in bundle.days if d.managed}
            members |= {c for c, r in bundle.lineage.items() if r == root and (c == cid or c not in managed_ids)}
    rows = [d for d in bundle.days if d.campaign_id in members and (d.settled or not settled_only)]
    if members == {cid}:
        return sorted(rows, key=lambda r: r.date)
    by_date: dict[date, list[T.CampaignDay]] = defaultdict(list)
    for r in rows:
        by_date[r.date].append(r)
    out = []
    for d in sorted(by_date):
        group = sorted(by_date[d], key=lambda r: (r.campaign_id != cid, r.campaign_id))
        own = group[0]
        merged = T.CampaignDay(**{f: getattr(own, f) for f in T.FACT_COLUMNS})
        merged.campaign_id = cid
        merged.labels = list(own.labels or [])
        for f in ("cost", "impressions", "clicks", "conversions", "installs"):
            setattr(merged, f, float(sum(getattr(x, f) or 0.0 for x in group)))
        merged.install_share = (merged.installs / merged.conversions) if merged.conversions and \
            all(x.install_share is not None for x in group) else (own.install_share if len(group) == 1 else None)
        merged.human_change = any(x.human_change for x in group)
        merged.bot_change = any(x.bot_change for x in group)
        out.append(merged)
    return out


def network_days(bundle: T.FactsBundle, campaign_id: str, *, level: str = "campaign") -> list[T.NetworkDay]:
    """NetworkDay của camp: level "campaign" (ad_group_id None) hoặc "ad_group". Không trộn hai cấp (cộng trùng)."""
    want_ag = level == "ad_group"
    return sorted([n for n in bundle.network if n.campaign_id == str(campaign_id)
                   and ((n.ad_group_id is not None) == want_ag)], key=lambda n: (n.date, n.network))


def _managed_ids_of(bundle: T.FactsBundle) -> set[str]:
    ids = getattr(bundle, "_managed_ids", None)
    if ids is None:   # bundle sao chép mất thuộc tính phụ → suy từ dòng ngày đã gắn cờ được quản
        ids = {d.campaign_id for d in bundle.days if d.managed}
    return {str(x) for x in ids}


def _conv_dates_of(bundle: T.FactsBundle) -> dict[str, date]:
    """{tài khoản: ngày bản chụp conversion_action đã dùng}. Bundle sao chép mất thuộc tính phụ → đọc lại từ tên file
    trong sources (google_ads_conversion_action_<tài khoản>_<MÃ>_<ngày>.csv)."""
    got = getattr(bundle, "_conv_action_dates", None)
    if got is not None:
        return dict(got)
    out: dict[str, date] = {}
    for rel in (bundle.sources or {}).get("conversion_action", []):
        m = re.search(r"google_ads_conversion_action_(\d+)_.+_(\d{4}-\d{2}-\d{2})\.csv$", Path(rel).name)
        if m:
            out[m.group(1)] = _d(m.group(2))
    return out


def conv_action_hash(bundle: T.FactsBundle) -> str:
    """Băm cấu hình conversion_action CÓ THỂ VÀO CPI (preset conversion_action: category/type/status/counting/lookback/
    attribution/include/primary — mọi cột trừ tên) + bộ action được chọn của từng camp ĐƯỢC QUẢN trong snapshot mới
    nhất. Action vào băm: category DOWNLOAD (định nghĩa install) hoặc có trong selectiveOptimization của một camp được
    quản. Action ẩn/khác loại không được chọn (sự kiện Firebase/GA4 tự nhập, PAGE_VIEW…) và camp không quản (nhân bản
    mới, camp người) KHÔNG làm đổi băm. Trả `<CONV_HASH_VERSION>:<sha256>`."""
    cfg = getattr(bundle, "_conv_action_config", None)
    if cfg is None:   # bundle dựng lại/sao chép: đọc lại đúng file đã ghi trong sources
        cfg = []
        try:
            import registry
            root = registry.repo_root()
        except Exception:  # noqa: BLE001
            root = Path.cwd()
        for rel in (bundle.sources or {}).get("conversion_action", []):
            p = Path(rel) if Path(rel).is_absolute() else root / rel
            if p.exists():
                m = re.search(r"google_ads_conversion_action_(\d+)_", p.name)
                cfg.extend({**r, "_account": m.group(1) if m else ""} for r in _read_csv(p))
    managed = _managed_ids_of(bundle)
    registered = {str(x) for x in (getattr(bundle, "_registered_ids", None) or set())}
    all_sel = {cid: sorted(_split(r.get("campaign.selectiveOptimization.conversionActions")))
               for cid, r in sorted(bundle.settings_latest.items()) if str(cid) in managed}
    # SPEC v3 (tích hợp Z): camp máy tạo nhân bản đúng conversion action của camp nguồn (writer CLONE_MISMATCH) — thêm
    # một camp như vậy không đổi định nghĩa CPI nên KHÔNG đổi băm (không thì mỗi lần tạo camp G10 chặn mọi lệnh tăng
    # của sản phẩm trong cả cửa sổ dựng lại nền CPI). Camp máy tạo mang action ngoài bộ của camp khai → vào băm.
    selected = {cid: v for cid, v in all_sel.items() if str(cid) not in registered}
    base_sel = {x for v in selected.values() for x in v}
    extra = sorted({x for cid, v in all_sel.items() if str(cid) in registered for x in v} - base_sel)
    if extra:
        selected["_registered_extra"] = extra
    sel_res = {x for v in all_sel.values() for x in v}
    sel_pairs = {(m.group(1), m.group(2)) for x in sel_res for m in [_CONV_RES_RE.search(x)] if m}
    actions = []
    for r in cfg:
        cat = str(r.get("conversionAction.category") or "").upper()
        res = str(r.get("conversionAction.resourceName") or "")
        m = _CONV_RES_RE.search(res)
        acct = m.group(1) if m else str(r.get("_account") or "")
        aid = m.group(2) if m else str(r.get("conversionAction.id") or "")
        if cat != INSTALL_CATEGORY and res not in sel_res and (acct, aid) not in sel_pairs:
            continue
        # bỏ tên (đổi tên không đổi định nghĩa) + ô rỗng (API bỏ trường false/rỗng — cột có/không theo ngày không
        # được làm đổi băm)
        actions.append({k: v for k, v in sorted(r.items())
                        if not k.lower().endswith(".name") and v not in (None, "")})
    actions.sort(key=lambda a: json.dumps(a, sort_keys=True))
    return f"{CONV_HASH_VERSION}:" + T.sha256_hex(T.canonical_json({"actions": actions, "selected": selected}))


def conv_hash_version(h: Optional[str]) -> str:
    """Phiên bản cách băm của một mã băm trên sổ ("v1" = mã cũ không tiền tố)."""
    s = str(h or "")
    return s.split(":", 1)[0] if ":" in s else "v1"


def conv_change_since(lines: Iterable[Mapping[str, Any]], *, before: Optional[date] = None) -> Optional[date]:
    """Ngày gần nhất mã băm conversion_action đổi, suy từ chuỗi RUN_DONE trên sổ (detail.conv_action_hash +
    detail.day): dòng RUN_DONE đầu tiên mang băm khác dòng trước nó CÙNG PHIÊN BẢN băm (đổi cách băm không phải đổi
    cấu hình). Chưa đổi lần nào / chưa có mốc → None. `before` (phát lại): chỉ xét dòng của ngày < before.
    So hôm nay với lượt trước là việc của integrity_gate (prev_conv_action_hash)."""
    prev, since = None, None
    for ln in lines or []:
        if ln.get("event") != T.LedgerEvent.RUN_DONE.value:
            continue
        d = ln.get("detail") or {}
        h = d.get("conv_action_hash")
        if not h:
            continue
        day = _d(d.get("day")) or _d(ln.get("ts"))
        if before is not None and (day is None or day >= before):
            continue
        if prev is not None and h != prev and conv_hash_version(h) == conv_hash_version(prev):
            since = day or since
        prev = h
    return since


def prev_conv_hash(lines: Iterable[Mapping[str, Any]], *, before: Optional[date] = None) -> Optional[str]:
    """Mốc băm lượt trước (RUN_DONE gần nhất có băm). Mốc khác phiên bản cách băm hiện hành → None (lấy lượt này làm
    mốc). `before` (phát lại): chỉ xét dòng của ngày < before — không so với băm của tương lai."""
    for ln in reversed(list(lines or [])):
        if ln.get("event") != T.LedgerEvent.RUN_DONE.value:
            continue
        d = ln.get("detail") or {}
        h = d.get("conv_action_hash")
        if not h:
            continue
        if before is not None:
            day = _d(d.get("day")) or _d(ln.get("ts"))
            if day is None or day >= before:
                continue
        return str(h) if conv_hash_version(h) == CONV_HASH_VERSION else None
    return None


# ============================================================================ asset (hằng tuần: D11/D12, R9)
def _latest_dated(code: str, preset: str, accounts: Iterable[str], as_of: date) -> list[dict[str, Any]]:
    """File bản chụp có ngày (`--by-app`) mới nhất ≤ as_of của MỖI tài khoản."""
    best: dict[str, dict[str, Any]] = {}
    for m in _find_meta(code, preset, accounts):
        if m["start"] is None or m["start"] != m["end"] or m["start"] > as_of:
            continue
        cur = best.get(m["account"])
        if cur is None or (m["start"], m["mtime"]) > (cur["start"], cur["mtime"]):
            best[m["account"]] = m
    return [best[a] for a in sorted(best)]


def _fresh_dated(code: str, preset: str, accounts: Iterable[str], as_of: date, days: int) -> list[dict[str, Any]]:
    """Như _latest_dated nhưng bỏ bản chụp cũ hơn `days` ngày (lượt kéo tuần hỏng nhiều tuần → không coi số cũ là
    hiện trạng: asset bị từ chối đã sửa không chặn R3 mãi, brief R9 không trích ad strength cũ)."""
    return [m for m in _latest_dated(code, preset, accounts, as_of) if m["start"] >= as_of - timedelta(days=days)]


def _media_kind(field_type: str) -> Optional[str]:
    ft = str(field_type or "").upper()
    if "VIDEO" in ft:
        return "video"
    if "IMAGE" in ft:
        return "ảnh"
    return None


def asset_replace_cap(field_type: str, n_assets: int) -> int:
    """Số asset tối đa được thay một lượt theo luật R9 (≤ 2/5 headline, ≤ 2/5 description, ≤ 30% ảnh/video)."""
    share = ASSET_REPLACE_SHARE.get(str(field_type or "").upper(), ASSET_REPLACE_SHARE_MEDIA)
    return int(n_assets * share + 1e-9)


def load_assets(ctx: T.ProductCtx, control: T.ControlFile, *, as_of: date,
                days: int = ASSET_DAYS_DEFAULT) -> dict[str, dict[str, Any]]:
    """Dữ liệu asset hằng tuần → `CampaignMetrics.extra` (diagnose D12, policy R3/R9). {campaign_id: {
    assets [{asset_id, field_type, asset_type, impressions, installs, cost, label}], asset_formats_missing [...],
    assets_disapproved [asset_id…], ad_strength {GOOD: n, …}, recommendations [type…], asset_window [đầu, cuối],
    asset_texts [{asset_id, field_type HEADLINE|DESCRIPTION, text, approval_status, enabled}] (chữ nguyên văn —
    đếm độ phủ chủ đề cốt lõi; vắng khoá = file không có cột chữ)}}.

    Nguồn (đều `google_ads_pull.py --by-app`, runner kéo thứ Hai): asset_performance (ngày × camp × asset; cửa sổ
    = `days` ngày kết thúc ở ngày có số mới nhất ≤ as_of − 1), asset_content (asset đang gắn camp + trạng thái
    duyệt), ad_strength, recommendation (chỉ đọc). `installs` = metrics.conversions của asset (camp mục tiêu
    install). Thiếu file — hoặc bản chụp asset_content/ad_strength/recommendation cũ hơn `days` ngày — → camp không
    có khoá đó (diagnose không gắn cờ — không đoán)."""
    code = ctx.code
    accounts = list(dict.fromkeys([*(ctx.accounts or []), *(control.accounts or [])]))
    out: dict[str, dict[str, Any]] = {}
    perf_meta = [m for m in _find_meta(code, "asset_performance", accounts)
                 if m["end"] is not None and m["start"] is not None and m["start"] < as_of]
    last = min(max(m["end"] for m in perf_meta), as_of - timedelta(days=1)) if perf_meta else None
    if last is not None and last >= as_of - timedelta(days=days):    # số asset cũ hơn cửa sổ → không dùng
        first = last - timedelta(days=days - 1)
        agg: dict[tuple[str, str, str], dict[str, Any]] = {}
        seen_days: dict[str, set[str]] = defaultdict(set)
        for r, acct in _read_by_day(perf_meta, first, last, []):
            _cust, cid = _camp_of(r, acct)
            if not cid or (r.get("app_id") and str(r.get("app_id")) not in ctx.app_ids):
                continue
            aid = str(r.get("asset.id") or "")
            ft = str(r.get("adGroupAdAssetView.fieldType") or "")
            if not aid:
                continue
            a = agg.setdefault((cid, aid, ft), {"asset_id": aid, "field_type": ft,
                                                "asset_type": str(r.get("asset.type") or ""),
                                                "impressions": 0.0, "installs": 0.0, "cost": 0.0, "label": ""})
            a["impressions"] += _f(r.get("metrics.impressions"))
            a["installs"] += _f(r.get("metrics.conversions"))
            a["cost"] += _f(r.get("metrics.costMicros"))
            a["label"] = str(r.get("adGroupAdAssetView.performanceLabel") or a["label"])
            seen_days[cid].add(str(r.get("segments.date") or "")[:10])
        for (cid, _aid, _ft), a in sorted(agg.items()):
            ds = sorted(x for x in seen_days.get(cid, ()) if x)
            o = out.setdefault(cid, {"assets": [], "asset_window": [ds[0], ds[-1]] if ds else
                                     [first.isoformat(), last.isoformat()], "asset_days": len(ds)})
            o["assets"].append(a)
        for cid, o in out.items():
            kinds = {_media_kind(a["field_type"]) for a in o["assets"] if a["impressions"] > 0}
            o["asset_formats_missing"] = [k for k in ("video", "ảnh") if k not in kinds]
    for m in _fresh_dated(code, "asset_content", accounts, as_of, days):
        for r in _read_csv(m["path"]):
            cid = str(r.get("campaign.id") or "")
            if not cid or (r.get("app_id") and str(r.get("app_id")) not in ctx.app_ids):
                continue
            o = out.setdefault(cid, {})
            o.setdefault("assets_disapproved", [])
            # Chữ asset (SPEC v2 §A — product_core): giữ nguyên văn HEADLINE/DESCRIPTION để đếm độ phủ chủ đề cốt
            # lõi (D21, brief R9, guard ghi chữ). Cột theo app là `asset.textAsset.text`, preset gốc là
            # `asset.text_asset.text`. Không vào JSON quyết định (report bỏ khoá này, chỉ giữ số đếm).
            ft = str(r.get("field_type") or "").upper()
            if ft in TEXT_FIELD_TYPES:
                txt = r.get("asset.textAsset.text")
                if txt is None:
                    txt = r.get("asset.text_asset.text")
                aid = str(r.get("asset.id") or "")
                if txt is None or not aid:
                    # file thiếu cột chữ (bản kéo cũ) → camp KHÔNG có khoá asset_texts = "chưa đọc được chữ"
                    # (không đếm thành độ phủ 0 — tránh báo thiếu chủ đề giả)
                    o["asset_texts_unreadable"] = int(o.get("asset_texts_unreadable") or 0) + 1
                else:
                    lst = o.setdefault("asset_texts", [])
                    if not any(x["asset_id"] == aid and x["field_type"] == ft for x in lst):
                        lst.append({"asset_id": aid, "field_type": ft, "text": str(txt),
                                    "approval_status": str(r.get("approval_status") or "").upper(),
                                    "enabled": r.get("enabled")})
            if str(r.get("approval_status") or "").upper() in ("DISAPPROVED", "AREA_OF_INTEREST_ONLY_DISAPPROVED"):
                aid = str(r.get("asset.id") or "")
                if aid and aid not in o["assets_disapproved"]:
                    o["assets_disapproved"].append(aid)
            o["asset_content_date"] = m["start"].isoformat()
    for m in _fresh_dated(code, "ad_strength", accounts, as_of, days):
        for r in _read_csv(m["path"]):
            cid = str(r.get("campaign.id") or "")
            if not cid or (r.get("app_id") and str(r.get("app_id")) not in ctx.app_ids):
                continue
            if str(r.get("adGroupAd.status") or "").upper() not in ("", "ENABLED"):
                continue
            s = str(r.get("adGroupAd.adStrength") or "") or "UNSPECIFIED"
            o = out.setdefault(cid, {})
            o.setdefault("ad_strength", {})
            o["ad_strength"][s] = o["ad_strength"].get(s, 0) + 1
    for m in _fresh_dated(code, "recommendation", accounts, as_of, days):
        for r in _read_csv(m["path"]):
            cid = str(r.get("campaign.id") or "")
            if not cid or (r.get("app_id") and str(r.get("app_id")) not in ctx.app_ids):
                continue
            if _bool(r.get("recommendation.dismissed")):
                continue
            o = out.setdefault(cid, {})
            t = str(r.get("recommendation.type") or "")
            if t and t not in o.setdefault("recommendations", []):
                o["recommendations"].append(t)
    return out


# ============================================================================ chữ quảng cáo theo ad (SPEC v2 §E)
_ASSET_VIEW_RE = re.compile(r"adGroupAdAssetViews/(\d+)~(\d+)~(\d+)~([A-Z_]+)")
AD_TEXT_PERF_DAYS = 60                              # lịch sử số asset theo ad giữ cho chọn chỗ thay + chấm 14 ngày


def _text_key(t: Any) -> str:
    import unicodedata
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", str(t or "")).casefold()).strip()


def load_ad_text(ctx: T.ProductCtx, control: T.ControlFile, *, as_of: date, max_age_days: int = 3,
                 perf_days: int = AD_TEXT_PERF_DAYS) -> dict[str, Any]:
    """Chữ quảng cáo THEO TỪNG AD (đòn thay chữ, SPEC v2 §E / rep_35 §3). Không bao giờ ném vì thiếu file: trả
    {"snapshot_date": None, "campaigns": {}, "why": lý do} → không có chỗ thay nào (đọc lỗi = không ghi chữ).

    {"snapshot_date": "YYYY-MM-DD", "campaigns": {campaign_id: {ad_id: {"ad_group_id", "status", "approval_status",
      "review_status", "lines": {"HEADLINE": [{position, text, approval_status, review_status, label, asset_id}],
      "DESCRIPTION": [...]}}}}, "perf": {(ad_id, field_type, asset_id): {"YYYY-MM-DD": {"impressions", "conversions",
      "label"}}}, "perf_end": "YYYY-MM-DD" | None}

    Nguồn (đều `google_ads_pull.py --by-app`): bản chụp `ad_text` mới nhất ≤ as_of, không cũ hơn `max_age_days`
    ngày (preset mới — chữ + trạng thái duyệt + nhãn theo dòng); `asset_content` (asset.id ↔ chữ theo camp, để nối
    với số); `asset_performance` (ngày × ad × asset — ad tách từ adGroupAdAssetView.resourceName)."""
    code = ctx.code
    accounts = list(dict.fromkeys([*(ctx.accounts or []), *(control.accounts or [])]))
    out: dict[str, Any] = {"snapshot_date": None, "campaigns": {}, "perf": {}, "perf_end": None, "why": ""}
    metas = _fresh_dated(code, "ad_text", accounts, as_of, max_age_days)
    if not metas:
        out["why"] = (f"chưa có bản chụp chữ theo ad (google_ads_pull --preset ad_text --by-app) trong {max_age_days} "
                      "ngày gần nhất")
        return out
    camps: dict[str, dict[str, Any]] = {}
    snap = None
    for m in metas:
        snap = max(snap, m["start"]) if snap else m["start"]
        for r in _read_csv(m["path"]):
            cid, ad_id = str(r.get("campaign.id") or ""), str(r.get("ad.id") or "")
            if not cid or not ad_id or (r.get("app_id") and str(r.get("app_id")) not in ctx.app_ids):
                continue
            if cid not in control.campaigns:
                continue
            ft = str(r.get("field_type") or "").upper()
            if ft not in TEXT_FIELD_TYPES:
                continue
            ad = camps.setdefault(cid, {}).setdefault(ad_id, {
                "ad_group_id": str(r.get("ad_group.id") or ""), "status": str(r.get("ad.status") or "").upper(),
                "approval_status": str(r.get("ad.approval_status") or "").upper(),
                "review_status": str(r.get("ad.review_status") or "").upper(),
                "lines": {"HEADLINE": [], "DESCRIPTION": []}})
            try:
                pos = int(float(r.get("position") or 0))
            except (TypeError, ValueError):
                pos = len(ad["lines"][ft])
            ad["lines"][ft].append({"position": pos, "text": str(r.get("text") or ""),
                                    "approval_status": str(r.get("approval_status") or "").upper(),
                                    "review_status": str(r.get("review_status") or "").upper(),
                                    "label": str(r.get("performance_label") or "").upper(), "asset_id": ""})
    for ads in camps.values():
        for ad in ads.values():
            for ft in TEXT_FIELD_TYPES:
                ad["lines"][ft].sort(key=lambda x: x["position"])
    # asset.id ↔ chữ (theo camp + loại) — nối dòng chữ với số asset_performance
    text_to_asset: dict[tuple[str, str, str], str] = {}
    for m in _fresh_dated(code, "asset_content", accounts, as_of, max(max_age_days, 14)):
        for r in _read_csv(m["path"]):
            cid = str(r.get("campaign.id") or "")
            ft = str(r.get("field_type") or "").upper()
            txt = r.get("asset.textAsset.text")
            if txt is None:
                txt = r.get("asset.text_asset.text")
            aid = str(r.get("asset.id") or "")
            if cid and ft in TEXT_FIELD_TYPES and txt and aid:
                text_to_asset.setdefault((cid, ft, _text_key(txt)), aid)
    for cid, ads in camps.items():
        for ad in ads.values():
            for ft in TEXT_FIELD_TYPES:
                for ln in ad["lines"][ft]:
                    ln["asset_id"] = text_to_asset.get((cid, ft, _text_key(ln["text"])), "")
    perf: dict[tuple[str, str, str], dict[str, dict[str, Any]]] = {}
    perf_meta = [m for m in _find_meta(code, "asset_performance", accounts)
                 if m["end"] is not None and m["start"] is not None and m["start"] < as_of]
    if perf_meta:
        last = min(max(m["end"] for m in perf_meta), as_of - timedelta(days=1))
        first = last - timedelta(days=perf_days - 1)
        for r, acct in _read_by_day(perf_meta, first, last, []):
            _cust, cid = _camp_of(r, acct)
            if cid not in camps:
                continue
            mv = _ASSET_VIEW_RE.search(str(r.get("adGroupAdAssetView.resourceName") or ""))
            if not mv:
                continue
            ft = mv.group(4)
            if ft not in TEXT_FIELD_TYPES:
                continue
            ds = str(r.get("segments.date") or "")[:10]
            cell = perf.setdefault((mv.group(2), ft, mv.group(3)), {}).setdefault(
                ds, {"impressions": 0.0, "conversions": 0.0, "label": ""})
            cell["impressions"] += _f(r.get("metrics.impressions"))
            cell["conversions"] += _f(r.get("metrics.conversions"))
            cell["label"] = str(r.get("adGroupAdAssetView.performanceLabel") or cell["label"]).upper()
        out["perf_end"] = last.isoformat()
    out.update(snapshot_date=snap.isoformat() if snap else None, campaigns=camps, perf=perf)
    return out


# ============================================================================ cây live (SPEC v3 §A.5.3-d)
TREE_PRESETS = ("ad_groups", "ad_group_ad_media")   # preset mới của google_ads_pull (chỉ đọc, `--by-app`, có ngày)
TREE_MAX_AGE_DAYS = 3                                # bản chụp cây cũ hơn → không dùng (luật cấu trúc tự từ chối)
NO_END_DATE = "2037-12-30"                           # Google: camp không hạn có end_date_time = 2037-12-30 23:59:59


def _end_date_of(v: Any) -> Optional[str]:
    d = _d(v)
    if d is None or d.isoformat() >= NO_END_DATE:
        return None
    return d.isoformat()


def _json_list(v: Any) -> tuple[str, ...]:
    if v in (None, ""):
        return ()
    try:
        x = json.loads(str(v))
    except (TypeError, ValueError):
        return tuple(_split(v))
    return tuple(str(i) for i in x) if isinstance(x, list) else ()


def ad_group_key_content(control: T.ControlFile, campaign_id: str, ad_group_id: str, *, name: Optional[str] = None,
                         lang_hint: Optional[str] = None) -> tuple[tuple[str, ...], str]:
    """(key content, nguồn) của một ad group (§A.5.3-d, §C.5): khai báo trước — control `ad_groups[]`
    ("declared"), ad group máy tạo đăng ký qua STRUCT_CREATED ("registered"), `mixed: true` → chủ đề cốt lõi ("mixed",
    hành vi v2) —, rồi mới suy từ TÊN ad group bằng product_core.theme_of_name ("name": CHỈ dùng cho báo cáo — không
    thay chữ, không dừng vì thua, không làm nguồn media / chữ). Không suy được → ((), "")."""
    mc = (control.campaigns or {}).get(str(campaign_id))
    decl = mc.ad_group(str(ad_group_id)) if mc is not None else None
    core = getattr(control, "product_core", None)
    if decl is not None:
        if decl.mixed:
            return tuple(th.name for th in (getattr(core, "themes", None) or [])), "mixed"
        if decl.key_content:
            return tuple(decl.key_content), ("registered" if decl.registered else "declared")
    if core is not None and name:
        try:
            hits = core.theme_of_name(name, lang_hint)
        except Exception:  # noqa: BLE001 — product_core hỏng = không suy (chỉ báo cáo)
            hits = []
        if hits:
            return tuple(dict.fromkeys(hits)), "name"
    return (), ""


def load_tree(ctx: T.ProductCtx, control: T.ControlFile, *, as_of: date,
              max_age_days: int = TREE_MAX_AGE_DAYS) -> T.LiveTree:
    """Cây live từ dữ liệu pull (không gọi API): camp (kể cả PAUSED, tên, ngân sách, hạn) từ ảnh chụp
    campaign_settings mới nhất ≤ as_of; ad group (id, tên, trạng thái, camp) từ preset `ad_groups`; ad (id, trạng
    thái, duyệt, ad strength, ảnh / video theo resource name, chữ) từ preset `ad_group_ad_media`. Bản chụp cây cũ hơn
    `max_age_days` ngày → không dùng + cảnh báo (thiếu cây = luật cấu trúc từ chối, đọc lỗi = từ chối). Lọc chặt
    app_id ∈ ctx.app_ids (KHÔNG MƯỢN). Camp đánh dấu managed / registered / ignored / unmanaged_cell theo `control`
    (nên là bản effective_control). Key content của ad group: ad_group_key_content."""
    code = ctx.code
    accounts = list(dict.fromkeys([*(ctx.accounts or []), *(control.accounts or [])]))
    tree = T.LiveTree(product=code, as_of=as_of, settings_date=None, ad_groups_date=None, ads_date=None)
    ignore = set(getattr(control, "ignore", None) or [])
    ua = dict(getattr(control, "unmanaged_assign", None) or {})

    def camp_node(cid: str, cust: str, row: Mapping[str, Any]) -> T.LiveCampaign:
        mc = (control.campaigns or {}).get(cid)
        return T.LiveCampaign(
            campaign_id=cid, customer_id=cust, name=display_name(row.get("campaign.name")),
            status=str(row.get("campaign.status") or "").upper(),
            app_id=str(row.get("campaign.appCampaignSetting.appId") or row.get("app_id") or ""),
            budget=_fo(row.get("campaignBudget.amountMicros")),
            tcpa=_fo(row.get("campaign.targetCpa.targetCpaMicros")) or
            _fo(row.get("campaign.maximizeConversions.targetCpaMicros")),
            end_date=_end_date_of(row.get("campaign.endDateTime")), managed=mc is not None,
            registered=bool(mc is not None and mc.registered), cell=(mc.cell if mc is not None else None),
            ignored=cid in ignore, unmanaged_cell=ua.get(cid))

    def app_ok(row: Mapping[str, Any]) -> bool:
        app = str(row.get("app_id") or row.get("campaign.appCampaignSetting.appId") or "")
        return bool(app) and app in ctx.app_ids

    tree.sources["campaign_settings"] = []
    for m in _latest_dated(code, "campaign_settings", accounts, as_of):
        tree.settings_date = max(tree.settings_date, m["start"]) if tree.settings_date else m["start"]
        tree.sources["campaign_settings"].append(_rel(m["path"]))
        for r in _read_csv(m["path"]):
            cust, cid = _camp_of(r, m["account"])
            if cid and app_ok(r):
                tree.campaigns[cid] = camp_node(cid, cust, r)
    if not tree.campaigns:
        tree.warnings.append("Chưa có ảnh chụp cài đặt camp (campaign_settings) ≤ ngày chạy — cây camp rỗng.")
    stale = as_of - timedelta(days=max_age_days)
    for preset in TREE_PRESETS:
        tree.sources[preset] = []
        metas = _latest_dated(code, preset, accounts, as_of)
        fresh = [m for m in metas if m["start"] >= stale]
        if not fresh:
            why = (f"bản chụp mới nhất {max(m['start'] for m in metas).isoformat()} cũ hơn {max_age_days} ngày"
                   if metas else "chưa có bản chụp")
            tree.warnings.append(f"Cây {preset}: {why} (google_ads_pull --preset {preset} --by-app) — luật đổi khung "
                                 "không có số ad group / ad để dựa vào.")
            continue
        day = max(m["start"] for m in fresh)
        if preset == "ad_groups":
            tree.ad_groups_date = day
        else:
            tree.ads_date = day
        for m in fresh:
            tree.sources[preset].append(_rel(m["path"]))
            for r in _read_csv(m["path"]):
                cid = str(r.get("campaign.id") or "")
                if not cid or (r.get("app_id") and str(r.get("app_id")) not in ctx.app_ids):
                    continue
                camp = tree.campaigns.get(cid)
                if camp is None:
                    if not r.get("app_id"):
                        continue                         # không gắn được app → không đoán
                    camp = tree.campaigns[cid] = camp_node(cid, m["account"], {
                        "campaign.name": r.get("campaign.name"), "campaign.status": r.get("campaign.status"),
                        "app_id": r.get("app_id")})
                if preset == "ad_groups":
                    agid = str(r.get("adGroup.id") or r.get("ad_group.id") or "")
                    if not agid:
                        continue
                    status = str(r.get("adGroup.status") or r.get("ad_group.status") or "").upper()
                    if status == "REMOVED":
                        continue
                    nm = display_name(r.get("adGroup.name") or r.get("ad_group.name"))
                    kc, src = ad_group_key_content(control, cid, agid, name=nm)
                    mc = (control.campaigns or {}).get(cid)
                    decl = mc.ad_group(agid) if mc is not None else None
                    camp.ad_groups[agid] = T.LiveAdGroup(
                        ad_group_id=agid, campaign_id=cid, name=nm, status=status,
                        type=str(r.get("adGroup.type") or r.get("ad_group.type") or ""), key_content=kc,
                        kc_source=src, language=(decl.language if decl is not None else None))
                else:
                    agid, ad_id = str(r.get("ad_group.id") or ""), str(r.get("ad.id") or "")
                    if not agid or not ad_id:
                        continue
                    status = str(r.get("ad.status") or "").upper()
                    if status == "REMOVED":
                        continue
                    ag = camp.ad_groups.get(agid)
                    if ag is None:                       # ad của ad group chưa có trong bản chụp ad_groups
                        ag = camp.ad_groups[agid] = T.LiveAdGroup(ad_group_id=agid, campaign_id=cid, name="",
                                                                  status="")
                    ag.ads.append(T.LiveAd(
                        ad_id=ad_id, ad_group_id=agid, campaign_id=cid, status=status,
                        approval_status=str(r.get("ad.approval_status") or "").upper(),
                        ad_strength=str(r.get("ad.ad_strength") or "").upper(),
                        images=tuple(_split(r.get("images"))), videos=tuple(_split(r.get("youtube_videos"))),
                        headlines=_json_list(r.get("headlines_json")),
                        descriptions=_json_list(r.get("descriptions_json"))))
    return tree


def undeclared_text_ad_groups(control: T.ControlFile, tree: T.LiveTree) -> list[str]:
    """§C.2: camp bật `text_assets` mà có ad group mang ad ENABLED chưa khai trong `ad_groups[]` → CẢNH BÁO (không lỗi;
    máy không thay chữ ở ad group đó). Trả câu cảnh báo tiếng Việt, mỗi camp một câu."""
    out = []
    for cid, mc in sorted((control.campaigns or {}).items()):
        if T.Field.TEXT_ASSETS not in (mc.allowed_levers or []) or cid not in tree.campaigns:
            continue
        declared = {ag.ad_group_id for ag in mc.ad_groups}
        miss = sorted(a for a, g in tree.campaigns[cid].ad_groups.items()
                      if a not in declared and any(ad.status == "ENABLED" for ad in g.ads))
        if miss:
            out.append(f"Camp {cid} bật thay chữ nhưng {len(miss)} ad group có ad đang chạy chưa khai key content "
                       f"({', '.join(miss[:5])}) — máy không thay chữ ở các ad group này.")
    return out


def product_media(tree: T.LiveTree, *, campaign_ids: Optional[Iterable[str]] = None) -> dict[str, set[str]]:
    """Asset ảnh / video đang gắn ad (status ≠ REMOVED) của camp THUỘC sản phẩm (cây đã lọc app_id) — nguồn media
    tái dùng (I15; writer kiểm lại live bằng asset_provenance). {"images": {resource name}, "videos": {…}}."""
    want = {str(x) for x in campaign_ids} if campaign_ids is not None else None
    out: dict[str, set[str]] = {"images": set(), "videos": set()}
    for cid, camp in tree.campaigns.items():
        if want is not None and cid not in want:
            continue
        for ag in camp.ad_groups.values():
            for ad in ag.ads:
                out["images"].update(ad.images)
                out["videos"].update(ad.videos)
    return out


def network_cpi(bundle: T.FactsBundle, campaign_id: str, *, start: date, end: date,
                networks: Iterable[str] = ("SEARCH",)) -> dict[str, Any]:
    """CPI theo network của một camp (vd camp cha của test "chỉ Search / Play", §D.6 `parent_search_cpi`) trong
    [start, end]: ưu tiên dòng network CẤP CAMP có install (action DOWNLOAD) phủ đủ mọi ngày; không đủ thì lùi về dòng
    network CẤP AD GROUP (adgroup_network_daily, metrics.conversions — ghi rõ nguồn). {cpi, cost, installs, days,
    source}; không có số → cpi None (không đoán)."""
    nets = {str(n).upper() for n in networks}
    days_all = {d for d in (start + timedelta(days=i) for i in range((end - start).days + 1))}
    camp_rows = [n for n in bundle.network if n.campaign_id == str(campaign_id) and n.ad_group_id is None
                 and start <= n.date <= end]
    have_inst = {n.date for n in camp_rows if n.installs is not None}
    if camp_rows and have_inst >= days_all:
        rows = [n for n in camp_rows if n.network.upper() in nets]
        cost = sum(n.cost for n in rows)
        inst = sum(float(n.installs or 0.0) for n in rows)
        src = "campaign_installs"
    else:
        rows = [n for n in bundle.network if n.campaign_id == str(campaign_id) and n.ad_group_id is not None
                and start <= n.date <= end and n.network.upper() in nets]
        cost = sum(n.cost for n in rows)
        inst = sum(n.conversions for n in rows)
        src = "ad_group_conversions"
    return {"cpi": (cost / inst) if inst > 0 else None, "cost": cost, "installs": inst,
            "days": len({n.date for n in rows}), "source": src if rows else ""}


# ============================================================================ phát lại: lịch sử thay đổi giao diện
_UI_TCPA_RE = re.compile(r"CPA Mục tiêu đã (?:tăng|giảm|thay đổi) từ (.+?) (?:lên|còn|thành) (.+)$")
_UI_TCPA_NEW_RE = re.compile(r"CPA Mục tiêu mới là (.+)$")
_UI_BUDGET_RE = re.compile(r"^(?:(.+?): )?Đã (?:thay đổi|tăng|giảm) Số tiền ngân sách từ (.+?) (?:thành|lên|còn) (.+)$")
_UI_STATUS_RE = re.compile(r"^Trạng thái đã thay đổi từ (.+?) thành (.+)$")
_UI_RENAME_RE = re.compile(r'tên Chiến dịch từ "([^"\n]*)" thành "([^"\n]*)"')
_UI_STATUS = {"hoạt động": "ENABLED", "đã bật": "ENABLED", "bật": "ENABLED", "tạm dừng": "PAUSED",
              "đã tạm dừng": "PAUSED", "đã xoá": "REMOVED", "đã xóa": "REMOVED", "xoá": "REMOVED", "xóa": "REMOVED"}


def parse_ui_money(text: Any) -> Optional[float]:
    """"1.600 ₫" → 1600.0 · "2.200.000 ₫" → 2200000.0 · "$1,234.50" → 1234.5 · "12,5" → 12.5. Không số → None."""
    s = re.sub(r"[^\d.,]", "", str(text or ""))
    if not s or not re.search(r"\d", s):
        return None
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".") if s.rfind(",") > s.rfind(".") else s.replace(",", "")
    elif "." in s:
        if re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
            s = s.replace(".", "")
    elif "," in s:
        s = s.replace(",", "") if re.fullmatch(r"\d{1,3}(,\d{3})+", s) else s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def parse_ui_change(text: str, *, campaign_col: str, adgroup_col: str) -> list[dict[str, Any]]:
    """Một ô "Thay đổi" (tiếng Việt) → [{field, before, after, campaign_name}] cho tCPA / ngân sách / trạng thái
    CẤP CAMP (dòng có nhóm quảng cáo → trạng thái của nhóm, bỏ). Ngân sách cấp tài khoản nêu tên camp ở đầu dòng."""
    out: list[dict[str, Any]] = []
    for raw in str(text or "").split("\n"):
        line = raw.strip()
        if not line:
            continue
        m = _UI_TCPA_RE.search(line)
        if m and campaign_col:
            out.append({"field": "target_cpa", "before": parse_ui_money(m.group(1)),
                        "after": parse_ui_money(m.group(2)), "campaign_name": campaign_col})
            continue
        m = _UI_TCPA_NEW_RE.search(line)
        if m and campaign_col and not adgroup_col:
            out.append({"field": "target_cpa", "before": None, "after": parse_ui_money(m.group(1)),
                        "campaign_name": campaign_col})
            continue
        m = _UI_BUDGET_RE.search(line)
        if m:
            name = (m.group(1) or campaign_col or "").strip()
            if name:
                out.append({"field": "daily_budget", "before": parse_ui_money(m.group(2)),
                            "after": parse_ui_money(m.group(3)), "campaign_name": name})
            continue
        m = _UI_STATUS_RE.search(line)
        if m and campaign_col and not adgroup_col:
            a, b = _UI_STATUS.get(m.group(1).strip().lower()), _UI_STATUS.get(m.group(2).strip().lower())
            if a or b:
                out.append({"field": "status", "before": a, "after": b, "campaign_name": campaign_col})
    return out


def load_ui_changes(ctx: T.ProductCtx, accounts: Iterable[str], names: Mapping[str, str],
                    *, tz_name: Optional[str], bots: Iterable[str] = ()) -> tuple[list[dict[str, Any]],
                                                                            dict[str, date], list[str]]:
    """Đọc `google_ads_ui_change_history_<tài khoản>_<MÃ>_<từ>_<đến>.csv` (gads_change_history_ingest.py) → bước đổi
    tCPA / ngân sách / trạng thái theo camp. Tên camp → campaign_id qua `names` (tên trong dữ liệu đã kéo) + chuỗi
    đổi tên của chính lịch sử. Trả (bước [{ts, account, campaign_id, field, before, after, user_hash, is_bot,
    source}], phủ {tài khoản: ngày cuối}, cảnh báo)."""
    tz = _tz(tz_name)
    bots_l = {b.strip().lower() for b in bots if b}
    steps: list[dict[str, Any]] = []
    cover: dict[str, date] = {}
    warns: list[str] = []
    rows_all: list[tuple[str, dict[str, str]]] = []
    for m in _find_meta(ctx.code, UI_HISTORY_PRESET, accounts):
        try:
            rows_m = _read_csv(m["path"])
        except T.DataError as exc:
            # AGN-INT-2 (vòng chốt): bản xuất lịch sử giao diện hỏng → bỏ file + cảnh báo, KHÔNG ghi độ phủ của file
            # (phát lại: cổng lịch sử thay đổi trượt; lịch sử dài: thiếu bước đổi → chỉ cảnh báo)
            warns.append(f"{exc} Bỏ bản xuất lịch sử thay đổi này.")
            continue
        if m["end"] is not None:
            cover[m["account"]] = max(cover.get(m["account"], m["end"]), m["end"])
        rows_all.extend((m["account"], r) for r in rows_m)
    rename: dict[str, str] = {}
    for _a, r in rows_all:
        for old, new in _UI_RENAME_RE.findall(str(r.get("Thay đổi") or "")):
            if old and new and old != new:
                rename[old] = new

    def resolve(name: str) -> Optional[str]:
        seen = set()
        while name and name not in names and name in rename and name not in seen:
            seen.add(name)
            name = rename[name]
        return names.get(name)

    unknown: set[str] = set()
    for acct, r in rows_all:
        ts_s = str(r.get("event_ts") or "")
        try:
            ts = datetime.strptime(ts_s[:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=tz)
        except ValueError:
            continue
        email = str(r.get("Người dùng") or "")
        for ch in parse_ui_change(str(r.get("Thay đổi") or ""), campaign_col=str(r.get("Chiến dịch") or "").strip(),
                                  adgroup_col=str(r.get("Nhóm quảng cáo") or "").strip()):
            cid = resolve(ch["campaign_name"])
            if cid is None:
                unknown.add(ch["campaign_name"])
                continue
            steps.append({"ts": ts, "account": str(r.get("gads_account") or acct), "campaign_id": cid,
                          "field": ch["field"], "before": ch["before"], "after": ch["after"],
                          "user_hash": _user_hash(email), "is_bot": email.strip().lower() in bots_l,
                          "source": "ui_history"})
    if unknown:
        warns.append(f"Lịch sử giao diện: {len(unknown)} tên camp không khớp camp nào của sản phẩm — bỏ qua.")
    steps.sort(key=lambda s: (s["ts"], s["campaign_id"], s["field"]))
    return steps, cover, warns


def _step_to_event(s: Mapping[str, Any]) -> T.ChangeEventRow:
    f = s["field"]
    return T.ChangeEventRow(
        ts=s["ts"], customer_id=str(s.get("account") or ""), campaign_id=str(s["campaign_id"]),
        resource_type="CAMPAIGN_BUDGET" if f == "daily_budget" else "CAMPAIGN", operation="UPDATE",
        client_type=UI_CLIENT_TYPE, user_hash=str(s.get("user_hash") or ""), is_bot=bool(s.get("is_bot")),
        changed_fields={"target_cpa": "target_cpa.target_cpa_micros", "daily_budget": "amount_micros",
                        "status": "status"}[f],
        old_tcpa=s["before"] if f == "target_cpa" else None, new_tcpa=s["after"] if f == "target_cpa" else None,
        old_budget=s["before"] if f == "daily_budget" else None,
        new_budget=s["after"] if f == "daily_budget" else None,
        change_event=f"ui:{s['campaign_id']}:{f}:{s['ts'].isoformat()}")


def _api_steps(rows: Iterable[T.ChangeEventRow], raw: Mapping[str, Mapping[str, Any]]) -> list[dict[str, Any]]:
    out = []
    for ev in rows:
        base = {"ts": ev.ts, "account": ev.customer_id, "campaign_id": ev.campaign_id, "user_hash": ev.user_hash,
                "is_bot": ev.is_bot, "source": "change_event"}
        if ev.resource_type == "CAMPAIGN_BUDGET" and (ev.old_budget is not None or ev.new_budget is not None):
            out.append({**base, "field": "daily_budget", "before": ev.old_budget, "after": ev.new_budget})
        if ev.resource_type == "CAMPAIGN" and (ev.old_tcpa is not None or ev.new_tcpa is not None):
            out.append({**base, "field": "target_cpa", "before": ev.old_tcpa, "after": ev.new_tcpa})
        if ev.resource_type == "CAMPAIGN" and "status" in (ev.changed_fields or "").lower():
            ob, nb = _ce_status(ev, raw.get(ev.change_event))
            if ob is not None or nb is not None:
                out.append({**base, "field": "status", "before": ob, "after": nb})
    return out


def merge_steps(*groups: Iterable[Mapping[str, Any]], window_s: int = 7200) -> list[dict[str, Any]]:
    """Gộp bước đổi từ nhiều nguồn; cùng (camp, trường, trước, sau) cách nhau ≤ window_s giây = một bước (bản xuất
    giao diện và change_event API trùng nhau ở 30 ngày gần nhất)."""
    out: list[dict[str, Any]] = []
    for s in sorted((dict(x) for g in groups for x in g), key=lambda x: (x["ts"], x["source"] != "change_event")):
        key = (s["campaign_id"], s["field"], T.money_or_status(s["field"], s["before"]),
               T.money_or_status(s["field"], s["after"]))
        if any((o["campaign_id"], o["field"], T.money_or_status(o["field"], o["before"]),
                T.money_or_status(o["field"], o["after"])) == key
               and abs((o["ts"] - s["ts"]).total_seconds()) <= window_s for o in out[-50:]):
            continue
        out.append(s)
    return out


# Cột trạng thái do Google TỰ tính (không có trong lịch sử thay đổi) — ảnh chụp thật ở NGÀY SAU không nói gì về ngày
# phát lại → bỏ trống (None = "không đọc được", guard G11 từ chối) thay vì mang giá trị tương lai sang.
REPLAY_UNKNOWN_COLS = ("campaign.primaryStatus", "campaign.primaryStatusReasons",
                       "campaign.biddingStrategySystemStatus", "campaign.servingStatus")
# trạng thái camp đã dựng ngược → primaryStatus suy được chắc chắn (camp tạm dừng/đã gỡ thì Google báo đúng trạng thái đó)
_REPLAY_PRIMARY_FROM_STATUS = {"PAUSED": "PAUSED", "REMOVED": "REMOVED"}


def _same_value(a: Any, b: Any) -> bool:
    """So giá trị cài đặt (số → so số, chữ → so không phân biệt hoa thường; rỗng ≡ None)."""
    if a in (None, "") or b in (None, ""):
        return a in (None, "") and b in (None, "")
    fa, fb = _fo(a), _fo(b)
    if fa is not None and fb is not None:
        return abs(fa - fb) <= 1e-6 * max(1.0, abs(fa), abs(fb))
    return str(a).strip().upper() == str(b).strip().upper()


def reconstruct_snapshot(future_rows: list[dict[str, Any]], steps: list[Mapping[str, Any]], *, at: datetime,
                         until: datetime, day: date,
                         unknown: Optional[list[tuple[str, str]]] = None,
                         pull_unknown: Optional[list[tuple[str, str]]] = None) -> list[dict[str, Any]]:
    """Ảnh chụp cài đặt lúc `at` dựng NGƯỢC từ ảnh chụp thật chụp trong ngày bắt đầu lúc `until` (00:00 ngày của ảnh
    chụp, ≥ `at`): giá trị lúc `at` của mỗi trường = `before` của bước đổi SỚM NHẤT có at ≤ ts < until + 1 ngày.
    Giờ kéo ảnh chụp trong ngày đó không ghi trong file → bước của CHÍNH ngày chụp có thể trước hoặc sau lúc kéo; hai
    cách đều cho cùng giá trị lúc `at` khi ảnh chụp khớp chuỗi bước (bằng giá trị sau một tiền tố bước của ngày đó);
    không khớp → trường KHÔNG dựng được: để trống + ghi (camp, trường) vào `pull_unknown`.
    Bước sớm nhất không có `before` → trường đó KHÔNG dựng được: để trống (None, guard đọc thành thiếu) và ghi (camp,
    trường) vào `unknown` — không mang giá trị tương lai sang.
    Cột trạng thái Google tự tính (REPLAY_UNKNOWN_COLS) không có lịch sử → để trống; riêng primaryStatus suy từ
    trạng thái đã dựng ngược khi chắc chắn (PAUSED/REMOVED). Giữ các cột còn lại của ảnh chụp thật; đánh dấu nguồn."""
    cols = {"target_cpa": _SNAPSHOT_FIELDS["target_cpa"], "daily_budget": _SNAPSHOT_FIELDS["daily_budget"],
            "status": _SNAPSHOT_FIELDS["status"]}
    out = []
    day_end = until + timedelta(days=1)
    by_cid: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    for s in steps:
        if at <= s["ts"] < day_end:
            by_cid[str(s["campaign_id"])].append(s)
    for r in future_rows:
        row = dict(r)
        cid = str(row.get("campaign.id"))
        chain: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
        for s in sorted(by_cid.get(cid, []), key=lambda x: x["ts"]):
            if str(s["field"]) in cols:
                chain[str(s["field"])].append(s)
        for fld, g in chain.items():
            s = g[0]                                      # bước sớm nhất của từng trường quyết định giá trị lúc `at`
            fc = cols[fld]
            c = next((x for x in fc if row.get(x) not in (None, "")), fc[0])   # tCPA: đúng cột đang mang giá trị
            n_pre = sum(1 for x in g if x["ts"] < until)
            if n_pre < len(g):
                # có bước trong ngày chụp: ảnh chụp phải bằng giá trị sau n bước, n ∈ [n_pre, len(g)]
                vals = [g[0]["before"], *[x["after"] for x in g]]
                if not any(_same_value(v, row.get(c)) for v in vals[n_pre:]):
                    for x in fc:
                        row[x] = None
                    if pull_unknown is not None:
                        pull_unknown.append((cid, fld))
                    continue
            if s["before"] is None:
                for x in fc:
                    row[x] = None
                if unknown is not None:
                    unknown.append((cid, fld))
                continue
            row[c] = s["before"]
        for x in REPLAY_UNKNOWN_COLS:
            row[x] = None
        st = str(row.get("campaign.status") or "").upper()
        if st in _REPLAY_PRIMARY_FROM_STATUS:
            row["campaign.primaryStatus"] = _REPLAY_PRIMARY_FROM_STATUS[st]
        row["snapshot_date"] = day.isoformat()
        row["snapshot_source"] = "replay_ui_history"
        out.append(row)
    return out


REPLAY_ACTIVE_LOOKBACK_DAYS = 7     # camp có chi trong 7 ngày trước ngày phát lại = đang chạy quanh ngày đó


def _start_dt(row: Mapping[str, Any], tz: Any) -> Optional[datetime]:
    """`campaign.startDateTime` của ảnh chụp (giờ tài khoản; Google không cho đặt ngày bắt đầu TRƯỚC lúc tạo →
    start ≤ ngày phát lại ⇒ camp đã tồn tại)."""
    raw = str(row.get("campaign.startDateTime") or row.get("campaign.start_date_time") or "").strip()
    if not raw:
        return None
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(raw[:19] if fmt.endswith("%S") else raw[:10], fmt).replace(tzinfo=tz)
        except ValueError:
            continue
    return None


def replay_existence(future_rows: list[dict[str, Any]], *, cutoff: datetime, until: datetime, tz: Any,
                     created_at: Mapping[str, datetime], first_spend: Mapping[str, date],
                     last_spend: Mapping[str, date], removed_at: Mapping[str, datetime],
                     known: Iterable[str]) -> dict[str, Any]:
    """Camp nào THẬT SỰ tồn tại lúc `cutoff` (00:00 ngày phát lại) — ảnh chụp thật dùng để dựng ngược không có camp đã
    gỡ (preset campaign_settings bỏ REMOVED) và có cả camp tạo SAU ngày đó.

    - Bằng chứng ĐÃ tạo trước cutoff: dòng CREATE của change_event trước cutoff · startDateTime < cutoff (Google không
      cho đặt ngày bắt đầu trước lúc tạo) · có chi trước ngày phát lại.
    - Bằng chứng CHƯA tạo: dòng CREATE ≥ cutoff, hoặc startDateTime ≥ cutoff mà không chi trước ngày đó → BỎ khỏi ảnh
      chụp dựng ngược (`dropped`).
    - Không có bằng chứng nào → giữ nhưng ghi `creation_unknown`.
    - Camp của sản phẩm (`known`: camp có số ngày / sự kiện) KHÔNG có trong ảnh chụp thật mà còn chi trong
      REPLAY_ACTIVE_LOOKBACK_DAYS ngày trước ngày phát lại (hoặc tới trước ảnh chụp), hoặc bị gỡ (REMOVE) sau cutoff →
      tồn tại ngày đó nhưng KHÔNG dựng được cài đặt (`unknown_settings`).
    Trả {rows, dropped, creation_unknown, unknown_settings, partial, partial_why}."""
    day = cutoff.date()
    keep: list[dict[str, Any]] = []
    dropped: list[str] = []
    unknown_c: list[str] = []
    in_snap: set[str] = set()
    for r in future_rows:
        cid = str(r.get("campaign.id") or "")
        in_snap.add(cid)
        cr, st, fs = created_at.get(cid), _start_dt(r, tz), first_spend.get(cid)
        if cr is not None:
            exists = cr < cutoff
        elif (st is not None and st < cutoff) or (fs is not None and fs < day):
            exists = True
        elif st is not None:
            exists = False
        else:
            exists = None
        if exists is False:
            dropped.append(cid)
            continue
        if exists is None:
            unknown_c.append(cid)
        keep.append(r)
    lo = day - timedelta(days=REPLAY_ACTIVE_LOOKBACK_DAYS)
    gone: list[str] = []
    for cid in sorted(set(known) - in_snap):
        cr, rm, ls = created_at.get(cid), removed_at.get(cid), last_spend.get(cid)
        if cr is not None and cr >= cutoff:
            continue                                  # tạo SAU ngày phát lại rồi bị gỡ trước ảnh chụp
        if rm is not None and rm < cutoff:
            continue                                  # đã gỡ trước ngày phát lại
        if (rm is not None and cutoff <= rm < until) or (ls is not None and ls >= lo):
            gone.append(cid)
    why = []
    if gone:
        why.append(f"{len(gone)} camp tồn tại ngày này nhưng đã bị gỡ trước ảnh chụp thật (không có cài đặt): "
                   + ", ".join(gone[:8]))
    if unknown_c:
        why.append(f"{len(unknown_c)} camp không rõ ngày tạo (không ngày bắt đầu, không chi, không dòng tạo): "
                   + ", ".join(sorted(unknown_c)[:8]))
    return {"rows": keep, "dropped": sorted(dropped), "creation_unknown": sorted(unknown_c),
            "unknown_settings": gone, "partial": bool(why), "partial_why": why}


def load_geo(ctx: T.ProductCtx, control: T.ControlFile, *, as_of: date, days: int = 14) -> dict[str, dict[str, Any]]:
    """Chi theo nước của camp ĐƯỢC QUẢN từ geo_daily (D13): {campaign_id: {spend, offgeo_spend, offgeo_share,
    unknown_spend, countries{ISO: chi}}}. Nước mục tiêu = cell.countries (mã ISO alpha-2). Mã vùng Google →
    ISO tra config/google_geo_targets.json (bảng dùng chung, không theo sản phẩm). Không có file → {}."""
    code = ctx.code
    accounts = list(dict.fromkeys([*(ctx.accounts or []), *(control.accounts or [])]))
    start, end = as_of - timedelta(days=days), as_of - timedelta(days=1)
    geo = _geo_table()
    srcs: list[str] = []
    out: dict[str, dict[str, Any]] = {}
    for r, acct in _read_by_day(_find_meta(code, "geo_daily", accounts), start, end, srcs):
        _cust, cid = _camp_of(r, acct)
        mc = control.campaigns.get(cid)
        if mc is None or (r.get("app_id") and r.get("app_id") != mc.app_id):
            continue
        cell = control.cells.get(mc.cell)
        targets = {c.upper() for c in (cell.countries if cell else [])}
        iso = geo.get(str(r.get("geographicView.countryCriterionId") or "").strip())
        cost = _f(r.get("metrics.costMicros"))
        o = out.setdefault(cid, {"spend": 0.0, "offgeo_spend": 0.0, "unknown_spend": 0.0, "countries": {}})
        o["spend"] += cost
        if iso is None:
            o["unknown_spend"] += cost
        else:
            o["countries"][iso] = o["countries"].get(iso, 0.0) + cost
            if targets and iso.upper() not in targets:
                o["offgeo_spend"] += cost
    for o in out.values():
        o["offgeo_share"] = (o["offgeo_spend"] / o["spend"]) if o["spend"] else None
    return out


def _geo_table() -> dict[str, str]:
    candidates = []
    try:
        import registry
        candidates.append(registry.repo_root() / "config" / "google_geo_targets.json")
    except Exception:  # noqa: BLE001
        pass
    candidates.append(_SCRIPTS.parent / "config" / "google_geo_targets.json")
    for p in candidates:
        if p.exists():
            try:
                tab = json.loads(p.read_text(encoding="utf-8")).get("countries") or {}
                return {str(k): str(v).split("|", 1)[0] for k, v in tab.items()}
            except Exception:  # noqa: BLE001
                continue
    return {}


def load_user_ads(ctx: T.ProductCtx, control: T.ControlFile, *, start: date, end: date) -> dict[str, Optional[float]]:
    """Σ `User Ads` (BusMetrics, tên cột nguyên văn) theo ô trong [start, end] — đầu vào CELL_USER_ADS của sản
    phẩm không có GA4. File `<MÃ>_busMetrics_<thị trường>_<nền tảng>[_Q#]_<năm>.csv` dưới
    product.raw_dir("Business Metrics"); file cả năm thắng file quý. Ô không có file → None."""
    import product
    import registry
    code = ctx.code
    base = product.raw_dir("Business Metrics", code=code)
    prefix = product.file_prefix(code)
    plat_tok = {k.lower(): v for k, v in registry.platform_source_map().items()}
    out: dict[str, Optional[float]] = {}
    for cell_id, cell in control.cells.items():
        tok = plat_tok.get(cell.platform.value.lower())
        if not tok:
            out[cell_id] = None
            continue
        total, found = 0.0, False
        for year in range(start.year, end.year + 1):
            ydir = base / str(year)
            full = ydir / f"{prefix}busMetrics_{cell.market}_{tok}_{year}.csv"
            files = [full] if full.exists() else [ydir / f"{prefix}busMetrics_{cell.market}_{tok}_Q{q}_{year}.csv"
                                                  for q in (1, 2, 3, 4)]
            for p in files:
                if not p.exists():
                    continue
                for r in _read_csv(p):
                    d = _d(r.get("Date"))
                    if d is not None and start <= d <= end and r.get("User Ads") not in (None, ""):
                        total += _f(r.get("User Ads"))
                        found = True
        out[cell_id] = total if found else None
    return out


# ============================================================================ cổng toàn vẹn (§3.1)
def _has_ga4(ctx: T.ProductCtx) -> bool:
    return bool(ctx.ga4_dataset) or ctx.quality_level == T.QualityLevel.CAMPAIGN


def integrity_gate(ctx: T.ProductCtx, control: T.ControlFile, policy: T.PolicyBundle, bundle: T.FactsBundle, *,
                   as_of: date, live_currency: Optional[str] = None, prev_conv_action_hash: Optional[str] = None,
                   quality_rows: Optional[list[T.QualityRow]] = None,
                   user_ads: Optional[Mapping[str, Optional[float]]] = None,
                   conv_changed_on: Optional[date] = None) -> T.IntegrityResult:
    """Plan §3.1 — 10 phép, mỗi phép một CheckResult (đủ T.IntegrityCheckId):
    DAILY_COVERAGE (campaign_daily tới D-1, sổ độ phủ complete, 1 − gap_pct ≥ integrity.min_daily_coverage) ·
    SETTINGS_TODAY (snapshot ngày as_of) · CHANGE_EVENTS_TODAY (mọi tài khoản: cửa sổ tới as_of, complete, không
    cắt cụt) · CURRENCY (live hoặc snapshot = control) · INSTALL_ACTION (mỗi camp được quản có conversion: đúng
    1 action DOWNLOAD chiếm ≥ install_action_min_share trong 28 ngày đã chín) · CONV_ACTION_HASH (so mốc trước;
    chưa có mốc → qua, ghi chú) · GA4_RATIO (sản phẩm có GA4: Σn GA4 ÷ install Google theo camp trên CÙNG tuần
    cohort T2–CN đang chấm; camp < integrity.ga4_ratio_min_installs install bỏ qua; theo integrity.ga4_ratio_mode —
    "absolute": tỉ lệ phải trong ga4_ratio_bands.first_open; "correlational" (LuongTD chốt 12/11/2026 — số chất lượng
    theo nguồn chỉ dùng tương quan): dải chỉ để tham khảo, trượt khi tỉ lệ < ga4_ratio_collapse_x × trung vị tỉ lệ của
    chính camp ở ≤ GA4_RATIO_BASELINE_WEEKS tuần đủ ngày liền trước (mỗi tuần ≥ min_installs install), chưa có nền →
    qua, ghi chú) ·
    GA4_TABLES (GA4 kéo theo TUẦN — LuongTD chốt 07/11/2026: tuần chấm = types.quality_verdict_week — tuần sẵn sàng
    CN + 4 ≤ as_of nếu đã kéo đủ, ngược lại tuần BẮT BUỘC CN + quality.week_staleness_days ≤ as_of; tuần đó phải đủ
    7 ngày cohort và Σn ≥ ga4_table_min_ratio_7d × TB các tuần đủ ngày liền trước (≤ 4 tuần); mặc định 5 → T2–T5
    đòi tuần trước nữa, từ thứ Sáu đòi tuần vừa rồi; thiếu/cũ → trượt) · CELL_USER_ADS (sản phẩm
    không GA4: |Σ install Google camp được quản − `User Ads`| ÷ `User Ads` ≤ cell_user_ads_gap_max, 7 ngày đã chín)
    · APP_ZERO_CONV (mỗi app: ngày dữ liệu mới nhất có chi > 0 mà 0 conversion → trượt + app_zero_conv).
    Trượt bất kỳ → passed False, allowed_directions [DOWN]. `user_ads` (tuỳ chọn, thêm so với stub): số `User
    Ads` theo ô đã tính sẵn; không truyền thì tự đọc BusMetrics (load_user_ads)."""
    p = policy
    checks: list[T.CheckResult] = []
    cov = bundle.coverage or {}
    d1 = as_of - timedelta(days=1)
    lag = int(p.get("windows.settle_lag_days", 2))
    settled_end = as_of - timedelta(days=lag)
    managed = {cid for cid in control.campaigns}
    managed_days = [d for d in bundle.days if d.managed]

    # DAILY_COVERAGE
    min_cov = float(p.get("integrity.min_daily_coverage", 0.98))
    blk = cov.get("google_ads:campaign_daily") or {}
    w_end = _d((blk.get("window") or {}).get("end"))
    gap = _fo(blk.get("gap_pct"))
    ratio = (1.0 - gap / 100.0) if gap is not None else None
    ok = bool(blk) and blk.get("complete", blk.get("reportable")) is True and w_end is not None and w_end >= d1 \
        and ratio is not None and ratio >= min_cov and bundle.data_through is not None and bundle.data_through >= d1
    why = "" if ok else ("sổ độ phủ thiếu khối google_ads:campaign_daily" if not blk else
                         f"độ phủ {ratio if ratio is not None else '—'} / cửa sổ tới {w_end} / dữ liệu tới "
                         f"{bundle.data_through} (cần ≥ {min_cov} tới {d1})")
    # AGN-INT-2 (vòng chốt): file phụ hỏng đã bị bỏ khi dựng facts → cổng tương ứng trượt (chỉ chiều giảm)
    corrupt = getattr(bundle, "_corrupt_files", None) or {}
    bad_net = [p for k in ("campaign_network_daily", "adgroup_network_daily") for p in corrupt.get(k) or []]
    if bad_net:
        ok = False
        why = (why + "; " if why else "") + "file network hỏng, đã bỏ: " + ", ".join(bad_net[:3])
    checks.append(T.CheckResult(T.IntegrityCheckId.DAILY_COVERAGE, ok, why,
                                {"coverage": ratio, "window_end": w_end, "data_through": bundle.data_through}))

    # SETTINGS_TODAY
    ok = bundle.settings_snapshot_date == as_of
    bad_snap = list(corrupt.get("campaign_settings") or [])
    checks.append(T.CheckResult(T.IntegrityCheckId.SETTINGS_TODAY, ok and not bad_snap,
                                "" if ok and not bad_snap else
                                (f"ảnh chụp cài đặt mới nhất là {bundle.settings_snapshot_date}, cần {as_of}" if not ok
                                 else "ảnh chụp cài đặt hỏng, đã bỏ: " + ", ".join(bad_snap[:3])),
                                {"snapshot_date": bundle.settings_snapshot_date}))

    # CHANGE_EVENTS_TODAY
    accts = list(dict.fromkeys([*(control.accounts or []), *(ctx.accounts or [])]))
    bad = [f"file change_events hỏng, đã bỏ: {p}" for p in (corrupt.get("change_events") or [])[:3]]
    rp = getattr(bundle, "_replay", None)
    if rp is not None:
        # PHÁT LẠI: lịch sử thay đổi = bản xuất giao diện (đã parse) ∪ change_event API; tài khoản phải có lịch sử phủ
        # tới hết ngày D-1 — đòi ở tài khoản có camp của sản phẩm chạy trong 7 ngày trước VÀ mọi tài khoản có camp của
        # sản phẩm trong ảnh chụp dựng ngược (camp tạm dừng không chi vẫn được dựng ngược từ lịch sử của tài khoản đó)
        active = sorted({d.customer_id for d in bundle.days if as_of - timedelta(days=7) <= d.date < as_of
                         and d.cost > 0} | {str(a) for a in (rp.get("snapshot_from") or {})})
        for a in active:
            e = (rp.get("cover") or {}).get(a)
            s0 = (rp.get("cover_from") or {}).get(a)
            # dựng ngược lùi MỌI bước từ 00:00 ngày phát lại tới ảnh chụp thật, gồm cả bước của CHÍNH ngày chụp (giờ
            # kéo không ghi) → lịch sử phải phủ tới hết ngày chụp (bước rơi vào khoảng hở sẽ không được tháo ngược mà
            # cổng vẫn đạt)
            sf = _d((rp.get("snapshot_from") or {}).get(a))
            need = max(d1, sf) if sf is not None else d1
            if e is None and s0 is not None and s0 > as_of:
                bad.append(f"{a}: lịch sử thay đổi (UI/API) chỉ bắt đầu từ {s0}, không phủ ngày {as_of}")
            elif e is None:
                bad.append(f"{a}: không có lịch sử thay đổi (UI/API) cho phát lại")
            elif e < need:
                bad.append(f"{a}: lịch sử thay đổi chỉ tới {e}, cần tới {need}"
                           + (f" (ảnh chụp thật dùng để dựng ngược là {sf})" if sf is not None and need > d1 else ""))
        checks.append(T.CheckResult(T.IntegrityCheckId.CHANGE_EVENTS_TODAY, not bad and bool(active), "; ".join(bad)
                                    or ("" if active else "không tài khoản nào có chi 7 ngày trước"),
                                    {"accounts": active, "replay": True}))
        accts = []
    for a in accts:
        b = cov.get(f"google_ads:change_events@{a}") or {}
        e = _d((b.get("window") or {}).get("end"))
        if not b:
            bad.append(f"{a}: chưa kéo")
        elif b.get("truncated"):
            bad.append(f"{a}: bị cắt cụt ({', '.join(map(str, b.get('truncated')))})")
        elif b.get("complete") is not True:
            bad.append(f"{a}: chưa đủ")
        elif e is None or e < as_of:
            bad.append(f"{a}: tới {e}")
    if rp is None:
        checks.append(T.CheckResult(T.IntegrityCheckId.CHANGE_EVENTS_TODAY, not bad and bool(accts), "; ".join(bad),
                                    {"accounts": accts}))

    # CURRENCY
    snap_cur = {str(r.get("customer.currencyCode")) for r in bundle.settings_latest.values()
                if r.get("customer.currencyCode")}
    cur = live_currency or (next(iter(snap_cur)) if len(snap_cur) == 1 else None)
    ok = bool(cur) and cur == control.currency and len(snap_cur) <= 1 \
        and (not live_currency or not snap_cur or live_currency in snap_cur)
    checks.append(T.CheckResult(T.IntegrityCheckId.CURRENCY, ok,
                                "" if ok else f"tiền tệ live/snapshot {cur or sorted(snap_cur) or '—'} ≠ control "
                                              f"{control.currency}",
                                {"live": live_currency, "snapshot": sorted(snap_cur), "control": control.currency}))

    # INSTALL_ACTION
    min_share = float(p.get("integrity.install_action_min_share", 0.98))
    win_start = settled_end - timedelta(days=int(p.get("windows.cpi_ref_days", 28)) - 1)
    per: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))
    cat_of: dict[str, str] = {}
    for ca in bundle.conv_actions:
        if ca.campaign_id in managed and win_start <= ca.date <= settled_end:
            per[ca.campaign_id][ca.conversion_action] += ca.conversions
            cat_of[ca.conversion_action] = ca.category.upper()
    fails, shares = [], {}
    for cid in sorted(managed):
        conv_total_daily = sum(d.conversions for d in managed_days
                               if d.campaign_id == cid and win_start <= d.date <= settled_end)
        if conv_total_daily <= 0:
            continue
        # ngày có conversion mà install_share None = ngày đó chưa kéo conv_action
        if any(d.install_share is None for d in managed_days if d.campaign_id == cid
               and win_start <= d.date <= settled_end and d.conversions > 0):
            fails.append(f"{cid}: thiếu conv_action")
            continue
        acts = per.get(cid, {})
        tot = sum(acts.values())
        inst = sorted(((v, a) for a, v in acts.items() if cat_of.get(a) == INSTALL_CATEGORY), reverse=True)
        share = (inst[0][0] / tot) if inst and tot > 0 else 0.0
        shares[cid] = round(share, 4)
        if share < min_share:
            fails.append(f"{cid}: action install chiếm {share:.1%} (< {min_share:.0%})")
    checks.append(T.CheckResult(T.IntegrityCheckId.INSTALL_ACTION, not fails, "; ".join(fails), {"share": shares}))

    # CONV_ACTION_HASH — đổi hôm nay: phép trượt; đổi trong `integrity.conv_action_change_freeze_days` ngày (14): chặn
    # tăng + ép giá (conv_action_changed); sau đó tới hết `windows.cpi_ref_days` (28) kể từ ngày đổi — khi cửa sổ CPI
    # nền chưa nằm trọn sau ngày đổi: nền đang dựng lại → tăng / ép giá cần Leader (T2) duyệt (classify đọc
    # conv_action_rebuild). Ngày đổi gần nhất suy từ sổ (conv_change_since) — runner truyền vào.
    # Độ tươi (fail-closed): mỗi tài khoản cần kiểm (có camp được quản, hoặc có chi 7 ngày trước) phải có bản chụp
    # conversion_action của CHÍNH ngày as_of — kéo hỏng / gán app hỏng thì bản mới nhất là bản cũ (băm không đổi,
    # đổi cấu hình lọt). Phát lại: chỉ đòi có bản ≤ ngày đó (lịch sử bản chụp thưa); không có → không kiểm được.
    h = conv_action_hash(bundle)
    ca_dates = _conv_dates_of(bundle)
    need_accts = sorted({str(mc.customer_id) for mc in control.campaigns.values() if mc.customer_id}
                        | {d.customer_id for d in bundle.days if as_of - timedelta(days=7) <= d.date < as_of
                           and d.cost > 0 and d.customer_id})
    stale = []
    for a in need_accts:
        fd = ca_dates.get(a)
        if fd is None:
            stale.append(f"{a}: không có bản chụp conversion_action" + (" tới ngày này" if rp is not None else ""))
        elif rp is None and fd != as_of:
            stale.append(f"{a}: bản chụp conversion_action mới nhất ngày {fd}, cần {as_of}")
    fresh = not stale
    changed_today = fresh and prev_conv_action_hash is not None and prev_conv_action_hash != h
    since = as_of if changed_today else conv_changed_on
    age = (as_of - since).days if since is not None else None
    block_days = int(p.get("integrity.conv_action_change_freeze_days", CONV_CHANGE_BLOCK_DAYS_DEFAULT))
    rebuild_days = int(p.get("windows.cpi_ref_days", 28))
    changed = age is not None and 0 <= age < block_days
    rebuild = age is not None and block_days <= age < max(rebuild_days, block_days)
    if not fresh:
        why = ("không kiểm được cấu hình conversion_action (lượt kéo hỏng hoặc chưa kéo) — "
               + "; ".join(stale) + ". Chặn tăng và ép giá tới khi có bản chụp hôm nay")
    elif changed_today:
        why = "cấu hình conversion_action đã đổi so với lượt trước"
    elif changed:
        why = (f"cấu hình conversion_action đổi ngày {since:%d/%m} — chặn tăng và ép giá tới hết "
               f"{since + timedelta(days=block_days - 1):%d/%m}")
    elif rebuild:
        why = (f"nền CPI đang dựng lại sau khi đổi conversion_action ngày {since:%d/%m} — lệnh tăng / ép giá cần "
               f"Leader (T2) duyệt tới hết {since + timedelta(days=max(rebuild_days, block_days) - 1):%d/%m}")
    else:
        why = "chưa có mốc băm lượt trước — lấy lượt này làm mốc" if prev_conv_action_hash is None else ""
    checks.append(T.CheckResult(T.IntegrityCheckId.CONV_ACTION_HASH, fresh and not changed_today, why,
                                {"hash": h, "prev": prev_conv_action_hash, "changed_on": since,
                                 "phase": "BLOCK" if changed else ("REBUILD" if rebuild else None),
                                 "fresh": fresh, "accounts": need_accts,
                                 "snapshot_dates": {a: ca_dates.get(a) for a in need_accts}}))

    # GA4_RATIO + GA4_TABLES  /  CELL_USER_ADS
    has_ga4 = _has_ga4(ctx)
    w7_start = settled_end - timedelta(days=6)
    if has_ga4:
        rows = list(quality_rows or [])
        lo, hi = (p.get("integrity.ga4_ratio_bands", {}) or {}).get("first_open", [0.85, 1.05])
        min_inst = float(p.get("integrity.ga4_ratio_min_installs", GA4_RATIO_MIN_INSTALLS_DEFAULT))
        mode = T.ga4_ratio_mode(p)
        collapse_x = float(p.get("integrity.ga4_ratio_collapse_x", GA4_RATIO_COLLAPSE_X_DEFAULT))
        stale = int(p.get("quality.week_staleness_days", T.QUALITY_WEEK_STALENESS_DEFAULT))
        wk, required, complete = T.quality_verdict_week(as_of, rows, stale)
        wk_end = wk + timedelta(days=6)
        wk_info = {"week": wk, "week_end": wk_end, "required_week": required,
                   "ready_week": T.quality_ready_week(as_of), "staleness_days": stale}
        if not rows:
            checks.append(T.CheckResult(T.IntegrityCheckId.GA4_RATIO, False, "thiếu bảng chất lượng GA4", wk_info))
            checks.append(T.CheckResult(T.IntegrityCheckId.GA4_TABLES, False, "thiếu bảng chất lượng GA4", wk_info))
        elif not complete:
            why = (f"bảng GA4 chưa có đủ 7 ngày cohort (hoặc R3 chưa chín) tuần {wk:%d/%m}–{wk_end:%d/%m} — "
                   f"tuần này bắt buộc từ "
                   f"{wk_end + timedelta(days=stale):%d/%m} (CN + {stale} ngày); lượt kéo tuần chưa chạy hoặc lỗi")
            checks.append(T.CheckResult(T.IntegrityCheckId.GA4_RATIO, False, why, wk_info))
            checks.append(T.CheckResult(T.IntegrityCheckId.GA4_TABLES, False, why, wk_info))
        else:
            # (T2 tuần cohort, camp) → Σn GA4 / Σ install Google (cùng tuần T2–CN)
            ga4_by: dict[tuple[date, str], float] = defaultdict(float)
            for q in rows:
                if q.traffic_group == "uac":
                    ga4_by[(T.week_monday(q.cohort_date), str(q.campaign_id))] += q.n
            g_by: dict[tuple[date, str], float] = defaultdict(float)
            for d in managed_days:
                g_by[(T.week_monday(d.date), d.campaign_id)] += d.installs
            first_day = min((d.date for d in managed_days), default=None)
            prev_weeks = [] if mode == "absolute" else \
                [w for w in (wk - timedelta(days=7 * i) for i in range(1, GA4_RATIO_BASELINE_WEEKS + 1))
                 if first_day is not None and w >= first_day and T.quality_week_complete(rows, w)]
            fails, ratios, skipped, outside = [], {}, [], []
            baseline, base_weeks, no_base = {}, {}, []
            for cid in sorted(managed):
                g_inst = g_by.get((wk, cid), 0.0)
                if g_inst < min_inst:
                    skipped.append(cid)
                    continue
                r = ga4_by.get((wk, cid), 0.0) / g_inst
                ratios[cid] = round(r, 4)
                if not (lo <= r <= hi):
                    outside.append(cid)
                    if mode == "absolute":
                        fails.append(f"{cid}: GA4/Google tuần {wk:%d/%m}–{wk_end:%d/%m} = {r:.2f} ngoài [{lo}, {hi}]")
                if mode == "absolute":
                    continue
                # tương quan: nền = trung vị tỉ lệ của CHÍNH camp ở các tuần đủ ngày liền trước (≥ min_inst install, tuần
                # nằm trọn trong cửa sổ dữ kiện) — chỉ bắt tỉ lệ SỤT (gắn GA4 hỏng), không chấm mức tuyệt đối
                prev = [ga4_by.get((w, cid), 0.0) / g_by[(w, cid)] for w in prev_weeks
                        if g_by.get((w, cid), 0.0) >= max(min_inst, 1.0)]
                if not prev:
                    no_base.append(cid)
                    continue
                med = statistics.median(prev)
                baseline[cid], base_weeks[cid] = round(med, 4), len(prev)
                if r < collapse_x * med:
                    fails.append(f"{cid}: GA4/Google tuần {wk:%d/%m}–{wk_end:%d/%m} = {r:.2f} sụt dưới {collapse_x:g} × "
                                 f"trung vị {med:.2f} của {len(prev)} tuần trước — gắn GA4 có thể đã hỏng")
            notes = []
            if mode != "absolute" and outside:
                notes.append(f"ngoài dải tham khảo [{lo}, {hi}] (chỉ dùng tương quan, không chặn): "
                             + ", ".join(f"{c} = {ratios[c]:.2f}" for c in outside))
            if no_base:
                notes.append("chưa có nền tuần trước (qua, ghi chú): " + ", ".join(no_base))
            checks.append(T.CheckResult(T.IntegrityCheckId.GA4_RATIO, not fails,
                                        "; ".join(fails) if fails else "; ".join(notes),
                                        {**wk_info, "mode": mode, "ratio": ratios, "skipped_low_volume": skipped,
                                         "band": [lo, hi], "outside_band": outside, "collapse_x": collapse_x,
                                         "baseline": baseline, "baseline_weeks": base_weeks, "no_baseline": no_base}))
            by_week: dict[date, float] = defaultdict(float)
            for q in rows:
                by_week[T.week_monday(q.cohort_date)] += q.n
            prev = [by_week[wk - timedelta(days=7 * i)] for i in range(1, GA4_TABLES_PREV_WEEKS + 1)
                    if T.quality_week_complete(rows, wk - timedelta(days=7 * i))]
            avg = sum(prev) / len(prev) if prev else 0.0
            min_r = float(p.get("integrity.ga4_table_min_ratio_7d", 0.85))
            ok = avg > 0 and by_week[wk] >= min_r * avg
            checks.append(T.CheckResult(T.IntegrityCheckId.GA4_TABLES, ok,
                                        "" if ok else f"bảng GA4 tuần {wk:%d/%m}–{wk_end:%d/%m}: Σn {by_week[wk]:.0f} so "
                                                      f"TB {len(prev)} tuần trước {avg:.0f} (cần ≥ {min_r} × TB và có "
                                                      "ít nhất 1 tuần đủ ngày liền trước)",
                                        {**wk_info, "n_week": by_week[wk], "avg_prev": avg,
                                         "prev_weeks": len(prev)}))
        checks.append(T.CheckResult(T.IntegrityCheckId.CELL_USER_ADS, True, "không áp dụng (sản phẩm có GA4)", {}))
    else:
        checks.append(T.CheckResult(T.IntegrityCheckId.GA4_RATIO, True, "không áp dụng (sản phẩm không có GA4)", {}))
        checks.append(T.CheckResult(T.IntegrityCheckId.GA4_TABLES, True, "không áp dụng (sản phẩm không có GA4)", {}))
        ua = dict(user_ads) if user_ads is not None else None
        if ua is None:
            try:
                ua = load_user_ads(ctx, control, start=w7_start, end=settled_end)
            except Exception as e:  # noqa: BLE001
                ua = {}
                bundle.warnings.append(f"Không đọc được `User Ads` BusMetrics: {e}")
        gap_max = float(p.get("integrity.cell_user_ads_gap_max", 0.05))
        fails, gaps = [], {}
        for cell_id in sorted({mc.cell for mc in control.campaigns.values()}):
            g = sum(d.installs for d in managed_days if d.cell == cell_id and w7_start <= d.date <= settled_end)
            u = (ua or {}).get(cell_id)
            if u is None or u <= 0:
                fails.append(f"{cell_id}: thiếu `User Ads`")
                continue
            gp = abs(g - u) / u
            gaps[cell_id] = round(gp, 4)
            if gp > gap_max:
                fails.append(f"{cell_id}: conversion Google {g:.0f} vs `User Ads` {u:.0f} lệch {gp:.1%}")
        checks.append(T.CheckResult(T.IntegrityCheckId.CELL_USER_ADS, not fails, "; ".join(fails), {"gap": gaps}))

    # APP_ZERO_CONV
    zero_apps = []
    last = bundle.data_through
    if last is not None:
        by_app: dict[str, list[float]] = defaultdict(lambda: [0.0, 0.0])
        for d in bundle.days:
            if d.date == last:
                by_app[d.app_id][0] += d.cost
                by_app[d.app_id][1] += d.conversions
        zero_apps = sorted(a for a, (c, cv) in by_app.items() if c > 0 and cv <= 0)
    checks.append(T.CheckResult(T.IntegrityCheckId.APP_ZERO_CONV, not zero_apps,
                                "" if not zero_apps else f"app {', '.join(zero_apps)} có chi mà 0 conversion ngày {last}",
                                {"apps": zero_apps, "day": last}))

    passed = all(c.ok for c in checks)
    return T.IntegrityResult(product=ctx.code, as_of=as_of, passed=passed, checks=checks,
                             allowed_directions=[T.Direction.UP, T.Direction.DOWN] if passed else [T.Direction.DOWN],
                             conv_action_changed=changed, app_zero_conv=bool(zero_apps),
                             data_through=bundle.data_through, zero_conv_apps=list(zero_apps),
                             conv_action_rebuild=rebuild, conv_action_changed_on=since)
