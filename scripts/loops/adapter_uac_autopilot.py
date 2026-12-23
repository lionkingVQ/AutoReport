#!/usr/bin/env python3
"""Loop Framework — ADAPTER 'uac_autopilot' (file-based, read-only). PRODUCT-AGNOSTIC. Chủ: loops.

Hợp đồng: contract.md §4.18 · plan §9b. Context `autopilot--google-ads--all` (family `change`, verifier `delta_v1`,
adapter `uac_autopilot`, playbook_scope product, gate vàng) — đăng ký bằng `register_context(code)` (integrator gọi
trong lệnh cài đặt autopilot của sản phẩm), không sửa tay `_registry.json`.

NGUỒN (mọi đường dẫn qua scripts/product.py với code= tường minh — không đọc thư mục sản phẩm khác):
  1. BẢN XUẤT SỔ ĐÃ LÀM SẠCH (nguồn T1): kb_dir("actions", "uac-autopilot") / "<MÃ>_uac-autopilot-ledger_<YYYY-MM>.jsonl"
     (= uac_autopilot.ledger.export_path). Mỗi dòng là một dòng sổ (khoá ⊂ types.LEDGER_FIELDS) đã bỏ băm header /
     message id / detail nội bộ. Adapter đọc:
       · EXECUTED / ALREADY_APPLIED có field ∈ {daily_budget, target_cpa, status} → MỘT bước thay đổi: before/after
         (đơn vị tiền tài khoản, chính xác), actor, rule_id, class, tier, cell, evidence, expected, parent_id;
       · WATCH_RESULT → phán quyết của engine: `detail.verdict` (KEEP|MARGINAL|REVERT|HALF_REVERT|NO_CONTROL|PENDING),
         `detail.eval_day`, `detail.eps` (đọc nếu có, chỉ để đối chiếu — loop tự chấm lại bằng số thật);
       · ROLLED_BACK (trên action cha) → đánh dấu bước đã bị hoàn.
     Dòng `product` khác sản phẩm đang chạy → BỎ (đếm `foreign_lines`), dòng hỏng → đếm `bad_lines`.
  2. SỐ THẬT theo ngày: google_ads_campaign_daily_* (chi) + google_ads_campaign_conv_action_daily_* (install = action
     DOWNLOAD; thiếu thì lùi về metrics.conversions) — dòng có cột `product` khác sản phẩm bị lọc.
  3. Thay đổi KHÁC (người / công cụ khác): google_ads_change_events_* (API) → nhiễu chồng; sự kiện API trùng một bước
     của bot (cùng camp, loại, hướng, giá trị sau, lệch ≤ 1 ngày) là chính bước đó, không tính là nhiễu.
  4. ĐỐI CHỨNG ORGANIC + R3: Raw Data/GA4/uac_quality/<MÃ>_uac_quality_*.csv (types.QUALITY_COLUMNS): nhóm
     `organic_play` cùng quốc gia của ô (control `cells[].countries`) → Δ install organic/ngày; nhóm `uac` theo
     campaign → R3 cho CPR3 = chi ÷ (install × R3) (chỉ đoàn hệ đã chín ≥ 3 ngày so với extracted_at).
  5. Control file autopilot của sản phẩm: múi giờ tài khoản (ngày dữ liệu), ô → thị trường/quốc gia, camp → ô.

UNIT: các bước LIỀN NHAU cùng camp + cùng đòn bẩy + cùng hướng (thang ép tCPA cách ≤ 21 ngày, ngân sách ≤ 7 ngày) gộp
thành MỘT đợt chấm LUỸ KẾ (đầu thang → cuối thang, plan §3.4); bước hoàn (rule hoàn + parent_id) luôn là đợt riêng.
TRƯỚC = `window` ngày liền trước bước đầu; SAU = `window` ngày sau bước cuối + `lag` ngày chừa học. Đổi trạng thái
(bật/tắt) là đợt `REGIME`: ghi nhận + là nhiễu chồng của đợt khác, không chấm. Unit theo family_change.UNIT_COLS,
source = SOURCE, user = "bot", market/platform lấy từ ô. KHÔNG gọi API, KHÔNG đọc sổ máy thô, KHÔNG ghi gì lên nền tảng.
"""
import csv
import datetime
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from zoneinfo import ZoneInfo

_HERE = Path(__file__).resolve().parent
_SCRIPTS = _HERE.parent
for _p in (str(_SCRIPTS), str(_HERE)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from product import assert_owner, kb_dir, product_info_dir, raw_dir  # noqa: E402
from uac_autopilot import types as T  # noqa: E402

import adapter_google_ads_changes as ga  # noqa: E402
import verifier_delta as vd  # noqa: E402

csv.field_size_limit(10 ** 9)

SOURCE = "uac_autopilot_ledger"
CONTEXT_ID = "autopilot--google-ads--all"
CONFIG = {
    "window_days": 14,
    "lag_days": {"budget": 1, "tcpa": 3, "status": 1, "placebo": 1},
    "min_conv": 10,
    "min_cov": 0.6,
    "ctrl_min_conv": 20,
    "ctrl_min_campaigns": 2,
    "placebo_step_days": 7,
    "placebo_cap": 600,
    "placebo_min_for_floor": 30,
    "episode_gap_days": {"tcpa": 21, "budget": 7, "status": 0},
    "org_min_installs": 50,
    "r3_min_users": 5,
    "r3_mature_days": 3,
    "own_event_match_days": 1,
    "own_event_rel_tol": 0.01,
}
LAST_STATS = {}

UNIT_EVENTS = {"EXECUTED", "ALREADY_APPLIED"}
EXPORT_EVENTS = UNIT_EVENTS | {"ROLLED_BACK", "WATCH_RESULT", "VERIFIED", "REVERTED_BY_HUMAN"}
FIELD_TYPE = {T.Field.DAILY_BUDGET.value: "budget", T.Field.TARGET_CPA.value: "tcpa", T.Field.STATUS.value: "status"}
SCORED = {"budget", "tcpa"}
# Thay đổi làm đổi chi tiêu/phạm vi → nhiễu chồng thật; creative chỉ ghi `minor_noise`.
MATERIAL = {"budget", "tcpa", "status", "pause", "resume", "remove", "create", "geo", "lang", "adgroup",
            "campaign_other"}
ROLLBACK_RULES = {r.value for r in T.ROLLBACK_RULES}
_EXPORT_RE = re.compile(r"_uac-autopilot-ledger_(\d{4}-\d{2})\.jsonl$")
_FILE_ACCT = re.compile(r"_(\d{10})_.*?(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})\.csv$")


def _f(x):
    try:
        return None if x in ("", None) else float(x)
    except (TypeError, ValueError):
        return None


def _d(x):
    return x if isinstance(x, datetime.date) else datetime.date.fromisoformat(str(x)[:10])


# ------------------------------------------------------------------ khai báo sản phẩm
def load_control(project):
    """Control file autopilot của CHÍNH sản phẩm → múi giờ, ô, camp→ô. Thiếu / khai sai sản phẩm → dừng, không mượn."""
    p = product_info_dir(T.CONTROL_SUBDIR, code=project) / T.CONTROL_FILE_NAME
    if not p.exists():
        sys.exit(f"Chưa có control file autopilot của {project} ({p}) — loop autopilot cần múi giờ tài khoản và "
                 "thị trường của từng ô để đo trước/sau.")
    try:
        raw = json.loads(p.read_text(encoding="utf-8"))
    except ValueError as e:
        sys.exit(f"Control file autopilot của {project} không đọc được ({p}): {e}")
    if str(raw.get("product", "")).upper() != str(project).upper():
        sys.exit(f"Control file {p} khai sản phẩm '{raw.get('product')}', không phải {project} — không dùng số "
                 "của sản phẩm khác.")
    tzname = raw.get("time_zone")
    if not tzname:
        sys.exit(f"Control file {p} chưa khai `time_zone` — không quy được giờ sổ (UTC) về ngày dữ liệu tài khoản.")
    cells = {}
    for c in raw.get("cells") or []:
        cid = str(c.get("cell") or "")
        parts = cid.split("|")
        mkt = c.get("market") or parts[0]
        cells[cid] = {"market": mkt, "platform": c.get("platform") or (parts[1] if len(parts) > 1 else ""),
                      "countries": [str(x).strip().lower() for x in (c.get("countries") or [mkt]) if str(x).strip()]}
    camp_cell = {str(c.get("campaign_id")): c.get("cell") for c in raw.get("campaigns") or []}
    return {"tz": ZoneInfo(tzname), "cells": cells, "camp_cell": camp_cell, "currency": raw.get("currency"),
            "path": p}


def _cell_info(ctl, cell):
    if cell and cell in ctl["cells"]:
        return ctl["cells"][cell]
    if cell:
        parts = str(cell).split("|")
        return {"market": parts[0], "platform": parts[1] if len(parts) > 1 else "", "countries": [parts[0].lower()]}
    return {"market": "??", "platform": "", "countries": []}


def _platform_label(p):
    p = str(p or "").lower()
    return {"android": "Android", "ios": "iOS"}.get(p, p)


# ------------------------------------------------------------------ bản xuất sổ
def export_dir(project):
    return kb_dir("actions", T.AUDIT_AREA, code=project)


def export_file(project, month):
    """= uac_autopilot.ledger.export_path(code, month) (contract §3.4)."""
    return export_dir(project) / f"{project}_uac-autopilot-ledger_{month}.jsonl"


def _local(ts, tz):
    dt = datetime.datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=datetime.timezone.utc)
    return dt.astimezone(tz)


def _read_export(project, tz):
    st = {"files": 0, "lines": 0, "bad_lines": 0, "foreign_lines": 0, "ignored_events": 0}
    out = []
    d = export_dir(project)
    for p in sorted(d.glob(f"{project}_uac-autopilot-ledger_*.jsonl")) if d.exists() else []:
        if not _EXPORT_RE.search(p.name):
            continue
        assert_owner(p, project)
        st["files"] += 1
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                r = json.loads(line)
                if not isinstance(r, dict):
                    raise ValueError("không phải object")
                loc = _local(r["ts"], tz)
            except (ValueError, KeyError, TypeError):
                st["bad_lines"] += 1
                continue
            if str(r.get("product", "")).upper() != str(project).upper():
                st["foreign_lines"] += 1
                continue
            if r.get("event") not in EXPORT_EVENTS:
                st["ignored_events"] += 1
                continue
            st["lines"] += 1
            out.append({**r, "_local": loc, "_src": f"{p.name}:{i}"})
    out.sort(key=lambda r: (r["_local"], _f(r.get("seq")) or 0))
    return out, st


def load_export(project, start, end):
    """Dòng bản xuất sổ (EXECUTED/ALREADY_APPLIED/ROLLED_BACK/WATCH_RESULT/…) có ngày tài khoản trong [start, end].
    Mỗi dòng thêm `_local` (datetime theo múi giờ tài khoản) + `_src` (file:dòng)."""
    ctl = load_control(project)
    lines, st = _read_export(project, ctl["tz"])
    LAST_STATS["export"] = st
    s, e = str(start)[:10], str(end)[:10]
    return [r for r in lines if s <= r["_local"].date().isoformat() <= e]


def _bot_events(lines):
    """Bước thay đổi của bot (mỗi action_id một lần) + phán quyết watch + action đã bị hoàn."""
    seen, ev = set(), []
    watch, rolled = defaultdict(list), {}
    skipped = 0
    for r in lines:
        e, aid = r.get("event"), r.get("action_id")
        if e == "WATCH_RESULT":
            det = r.get("detail") if isinstance(r.get("detail"), dict) else {}
            watch[aid].append({"date": r["_local"].date().isoformat(), "verdict": det.get("verdict"),
                               "eval_day": det.get("eval_day"), "eps": det.get("eps")})
            continue
        if e == "ROLLED_BACK":
            rolled[aid] = r["_local"].date().isoformat()
            continue
        if e not in UNIT_EVENTS:
            continue
        typ = FIELD_TYPE.get(str(r.get("field") or ""))
        if not typ or not r.get("campaign_id") or not aid or aid in seen:
            skipped += 1
            continue
        before, after = r.get("before"), r.get("after")
        if typ == "status":
            if str(before or "").upper() == str(after or "").upper():
                skipped += 1
                continue
            direction = "up" if str(after).upper() == "ENABLED" else "down"
        else:
            b, a = _f(before), _f(after)
            if b is None or a is None or a == b:
                skipped += 1
                continue
            direction = "up" if a > b else "down"
        seen.add(aid)
        loc = r["_local"]
        ev.append({"key": (str(r.get("customer_id") or ""), str(r["campaign_id"])), "type": typ,
                   "direction": direction, "ts": loc.strftime("%Y-%m-%d %H:%M:%S"), "ts_utc": str(r.get("ts")),
                   "date": loc.date(), "old": before, "new": after, "action_id": aid,
                   "parent_id": r.get("parent_id"), "rule_id": r.get("rule_id"), "actor": r.get("actor"),
                   "cell": r.get("cell"), "evidence": r.get("evidence"), "expected": r.get("expected"),
                   "class": r.get("class"), "tier": r.get("tier"), "currency": r.get("currency"), "event": e,
                   "bot": True, "src": r["_src"],
                   "is_rollback": bool(r.get("parent_id")) and str(r.get("rule_id")) in ROLLBACK_RULES})
    return ev, watch, rolled, skipped


def ledger_change_events(project):
    """Bước của bot dạng sự kiện thay đổi (cho adapter_google_ads_changes: nguồn T1 + nhiễu chồng của người).
    Không có control file / bản xuất → [] (sản phẩm chưa chạy autopilot)."""
    p = product_info_dir(T.CONTROL_SUBDIR, code=project) / T.CONTROL_FILE_NAME
    if not p.exists():
        return []
    ctl = load_control(project)
    lines, _ = _read_export(project, ctl["tz"])
    return _bot_events(lines)[0]


# ------------------------------------------------------------------ số thật
def _gads_dir(project):
    return raw_dir("UA", "Paid Ads", "Google Ads", code=project)


def _load_installs(project):
    """{(tài khoản, campaign.id): {ngày: install}} từ conv_action_daily (category DOWNLOAD). Bản kéo muộn hơn thắng."""
    files = []
    for p in _gads_dir(project).glob(f"google_ads_campaign_conv_action_daily_*_{project}_*.csv"):
        m = _FILE_ACCT.search(p.name)
        if m:
            files.append((m.group(3), m.group(2), p, m.group(1)))
    files.sort()
    out, foreign = defaultdict(dict), 0
    for _e, _s, p, acct in files:
        per = defaultdict(lambda: defaultdict(float))
        with open(p, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                if r.get("product") and str(r["product"]).upper() != str(project).upper():
                    foreign += 1
                    continue
                if str(r.get("segments.conversionActionCategory", "")).upper() != "DOWNLOAD":
                    continue
                v = _f(r.get("metrics.conversions"))
                if v is not None and r.get("campaign.id") and r.get("segments.date"):
                    per[(acct, r["campaign.id"])][r["segments.date"]] += v
        for k, days in per.items():
            out[k].update(days)
    return out, {"files": len(files), "foreign_rows": foreign}


def _merge_series(daily, installs):
    """Chi từ campaign_daily; lượng = install (conv_action) trong khoảng ngày nó phủ, ngoài khoảng đó = conversions."""
    series, used = {}, 0
    for k, s in daily.items():
        inst = installs.get(k)
        if not inst:
            series[k] = s
            continue
        lo, hi = min(inst), max(inst)
        series[k] = {d: ([v[0], inst.get(d, 0.0), v[2], v[3]] if lo <= d <= hi else v) for d, v in s.items()}
        used += 1
    return series, used


def _load_quality(project):
    """(uac {campaign_id: {ngày: [n, r3 đã chín]}}, organic {quốc gia: {ngày: n}}, thống kê)."""
    d = raw_dir("GA4", "uac_quality", code=project)
    uac, org = defaultdict(dict), defaultdict(dict)
    files = sorted(d.glob(f"{project}_uac_quality_*.csv")) if d.exists() else []
    for p in files:
        fu, fo = defaultdict(lambda: defaultdict(lambda: [0.0, 0.0, True])), defaultdict(lambda: defaultdict(float))
        with open(p, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                day, n = r.get("cohort_date", "")[:10], _f(r.get("n")) or 0.0
                if not day:
                    continue
                g = str(r.get("traffic_group", "")).lower()
                if g == "organic_play":
                    fo[str(r.get("country", "")).strip().lower()][day] += n
                elif g == "uac" and r.get("campaign_id"):
                    try:
                        mature = (_d(day) + datetime.timedelta(days=CONFIG["r3_mature_days"])
                                  <= _d(r.get("extracted_at") or "9999-12-31"))
                    except ValueError:
                        mature = False
                    cell = fu[str(r["campaign_id"])][day]
                    cell[0] += n
                    cell[1] += _f(r.get("r3_users")) or 0.0
                    cell[2] = cell[2] and mature
        for cid, days in fu.items():
            uac[cid].update({k: v for k, v in days.items()})
        for c, days in fo.items():
            org[c].update(days)
    return uac, org, {"files": len(files)}


def _evaluate(series, d0, d1, lag, cfg):
    """Như adapter_google_ads_changes.evaluate nhưng KHÔNG làm tròn CPA về số nguyên (tiền tài khoản có thể lẻ)."""
    w = cfg["window_days"]
    (p0, p1), (a0, a1) = ga._windows(d0, d1, lag, w)
    pre, post = ga._sum(series, p0, p1), ga._sum(series, a0, a1)
    cpa_pre = pre["cost"] / pre["conv"] if pre["conv"] else None
    cpa_post = post["cost"] / post["conv"] if post["conv"] else None
    out = {"pre_days": pre["days"], "post_days": post["days"], "pre_cost": round(pre["cost"], 2),
           "post_cost": round(post["cost"], 2), "pre_conv": round(pre["conv"], 1), "post_conv": round(post["conv"], 1),
           "cpa_pre": round(cpa_pre, 4) if cpa_pre is not None else None,
           "cpa_post": round(cpa_post, 4) if cpa_post is not None else None}
    out["cpa_delta"] = round(cpa_post / cpa_pre - 1, 4) if cpa_pre and cpa_post else None
    cd = ga._ratio(post["conv"] / w, pre["conv"] / w)
    sd = ga._ratio(post["cost"] / w, pre["cost"] / w)
    out["conv_pd_delta"] = round(cd, 4) if cd is not None else None
    out["spend_pd_delta"] = round(sd, 4) if sd is not None else None
    return out, pre, post


def _status_of(pre, post, cfg):
    w = cfg["window_days"]
    if (pre["days"] / w < cfg["min_cov"] or post["days"] / w < cfg["min_cov"]
            or pre["conv"] < cfg["min_conv"] or post["conv"] < cfg["min_conv"]):
        return "INSUFFICIENT"
    return "OK"


def _pick_control(b, key, d0, d1, lag, cfg):
    """Camp KHÁC cùng sản phẩm, không có thay đổi vật chất (bot lẫn người) trong khung; ưu tiên cùng thị trường."""
    w = cfg["window_days"]
    lo, hi = d0 - datetime.timedelta(days=w), d1 + datetime.timedelta(days=lag + w)
    free = [k for k in b["series"] if k != key and not any(
        lo <= x["date"] <= hi and x["type"] in MATERIAL for x in b["cal"].get(k, []))]
    mk = b["mkt_of"].get(key)
    for scope, ks in (("market", [k for k in free if mk not in (None, "??") and b["mkt_of"].get(k) == mk]),
                      ("product", free)):
        c = ga._control(b["series"], ks, d0, d1, lag, cfg)
        if c:
            c["scope"] = scope
            return c
    return None


def _organic(b, countries, d0, d1, lag, cfg):
    """Δ install organic/ngày cùng quốc gia (cùng hai cửa sổ). Thiếu phủ / quá ít → None."""
    if not countries:
        return None
    w = cfg["window_days"]
    (p0, p1), (a0, a1) = ga._windows(d0, d1, lag, w)

    def win(x0, x1):
        tot = days = 0
        d = x0
        while d <= x1:
            iso = d.isoformat()
            vals = [b["org"][c][iso] for c in countries if iso in b["org"].get(c, {})]
            if vals:
                days += 1
                tot += sum(vals)
            d += datetime.timedelta(days=1)
        return tot, days
    s0, n0 = win(p0, p1)
    s1, n1 = win(a0, a1)
    if n0 / w < cfg["min_cov"] or n1 / w < cfg["min_cov"] or s0 < cfg["org_min_installs"] or not s1:
        return None
    return round((s1 / n1) / (s0 / n0) - 1, 4)


def _cpr3(b, key, d0, d1, lag, cfg):
    """(CPR3 trước, sau, Δ) = chi ÷ (install × R3), R3 từ đoàn hệ GA4 đã chín của chính camp."""
    q = b["uac"].get(key[1])
    if not q:
        return None, None, None
    w = cfg["window_days"]
    s = b["series"][key]
    res = []
    for x0, x1 in ga._windows(d0, d1, lag, w):
        agg = ga._sum(s, x0, x1)
        n = r3 = 0.0
        d = x0
        while d <= x1:
            v = q.get(d.isoformat())
            if v and v[2]:
                n += v[0]
                r3 += v[1]
            d += datetime.timedelta(days=1)
        if r3 < cfg["r3_min_users"] or not n or not agg["conv"]:
            return None, None, None
        res.append(agg["cost"] / (agg["conv"] * (r3 / n)))
    return round(res[0], 4), round(res[1], 4), round(res[1] / res[0] - 1, 4)


def _expect_hit(expected, m, cpr3_post, cfg):
    """Kết quả SAU có nằm trong kỳ vọng lúc quyết (Expectation metric/lo/hi) không. Không so được → None."""
    if not isinstance(expected, dict):
        return None
    metric = str(expected.get("metric") or "").upper()
    lo, hi = _f(expected.get("lo")), _f(expected.get("hi"))
    w = cfg["window_days"]
    if metric.startswith("CPI"):
        v = m.get("cpa_post")
    elif metric == "INSTALLS_PER_DAY":
        v = m["post_conv"] / w
    elif metric == "SPEND_PER_DAY":
        v = m["post_cost"] / w
    elif metric == "CPR3":
        v = cpr3_post
    else:
        v = None
    if v is None or (lo is None and hi is None):
        return None
    return bool((lo is None or v >= lo) and (hi is None or v <= hi))


# ------------------------------------------------------------------ nhiễu chồng từ change_events (API)
def _same_change(a, b, cfg):
    if a["type"] != b["type"] or a["direction"] != b["direction"]:
        return False
    if abs((a["date"] - b["date"]).days) > cfg["own_event_match_days"]:
        return False
    if a["type"] in SCORED:
        x, y = _f(a.get("new")), _f(b.get("new"))
        return x is not None and y is not None and abs(x - y) <= cfg["own_event_rel_tol"] * max(abs(x), abs(y), 1e-9)
    return True


def _other_events(project, bot, cfg):
    """Thay đổi KHÔNG phải của bot trên các camp của sản phẩm (từ google_ads_change_events_*). Trả (events, thống kê)."""
    files = []
    for p in _gads_dir(project).glob(f"google_ads_change_events_*_{project}_*.csv"):
        m = re.search(r"google_ads_change_events_(\d{10})_", p.name)
        if m:
            files.append((p.name, p, m.group(1)))
    files.sort()
    seen, out = set(), []
    st = {"files": len(files), "rows": 0, "own_bot": 0, "foreign_rows": 0}
    by_cid = defaultdict(list)
    for e in bot:
        by_cid[e["key"][1]].append(e)
    for _n, p, acct in files:
        with open(p, encoding="utf-8-sig", newline="") as fh:
            for i, r in enumerate(csv.DictReader(fh), 1):
                if r.get("product") and str(r["product"]).upper() != str(project).upper():
                    st["foreign_rows"] += 1
                    continue
                cid = str(r.get("campaign.id") or "")
                rid = r.get("change_event") or f"{p.name}:{i}"
                if not cid or rid in seen:
                    continue
                seen.add(rid)
                ts = str(r.get("change_date_time") or "")[:19]
                try:
                    day = _d(ts)
                except ValueError:
                    continue
                for c in ga.classify_api_change(r):
                    st["rows"] += 1
                    e = {"key": (acct, cid), "type": c["type"], "direction": c["direction"], "ts": ts, "date": day,
                         "old": c.get("old"), "new": c.get("new"), "bot": False,
                         "client_type": r.get("client_type", ""), "src": f"{p.name}:{i}"}
                    if any(_same_change(e, x, cfg) for x in by_cid.get(cid, [])):
                        st["own_bot"] += 1
                        continue
                    out.append(e)
    return out, st


# ------------------------------------------------------------------ bó dữ liệu
def _resolve_key(key, series):
    if key in series:
        return key
    cands = [k for k in series if k[1] == key[1]]
    return cands[0] if len(cands) == 1 else key


def _bundle(project, cfg):
    ctl = load_control(project)
    lines, est = _read_export(project, ctl["tz"])
    daily, names = ga.load_daily(project, only_product=project)
    if not daily:
        sys.exit(f"Không có google_ads_campaign_daily_*.csv của {project} — chưa có số thật theo ngày để đo trước/sau.")
    installs, ist = _load_installs(project)
    series, n_inst = _merge_series(daily, installs)
    uac, org, qst = _load_quality(project)
    bot, watch, rolled, skipped = _bot_events(lines)
    for e in bot:
        e["key"] = _resolve_key(e["key"], series)
    other, ost = _other_events(project, bot, cfg)
    for e in other:
        e["key"] = _resolve_key(e["key"], series)
    cal = defaultdict(list)
    for e in bot + other:
        cal[e["key"]].append(e)
    mkt_of = {k: _cell_info(ctl, ctl["camp_cell"].get(k[1]))["market"] for k in series}
    data_end = _d(max(max(s) for s in series.values() if s))
    return {"project": project, "ctl": ctl, "series": series, "names": names, "uac": uac, "org": org, "bot": bot,
            "watch": watch, "rolled": rolled, "other": other, "cal": cal, "mkt_of": mkt_of, "data_end": data_end,
            "stats": {"export": est, "bot_steps": len(bot), "bot_steps_skipped": skipped,
                      "install_series": n_inst, "conv_action": ist, "quality": qst, "change_events": ost}}


def _episodes(bot, cfg):
    by = defaultdict(list)
    for e in bot:
        by[(e["key"], e["type"])].append(e)
    eps = []
    for (key, typ), es in by.items():
        es.sort(key=lambda x: x["ts"])
        cur = None
        gap = cfg["episode_gap_days"].get(typ, 0)
        for e in es:
            same = (cur is not None and typ != "status" and not e["is_rollback"] and not cur["rollback"]
                    and e["direction"] == cur["direction"] and (e["date"] - cur["d1"]).days <= gap)
            if same:
                cur["steps"].append(e)
                cur["d1"] = e["date"]
                cur["new"] = e["new"]
            else:
                cur = {"key": key, "type": typ, "direction": e["direction"], "d0": e["date"], "d1": e["date"],
                       "steps": [e], "old": e["old"], "new": e["new"], "rollback": e["is_rollback"]}
                eps.append(cur)
    eps.sort(key=lambda x: (x["d0"], x["key"]))
    return eps


def _measure_unit(b, u, key, d0, d1, lag, cfg, countries):
    """Điền số TRƯỚC/SAU + đối chứng camp trả phí + organic + CPR3 vào unit `u`. Trả (pre, post)."""
    m, pre, post = _evaluate(b["series"][key], d0, d1, lag, cfg)
    u.update(m)
    if u.get("status") is None:
        u["status"] = _status_of(pre, post, cfg)
    if u["status"] == "OK":
        c = _pick_control(b, key, d0, d1, lag, cfg)
        if c:
            u["ctrl_n"], u["ctrl_scope"] = c["n"], c["scope"]
            u["ctrl_cpa_delta"], u["ctrl_conv_pd_delta"] = round(c["cpa_delta"], 4), round(c["conv_pd_delta"], 4)
            if u.get("cpa_delta") is not None:
                u["net_cpa_delta"] = round((1 + u["cpa_delta"]) / (1 + c["cpa_delta"]) - 1, 4)
            if u.get("conv_pd_delta") is not None and (1 + c["conv_pd_delta"]) > 0:
                u["net_conv_pd_delta"] = round((1 + u["conv_pd_delta"]) / (1 + c["conv_pd_delta"]) - 1, 4)
        u["org_conv_pd_delta"] = _organic(b, countries, d0, d1, lag, cfg)
        u["cpr3_pre"], u["cpr3_post"], u["cpr3_delta"] = _cpr3(b, key, d0, d1, lag, cfg)
    return m


def _units(b, start, end, cfg):
    w = cfg["window_days"]
    out, pending, nodata = [], 0, 0
    for ep in _episodes(b["bot"], cfg):
        if not (str(start)[:10] <= ep["d0"].isoformat() <= str(end)[:10]):
            continue
        key, typ, d0, d1 = ep["key"], ep["type"], ep["d0"], ep["d1"]
        lag = cfg["lag_days"].get(typ, 1)
        first, last = ep["steps"][0], ep["steps"][-1]
        info = _cell_info(b["ctl"], first.get("cell") or b["ctl"]["camp_cell"].get(key[1]))
        ids = [s["action_id"] for s in ep["steps"]]
        src = {"action_ids": ids, "rule_ids": sorted({str(s["rule_id"]) for s in ep["steps"] if s.get("rule_id")}),
               "actor": first.get("actor"), "class": last.get("class"), "tier": last.get("tier"),
               "currency": first.get("currency") or b["ctl"]["currency"], "cell": first.get("cell"),
               "evidence": first.get("evidence"), "expected": last.get("expected"),
               "steps": [{"action_id": s["action_id"], "date": s["date"].isoformat(), "before": s["old"],
                          "after": s["new"], "event": s["event"]} for s in ep["steps"]],
               "watch": {a: b["watch"][a][-1] for a in ids if b["watch"].get(a)},
               "rolled_back": {a: b["rolled"][a] for a in ids if a in b["rolled"]},
               "is_rollback": ep["rollback"], "parent_id": first.get("parent_id"), "ledger_src": first["src"]}
        old, new = _f(ep["old"]), _f(ep["new"])
        u = {"source": SOURCE, "account": key[0], "campaign": b["names"].get(key) or key[1], "campaign_id": key[1],
             "market": info["market"], "platform": _platform_label(info["platform"]), "change_type": typ,
             "direction": ep["direction"], "ts": first["ts_utc"], "date": d0.isoformat(), "date_end": d1.isoformat(),
             "user": "bot", "old_value": ep["old"], "new_value": ep["new"], "n_steps": len(ep["steps"]),
             "ratio": round(new / old, 4) if typ in SCORED and old and new else None, "src": src, "assets": None}
        if key not in b["series"]:
            nodata += 1
            u["status"] = "NO_DATA"
            out.append(u)
            continue
        if d1 + datetime.timedelta(days=lag + w) > b["data_end"]:
            pending += 1
            continue
        lo, hi = d0 - datetime.timedelta(days=w), d1 + datetime.timedelta(days=lag + w)
        mine = {id(x) for x in ep["steps"]}
        near = [x for x in b["cal"].get(key, []) if id(x) not in mine and lo <= x["date"] <= hi]
        conf = [x for x in near if x["type"] in MATERIAL]
        u["confounders"] = ";".join(sorted({f"{'bot' if x.get('bot') else 'khác'}:{x['type']}_{x['direction']}"
                                            f"@{x['date'].isoformat()}" for x in conf}))[:300]
        u["minor_noise"] = sum(1 for x in near if x["type"] == "creative")
        u["status"] = "REGIME" if typ == "status" else ("CONFOUNDED" if conf else None)
        m = _measure_unit(b, u, key, d0, d1, lag, cfg, info["countries"])
        u["expect_hit"] = _expect_hit(src["expected"], m, u.get("cpr3_post"), cfg) if u["status"] == "OK" else None
        out.append(u)
    return out, pending, nodata


def _placebo(b, start, end, cfg):
    w = cfg["window_days"]
    lag = cfg["lag_days"]["placebo"]
    span = w + max(cfg["lag_days"].values()) + 1
    s_lo = _d(start) if start else None
    s_hi = min(_d(end), b["data_end"]) if end else b["data_end"]
    out = []
    for k in sorted(b["series"]):
        s = b["series"][k]
        ds = sorted(s)
        if len(ds) < 3 * w:
            continue
        info = _cell_info(b["ctl"], b["ctl"]["camp_cell"].get(k[1]))
        d = _d(ds[0]) + datetime.timedelta(days=w)
        if s_lo and d < s_lo:
            d += datetime.timedelta(days=((s_lo - d).days + cfg["placebo_step_days"] - 1)
                                    // cfg["placebo_step_days"] * cfg["placebo_step_days"])
        last = min(_d(ds[-1]), s_hi)
        while d + datetime.timedelta(days=lag + w) <= last:
            if not any(abs((x["date"] - d).days) <= span for x in b["cal"].get(k, []) if x["type"] in MATERIAL):
                u = {"source": "placebo", "account": k[0], "campaign": b["names"].get(k) or k[1], "campaign_id": k[1],
                     "market": info["market"], "platform": _platform_label(info["platform"]),
                     "change_type": "placebo", "direction": "none", "ts": d.isoformat() + " 12:00:00",
                     "date": d.isoformat(), "user": "placebo", "ratio": None, "status": None}
                _measure_unit(b, u, k, d, d, lag, cfg, info["countries"])
                out.append(u)
                if len(out) >= cfg["placebo_cap"]:
                    return out
            d += datetime.timedelta(days=cfg["placebo_step_days"])
    return out


def _floor(ph, cfg):
    """Phân vị 80 của |trục v1| trên ngày giả có đối chứng. Dưới `placebo_min_for_floor` → None (dùng sàn cứng)."""
    eff, vol = [], []
    for u in ph:
        if u.get("status") != "OK":
            continue
        e, v, kind = vd.v1_axes(u)
        if kind is None:
            continue
        eff.append(abs(e))
        vol.append(abs(v))
    if len(eff) < cfg["placebo_min_for_floor"]:
        return {"n": len(eff), "cpa_p80": None, "vol_p80": None}

    def p80(v):
        v = sorted(v)
        return round(v[int(0.8 * (len(v) - 1))], 4)
    return {"n": len(eff), "cpa_p80": p80(eff), "vol_p80": p80(vol)}


# ------------------------------------------------------------------ API của adapter (loop.py gọi)
def collect(project, start, end, cfg=None):
    """→ list unit thô cho family_change.build_units (change_type budget|tcpa|status, direction up|down,
    old_value/new_value đơn vị tiền tài khoản; bằng chứng/kỳ vọng/actor/rule trong `src` → features.src)."""
    cfg = cfg or CONFIG
    b = _bundle(project, cfg)
    out, pending, nodata = _units(b, start, end, cfg)
    noise = _floor(_placebo(b, start, end, cfg), cfg)
    for u in out:
        u["noise_cpa"], u["noise_vol"] = noise["cpa_p80"], noise["vol_p80"]
    by_type = defaultdict(int)
    for e in b["bot"]:
        by_type[f"{e['type']}_{e['direction']}"] += 1
    LAST_STATS.clear()
    LAST_STATS.update({"project": project, "source": SOURCE, "data_end": b["data_end"].isoformat(),
                       "window_days": cfg["window_days"], "lag_days": dict(cfg["lag_days"]),
                       "bot_steps_by_type": dict(by_type), "episodes_pending_post_window": pending,
                       "episodes_without_daily": nodata, "units": len(out), "daily_campaigns": len(b["series"]),
                       "noise_floor": noise, **b["stats"]})
    return out


def placebo_units(project, start="2025-01-01", end=None, cfg=None):
    """Ngày GIẢ (không có thay đổi vật chất nào quanh đó) đo bằng ĐÚNG phương pháp của unit thật — kể cả đối chứng
    organic và CPR3 — để audit biết bậc WIN/CUT có thoát khỏi nhiễu nền không."""
    cfg = cfg or CONFIG
    return _placebo(_bundle(project, cfg), start, end, cfg)


def noise_floor(project, start="2025-01-01", cfg=None):
    cfg = cfg or CONFIG
    return _floor(placebo_units(project, start, None, cfg), cfg)


def measure_config(window=None, lag=None, base=None):
    """CONFIG với `window`/`lag` của lệnh measure có hiệu lực (lag áp đồng loạt mọi loại thay đổi)."""
    cfg = json.loads(json.dumps(base or CONFIG))
    if window:
        cfg["window_days"] = int(window)
    if lag is not None:
        cfg["lag_days"] = {k: int(lag) for k in cfg["lag_days"]}
    return cfg


def measure(project, applied, window=14, lag=7, market=None):
    """Ground truth sau khi áp: mọi đợt bot từ ngày `applied` đã đủ cửa sổ SAU (theo `window`/`lag` truyền vào), chấm
    bằng delta-v1. In bảng + trả list unit đã chấm."""
    import family_change as fam
    cfg = measure_config(window, lag)
    raw = collect(project, str(applied), datetime.date.today().isoformat(), cfg)
    units = vd.score_v1(fam.build_units([u for u in raw if not market or u.get("market") == market]))
    print(f"MEASURE {project}{('·' + market) if market else ''} | autopilot từ {applied} | cửa sổ {cfg['window_days']} "
          f"ngày, chừa {lag} ngày | số tới {LAST_STATS.get('data_end')} "
          f"(còn chờ cửa sổ SAU: {LAST_STATS.get('episodes_pending_post_window')})")
    if not units:
        print("  Chưa có đợt nào đủ cửa sổ SAU để đo — chờ thêm số.")
        return units
    for u in sorted(units, key=lambda x: x["ts"]):
        f = u.get("features") or {}
        net = u.get("net_cpa_delta")
        print(f"  {u['date']} {str(u['campaign'])[:36]:36} {u['field_type']:12} x{u.get('ratio')} "
              f"{u.get('status', ''):12} {u.get('tier', ''):12} CPA ròng "
              f"{('%+.0f%%' % (net * 100)) if net is not None else 'n/a':>6} · ε {f.get('eps')} · "
              f"phán quyết {f.get('verdict') or '—'} · CPR3 {f.get('cpr3_delta')}")
    print("  ⚠️ Tương quan có hướng: bot chỉnh khi số đã lệch → có hồi quy về trung bình. Verifier delta-v1 CHỜ DUYỆT.")
    return units


# ------------------------------------------------------------------ đăng ký context (integrator gọi)
def registry_path(code):
    return kb_dir("insights", "loops", code=code) / "_registry.json"


def registry_entry(code):
    return {
        "id": CONTEXT_ID, "family": "change", "channel": "google-ads", "stage": "all",
        "verifier": "delta_v1", "adapter": "uac_autopilot", "project": code,
        "gate_level": "yellow", "status": "active", "playbook_scope": "product",
        "note": ("Hành động của UAC Autopilot (ngân sách · tCPA · bật/tắt) → kết quả cấp campaign sau thay đổi. Nguồn T1 = "
                 "bản xuất sổ đã làm sạch (knowledge-base/actions/uac-autopilot/) + google_ads_campaign_daily + "
                 "conv_action_daily (install) + GA4 uac_quality (đối chứng organic, CPR3). Verifier delta-v1 = delta-v0 "
                 "+ ε + CPR3 + đối chứng organic + nền nhiễu ngày giả, CHỜ DUYỆT; gate yellow: bài học chỉ sinh đề xuất, "
                 "không mở AUTO cho luật nào tới khi verifier được duyệt. Tương quan có hướng, không phải nhân quả."),
    }


_KEEP_ON_UPDATE = ("gate_level", "status", "note")   # người có thể đã đổi sau duyệt — cài lại không được đè


def register_context(code, *, write=True, require_flag=True):
    """Thêm/cập nhật context `autopilot--google-ads--all` vào `_registry.json` của CHÍNH sản phẩm. Idempotent.

    Giữ nguyên mọi context khác; context đã có thì chỉ sửa khoá kỹ thuật (family/verifier/adapter/project/…), GIỮ
    gate_level/status/note do người đặt (vd gate xanh sau khi verifier được duyệt). Trả {"path", "changed", "entry"}.
    Mã chưa khai / chưa bật autopilot → lỗi, không đăng ký nhầm sản phẩm."""
    import registry as _reg
    try:
        proj = _reg.project(code)
    except Exception as e:  # noqa: BLE001
        raise T.ConfigError(f"Không đăng ký được loop autopilot cho '{code}': {e}") from e
    if require_flag and proj.get("google_uac_autopilot") is not True:
        raise T.ConfigError(f"Sản phẩm {code} chưa bật `google_uac_autopilot` trong config/projects.json — "
                            "không đăng ký loop autopilot.")
    p = registry_path(code)
    try:
        cur = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
    except ValueError as e:
        raise T.ConfigError(f"_registry.json của {code} hỏng ({p}): {e} — sửa file trước, không ghi đè.") from e
    if not isinstance(cur, list):
        raise T.ConfigError(f"_registry.json của {code} không phải danh sách context ({p}).")
    want = registry_entry(code)
    out, changed, found = [], False, False
    for e in cur:
        if isinstance(e, dict) and e.get("id") == CONTEXT_ID:
            found = True
            merged = {**e, **{k: v for k, v in want.items() if k not in _KEEP_ON_UPDATE or k not in e}}
            changed = merged != e
            out.append(merged)
        else:
            out.append(e)
    if not found:
        out.append(want)
        changed = True
    entry = next(e for e in out if isinstance(e, dict) and e.get("id") == CONTEXT_ID)
    if write and changed:
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        tmp.replace(p)
    return {"path": p, "changed": changed, "entry": entry}


# ------------------------------------------------------------------ tự kiểm
def _selftest():
    """Chạy bộ selftest nhóm loops (sản phẩm giả trong thư mục tạm, offline). Exit 0 = đạt."""
    import shutil
    import tempfile
    from uac_autopilot._selftests import selftest_loops
    tmp = Path(tempfile.mkdtemp(prefix="uac_loops_selftest_"))
    try:
        passed, total, failures = selftest_loops.run(tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    for f in failures:
        print("  ✗", f)
    print(f"[adapter_uac_autopilot] selftest {passed}/{total}")
    return 0 if passed == total and total else 1


if __name__ == "__main__":
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    if "--selftest" in sys.argv:
        sys.exit(_selftest())
    sys.exit("Chạy qua scripts/loops/loop.py (CLI 1 cửa). Tự kiểm: python scripts/loops/adapter_uac_autopilot.py --selftest")
