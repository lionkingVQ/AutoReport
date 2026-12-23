#!/usr/bin/env python3
"""Loop Framework — ADAPTER 'asa_changes' (file-based, read-only). PRODUCT-AGNOSTIC.

COLLECT: đọc NHẬT KÝ THAY ĐỔI Apple Search Ads của MỘT sản phẩm (họ file `asa_change_history_*` do
`scripts/asa_change_history_pull.py` ghi, đã tách theo sản phẩm) + SỐ THẬT theo ngày của từng ad group (họ
`asa_adgroup_daily_usd_<MÃ>_*` do `scripts/asa_pull.py` ghi). Mỗi thay đổi cấu hình có thể làm đổi hiệu suất thành MỘT
unit; đo cửa sổ TRƯỚC vs SAU (CPI = chi tiêu / lượt cài, USD; lượng = lượt cài/ngày).

Loại thay đổi được CHẤM (nhóm các bước liền nhau thành một ĐỢT):
  bid      — bid từ khoá đổi (đo ở cấp AD GROUP; mỗi bước = một từ khoá)
  defbid   — bid mặc định của ad group đổi
  cpagoal  — CPA goal của ad group đổi
  budget   — ngân sách ngày của campaign đổi (đo ở cấp CAMPAIGN = cộng các ad group)
  kwadd    — thêm từ khoá vào ad group (không tính đợt dựng nhóm mới)
  negadd   — thêm từ khoá phủ định (không tính đợt dựng nhóm mới)
Loại thay đổi chỉ làm NHIỄU (chồng khung thì unit khác thành CONFOUNDED): dừng/bật campaign-ad group-từ khoá, tạo/xoá,
đổi chiến lược giá thầu, đổi nhắm mục tiêu, xoá từ khoá/từ khoá phủ định, dựng nhóm mới.

KHÔNG gọi API, KHÔNG đọc dữ liệu sản phẩm khác (mọi đường dẫn qua `product.raw_dir(code=<sản phẩm>)`).

Phương pháp đo (đổi = verifier phiên bản mới, phải duyệt lại — xem verifier_delta.py). Cùng khung với adapter Google Ads:
  TRƯỚC = `window` ngày liền trước đợt · SAU = `window` ngày bắt đầu sau `lag` ngày chừa học; ngày đổi bị loại khỏi cả hai.
  ĐỐI CHỨNG = ad group (hoặc campaign) KHÁC cùng sản phẩm, không có thay đổi chi tiêu/phạm vi nào trong khung — ưu tiên cùng
  thị trường + cùng loại campaign, rồi cùng thị trường, rồi cả sản phẩm (`ctrl_scope`).
  NHIỄU CHỒNG: còn thay đổi khác trong khung [TRƯỚC..SAU] của cùng ad group/campaign → CONFOUNDED, không chấm bậc.
Lưu ý múi giờ: sự kiện ghi theo UTC, số theo ngày của org Apple Ads; lệch tối đa một ngày ở biên, bị loại khỏi cả hai cửa sổ.
"""
import csv
import datetime
import glob
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_SCRIPTS))
from product import raw_dir  # noqa: E402

csv.field_size_limit(10 ** 9)
SOURCE = "asa_change_history"

CONFIG = {
    "window_days": 14,
    "lag_days": {"bid": 1, "defbid": 1, "cpagoal": 3, "budget": 1, "kwadd": 2, "negadd": 2, "placebo": 1},
    "min_conv": 10,              # mỗi cửa sổ cần ≥ ngần này lượt cài mới tính CPI
    "min_cov": 0.6,              # tỉ lệ ngày có số trong cửa sổ
    "ctrl_min_conv": 20,         # đối chứng cần ≥ ngần này lượt cài mỗi cửa sổ (cộng các đối chứng)
    "ctrl_min_series": 2,        # đối chứng 1 ad group/campaign quá mỏng → coi như không có
    "setup_days": 3,             # từ khoá/phủ định thêm trong ngần này ngày sau khi tạo nhóm = dựng nhóm, không phải một tác động
    "placebo_step_days": 7,
    "placebo_cap": 600,
}
GAP_DAYS = {"bid": 5, "defbid": 5, "cpagoal": 5, "budget": 5, "kwadd": 3, "negadd": 3}
SCORED = set(GAP_DAYS)
MINOR = {"creative"}                       # đổi ad/creative: ghi nhận (`minor_noise`), không coi là nhiễu thật
LAST_STATS = {}


def _date(s):
    return datetime.date.fromisoformat(str(s)[:10])


def _fl(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


# ------------------------------------------------------------------ đọc dữ liệu thô
def _change_dir(project):
    return raw_dir("UA", "Paid Ads", "ASA", code=project)


def _cleaned_dir(project):
    return raw_dir("UA", "Paid Ads", "Cleaned", code=project)


def load_change_rows(project):
    rows = []
    for p in sorted(glob.glob(str(_change_dir(project) / "asa_change_history_*.csv"))):  # agnostic-ok: thư mục đã theo sản phẩm (raw_dir code=)
        with open(p, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                r["_src"] = Path(p).name
                rows.append(r)
    return rows


def load_daily(project):
    """series[(campaignId, adGroupId)] = {ngày: [chi tiêu USD, lượt cài, lượt bấm, hiển thị]} + meta từng ad group
    + camp_series[campaignId] = tổng các ad group. Nhiều lần kéo chồng ngày → bản kéo CÓ NGÀY CUỐI MUỘN HƠN thắng."""
    files = []
    for p in glob.glob(str(_cleaned_dir(project) / f"asa_adgroup_daily_usd_{project}_*.csv")):  # agnostic-ok: thư mục đã theo sản phẩm (raw_dir code=)
        m = re.search(r"(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})\.csv$", Path(p).name)
        if m:
            files.append((m.group(2), m.group(1), p))
    files.sort()
    series, meta = defaultdict(dict), {}
    for _end, _start, p in files:
        with open(p, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                try:
                    key = (str(r["campaignId"]), str(r["adGroupId"]))
                    series[key][r["date"]] = [float(r["spend"] or 0), float(r["installs"] or 0),
                                              float(r["taps"] or 0), float(r["impressions"] or 0)]
                    meta[key] = {"campaign": r.get("campaignName", ""), "ad_group": r.get("adGroupName", ""),
                                 "market": (r.get("market") or "").strip(), "kind": (r.get("loai_campaign") or "").strip()}
                except (KeyError, ValueError):
                    continue
    camp_series, camp_meta = defaultdict(lambda: defaultdict(lambda: [0.0, 0.0, 0.0, 0.0])), {}
    for (cid, _ag), s in series.items():
        for d, v in s.items():
            acc = camp_series[cid][d]
            for i in range(4):
                acc[i] += v[i]
        camp_meta.setdefault(cid, meta[(cid, _ag)])
    return series, meta, {c: dict(s) for c, s in camp_series.items()}, camp_meta


# ------------------------------------------------------------------ bóc sự kiện từ dòng nhật ký
def parse_events(rows):
    """Mỗi dòng nhật ký (một trường đổi của một đối tượng) → 0..1 sự kiện chuẩn hoá.
    Sự kiện: ts, date, account, user, camp, ag ('' nếu cấp campaign), type, direction, old, new, src."""
    ev = []
    created = {}                                   # (camp, ag|'') -> ngày tạo (để nhận ra 'dựng nhóm mới')
    for r in rows:
        if r["event_type"] == "CREATE" and r["entity_type"] in ("Campaign", "AdGroup"):
            camp = r["campaign_id"]
            ag = r["entity_id"] if r["entity_type"] == "AdGroup" else ""
            created[(camp, ag)] = min(created.get((camp, ag), "9999"), r["event_date"])
    for i, r in enumerate(rows):
        et, evt, fld = r["entity_type"], r["event_type"], r["field"]
        camp, ag = r["campaign_id"], r["ad_group_id"]
        ts = (r["event_ts_utc"] or "")[:19].replace("T", " ")
        if not ts or not camp:
            continue
        base = {"ts": ts, "date": ts[:10], "account": r["ad_account_id"], "user": r["modified_by"],
                "camp": camp, "ag": ag, "src": f"{r.get('_src', '')}:{i + 2}", "old": None, "new": None}

        def add(**kw):
            ev.append({**base, **kw})
        o, n = _fl(r["old_value"]), _fl(r["new_value"])
        if evt == "UPDATE":
            if et == "Keyword" and fld == "bid.amount" and o and n and o != n and ag:
                add(type="bid", direction="up" if n > o else "down", old=o, new=n)
            elif et == "AdGroup" and fld == "cpaGoal.amount" and o and n and o != n:
                add(type="cpagoal", direction="up" if n > o else "down", old=o, new=n, ag=r["entity_id"])
            elif et == "AdGroup" and fld == "bidStrategy.bidAmount" and o and n and o != n:
                add(type="defbid", direction="up" if n > o else "down", old=o, new=n, ag=r["entity_id"])
            elif et == "Campaign" and fld == "dailyBudget.value.amount" and o and n and o != n:
                add(type="budget", direction="up" if n > o else "down", old=o, new=n, ag="")
            elif fld == "status" and et in ("Campaign", "AdGroup", "Keyword"):
                typ = "pause" if "PAUSE" in r["new_value"].upper() else ("resume" if "ENABLE" in r["new_value"].upper() else "")
                if typ:
                    add(type=("kwstatus" if et == "Keyword" else typ), direction=typ,
                        ag=("" if et == "Campaign" else ag or r["entity_id"]))
            elif fld in ("campaign_bidStrategyType", "bidStrategy.bidStrategyType", "bidStrategy.type", "bidStrategy.bidStrategyGoal",
                         "bidStrategy.goal") and et in ("Campaign", "AdGroup"):
                # Chỉ là ĐỔI CHIẾN LƯỢC thật khi cả giá trị cũ lẫn mới đều có (vd MAX_CONVERSIONS→MANUAL_CPT). Apple còn ghi '' ↔ giá trị
                # kèm theo mọi lần sửa cpaGoal/tạo nhóm (đo: 126/126 dòng `campaign_bidStrategyType` là ''→MANUAL_CPT) — dấu vết
                # chuyển trường dữ liệu cũ sang mới, KHÔNG phải quyết định của người chỉnh.
                if r["old_value"] and r["new_value"] and r["old_value"] != r["new_value"]:
                    add(type="strategy", direction="change", ag=("" if et == "Campaign" else r["entity_id"]))
            elif fld.startswith("targeting.") and et in ("Campaign", "AdGroup"):
                add(type="targeting", direction="change", ag=("" if et == "Campaign" else r["entity_id"]))
            elif et == "Ad" and fld in ("status",):
                add(type="creative", direction="change")
        elif evt == "CREATE":
            if et == "Keyword" and ag:
                add(type="kwadd", direction="add", old=0, new=1)
            elif et == "NegativeKeyword":
                add(type="negadd", direction="add", old=0, new=1)
            elif et in ("Campaign", "AdGroup"):
                add(type="create", direction="create", ag=(r["entity_id"] if et == "AdGroup" else ""))
            elif et == "Ad":
                add(type="creative", direction="new_ad")
        elif evt == "DELETE":
            if et in ("Campaign", "AdGroup"):
                add(type="remove", direction="remove", ag=(r["entity_id"] if et == "AdGroup" else ""))
            elif et == "Keyword":
                add(type="kwremove", direction="remove")
            elif et == "NegativeKeyword":
                add(type="negremove", direction="remove")
    # từ khoá/phủ định thêm ngay sau khi tạo nhóm/campaign = DỰNG NHÓM (không phải một tác động riêng)
    sd = CONFIG["setup_days"]
    for e in ev:
        if e["type"] in ("kwadd", "negadd"):
            for k in ((e["camp"], e["ag"]), (e["camp"], "")):
                d0 = created.get(k)
                if d0 and 0 <= (_date(e["date"]) - _date(d0)).days <= sd:
                    e["type"], e["direction"] = "setup", "setup"
                    break
    for e in ev:
        e["key"] = (e["camp"], e["ag"])
    return ev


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
    pre = (d0 - datetime.timedelta(days=w), d0 - datetime.timedelta(days=1))
    post = (d1 + datetime.timedelta(days=1 + lag), d1 + datetime.timedelta(days=lag + w))
    return pre, post


def evaluate(series, d0, d1, lag, cfg=CONFIG):
    """Số TRƯỚC/SAU quanh một đợt [d0..d1]. CPI giữ 4 chữ số thập phân (USD)."""
    w = cfg["window_days"]
    (p0, p1), (a0, a1) = _windows(d0, d1, lag, w)
    pre, post = _sum(series, p0, p1), _sum(series, a0, a1)
    out = {"pre_days": pre["days"], "post_days": post["days"], "pre_cost": round(pre["cost"], 2), "post_cost": round(post["cost"], 2),
           "pre_conv": round(pre["conv"], 1), "post_conv": round(post["conv"], 1),
           "cpa_pre": round(pre["cost"] / pre["conv"], 4) if pre["conv"] else None,
           "cpa_post": round(post["cost"] / post["conv"], 4) if post["conv"] else None}
    cpa_d = (out["cpa_post"] / out["cpa_pre"] - 1.0) if out["cpa_pre"] and out["cpa_post"] else None
    out["cpa_delta"] = round(cpa_d, 4) if cpa_d is not None else None
    cd, sd = _ratio(post["conv"] / w, pre["conv"] / w), _ratio(post["cost"] / w, pre["cost"] / w)
    out["conv_pd_delta"] = round(cd, 4) if cd is not None else None
    out["spend_pd_delta"] = round(sd, 4) if sd is not None else None
    out["_pre"], out["_post"] = pre, post
    return out


def _control(get, ctrl_keys, d0, d1, lag, cfg=CONFIG):
    w = cfg["window_days"]
    (p0, p1), (a0, a1) = _windows(d0, d1, lag, w)
    cost0 = conv0 = cost1 = conv1 = 0.0
    used = 0
    for k in ctrl_keys:
        s = get(k)
        a, b = _sum(s, p0, p1), _sum(s, a0, a1)
        if a["days"] and b["days"]:
            used += 1
            cost0 += a["cost"]; conv0 += a["conv"]; cost1 += b["cost"]; conv1 += b["conv"]
    if used < cfg["ctrl_min_series"] or conv0 < cfg["ctrl_min_conv"] or conv1 < cfg["ctrl_min_conv"] or not cost0 or not cost1:
        return None
    return {"n": used, "cpa_delta": (cost1 / conv1) / (cost0 / conv0) - 1.0, "conv_pd_delta": conv1 / conv0 - 1.0}


class Ctx:
    """Gói dữ liệu một sản phẩm: số theo ngày, lịch thay đổi, chỉ mục đối chứng."""

    def __init__(self, series, meta, camp_series, camp_meta, events):
        self.series, self.meta, self.camp_series, self.camp_meta = series, meta, camp_series, camp_meta
        self.cal = defaultdict(list)             # lịch theo (camp, ag)
        self.camp_all = defaultdict(list)        # mọi sự kiện của một campaign (mọi ad group)
        for e in events:
            self.cal[e["key"]].append(e)
            self.camp_all[e["camp"]].append(e)

    def get(self, key):
        return self.series.get(key) if key[1] else self.camp_series.get(key[0])

    def related(self, key):
        """Sự kiện có thể làm nhiễu `key`: ad group → chính nó + cấp campaign của nó; campaign → mọi thứ trong campaign."""
        if key[1]:
            return self.cal.get(key, []) + self.cal.get((key[0], ""), [])
        return self.camp_all.get(key[0], [])

    def market_kind(self, key):
        m = self.meta.get(key) if key[1] else self.camp_meta.get(key[0])
        return ((m or {}).get("market", ""), (m or {}).get("kind", ""))

    def pick_control(self, key, d0, d1, lag, cfg=CONFIG):
        w = cfg["window_days"]
        lo, hi = d0 - datetime.timedelta(days=w), d1 + datetime.timedelta(days=lag + w)
        pool = list(self.series) if key[1] else [(c, "") for c in self.camp_series]
        mk, kd = self.market_kind(key)
        free = []
        for k in pool:
            if k == key or not self.get(k):
                continue
            if any(lo <= _date(x["date"]) <= hi and x["type"] not in MINOR for x in self.related(k)):
                continue
            free.append(k)
        for scope, ks in (("market+type", [k for k in free if self.market_kind(k) == (mk, kd)]),
                          ("market", [k for k in free if self.market_kind(k)[0] == mk]),
                          ("product", free)):
            c = _control(self.get, ks, d0, d1, lag, cfg)
            if c:
                c["scope"] = scope
                return c
        return None


def _episodes(events):
    """Gộp các bước LIỀN NHAU cùng đối tượng + cùng loại + cùng hướng thành MỘT đợt."""
    by = defaultdict(list)
    for e in events:
        if e["type"] in SCORED:
            k = (e["camp"], e["ag"]) if e["type"] != "budget" else (e["camp"], "")
            by[(k, e["type"])].append(e)
    eps = []
    for (key, typ), es in by.items():
        es.sort(key=lambda x: x["ts"])
        cur = None
        for e in es:
            d = _date(e["date"])
            if cur and (d - cur["d1"]).days <= GAP_DAYS[typ] and e["direction"] == cur["direction"]:
                cur["steps"].append(e)
                cur["d1"] = d
            else:
                cur = {"key": key, "type": typ, "direction": e["direction"], "d0": d, "d1": d, "steps": [e]}
                eps.append(cur)
    for ep in eps:
        es = ep["steps"]
        if ep["type"] in ("kwadd", "negadd"):
            ep["old"], ep["new"] = 0, len(es)
        elif ep["type"] == "bid":
            ep["old"], ep["new"] = round(statistics.median(x["old"] for x in es), 4), round(statistics.median(x["new"] for x in es), 4)
        else:
            ep["old"], ep["new"] = es[0]["old"], es[-1]["new"]
        ep["first"] = es[0]
    return eps


def _unit_base(ctx, ep, status=None):
    key, typ = ep["key"], ep["type"]
    f = ep["first"]
    m = ctx.meta.get(key) if key[1] else ctx.camp_meta.get(key[0])
    m = m or {}
    name = m.get("campaign", "") + (f" › {m.get('ad_group', '')}" if key[1] and m.get("ad_group") else "")
    old, new = ep["old"], ep["new"]
    u = {"source": SOURCE, "account": f["account"], "campaign": name or f"{key[0]}/{key[1]}".strip("/"),
         "campaign_id": f"{key[0]}/{key[1]}" if key[1] else key[0], "market": m.get("market") or "??", "platform": "iOS",
         "change_type": typ, "direction": ep["direction"], "ts": f["ts"], "date": f["ts"][:10], "date_end": ep["d1"].isoformat(),
         "user": f["user"], "old_value": old, "new_value": new, "n_steps": len(ep["steps"]), "src": f["src"], "assets": None,
         "ratio": round(new / old, 4) if typ in ("bid", "defbid", "cpagoal", "budget") and old and new else None}
    if status:
        u["status"] = status
    return u


def _measure_episode(ctx, ep, data_end_d, cfg):
    """-> (unit, 'pending'|'ok'). Gắn số trước/sau, nhiễu chồng, đối chứng."""
    typ, key, d0, d1 = ep["type"], ep["key"], ep["d0"], ep["d1"]
    w, lag = cfg["window_days"], cfg["lag_days"][typ]
    series = ctx.get(key)
    if not series:
        return _unit_base(ctx, ep, status="NO_DATA"), "ok"
    if d1 + datetime.timedelta(days=lag + w) > data_end_d:
        return None, "pending"
    u = _unit_base(ctx, ep)
    m = evaluate(series, d0, d1, lag, cfg)
    pre, post = m.pop("_pre"), m.pop("_post")
    u.update(m)
    lo, hi = d0 - datetime.timedelta(days=w), d1 + datetime.timedelta(days=lag + w)
    mine = {id(x) for x in ep["steps"]}
    near = [x for x in ctx.related(key) if id(x) not in mine and lo <= _date(x["date"]) <= hi]
    conf = [x for x in near if x["type"] not in MINOR]
    minor = [x for x in near if x["type"] in MINOR]
    u["confounders"] = ";".join(sorted({f"{x['type']}_{x['direction']}@{x['date']}" for x in conf}))[:300]
    u["minor_noise"] = len(minor)
    if conf:
        u["status"] = "CONFOUNDED"
    elif (pre["days"] / w < cfg["min_cov"] or post["days"] / w < cfg["min_cov"]
          or pre["conv"] < cfg["min_conv"] or post["conv"] < cfg["min_conv"]):
        u["status"] = "INSUFFICIENT"
    else:
        u["status"] = "OK"
    if u["status"] == "OK":
        c = ctx.pick_control(key, d0, d1, lag, cfg)
        if c:
            u["ctrl_n"], u["ctrl_scope"] = c["n"], c["scope"]
            u["ctrl_cpa_delta"], u["ctrl_conv_pd_delta"] = round(c["cpa_delta"], 4), round(c["conv_pd_delta"], 4)
            if u.get("cpa_delta") is not None:
                u["net_cpa_delta"] = round((1 + u["cpa_delta"]) / (1 + c["cpa_delta"]) - 1, 4)
            if u.get("conv_pd_delta") is not None and (1 + c["conv_pd_delta"]) > 0:
                u["net_conv_pd_delta"] = round((1 + u["conv_pd_delta"]) / (1 + c["conv_pd_delta"]) - 1, 4)
    return u, "ok"


def _load_ctx(project):
    rows = load_change_rows(project)
    if not rows:
        sys.exit(f"Không có file asa_change_history_*.csv cho {project} — chạy scripts/asa_change_history_pull.py trước "
                 "(hoặc sản phẩm không chạy ASA).")
    series, meta, camp_series, camp_meta = load_daily(project)
    if not series:
        sys.exit(f"Không có asa_adgroup_daily_usd_{project}_*.csv — chưa có số thật theo ngày để đo trước/sau "
                 "(kéo bằng scripts/asa_pull.py --adgroup-daily).")
    events = parse_events(rows)
    return Ctx(series, meta, camp_series, camp_meta, events), events


def collect(project, start, end):
    cfg = CONFIG
    ctx, events = _load_ctx(project)
    events = [e for e in events if start <= e["date"] <= end]
    ctx = Ctx(ctx.series, ctx.meta, ctx.camp_series, ctx.camp_meta, events)
    data_end_d = max(_date(d) for s in ctx.series.values() for d in s)
    out, pending = [], 0
    for ep in _episodes(events):
        u, st = _measure_episode(ctx, ep, data_end_d, cfg)
        if st == "pending":
            pending += 1
        elif u:
            out.append(u)
    noise = noise_floor(project, start, cfg)
    for u in out:
        u["noise_cpa"], u["noise_vol"] = noise["cpa_p80"], noise["vol_p80"]
    by_type = defaultdict(int)
    for e in events:
        by_type[e["type"]] += 1
    LAST_STATS.clear()
    LAST_STATS.update({"project": project, "data_end": data_end_d.isoformat(), "events_parsed": len(events),
                       "events_by_type": dict(by_type), "episodes_pending_post_window": pending, "units": len(out),
                       "daily_ad_groups": len(ctx.series), "noise_floor": noise})
    return out


# ------------------------------------------------------------------ placebo (soi verifier)
def placebo_units(project, start="2025-01-01", end=None, cfg=CONFIG):
    """Ngày GIẢ (ad group không có thay đổi nào quanh đó) → đo CÙNG phương pháp: cho biết nhiễu nền của verifier."""
    ctx, events = _load_ctx(project)
    data_end = max(_date(d) for s in ctx.series.values() for d in s)
    w, lag = cfg["window_days"], cfg["lag_days"]["placebo"]
    span = w + max(v for k, v in cfg["lag_days"].items() if k != "placebo") + 1
    out = []
    for key in sorted(ctx.series):
        s = ctx.series[key]
        ds = sorted(s)
        if len(ds) < 3 * w:
            continue
        mat = [_date(x["date"]) for x in ctx.related(key) if x["type"] not in MINOR]
        d = _date(ds[0]) + datetime.timedelta(days=w)
        last = _date(ds[-1])
        mk = ctx.meta[key].get("market") or "??"
        while d + datetime.timedelta(days=lag + w) <= min(last, data_end):
            if not any(abs((x - d).days) <= span for x in mat):
                m = evaluate(s, d, d, lag, cfg)
                pre, post = m.pop("_pre"), m.pop("_post")
                st = "OK" if not (pre["days"] / w < cfg["min_cov"] or post["days"] / w < cfg["min_cov"]
                                  or pre["conv"] < cfg["min_conv"] or post["conv"] < cfg["min_conv"]) else "INSUFFICIENT"
                u = {"source": "placebo", "account": "", "campaign": ctx.meta[key].get("campaign", ""), "campaign_id": f"{key[0]}/{key[1]}",
                     "market": mk, "platform": "iOS", "change_type": "placebo", "direction": "none",
                     "ts": d.isoformat() + " 12:00:00", "date": d.isoformat(), "status": st, **m}
                if st == "OK":
                    c = ctx.pick_control(key, d, d, lag, cfg)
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


def noise_floor(project, start="2025-01-01", cfg=CONFIG):
    """Phân vị 80 của |Δ ròng| trên NGÀY GIẢ = dao động do nhiễu thuần (ad group). Dưới 30 ngày giả có đối chứng → None."""
    ph = [u for u in placebo_units(project, start) if u.get("net_cpa_delta") is not None and u.get("net_conv_pd_delta") is not None]
    if len(ph) < 30:
        return {"n": len(ph), "cpa_p80": None, "vol_p80": None}

    def p80(v):
        v = sorted(abs(x) for x in v)
        return round(v[int(0.8 * (len(v) - 1))], 4)
    return {"n": len(ph), "cpa_p80": p80([u["net_cpa_delta"] for u in ph]), "vol_p80": p80([u["net_conv_pd_delta"] for u in ph])}


# ------------------------------------------------------------------ MEASURE
def measure(project, applied, window=14, lag=7, market=None):
    """Ground truth sau khi áp: liệt kê các đợt từ ngày `applied` trở đi mà cửa sổ SAU đã có số, kèm kết quả."""
    raw = collect(project, applied, datetime.date.today().isoformat())
    scoped = [u for u in raw if (not market or u.get("market") == market)]
    print(f"MEASURE {project}{('·' + market) if market else ''} | thay đổi từ {applied} | số tới {LAST_STATS.get('data_end')} "
          f"(còn chờ cửa sổ SAU: {LAST_STATS.get('episodes_pending_post_window')})")
    if not scoped:
        print("  Chưa có đợt nào đủ cửa sổ SAU để đo — chờ thêm số.")
        return
    for u in sorted(scoped, key=lambda x: x["ts"]):
        net, raw_d = u.get("net_cpa_delta"), u.get("cpa_delta")
        print(f"  {u['date']} {u['campaign'][:46]:46} {u['change_type']}_{u['direction']:6} "
              f"{u.get('status', ''):12} CPI {('%+.0f%%' % (raw_d * 100)) if raw_d is not None else 'n/a':>6} "
              f"(ròng {('%+.0f%%' % (net * 100)) if net is not None else 'n/a'})")
    print("  ⚠️ Tương quan có hướng, không phải nhân quả: chỉnh bid thường xảy ra SAU khi CPI xấu đi → có hồi quy về trung bình.")


# ------------------------------------------------------------------ tự kiểm (không chạm đĩa dữ liệu)
def _selftest():
    """Bóc sự kiện từ dòng nhật ký + gộp đợt + đo cửa sổ trên chuỗi số giả. Exit 0 = đạt."""
    def row(d, et, evt, fld, old="", new="", camp="C1", ag="G1", eid=None):
        return {"event_ts_utc": f"{d}T10:00:00.000", "event_date": d, "ad_account_id": "1", "modified_by": "9", "event_type": evt,
                "entity_type": et, "entity_id": eid or ag, "campaign_id": camp, "ad_group_id": ag, "field": fld,
                "old_value": str(old), "new_value": str(new), "_src": "t.csv"}
    rows = [
        row("2026-01-01", "Campaign", "CREATE", "(tạo mới)", camp="C1", ag="", eid="C1"),
        row("2026-01-01", "AdGroup", "CREATE", "(tạo mới)", eid="G1"),
        row("2026-01-02", "Keyword", "CREATE", "(tạo mới)", eid="K0"),                       # dựng nhóm → setup
        row("2026-01-20", "Keyword", "UPDATE", "bid.amount", 1.0, 1.2, eid="K1"),
        row("2026-01-21", "Keyword", "UPDATE", "bid.amount", 2.0, 2.4, eid="K2"),            # liền nhau → cùng đợt
        row("2026-02-20", "Keyword", "UPDATE", "bid.amount", 1.2, 1.0, eid="K1"),            # xa → đợt khác, ngược hướng
        row("2026-01-25", "AdGroup", "UPDATE", "cpaGoal.amount", 3.0, 2.5, eid="G1"),
        row("2026-01-26", "Campaign", "UPDATE", "dailyBudget.value.amount", 50, 60, ag="", eid="C1"),
        row("2026-01-27", "Campaign", "UPDATE", "status", "ENABLED", "PAUSED", ag="", eid="C1"),
        row("2026-01-28", "Keyword", "CREATE", "(tạo mới)", eid="K9"),
        row("2026-01-29", "NegativeKeyword", "CREATE", "(tạo mới)", eid="N1"),
        row("2026-01-30", "Campaign", "UPDATE", "modifiedUserId", 1, 2, ag="", eid="C1"),    # nhiễu hệ thống → bỏ
    ]
    ev = parse_events(rows)
    got = [(e["type"], e["direction"]) for e in ev]
    want = [("create", "create"), ("create", "create"), ("setup", "setup"), ("bid", "up"), ("bid", "up"), ("bid", "down"),
            ("cpagoal", "down"), ("budget", "up"), ("pause", "pause"), ("kwadd", "add"), ("negadd", "add")]
    assert got == want, f"bóc sự kiện sai: {got}"
    eps = _episodes(ev)
    bids = [e for e in eps if e["type"] == "bid"]
    assert len(bids) == 2 and len(bids[0]["steps"]) == 2 and abs(bids[0]["old"] - 1.5) < 1e-9, bids
    d0 = datetime.date(2026, 1, 20)
    series = {}
    for i in range(-14, 21):
        d = d0 + datetime.timedelta(days=i)
        series[d.isoformat()] = [10.0, 10.0, 50.0, 1000.0] if i < 0 else [10.0, 20.0, 50.0, 1000.0]
    m = evaluate(series, d0, d0, 1)
    assert m["cpa_pre"] == 1.0 and m["cpa_post"] == 0.5 and abs(m["cpa_delta"] + 0.5) < 1e-9, m
    assert abs(m["conv_pd_delta"] - 1.0) < 1e-9 and m["_pre"]["days"] == 14 and m["_post"]["days"] == 14, m
    print("[adapter_asa_changes] selftest OK")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        _selftest()
    else:
        sys.exit("Chạy qua scripts/loops/loop.py (CLI 1 cửa). Tự kiểm: python scripts/loops/adapter_asa_changes.py --selftest")
