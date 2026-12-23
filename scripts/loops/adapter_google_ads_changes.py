#!/usr/bin/env python3
"""Loop Framework — ADAPTER 'google_ads_changes' (file-based, read-only). PRODUCT-AGNOSTIC.

COLLECT: đọc LỊCH SỬ THAY ĐỔI Google Ads của MỘT sản phẩm (bản xuất giao diện đã tách theo sản phẩm bởi
`scripts/gads_change_history_ingest.py`, họ file `ui_change_history`) + SỐ THẬT theo ngày của từng campaign (họ file
`campaign_daily` cùng thư mục, cùng sản phẩm). Mỗi thay đổi cấu hình có tác động tới
hiệu suất (ngân sách · CPA mục tiêu · creative · quốc gia/ngôn ngữ) thành MỘT unit; đo cửa sổ TRƯỚC vs SAU.

NGUỒN THAY ĐỔI (gộp, khử trùng theo thứ bậc tin cậy T1 > API > UI):
  · T1 — bản xuất sổ UAC Autopilot đã làm sạch (adapter_uac_autopilot.ledger_change_events): giá trị cũ/mới chính xác,
    actor = bot. Bước của bot là NHIỄU CHỒNG của thay đổi người, nhưng KHÔNG thành unit ở context này (`include_bot_units`
    = False) — chúng được chấm ở context `autopilot--google-ads--all`. Thay đổi API trùng một bước bot = chính bước đó.
  · API — `google_ads_change_events_*` (mọi loại tài nguyên, có campaign.id + client_type) và `google_ads_change_history_*`
    (chỉ CAMPAIGN; bản cũ không có campaign.id → gắn theo tên như bản xuất UI).
  · UI — `google_ads_ui_change_history_*` (bản xuất giao diện, chữ tiếng Việt).
`window`/`lag` của lệnh measure có hiệu lực (CONFIG được ghi đè cho lượt đó).

KHÔNG gọi API, KHÔNG đọc dữ liệu sản phẩm khác (mọi đường dẫn qua `product.raw_dir(code=<sản phẩm>)`).

Phương pháp đo (đổi = verifier phiên bản mới, phải duyệt lại — xem verifier_delta.py):
  TRƯỚC = `window` ngày liền trước ngày thay đổi · SAU = `window` ngày bắt đầu sau `lag` ngày chừa học (learning);
  ngày thay đổi bị loại khỏi cả hai cửa sổ (thay đổi giữa ngày → ngày đó nửa trước nửa sau).
  ĐỐI CHỨNG = các campaign KHÁC cùng sản phẩm + cùng thị trường, không có thay đổi nào trong cùng khung → bóc phần
  chung (mùa vụ, giá thầu thị trường) khỏi phần do thay đổi. Không có đối chứng thì chỉ có số thô và ghi rõ.
  NHIỄU CHỒNG: campaign còn thay đổi khác trong khung [TRƯỚC..SAU] → CONFOUNDED, không chấm bậc.
"""
import csv
import datetime
import glob
import json
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_SCRIPTS))
from product import raw_dir  # noqa: E402

csv.field_size_limit(10 ** 9)
SOURCE = "google_ads_ui_change_history"

CONFIG = {
    "window_days": 14,
    "lag_days": {"budget": 1, "tcpa": 3, "creative": 3, "geo": 3, "lang": 3, "placebo": 1},
    "min_conv": 10,              # mỗi cửa sổ cần ≥ ngần này lượt chuyển đổi mới tính CPA
    "min_cov": 0.6,              # tỉ lệ ngày có số trong cửa sổ
    "ctrl_min_conv": 20,         # đối chứng cần ≥ ngần này lượt chuyển đổi mỗi cửa sổ
    "ctrl_min_campaigns": 2,   # đối chứng 1 campaign quá mỏng → coi như không có
    "placebo_step_days": 7,
    "placebo_cap": 600,
    "include_bot_units": False,  # bước của UAC Autopilot chỉ là nhiễu chồng ở đây (chấm ở autopilot--google-ads--all)
    "dedup_days": 1,             # cùng camp + loại + hướng + giá trị sau, lệch ≤ ngần này ngày → một thay đổi
    "dedup_rel_tol": 0.01,
}
# Loại thay đổi LÀM ĐỔI chế độ (không chấm CPA trước/sau, nhưng LUÔN là nhiễu nếu rơi vào khung của thay đổi khác)
REGIME = {"pause", "resume", "remove", "create"}
SCORED = {"budget", "tcpa", "creative", "geo", "lang"}

LAST_STATS = {}

_NBSP = "\xa0"
_NUM = r"([\d\.\s]+?)"
RE_BUDGET = re.compile(r"^\s*(?P<c>.+?): Đã thay đổi Số tiền ngân sách từ " + _NUM + r"\s*₫ thành " + _NUM + r"\s*₫\s*$")
RE_TCPA = re.compile(r"^\s*CPA Mục tiêu đã (tăng|giảm) từ " + _NUM + r"\s*₫ (?:lên|còn) " + _NUM + r"\s*₫\s*$")
RE_STATUS = re.compile(r"^\s*Trạng thái đã thay đổi từ (.+?) thành (.+?)\s*$")
RE_CREATIVE_HEAD = re.compile(r"^(Đã thay đổi|Đã tạo) (\d+) quảng cáo ứng dụng toàn cầu")
RE_ASSET_ADD = re.compile(r"^\s*(Tiêu đề|Mô tả|Hình ảnh tiếp thị|Video trên YouTube) (?:hiện là|mới có nội dung)")
RE_ASSET_DEL = re.compile(r"^\s*(Tiêu đề|Mô tả|Hình ảnh tiếp thị|Video trên YouTube) đã là")
RE_ASSET_SWAP = re.compile(r'^\s*(Tiêu đề|Mô tả|Hình ảnh tiếp thị|Video trên YouTube) đã thay đổi từ "(.*?)" thành "(.*?)"\s*$')
RE_GEO = re.compile(r"^Đã (thêm|loại bỏ) (\d+) (quốc gia|ngôn ngữ)(?! phủ định)\s*$")
RE_RENAME = re.compile(r'tên Chiến dịch từ "([^"\n]*)" thành "([^"\n]*)"')
_ASSET_KIND = {"Tiêu đề": "headline", "Mô tả": "description", "Hình ảnh tiếp thị": "image", "Video trên YouTube": "video"}


def _vnd(s):
    d = re.sub(r"[^\d]", "", s or "")
    return int(d) if d else None


def _date(ts):
    return datetime.date.fromisoformat(ts[:10])


# ------------------------------------------------------------------ đọc dữ liệu thô
def _dir(project):
    return raw_dir("UA", "Paid Ads", "Google Ads", code=project)


def load_change_rows(project):
    rows = []
    for p in sorted(glob.glob(str(_dir(project) / "google_ads_ui_change_history_*.csv"))):  # agnostic-ok: thư mục đã theo sản phẩm (raw_dir code=)
        with open(p, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                rows.append(r)
    return rows


def load_daily(project, only_product=None):
    """{(tài khoản, campaign.id): {ngày: [cost, conv, clicks, impr]}} + {(tài khoản, id): tên mới nhất}.

    Nhiều lần kéo chồng ngày → bản kéo CÓ NGÀY CUỐI MUỘN HƠN thắng (số chuyển đổi còn được Google cập nhật bù).
    `only_product`: file kéo `--by-app` có cột `product` → bỏ dòng của sản phẩm khác (camp app khác cùng tài khoản)."""
    files = []
    for p in glob.glob(str(_dir(project) / "google_ads_campaign_daily_*.csv")):  # agnostic-ok: thư mục đã theo sản phẩm (raw_dir code=)
        m = re.search(r"_(\d{10})_.*?(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})\.csv$", Path(p).name)
        if m:
            files.append((m.group(3), m.group(2), p, m.group(1)))
    files.sort()
    daily, names = defaultdict(dict), {}
    for _end, _start, p, acct in files:
        with open(p, encoding="utf-8-sig", newline="") as fh:
            r = csv.reader(fh)
            h = next(r, None)
            if not h or "campaign.id" not in h:
                continue
            ix = {c: h.index(c) for c in ("campaign.id", "campaign.name", "segments.date", "metrics.costMicros",
                                          "metrics.conversions", "metrics.clicks", "metrics.impressions") if c in h}
            if len(ix) < 7:
                continue
            ipr = h.index("product") if only_product and "product" in h else None
            for row in r:
                if ipr is not None and ipr < len(row) and row[ipr] and row[ipr].upper() != str(only_product).upper():
                    continue
                try:
                    key = (acct, row[ix["campaign.id"]])
                    daily[key][row[ix["segments.date"]]] = [float(row[ix["metrics.costMicros"]] or 0),
                                                            float(row[ix["metrics.conversions"]] or 0),
                                                            float(row[ix["metrics.clicks"]] or 0),
                                                            float(row[ix["metrics.impressions"]] or 0)]
                    names[key] = row[ix["campaign.name"]]
                except (ValueError, IndexError):
                    continue
    return daily, names


# ------------------------------------------------------------------ bóc sự kiện từ chữ tiếng Việt
def parse_events(rows):
    """Mỗi dòng lịch sử có thể chứa NHIỀU thay đổi → list sự kiện thô (chưa gắn campaign.id)."""
    ev, renames = [], []
    for ri, r in enumerate(rows):
        ts, user, camp = r["event_ts"], r["Người dùng"], r["Chiến dịch"]
        acct = r["gads_account"]
        lines = [l.replace(_NBSP, " ") for l in r["Thay đổi"].split("\n")]
        for m in RE_RENAME.finditer(r["Thay đổi"]):
            renames.append((acct, m.group(1), m.group(2)))
        base = {"ts": ts, "user": user, "account": acct, "src": f"{r.get('src_file','')}:{r.get('src_row','')}"}
        head, n = "", 0

        def add(**kw):
            nonlocal n
            n += 1
            ev.append({**base, "seq": f"{ri}.{n}", **kw})

        creative = None
        for l in lines:
            if not l.strip():
                continue
            indented = l.startswith(" ")
            if not indented:
                head = l.strip()
                mc = RE_CREATIVE_HEAD.match(head)
                if mc:
                    if creative:
                        _flush_creative(creative, camp, add)
                    creative = {"new_ad": mc.group(1) == "Đã tạo", "add": defaultdict(int), "del": defaultdict(int)}
                else:
                    if creative:
                        _flush_creative(creative, camp, add)
                        creative = None
                    mg = RE_GEO.match(head)
                    if mg and camp:
                        add(campaign=camp, type="geo" if mg.group(3) == "quốc gia" else "lang",
                            direction="add" if mg.group(1) == "thêm" else "remove", old=None, new=int(mg.group(2)))
                    elif head.startswith("Chiến dịch đã được tạo") and camp:
                        add(campaign=camp, type="create", direction="create", old=None, new=None)
                continue
            mb = RE_BUDGET.match(l)
            if mb:
                a, b = _vnd(mb.group(2)), _vnd(mb.group(3))
                if a and b and a != b:
                    add(campaign=mb.group("c").strip(), type="budget", direction="up" if b > a else "down", old=a, new=b)
                continue
            mt = RE_TCPA.match(l)
            if mt and camp:
                a, b = _vnd(mt.group(2)), _vnd(mt.group(3))
                add(campaign=camp, type="tcpa", direction="up" if mt.group(1) == "tăng" else "down", old=a, new=b)
                continue
            ms = RE_STATUS.match(l)
            if ms and camp and not r["Nhóm quảng cáo"] and re.search(r"chiến dịch", head, re.I) is not None:
                new = ms.group(2).lower()
                typ = "remove" if "loại bỏ" in new else ("pause" if "tạm dừng" in new else "resume")
                add(campaign=camp, type=typ, direction=typ, old=None, new=None)
                continue
            if creative is not None:
                if RE_ASSET_ADD.match(l):
                    creative["add"][_ASSET_KIND[RE_ASSET_ADD.match(l).group(1)]] += 1
                elif RE_ASSET_DEL.match(l):
                    creative["del"][_ASSET_KIND[RE_ASSET_DEL.match(l).group(1)]] += 1
                else:
                    msw = RE_ASSET_SWAP.match(l)
                    if msw and msw.group(2) != msw.group(3):
                        k = _ASSET_KIND[msw.group(1)]
                        creative["add"][k] += 1
                        creative["del"][k] += 1
        if creative:
            _flush_creative(creative, camp, add)
    return ev, renames


def _flush_creative(c, camp, add):
    if not camp:
        return
    na, nd = sum(c["add"].values()), sum(c["del"].values())
    if na + nd == 0:
        return
    direction = "new_ad" if c["new_ad"] else ("add" if nd == 0 else ("remove" if na == 0 else "swap"))
    add(campaign=camp, type="creative", direction=direction, old=nd, new=na,
        assets={"add": dict(c["add"]), "del": dict(c["del"])})


# ------------------------------------------------------------------ nguồn API (change_events / change_history)
_CREATIVE_RT = {"AD_GROUP_AD", "AD_GROUP_ASSET", "ASSET", "AD", "CAMPAIGN_ASSET", "ASSET_GROUP", "ASSET_GROUP_ASSET",
                "ASSET_SET", "CAMPAIGN_ASSET_SET", "AD_GROUP_BID_MODIFIER"}
_BID_KEYS = ("biddingstrategy", "targetroas", "selectiveoptimization", "appcampaignsetting", "maximizeconversionvalue")
_STATUS_TYPE = {"PAUSED": "pause", "ENABLED": "resume", "REMOVED": "remove"}
_ORIGIN_RANK = {"ledger": 0, "api": 1, "ui": 2}


def _num(x):
    try:
        return None if x in ("", None) else float(x)
    except (TypeError, ValueError):
        return None


def _res(s):
    try:
        v = json.loads(s) if s else {}
    except ValueError:
        return {}
    return v if isinstance(v, dict) else {}


def classify_api_change(r):
    """Một dòng change_event (khuôn google_ads_pull.build_change_row; tiền đã ra đơn vị tài khoản) → list thay đổi
    {type, direction, old, new[, assets]} cùng bộ loại với bản xuất UI. Dòng không ảnh hưởng hiệu suất → []."""
    rt = str(r.get("change_resource_type") or "").upper()
    op = str(r.get("resource_change_operation") or "").upper()
    fields = [x.strip().lower().replace("_", "") for x in re.split(r"[,\s]+", r.get("changed_fields") or "") if x.strip()]
    out = []
    if rt in ("", "CAMPAIGN"):                    # bản change_history cũ không có cột loại tài nguyên: chỉ CAMPAIGN
        if op in ("CREATE", "REMOVE"):
            t = op.lower()
            return [{"type": t, "direction": t, "old": None, "new": None}]
        ot, nt = _num(r.get("old_tcpa")), _num(r.get("new_tcpa"))
        if ot and nt and ot != nt:
            out.append({"type": "tcpa", "direction": "up" if nt > ot else "down", "old": ot, "new": nt})
        os_, ns = _res(r.get("old_resource")).get("status"), _res(r.get("new_resource")).get("status")
        t = _STATUS_TYPE.get(str(ns or "").upper())
        if ns and os_ != ns and t:
            out.append({"type": t, "direction": t, "old": None, "new": None})
        if any(any(k in f for k in _BID_KEYS) and "targetcpa" not in f for f in fields):
            out.append({"type": "campaign_other", "direction": "change", "old": None, "new": None})
    elif rt == "CAMPAIGN_BUDGET":
        ob, nb = _num(r.get("old_budget")), _num(r.get("new_budget"))
        if ob and nb and ob != nb:
            out.append({"type": "budget", "direction": "up" if nb > ob else "down", "old": ob, "new": nb})
    elif rt == "CAMPAIGN_CRITERION":
        blob = f"{r.get('old_resource') or ''}{r.get('new_resource') or ''}".lower()
        t = "geo" if "location" in blob else ("lang" if "language" in blob else None)
        d = {"CREATE": "add", "REMOVE": "remove"}.get(op)
        if t and d:
            out.append({"type": t, "direction": d, "old": None, "new": 1})
    elif rt in _CREATIVE_RT:
        d = {"CREATE": "add", "REMOVE": "remove"}.get(op, "swap")
        add, dele = (1 if d in ("add", "swap") else 0), (1 if d in ("remove", "swap") else 0)
        out.append({"type": "creative", "direction": d, "old": dele, "new": add,
                    "assets": {"add": {"asset": add} if add else {}, "del": {"asset": dele} if dele else {}}})
    elif rt == "AD_GROUP" and (op in ("CREATE", "REMOVE") or "status" in fields):
        out.append({"type": "adgroup", "direction": op.lower() or "status", "old": None, "new": None})
    return out


def load_api_events(project):
    """Sự kiện từ file API (change_events: mọi loại tài nguyên · change_history: chỉ CAMPAIGN), khử trùng giữa các lần
    kéo chồng cửa sổ. Dòng có cột `product` khác sản phẩm bị bỏ."""
    ev, seen = [], set()
    files = sorted(glob.glob(str(_dir(project) / "google_ads_change_events_*.csv"))  # agnostic-ok: thư mục đã theo sản phẩm (raw_dir code=)
                   + glob.glob(str(_dir(project) / "google_ads_change_history_*.csv")))  # agnostic-ok: như trên
    for p in files:
        m = re.search(r"google_ads_change_(?:events|history)_(\d{10})_", Path(p).name)
        if not m:
            continue
        acct = m.group(1)
        with open(p, encoding="utf-8-sig", newline="") as fh:
            for i, r in enumerate(csv.DictReader(fh), 1):
                if r.get("product") and str(r["product"]).upper() != str(project).upper():
                    continue
                ts = str(r.get("change_date_time") or "")[:19]
                if len(ts) < 10:
                    continue
                rid = r.get("change_event") or (acct, ts, r.get("campaign.name"), r.get("changed_fields"),
                                                r.get("old_resource"), r.get("new_resource"))
                if rid in seen:
                    continue
                seen.add(rid)
                for n, c in enumerate(classify_api_change(r), 1):
                    ev.append({"ts": ts, "user": r.get("user_email") or "", "account": acct,
                               "campaign": r.get("campaign.name") or "", "campaign_id": str(r.get("campaign.id") or ""),
                               "client_type": r.get("client_type", ""), "origin": "api",
                               "src": f"{Path(p).name}:{i}", "seq": f"api{i}.{n}", **c})
    return ev


def load_ledger_events(project):
    """Bước của UAC Autopilot từ bản xuất sổ đã làm sạch (nguồn T1, actor = bot). Không có autopilot → []."""
    try:
        import adapter_uac_autopilot as uap
    except ImportError:
        return []
    out = []
    for e in uap.ledger_change_events(project):
        typ, d = e["type"], e["direction"]
        if typ == "status":
            typ = d = "resume" if d == "up" else "pause"
        out.append({"ts": e["ts"], "user": "bot", "account": e["key"][0], "campaign": "", "campaign_id": e["key"][1],
                    "type": typ, "direction": d, "old": _num(e["old"]) if typ in ("budget", "tcpa") else None,
                    "new": _num(e["new"]) if typ in ("budget", "tcpa") else None, "origin": "ledger", "bot": True,
                    "src": e["src"], "seq": e["action_id"], "action_id": e["action_id"]})
    return out


def _dup(a, b, cfg):
    if a.get("key") != b.get("key") or a["type"] != b["type"] or a["direction"] != b["direction"]:
        return False
    if abs((_date(a["ts"]) - _date(b["ts"])).days) > cfg["dedup_days"]:
        return False
    if a["type"] in ("budget", "tcpa"):
        x, y = _num(a.get("new")), _num(b.get("new"))
        return x is not None and y is not None and abs(x - y) <= cfg["dedup_rel_tol"] * max(abs(x), abs(y), 1e-9)
    return True


def dedup_events(events, cfg=CONFIG):
    """Khử trùng giữa các NGUỒN (sổ bot > API > UI): một thay đổi xuất hiện ở nguồn tin cậy hơn thì bản ở nguồn kém
    hơn bị bỏ. Trong cùng một nguồn không gộp (mỗi dòng là một thay đổi thật). Trả (giữ, số bị bỏ theo nguồn)."""
    kept, by_key, dropped = [], defaultdict(list), defaultdict(int)
    for e in sorted(events, key=lambda x: (_ORIGIN_RANK.get(x.get("origin", "ui"), 9), x["ts"])):
        if e.get("key") and any(_ORIGIN_RANK.get(k.get("origin", "ui"), 9) < _ORIGIN_RANK.get(e.get("origin", "ui"), 9)
                                and _dup(e, k, cfg) for k in by_key[e["key"]]):
            dropped[e.get("origin", "ui")] += 1
            continue
        kept.append(e)
        if e.get("key"):
            by_key[e["key"]].append(e)
    kept.sort(key=lambda x: x["ts"])
    return kept, dict(dropped)


def load_events(project, daily, names, cfg=CONFIG):
    """Mọi nguồn thay đổi của sản phẩm → sự kiện đã gắn campaign.id + khử trùng. Trả (events, renames, thống kê)."""
    ui_rows = load_change_rows(project)
    ui, renames = parse_events(ui_rows)
    for e in ui:
        e["origin"] = "ui"
    api, led = load_api_events(project), load_ledger_events(project)
    events, st = _build_index(ui + api + led, renames, daily, names)
    events, dropped = dedup_events(events, cfg)
    st.update({"events_ui": len(ui), "events_api": len(api), "events_ledger": len(led),
               "events_dup_dropped": dropped})
    return events, renames, st


# ------------------------------------------------------------------ đo cửa sổ
def _sum(series, d0, d1):
    cost = conv = clk = imp = 0.0
    days = 0
    d = d0
    while d <= d1:
        v = series.get(d.isoformat())
        if v:
            cost += v[0]; conv += v[1]; clk += v[2]; imp += v[3]
            if v[0] > 0 or v[3] > 0:
                days += 1
        d += datetime.timedelta(days=1)
    return {"cost": cost, "conv": conv, "clicks": clk, "impr": imp, "days": days}


def _ratio(a, b):
    return (a / b - 1.0) if b else None


def _windows(d0, d1, lag, w):
    """TRƯỚC = w ngày liền trước ngày đầu đợt (d0); SAU = w ngày bắt đầu sau ngày cuối đợt (d1) + lag chừa học."""
    pre = (d0 - datetime.timedelta(days=w), d0 - datetime.timedelta(days=1))
    post = (d1 + datetime.timedelta(days=1 + lag), d1 + datetime.timedelta(days=lag + w))
    return pre, post


def evaluate(series, d0, d1, lag, cfg=CONFIG):
    """Số TRƯỚC/SAU của một campaign quanh một đợt thay đổi [d0..d1]. Trả dict (không gồm đối chứng)."""
    w = cfg["window_days"]
    (p0, p1), (a0, a1) = _windows(d0, d1, lag, w)
    pre, post = _sum(series, p0, p1), _sum(series, a0, a1)
    out = {"pre_days": pre["days"], "post_days": post["days"], "pre_cost": round(pre["cost"]), "post_cost": round(post["cost"]),
           "pre_conv": round(pre["conv"], 1), "post_conv": round(post["conv"], 1),
           "cpa_pre": round(pre["cost"] / pre["conv"]) if pre["conv"] else None,
           "cpa_post": round(post["cost"] / post["conv"]) if post["conv"] else None}
    cpa_d = None
    if out["cpa_pre"] and out["cpa_post"]:
        cpa_d = out["cpa_post"] / out["cpa_pre"] - 1.0
    out["cpa_delta"] = round(cpa_d, 4) if cpa_d is not None else None
    cd = _ratio(post["conv"] / w, pre["conv"] / w)
    sd = _ratio(post["cost"] / w, pre["cost"] / w)
    out["conv_pd_delta"] = round(cd, 4) if cd is not None else None
    out["spend_pd_delta"] = round(sd, 4) if sd is not None else None
    out["_pre"], out["_post"] = pre, post
    return out


def _control(daily, ctrl_keys, d0, d1, lag, cfg=CONFIG):
    w = cfg["window_days"]
    (p0, p1), (a0, a1) = _windows(d0, d1, lag, w)
    cost0 = conv0 = cost1 = conv1 = 0.0
    used = 0
    for k in ctrl_keys:
        s = daily[k]
        a, b = _sum(s, p0, p1), _sum(s, a0, a1)
        if a["days"] and b["days"]:
            used += 1
            cost0 += a["cost"]; conv0 += a["conv"]; cost1 += b["cost"]; conv1 += b["conv"]
    if used < cfg["ctrl_min_campaigns"] or conv0 < cfg["ctrl_min_conv"] or conv1 < cfg["ctrl_min_conv"]:
        return None
    return {"n": used, "cpa_delta": (cost1 / conv1) / (cost0 / conv0) - 1.0,
            "conv_pd_delta": conv1 / conv0 - 1.0}


def pick_control(daily, cal, mkt_of, key, d0, d1, lag, cfg=CONFIG):
    """Đối chứng cho campaign `key` quanh đợt [d0..d1]: campaign KHÁC cùng sản phẩm, KHÔNG có thay đổi làm đổi chi tiêu/phạm vi
    trong khung. Ưu tiên cùng thị trường; thiếu mẫu thì lùi về cả sản phẩm (ghi `ctrl_scope`)."""
    w = cfg["window_days"]
    lo, hi = d0 - datetime.timedelta(days=w), d1 + datetime.timedelta(days=lag + w)
    free = [k for k in daily if k != key and not any(lo <= _date(x["ts"]) <= hi and x["type"] in MATERIAL
                                                      for x in cal.get(k, []))]
    for scope, ks in (("market", [k for k in free if mkt_of.get(k) == mkt_of.get(key)]), ("product", free)):
        c = _control(daily, ks, d0, d1, lag, cfg)
        if c:
            c["scope"] = scope
            return c
    return None


def _market(name):
    return (name.split("_")[0] or "??").strip() if "_" in name else "??"


def _platform(name):
    low = name.lower()
    if re.search(r"(^|_)(ios)(_|$)|ios", low):
        return "iOS"
    if re.search(r"(^|_)(and|android)(_|$)", low):
        return "Android"
    return ""


def _build_index(events, renames, daily, names):
    """Gắn sự kiện vào campaign.id. Trả (events_có_id, thống kê)."""
    parent = {}

    def find(k):
        parent.setdefault(k, k)
        while parent[k] != k:
            parent[k] = parent[parent[k]]
            k = parent[k]
        return k
    for acct, a, b in renames:
        if a and b:
            ra, rb = find((acct, a)), find((acct, b))
            if ra != rb:
                parent[ra] = rb
    by_name = defaultdict(set)
    for k, n in names.items():
        by_name[(k[0], n)].add(k)
    comp_members = defaultdict(set)
    for k in list(parent):
        comp_members[find(k)].add(k[1])
    n_miss = n_amb = 0
    out = []
    for e in events:
        acct = e["account"]
        cid = e.get("campaign_id")
        if cid:                                    # nguồn API / sổ bot có campaign.id → gắn thẳng, không qua tên
            ks = [(acct, cid)] if (acct, cid) in names else [k for k in names if k[1] == cid]
            if len(ks) == 1:
                out.append({**e, "key": ks[0], "campaign": e.get("campaign") or names[ks[0]]})
                continue
            if not e.get("campaign"):
                n_miss += 1
                out.append({**e, "key": None, "status": "NO_DATA"})
                continue
        cands = set(by_name.get((acct, e["campaign"]), ()))
        if not cands:
            for alias in comp_members.get(find((acct, e["campaign"])), ()):
                cands |= by_name.get((acct, alias), set())
        if not cands:
            # tên có thể nằm ở tài khoản khác của cùng sản phẩm
            cands = {k for (a, n), ks in by_name.items() if n == e["campaign"] for k in ks}
        if len(cands) == 1:
            e = {**e, "key": next(iter(cands))}
            out.append(e)
        elif not cands:
            n_miss += 1
            out.append({**e, "key": None, "status": "NO_DATA"})
        else:
            n_amb += 1
            out.append({**e, "key": None, "status": "AMBIGUOUS"})
    return out, {"events_no_daily": n_miss, "events_ambiguous": n_amb}


MATERIAL = {"budget", "tcpa", "pause", "resume", "remove", "create", "geo", "lang"}   # đổi chi tiêu/phạm vi → nhiễu thật
GAP_DAYS = {"budget": 5, "tcpa": 5, "geo": 5, "lang": 5, "creative": 7}


def _episodes(events):
    """Gộp các bước LIỀN NHAU cùng campaign + cùng loại + cùng hướng thành MỘT đợt (vd tăng ngân sách 3 nấc trong 5 ngày =
    một can thiệp). Đợt tính từ bước đầu (ngày d0) tới bước cuối (d1); old = giá trị trước bước đầu, new = sau bước cuối."""
    by = defaultdict(list)
    for e in events:
        if e["key"] and e["type"] in SCORED:
            by[(e["key"], e["type"])].append(e)
    eps = []
    for (key, typ), es in by.items():
        es.sort(key=lambda x: x["ts"])
        cur = None
        for e in es:
            d = _date(e["ts"])
            same = cur and (d - cur["d1"]).days <= GAP_DAYS[typ] and (
                typ == "creative" or e["direction"] == cur["direction"])
            if same:
                cur["steps"].append(e)
                cur["d1"] = d
                if typ != "creative":
                    cur["new"] = e["new"]
            else:
                cur = {"key": key, "type": typ, "direction": e["direction"], "d0": d, "d1": d, "steps": [e],
                       "old": e["old"], "new": e["new"]}
                eps.append(cur)
    for ep in eps:
        es = ep["steps"]
        if ep["type"] == "creative":
            add, dele = defaultdict(int), defaultdict(int)
            dirs = {x["direction"] for x in es}
            for x in es:
                for k, v in (x.get("assets") or {}).get("add", {}).items():
                    add[k] += v
                for k, v in (x.get("assets") or {}).get("del", {}).items():
                    dele[k] += v
            ep["direction"] = "new_ad" if "new_ad" in dirs else ("add" if dirs == {"add"} else ("remove" if dirs == {"remove"} else "swap"))
            ep["assets"] = {"add": dict(add), "del": dict(dele)}
            ep["old"], ep["new"] = sum(dele.values()), sum(add.values())
        ep["first"] = es[0]
    return eps


def _unit_base(account, campaign, cid, typ, direction, ts, user, old, new, src, assets, n_steps, status=None):
    u = {"source": SOURCE, "account": account, "campaign": campaign, "campaign_id": cid, "market": _market(campaign),
         "platform": _platform(campaign), "change_type": typ, "direction": direction, "ts": ts, "date": ts[:10],
         "date_end": ts[:10], "user": user, "old_value": old, "new_value": new, "n_steps": n_steps,
         "ratio": round(new / old, 4) if typ in ("budget", "tcpa") and old and new else None,
         "src": src, "assets": assets}
    if status:
        u["status"] = status
    return u


def collect(project, start, end, cfg=None):
    cfg = cfg or CONFIG
    daily, names = load_daily(project, only_product=project)
    if not daily:
        sys.exit(f"Không có google_ads_campaign_daily_*.csv cho {project} — chưa có số thật theo ngày để đo trước/sau.")
    events, renames, st = load_events(project, daily, names, cfg)
    if not events:
        sys.exit(f"Không có lịch sử thay đổi nào cho {project} (google_ads_ui_change_history_* · google_ads_change_events_* "
                 "· google_ads_change_history_* · bản xuất sổ autopilot) — chạy scripts/gads_change_history_ingest.py "
                 "hoặc kéo preset change_events trước (hoặc sản phẩm không có dữ liệu).")
    events = [e for e in events if start <= e["ts"][:10] <= end]
    data_end_d = datetime.date.fromisoformat(max(max(s) for s in daily.values()))

    cal = defaultdict(list)                       # lịch MỌI sự kiện theo campaign (để bắt nhiễu chồng)
    for e in events:
        if e["key"]:
            cal[e["key"]].append(e)
    mkt_of = {k: _market(n) for k, n in names.items()}
    w = cfg["window_days"]
    out, pending, nocamp = [], 0, 0

    # bước của bot: luôn có trong lịch (nhiễu chồng), chỉ thành unit khi bật include_bot_units
    unit_events = [e for e in events if cfg.get("include_bot_units") or not e.get("bot")]
    # sự kiện chấm được nhưng không gắn được campaign.id → ghi nhận, không đo
    for e in unit_events:
        if not e["key"] and e["type"] in SCORED:
            nocamp += 1
            out.append(_unit_base(e["account"], e["campaign"], "", e["type"], e["direction"], e["ts"], e["user"],
                                  e["old"], e["new"], e["src"], e.get("assets"), 1, status=e["status"]))

    for ep in _episodes(unit_events):
        typ, key, d0, d1 = ep["type"], ep["key"], ep["d0"], ep["d1"]
        lag = cfg["lag_days"][typ]
        f = ep["first"]
        u = _unit_base(f["account"], f["campaign"], key[1], typ, ep["direction"], f["ts"], f["user"], ep["old"], ep["new"],
                       f["src"], ep.get("assets"), len(ep["steps"]))
        u["date_end"] = d1.isoformat()
        if d1 + datetime.timedelta(days=lag + w) > data_end_d:
            pending += 1
            continue
        m = evaluate(daily[key], d0, d1, lag, cfg)
        pre, post = m.pop("_pre"), m.pop("_post")
        u.update(m)
        lo, hi = d0 - datetime.timedelta(days=w), d1 + datetime.timedelta(days=lag + w)
        mine = {id(x) for x in ep["steps"]}
        near = [x for x in cal[key] if id(x) not in mine and lo <= _date(x["ts"]) <= hi]
        # Đợt creative bị nhiễu bởi BẤT KỲ thay đổi nào khác; đợt ngân sách/CPA/phạm vi chỉ bị nhiễu bởi thay đổi
        # làm đổi chi tiêu/phạm vi — creative xung quanh chỉ ghi nhận (`minor_noise`), vì creative đổi liên tục.
        conf = near if typ == "creative" else [x for x in near if x["type"] in MATERIAL]
        minor = [x for x in near if x["type"] == "creative"] if typ != "creative" else []
        u["confounders"] = ";".join(sorted({f"{x['type']}_{x['direction']}@{x['ts'][:10]}" for x in conf}))[:300]
        u["minor_noise"] = len(minor)
        if conf:
            u["status"] = "CONFOUNDED"
        elif (pre["days"] / w < cfg["min_cov"] or post["days"] / w < cfg["min_cov"]
              or pre["conv"] < cfg["min_conv"] or post["conv"] < cfg["min_conv"]):
            u["status"] = "INSUFFICIENT"
        else:
            u["status"] = "OK"
        if u["status"] == "OK":
            c = pick_control(daily, cal, mkt_of, key, d0, d1, lag, cfg)
            if c:
                u["ctrl_n"], u["ctrl_scope"] = c["n"], c["scope"]
                u["ctrl_cpa_delta"], u["ctrl_conv_pd_delta"] = round(c["cpa_delta"], 4), round(c["conv_pd_delta"], 4)
                if u.get("cpa_delta") is not None:
                    u["net_cpa_delta"] = round((1 + u["cpa_delta"]) / (1 + c["cpa_delta"]) - 1, 4)
                if u.get("conv_pd_delta") is not None and (1 + c["conv_pd_delta"]) > 0:
                    u["net_conv_pd_delta"] = round((1 + u["conv_pd_delta"]) / (1 + c["conv_pd_delta"]) - 1, 4)
        out.append(u)

    noise = noise_floor(project, start, cfg)
    for u in out:
        u["noise_cpa"], u["noise_vol"] = noise["cpa_p80"], noise["vol_p80"]
    by_type = defaultdict(int)
    for e in events:
        by_type[e["type"]] += 1
    LAST_STATS.clear()
    LAST_STATS.update({"project": project, "data_end": data_end_d.isoformat(), "events_parsed": len(events),
                       "events_by_type": dict(by_type), "episodes_pending_post_window": pending,
                       "scored_events_without_campaign_data": nocamp, "units": len(out), "daily_campaigns": len(daily),
                       "noise_floor": noise, **st})
    return out


# ------------------------------------------------------------------ placebo (soi verifier)
def placebo_units(project, start="2025-01-01", end=None, cfg=None):
    """Ngày GIẢ không có thay đổi nào quanh đó → đo CÙNG phương pháp. Cho biết 'nhiễu nền' của verifier:
    nếu bậc WIN/CUT xuất hiện trên ngày giả với tỉ lệ ngang ngày thật thì verifier chưa tách được tín hiệu khỏi nhiễu."""
    cfg = cfg or CONFIG
    daily, names = load_daily(project, only_product=project)
    events, _renames, _st = load_events(project, daily, names, cfg)
    cal = defaultdict(list)
    for e in events:
        if e["key"]:
            cal[e["key"]].append(e)
    data_end = datetime.date.fromisoformat(max(max(s) for s in daily.values()))
    mkt_of = {k: _market(n) for k, n in names.items()}
    w = cfg["window_days"]
    lag = cfg["lag_days"]["placebo"]
    span = datetime.timedelta(days=w + max(cfg["lag_days"].values()) + 1)
    out = []
    for k in sorted(daily):
        s = daily[k]
        ds = sorted(s)
        if len(ds) < 3 * w:
            continue
        d = datetime.date.fromisoformat(ds[0]) + datetime.timedelta(days=w)
        last = datetime.date.fromisoformat(ds[-1])
        while d + datetime.timedelta(days=lag + w) <= min(last, data_end):
            if not any(abs((_date(x["ts"]) - d).days) <= span.days for x in cal.get(k, []) if x["type"] in MATERIAL):
                m = evaluate(s, d, d, lag, cfg)
                pre, post = m.pop("_pre"), m.pop("_post")
                st = "OK" if not (pre["days"] / w < cfg["min_cov"] or post["days"] / w < cfg["min_cov"]
                                  or pre["conv"] < cfg["min_conv"] or post["conv"] < cfg["min_conv"]) else "INSUFFICIENT"
                u = {"source": "placebo", "account": k[0], "campaign": names[k], "campaign_id": k[1], "market": mkt_of[k],
                     "platform": "", "change_type": "placebo", "direction": "none", "ts": d.isoformat() + " 12:00:00",
                     "date": d.isoformat(), "status": st, **m}
                if st == "OK":
                    c = pick_control(daily, cal, mkt_of, k, d, d, lag, cfg)
                    if c and u.get("cpa_delta") is not None:
                        u["ctrl_n"], u["ctrl_scope"], u["ctrl_cpa_delta"] = c["n"], c["scope"], round(c["cpa_delta"], 4)
                        u["net_cpa_delta"] = round((1 + u["cpa_delta"]) / (1 + c["cpa_delta"]) - 1, 4)
                        if u.get("conv_pd_delta") is not None and (1 + c["conv_pd_delta"]) > 0:
                            u["net_conv_pd_delta"] = round((1 + u["conv_pd_delta"]) / (1 + c["conv_pd_delta"]) - 1, 4)
                out.append(u)
            d += datetime.timedelta(days=cfg["placebo_step_days"])
            if len(out) >= cfg["placebo_cap"]:
                return out
    return out


def noise_floor(project, start="2025-01-01", cfg=None):
    """Phân vị 80 của |Δ ròng| trên NGÀY GIẢ = mức dao động do nhiễu thuần. Verifier lấy max(sàn cứng, mức này) làm ngưỡng
    'khác biệt thật' → mỗi sản phẩm tự co theo độ ồn của chính dữ liệu nó. Dưới 30 ngày giả có đối chứng thì không đủ tin → None."""
    ph = [u for u in placebo_units(project, start, None, cfg or CONFIG)
          if u.get("net_cpa_delta") is not None and u.get("net_conv_pd_delta") is not None]
    if len(ph) < 30:
        return {"n": len(ph), "cpa_p80": None, "vol_p80": None}

    def p80(v):
        v = sorted(abs(x) for x in v)
        return round(v[int(0.8 * (len(v) - 1))], 4)
    return {"n": len(ph), "cpa_p80": p80([u["net_cpa_delta"] for u in ph]), "vol_p80": p80([u["net_conv_pd_delta"] for u in ph])}


# ------------------------------------------------------------------ MEASURE
def measure_config(window=None, lag=None, base=None):
    """CONFIG cho một lượt measure: `window` → window_days, `lag` → lag_days của MỌI loại (kể cả placebo)."""
    cfg = json.loads(json.dumps(base or CONFIG))
    if window:
        cfg["window_days"] = int(window)
    if lag is not None:
        cfg["lag_days"] = {k: int(lag) for k in cfg["lag_days"]}
    return cfg


def measure(project, applied, window=14, lag=7, market=None):
    """Ground truth sau khi áp: liệt kê các thay đổi từ ngày `applied` trở đi mà cửa sổ SAU đã có số, kèm kết quả.
    `window`/`lag` CÓ HIỆU LỰC (trước đây bị bỏ qua): cửa sổ TRƯỚC/SAU = window ngày, chừa lag ngày học. Trả list unit."""
    cfg = measure_config(window, lag)
    raw = collect(project, applied, datetime.date.today().isoformat(), cfg)
    scoped = [u for u in raw if (not market or u.get("market") == market)]
    print(f"MEASURE {project}{('·' + market) if market else ''} | thay đổi từ {applied} | cửa sổ {cfg['window_days']} ngày, "
          f"chừa {lag} ngày | số tới {LAST_STATS.get('data_end')} "
          f"(còn chờ cửa sổ SAU: {LAST_STATS.get('episodes_pending_post_window')})")
    if not scoped:
        print("  Chưa có thay đổi nào đủ cửa sổ SAU để đo — chờ thêm số.")
        return scoped
    for u in sorted(scoped, key=lambda x: x["ts"]):
        net = u.get("net_cpa_delta")
        raw_d = u.get("cpa_delta")
        print(f"  {u['date']} {u['campaign'][:42]:42} {u['change_type']}_{u['direction']:7} "
              f"{u.get('status',''):12} CPA {('%+.0f%%' % (raw_d*100)) if raw_d is not None else 'n/a':>6} "
              f"(ròng {('%+.0f%%' % (net*100)) if net is not None else 'n/a'})")
    print("  ⚠️ Tương quan có hướng, không phải nhân quả: chỉnh thường xảy ra SAU khi CPA xấu đi → có hồi quy về trung bình.")
    return scoped


# ------------------------------------------------------------------ tự kiểm (không chạm đĩa dữ liệu)
def _selftest():
    """Bóc sự kiện từ chữ tiếng Việt thật + đo cửa sổ trên chuỗi số giả. Exit 0 = đạt."""
    def row(ts, camp, grp, text):
        return {"event_ts": ts, "Người dùng": "u@x", "Chiến dịch": camp, "Nhóm quảng cáo": grp, "Thay đổi": text,
                "gads_account": "1", "src_file": "1", "src_row": "1"}
    rows = [
        row("2026-01-10 10:00:00", "", "", "Đã tăng 1 số tiền ngân sách\n  VN_X_a: Đã thay đổi Số tiền ngân sách từ 500.000 ₫ thành 600.000 ₫"),
        row("2026-01-11 10:00:00", "VN_X_a", "", "Chiến dịch đã thay đổi\n  CPA Mục tiêu đã giảm từ 3.000 ₫ còn 2.500 ₫"),
        row("2026-01-12 10:00:00", "VN_X_a", "", "1 chiến dịch tạm dừng\n  Trạng thái đã thay đổi từ hoạt động thành tạm dừng"),
        row("2026-01-13 10:00:00", "VN_X_a", "G1", "1 nhóm quảng cáo tạm dừng\n  Trạng thái đã thay đổi từ hoạt động thành tạm dừng"),
        row("2026-01-14 10:00:00", "VN_X_a", "G1", 'Đã thay đổi 1 quảng cáo ứng dụng toàn cầu\n  Tiêu đề hiện là "A (Asset ID: 1)"\n'
                                                   '  Tiêu đề đã là "B (Asset ID: 2)"\n  Hình ảnh nâng cao của hệ thống đã là "9"'),
        row("2026-01-15 10:00:00", "VN_X_a", "", "Đã thêm 2 quốc gia\n  Việt Nam\n  Nhật Bản"),
        row("2026-01-16 10:00:00", "VN_X_a", "", "Đã thêm 1 quốc gia phủ định\n  Mỹ"),
    ]
    ev, _ = parse_events(rows)
    got = [(e["type"], e["direction"]) for e in ev]
    want = [("budget", "up"), ("tcpa", "down"), ("pause", "pause"), ("creative", "swap"), ("geo", "add")]
    assert got == want, f"bóc sự kiện sai: {got}"
    assert ev[0]["old"] == 500000 and ev[0]["new"] == 600000 and ev[0]["campaign"] == "VN_X_a"
    assert not any(e["type"] == "creative" and e["assets"]["add"].get("image") for e in ev), "ảnh hệ thống phải bị bỏ"
    # cửa sổ: ngày thay đổi 2026-01-20, lag 1: TRƯỚC 01-06..01-19, SAU 01-22..02-04
    d0 = datetime.date(2026, 1, 20)
    series = {}
    for i in range(-14, 21):
        d = d0 + datetime.timedelta(days=i)
        series[d.isoformat()] = [1000.0, 10.0, 50.0, 1000.0] if i < 0 else [1000.0, 20.0, 50.0, 1000.0]
    m = evaluate(series, d0, d0, 1)
    assert m["cpa_pre"] == 100 and m["cpa_post"] == 50 and abs(m["cpa_delta"] + 0.5) < 1e-9, m
    assert abs(m["conv_pd_delta"] - 1.0) < 1e-9 and m["_pre"]["days"] == 14 and m["_post"]["days"] == 14, m
    # đợt: 3 nấc ngân sách cùng hướng cách ≤5 ngày = 1 đợt; ngược hướng = đợt riêng
    mk = lambda d, dr, o, n: {"key": ("1", "1"), "type": "budget", "direction": dr, "ts": f"2026-01-{d:02d} 10:00:00", "old": o, "new": n}
    eps = _episodes([mk(1, "up", 100, 120), mk(3, "up", 120, 150), mk(5, "up", 150, 200), mk(7, "down", 200, 100)])
    assert len(eps) == 2 and eps[0]["old"] == 100 and eps[0]["new"] == 200 and len(eps[0]["steps"]) == 3, eps
    print("[adapter_google_ads_changes] selftest OK")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        _selftest()
    else:
        sys.exit("Chạy qua scripts/loops/loop.py (CLI 1 cửa). Tự kiểm: python scripts/loops/adapter_google_ads_changes.py --selftest")
