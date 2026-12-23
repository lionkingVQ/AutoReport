#!/usr/bin/env python3
"""Báo cáo KẾT QUẢ KINH DOANH NGÀY gộp nhiều sản phẩm.

Ra hai thứ: (1) file .md đầy đủ (Tổng quan · Cảnh báo · từng sản phẩm: Doanh thu · Thị trường × nền tảng · Quảng cáo ·
Sản phẩm · Nhận định · Ghi chú dữ liệu), (2) MỘT tin tóm tắt cho bot chat. Nhóm sản phẩm khai ở config/chat_bot_kqkd.json.

  python scripts/chat_bot/kqkd.py --group HA-HC preview [--day 2026-11-14]   # ghi file + in tin tóm tắt, KHÔNG gửi
  python scripts/chat_bot/kqkd.py --group HA-HC chats                       # các chat bot đang là thành viên
  python scripts/chat_bot/kqkd.py --group HA-HC send [--day D] [--chat ID]  # gửi ngay (mặc định: post_chats của nhóm)
  python scripts/chat_bot/kqkd.py --group HA-HC scheduled [--force]         # kéo số mới → chờ giờ hẹn → gửi (lịch gọi)
  python scripts/chat_bot/kqkd.py --group HA-HC install | uninstall         # đặt/gỡ lịch chạy hằng ngày trên máy này

Chỉ ĐỌC dữ liệu đã kéo trên đĩa (Power BI BusMetrics hạt ngày + file gộp paid ads 4 kênh). Quy tắc:
  * Ngày báo cáo = ngày MỚI NHẤT ≤ hôm qua mà MỌI sản phẩm đã có doanh thu của cả iOS lẫn Android (Power BI về iOS trễ).
  * So với TB cùng thứ của 4 tuần trước. Ô thiếu số in "—", không điền 0.
  * Ngày sau ngày báo cáo (≤ hôm qua) đã có số quảng cáo → khối "Tín hiệu sớm".
  * Chỉ số giữ nguyên tên nguồn Power BI (Re, IAP, Admob, Transfer = chuyển khoản, Số đơn); ARPU = Re ÷ Số đơn.
"""

from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
import time
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from product import product_root, raw_dir  # noqa: E402
from registry import project  # noqa: E402
import weekly_mkt_report as W  # noqa: E402

CFG_PATH = ROOT / "config" / "chat_bot_kqkd.json"
OUT_DIR = ROOT / "Portfolio" / "Reports" / "Daily" / "kqkd"
STATE = ROOT / "tmp" / "chat_bot"
DASH = "—"
THU = ["Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7", "Chủ nhật"]
THU_SHORT = ["thứ 2", "thứ 3", "thứ 4", "thứ 5", "thứ 6", "thứ 7", "chủ nhật"]
CHANNELS = (("apple search ads", "ASA"), ("google ads", "UAC"), ("facebook ads", "Meta"), ("tiktok ads", "TikTok"))
PF_NAME = {"iOS": "iOS", "Adr": "Android", "Web": "Web"}
MK_NAME = {"VN": "Vietnam", "CN": "China", "TW": "Taiwan", "HK": "Hong Kong", "JP": "Japan", "KR": "South Korea",
           "US": "United States", "ID": "Indonesia", "TH": "Thailand", "DE": "Germany", "FR": "France",
           "AU": "Australia", "MY": "Malaysia", "SG": "Singapore", "PH": "Philippines", "IN": "India", "Other": "Khác"}
FLAG = {"red": "🔴", "yellow": "🟡", "blue": "🔵", "green": "🟢", "na": "⚪"}


# ── định dạng số ──────────────────────────────────────────────────
def _na(x) -> bool:
    return x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x)))


def num(x, d: int = 0) -> str:
    if _na(x):
        return DASH
    s = f"{x:,.{d}f}".replace(",", "§").replace(".", ",").replace("§", ".")
    return s.replace("-", "−")


def money(x) -> str:
    """45.612.000 → 45,6M · 805.900 → 805,9K · 0 → 0."""
    if _na(x):
        return DASH
    a = abs(x)
    if a >= 1e9:
        return num(x / 1e6, 1) + "M" if a < 1e10 else num(x / 1e9, 1) + "B"
    if a >= 1e6:
        return num(x / 1e6, 1) + "M"
    if a >= 1e3:
        return num(x / 1e3, 1) + "K"
    return num(x, 0)


def pct(cur, base, d: int = 0) -> str:
    if _na(cur) or _na(base) or base == 0:
        return DASH
    c = (cur / base - 1) * 100
    return ("+" if c > 0 else "") + num(c, d) + "%"


def chg(cur, base):
    return None if _na(cur) or _na(base) or base == 0 else (cur / base - 1) * 100


def signed_money(x) -> str:
    return DASH if _na(x) else ("+" if x > 0 else "") + money(x)


def ratio(a, b):
    return None if _na(a) or _na(b) or not b else a / b


def vn(d: date) -> str:
    return f"{d.day:02d}/{d.month:02d}"


# ── cấu hình ─────────────────────────────────────────────────────
def load_cfg() -> dict:
    """Cấu hình chung + các báo cáo ngày khai theo sản phẩm (products/<MÃ>/product-info/kqkd-bot.json)."""
    cfg = json.loads(CFG_PATH.read_text(encoding="utf-8"))
    groups = {}
    for f in sorted((ROOT / "products").glob("*/product-info/kqkd-bot.json")):
        code = f.parent.parent.name
        g = json.loads(f.read_text(encoding="utf-8"))
        g.setdefault("products", [code])
        groups[code] = g
    cfg["groups"] = groups
    return cfg


def name_of(code: str) -> str:
    p = project(code)
    return (p.get("powerbi_name") or p.get("name") or code).strip()


def targets(code: str) -> dict:
    p = product_root(code) / "product-info" / "kqkd-targets.json"
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


# ── nạp dữ liệu ───────────────────────────────────────────────────
def load_bi(code: str, years) -> pd.DataFrame:
    frames = []
    for y in sorted(set(years)):
        try:
            d, _ = W.load_bi(code, y)
        except (ValueError, OSError, FileNotFoundError):
            continue
        frames.append(d)
    if not frames:
        return pd.DataFrame(columns=["Date", "mk", "pf", "Re"])
    d = pd.concat(frames, ignore_index=True)
    # hai file cùng (thị trường × nền tảng × ngày) — giữ dòng cuối
    return d.drop_duplicates(["Date", "mk", "pf"], keep="last")


def load_ads(code: str) -> pd.DataFrame:
    try:
        d = W.load_ads(code)
    except (OSError, ValueError):
        return pd.DataFrame(columns=["date", "channel", "type", "spend", "conversion", "campaign_name"])
    return d[d["type"] == "install"]


def day_complete(bi: pd.DataFrame, d: date, min_share: float = 0.4) -> bool:
    """Đủ số = có Re của cả iOS lẫn Android VÀ Re iOS không thấp hơn `min_share` × TB iOS cùng thứ 4 tuần trước
    (Power BI về iOS dần trong 1–2 ngày: ngày D−1 thường mới có ~1/3 doanh thu iOS)."""
    x = bi[(bi.Date == pd.Timestamp(d)) & bi.Re.notna()]
    if not {"iOS", "Adr"} <= set(x.pf):
        return False
    ios = bi[(bi.pf == "iOS") & bi.Re.notna()].groupby("Date").Re.sum()
    prev = [ios.get(pd.Timestamp(d - timedelta(days=7 * k))) for k in range(1, 5)]
    prev = [v for v in prev if v is not None and not pd.isna(v)]
    return not prev or ios.get(pd.Timestamp(d), 0) >= min_share * (sum(prev) / len(prev))


def pick_day(bis: dict, yesterday: date, lookback: int = 10) -> date | None:
    # Ngày hôm qua luôn chưa chốt doanh thu iOS ở Power BI → bắt đầu từ hôm kia (ngày 16 báo ngày 14)
    for k in range(1, lookback):
        d = yesterday - timedelta(days=k)
        if all(day_complete(b, d) for b in bis.values()):
            return d
    return None


# ── chỉ số ───────────────────────────────────────────────────────
BIZ_COLS = {"Re": "Re", "IAP": "IAP", "Transfer": "Transfer", "Admob": "Admob", "orders": "Số đơn",
            "new": "New User Tổng", "users": "User tổng", "me_ads": "ME Ads Install", "me_non": "ME Ads Non-Install",
            "nu_ads": "User Ads"}
# CPI theo nền tảng = ME Ads Install ÷ User Ads của đúng nền tảng (Power BI) — cùng nguồn với NU Ads
PF_COLS = {"me_ios": ("ME Ads Install", "iOS"), "nu_ios": ("User Ads", "iOS"),
           "me_adr": ("ME Ads Install", "Adr"), "nu_adr": ("User Ads", "Adr")}


def _derive(r: dict) -> dict:
    r["arpu"] = ratio(r["Re"], r["orders"])
    r["cpi_ios"] = ratio(r["me_ios"], r["nu_ios"])
    r["cpi_adr"] = ratio(r["me_adr"], r["nu_adr"])
    return r


def biz_day(bi: pd.DataFrame, d: date) -> dict | None:
    x = bi[bi.Date == pd.Timestamp(d)]
    if not len(x) or not x.Re.notna().any():
        return None
    r = {k: (float(x[c].sum(min_count=1)) if c in x and x[c].notna().any() else None) for k, c in BIZ_COLS.items()}
    for k, (c, pf) in PF_COLS.items():
        y = x[x.pf == pf]
        r[k] = float(y[c].sum(min_count=1)) if c in y and y[c].notna().any() else None
    if r["nu_ios"] is None or r["nu_adr"] is None:
        r["nu_ads"] = None  # thiếu một nền tảng thì tổng NU Ads chưa đủ
    _derive(r)
    # New User của từng nền tảng hay về trễ: thiếu iOS/Android thì coi là chưa load
    nu = x[x["New User Tổng"].notna()] if "New User Tổng" in x else x.iloc[0:0]
    if not {"iOS", "Adr"} <= set(nu.pf):
        r["new"] = None
    return r


def biz_base(bi: pd.DataFrame, d: date, weeks: int) -> dict | None:
    days = [biz_day(bi, d - timedelta(days=7 * k)) for k in range(1, weeks + 1)]
    days = [x for x in days if x]
    if not days:
        return None
    r = {}
    for k in list(BIZ_COLS) + list(PF_COLS):
        v = [x[k] for x in days if x[k] is not None]
        r[k] = sum(v) / len(v) if v else None
    _derive(r)
    r["n"] = len(days)
    return r


def series_change(bi: pd.DataFrame, d: date, key: str, weeks: int) -> float | None:
    cur, base = biz_day(bi, d), biz_base(bi, d, weeks)
    if not cur or not base:
        return None
    return chg(cur[key], base[key])


def cpi_flag(x, fl) -> str:
    """Cờ CPI (tăng là xấu): +20% 🟡 · +50% 🔴 · −30% 🔵 rẻ bất thường."""
    if x is None:
        return "na"
    return ("red" if x >= fl["cpi_red_pct"] else "yellow" if x >= fl["cpi_yellow_pct"]
            else "blue" if x <= -fl["cpi_cheap_pct"] else "green")


def sigma(bi: pd.DataFrame, d: date, key: str, weeks: int, hist: int) -> float | None:
    v = [series_change(bi, d - timedelta(days=7 * k), key, weeks) for k in range(1, hist + 1)]
    v = sorted(abs(x) for x in v if x is not None)
    return v[len(v) // 2] if len(v) >= 4 else None


def flag_change(c, sig, fl) -> str:
    if c is None:
        return "na"
    yel = max(fl["min_yellow_pct"], (sig or 0) * fl["yellow_sigma"])
    red = max(fl["min_red_pct"], (sig or 0) * fl["red_sigma"])
    if c <= -red:
        return "red"
    if c <= -yel:
        return "yellow"
    if c >= red:
        return "blue"
    return "green"


def mkpf(bi: pd.DataFrame, d: date, weeks: int) -> list[tuple]:
    """(thị trường, nền tảng, ngày, TB, chênh) — 3 ô giảm mạnh nhất + 2 ô tăng mạnh nhất."""
    cur = bi[bi.Date == pd.Timestamp(d)].groupby(["mk", "pf"]).Re.sum(min_count=1).fillna(0)
    days = [d - timedelta(days=7 * k) for k in range(1, weeks + 1)]
    days = [x for x in days if biz_day(bi, x)]
    if not days:
        return []
    b = bi[bi.Date.isin([pd.Timestamp(x) for x in days])].groupby(["mk", "pf"]).Re.sum(min_count=1).fillna(0) / len(days)
    idx = cur.index.union(b.index)
    cur, b = cur.reindex(idx, fill_value=0), b.reindex(idx, fill_value=0)
    diff = (cur - b).sort_values()
    rows = [(i, "↓") for i in diff.index[:3] if diff[i] < 0] + [(i, "↑") for i in diff.index[::-1][:2] if diff[i] > 0]
    return [(arrow, i[0], i[1], cur[i], b[i], diff[i]) for i, arrow in rows]


def month_info(bi: pd.DataFrame, d: date, tgt: dict) -> dict:
    a = d.replace(day=1)
    x = bi[(bi.Date >= pd.Timestamp(a)) & (bi.Date <= pd.Timestamp(d))]
    re_mtd = float(x.Re.sum(min_count=1)) if x.Re.notna().any() else None
    me = sum(float(x[c].sum()) for c in ("ME Ads Install", "ME Ads Non-Install") if c in x)
    nxt = (a + timedelta(days=32)).replace(day=1)
    dim = (nxt - a).days
    tm = tgt.get(f"{d:%Y-%m}") or {}
    t = tm.get("Re")
    expected = t * d.day / dim if t else None
    return {"re": re_mtd, "target": t, "progress": ratio(re_mtd, expected), "achieved": ratio(re_mtd, t), "me_re": ratio(me, re_mtd) if me else None,
            "me_re_target": tm.get("Me/Re"),
            "label": f"T{d.month}, tới {vn(d)}", "dim": dim}


@dataclass
class Chan:
    key: str
    spend: float | None = None
    inst: float | None = None
    b_spend: float | None = None
    b_inst: float | None = None
    flag: str = "na"
    note: str = ""

    @property
    def cpi(self):
        return ratio(self.spend, self.inst)

    @property
    def b_cpi(self):
        return ratio(self.b_spend, self.b_inst)


def ads_day(ads: pd.DataFrame, d: date, weeks: int, fl: dict) -> list[Chan]:
    out = []
    for ch, key in CHANNELS:
        z = ads[ads.channel == ch]
        if not len(z):
            continue
        last = z.date.max().date()
        if d > last:
            continue  # kênh chưa có số tới ngày này → không điền 0
        cur = z[z.date == pd.Timestamp(d)]
        days = [d - timedelta(days=7 * k) for k in range(1, weeks + 1)]
        bz = z[z.date.isin([pd.Timestamp(x) for x in days])]
        c = Chan(key, float(cur.spend.sum()), float(cur.conversion.sum()),
                 float(bz.spend.sum()) / weeks, float(bz.conversion.sum()) / weeks)
        if not c.spend and not c.b_spend:
            continue
        if c.spend == 0 and (c.b_spend or 0) >= fl["delivery_min_spend"]:
            c.flag, c.note = "yellow", f"mất delivery: chi 0 so với TB {money(c.b_spend)}"
        elif c.spend and not c.inst:
            c.flag, c.note = "na", f"chi {money(c.spend)} nhưng 0 install"
        else:
            x = chg(c.cpi, c.b_cpi)
            if x is None:
                c.flag = "na"
            elif x >= fl["cpi_red_pct"]:
                c.flag = "red"
            elif x >= fl["cpi_yellow_pct"]:
                c.flag = "yellow"
            elif x <= -fl["cpi_cheap_pct"]:
                c.flag = "blue"
            else:
                c.flag = "green"
            if c.flag in ("red", "yellow"):
                c.note = f"CPI {key} {pct(c.cpi, c.b_cpi)} ({money(c.cpi)} so với {money(c.b_cpi)})"
            elif c.flag == "blue":
                c.note = (f"CPI {key} rẻ bất thường {pct(c.cpi, c.b_cpi)} ({money(c.cpi)} so với {money(c.b_cpi)}) "
                          "— kiểm chất lượng user trước khi tăng ngân sách")
        out.append(c)
    return out


def cpi_trend(ads: pd.DataFrame, d: date, fl: dict) -> list[str]:
    """CPI 7 ngày tới d so với 4 tuần trước đó, kênh tăng dần nhưng từng ngày chưa vượt ngưỡng."""
    out = []
    for ch, key in CHANNELS:
        z = ads[ads.channel == ch]
        if not len(z) or d > z.date.max().date():
            continue
        w = z[(z.date > pd.Timestamp(d - timedelta(days=7))) & (z.date <= pd.Timestamp(d))]
        p = z[(z.date > pd.Timestamp(d - timedelta(days=35))) & (z.date <= pd.Timestamp(d - timedelta(days=7)))]
        a, b = ratio(w.spend.sum(), w.conversion.sum()), ratio(p.spend.sum(), p.conversion.sum())
        c = chg(a, b)
        if c is not None and c >= fl["cpi_trend_pct"] and w.spend.sum() > 0:
            out.append(f"CPI {key} 7 ngày tăng {pct(a, b)} so với 4 tuần trước ({money(a)} so với {money(b)}) "
                       "— tăng dần, từng ngày chưa vượt ngưỡng")
    return out


# ── dựng báo cáo ─────────────────────────────────────────────────
@dataclass
class Prod:
    code: str
    name: str
    cur: dict | None = None
    base: dict | None = None
    flags: dict = field(default_factory=dict)
    month: dict = field(default_factory=dict)
    mp: list = field(default_factory=list)
    ads: list = field(default_factory=list)
    ads_early: list = field(default_factory=list)
    trend: list = field(default_factory=list)
    alerts: list = field(default_factory=list)   # (flag, text, early)


def analyse(code: str, d: date, early: date | None, cfg: dict) -> Prod:
    fl, wk = cfg["flags"], cfg["baseline_weeks"]
    bi = load_bi(code, {d.year, (d - timedelta(days=7 * (wk + fl["history_weeks"]) + 7)).year})
    ads = load_ads(code)
    p = Prod(code, name_of(code), biz_day(bi, d), biz_base(bi, d, wk))
    for k in ("Re", "orders", "arpu", "nu_ads"):
        p.flags[k] = flag_change(series_change(bi, d, k, wk), sigma(bi, d, k, wk, fl["history_weeks"]), fl)
    for k in ("cpi_ios", "cpi_adr"):
        p.flags[k] = cpi_flag(series_change(bi, d, k, wk), fl)
    p.month = month_info(bi, d, targets(code))
    pr = p.month["progress"]
    p.month["flag"] = "na" if pr is None else "red" if pr < fl["target_red"] else "yellow" if pr < fl["target_yellow"] else "green"
    p.mp = mkpf(bi, d, wk)
    p.ads = ads_day(ads, d, wk, fl)
    p.ads_early = ads_day(ads, early, wk, fl) if early else []
    p.trend = cpi_trend(ads, early or d, fl)
    # cảnh báo
    lab = {"Re": "Doanh thu", "orders": "Số đơn", "arpu": "ARPU"}
    for k in ("Re", "orders", "arpu"):
        f = p.flags[k]
        if f in ("red", "yellow", "blue") and p.cur and p.base:
            p.alerts.append((f, f"{lab[k]} {pct(p.cur[k], p.base[k])} so với TB 4 {THU_SHORT[d.weekday()]} trước", False))
    if p.cur and p.base:
        f = p.flags["nu_ads"]
        if f in ("red", "yellow", "blue"):
            p.alerts.append((f, f"NU Ads {num(p.cur['nu_ads'])}, {pct(p.cur['nu_ads'], p.base['nu_ads'])} so với TB 4 {THU_SHORT[d.weekday()]} trước", False))
        for k, nm in (("cpi_ios", "iOS"), ("cpi_adr", "Android")):
            f = p.flags[k]
            if f in ("red", "yellow"):
                p.alerts.append((f, f"CPI {nm} {pct(p.cur[k], p.base[k])} ({money(p.cur[k])} so với {money(p.base[k])})", False))
            elif f == "blue":
                p.alerts.append((f, f"CPI {nm} rẻ bất thường {pct(p.cur[k], p.base[k])} ({money(p.cur[k])} so với {money(p.base[k])}) — kiểm chất lượng user trước khi tăng ngân sách", False))
    if p.month["flag"] in ("red", "yellow"):
        m = p.month
        p.alerts.append((m["flag"], f"Doanh thu {m['label']} đạt {num(m['achieved'] * 100, 1)}% target tháng ({money(m['re'])} / {money(m['target'])}) — chậm nhịp: kỳ vọng {num(d.day / m['dim'] * 100, 1)}% tới {vn(d)}", False))
    for c in p.ads:
        if c.note:
            p.alerts.append((c.flag, c.note, False))
    for c in p.ads_early:
        if c.note and c.flag != "green":
            p.alerts.append((c.flag if c.flag != "na" else "yellow", c.note, True))
    for t in p.trend:
        p.alerts.append(("yellow", t, bool(early)))
    if p.cur and p.base and p.cur["new"] is not None and p.base["new"]:
        c = chg(p.cur["new"], p.base["new"])
        if c is not None and c <= -fl["min_yellow_pct"]:
            p.alerts.append(("yellow", f"User mới {num(p.cur['new'])}, {pct(p.cur['new'], p.base['new'])} so với TB 4 tuần cùng thứ", False))
    return p


ORDER = {"red": 0, "yellow": 1, "blue": 2, "green": 3, "na": 4}


def decompose(p: Prod):
    c, b = p.cur, p.base
    if not c or not b or _na(c["orders"]) or _na(b["orders"]) or _na(b["arpu"]) or _na(c["arpu"]):
        return None
    return c["Re"] - b["Re"], (c["orders"] - b["orders"]) * b["arpu"], (c["arpu"] - b["arpu"]) * c["orders"]


def insights(p: Prod, d: date) -> list[str]:
    """Nhận định do LUẬT MÁY sinh từ số (không phải ý kiến người): Fact · Gợi ý · Cần kiểm."""
    out = []
    c, b = p.cur, p.base
    if c and b:
        dec = decompose(p)
        s = f"**Fact:** Doanh thu {money(c['Re'])} ({pct(c['Re'], b['Re'])}), số đơn {num(c['orders'])} ({pct(c['orders'], b['orders'])}), ARPU {money(c['arpu'])} ({pct(c['arpu'], b['arpu'])})."
        if dec:
            s += f" Phân rã: số đơn {signed_money(dec[1])}, ARPU {signed_money(dec[2])}."
        parts = [f"{MK_NAME.get(mk, mk)} {PF_NAME.get(pf, pf)} {signed_money(df)}" for _, mk, pf, _, _, df in p.mp]
        if parts:
            s += " Thị trường đổi nhiều nhất: " + "; ".join(parts) + "."
        out.append(s)
    if p.ads:
        tot = sum(x.spend or 0 for x in p.ads)
        btot = sum(x.b_spend or 0 for x in p.ads)
        s = f"**Fact:** Chi quảng cáo {money(tot)} ({pct(tot, btot)})"
        s += "; " + ", ".join(f"{x.key} {money(x.spend)} · CPI {money(x.cpi)} ({pct(x.cpi, x.b_cpi)})" for x in p.ads) + "."
        if c and b and c["new"] is not None:
            s += f" User mới {num(c['new'])} ({pct(c['new'], b['new'])})."
        out.append(s)
    if c and b and c["nu_ads"] is not None:
        out.append(f"**Fact:** NU Ads {num(c['nu_ads'])} ({pct(c['nu_ads'], b['nu_ads'])}); "
                   f"CPI iOS {money(c['cpi_ios'])} ({pct(c['cpi_ios'], b['cpi_ios'])}), "
                   f"CPI Android {money(c['cpi_adr'])} ({pct(c['cpi_adr'], b['cpi_adr'])}) — theo Power BI.")
    hint = []
    if c and b:
        o, a = chg(c["orders"], b["orders"]), chg(c["arpu"], b["arpu"])
        if o is not None and a is not None and o >= 50 and a <= -25:
            hint.append("số đơn tăng mạnh nhưng ARPU giảm sâu → cơ cấu gói dịch chuyển sang gói giá thấp/khuyến mãi")
        if o is not None and a is not None and o <= -25 and a >= 25:
            hint.append("ít đơn nhưng ARPU cao → doanh thu dựa vào vài đơn gói dài, dễ dao động")
    cut = [x.key for x in p.ads if x.b_spend and chg(x.spend, x.b_spend) is not None and chg(x.spend, x.b_spend) <= -30]
    if len(cut) >= 2:
        hint.append(f"{', '.join(cut)} cùng giảm chi ≥30% → giống điều chỉnh ngân sách chủ động hơn là mất delivery")
    up = [x.key for x in p.ads if x.b_spend and chg(x.spend, x.b_spend) is not None and chg(x.spend, x.b_spend) >= 50]
    if up:
        hint.append(f"{', '.join(up)} tăng chi ≥50% so với TB")
    if hint:
        out.append("**Gợi ý (luật máy, chưa kiểm action log):** " + "; ".join(hint) + ".")
    chk = [t for f, t, _ in p.alerts if f in ("blue", "na")]
    chk += [x.note for x in p.ads if x.flag == "na" and x.note]
    if chk:
        out.append("**Cần kiểm:** " + "; ".join(dict.fromkeys(chk)) + ".")
    return out


def ads_table(rows: list[Chan]) -> list[str]:
    L = ["| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |",
         "|------|----:|----:|----:|----:|----:|----:|:--:|"]
    for x in sorted(rows, key=lambda c: -(c.spend or 0)):
        L.append(f"| {x.key} | {money(x.spend)} | {pct(x.spend, x.b_spend)} | {num(x.inst)} | {money(x.cpi) if x.inst else DASH} "
                 f"| {money(x.b_cpi)} | {pct(x.cpi, x.b_cpi)} | {FLAG[x.flag]} |")
    ts, ti = sum(x.spend or 0 for x in rows), sum(x.inst or 0 for x in rows)
    L.append(f"| **Tổng** | **{money(ts)}** | {pct(ts, sum(x.b_spend or 0 for x in rows))} | **{num(ti)}** | {money(ratio(ts, ti))} | | | |")
    return L


def build(group: str, day: date | None = None, today: date | None = None, note: str | None = None) -> dict:
    cfg = load_cfg()
    g = cfg["groups"][group]
    today = today or date.today()
    yest = today - timedelta(days=1)
    wk = cfg["baseline_weeks"]
    if day is None:
        bis = {c: load_bi(c, {yest.year, (yest - timedelta(days=12)).year}) for c in g["products"]}
        day = pick_day(bis, yest)
        if day is None:
            raise SystemExit("Chưa có ngày nào trong 10 ngày gần nhất đủ doanh thu iOS + Android cho mọi sản phẩm — kéo Power BI trước.")
    early = day + timedelta(days=1) if day + timedelta(days=1) <= yest else None
    P = [analyse(c, day, early, cfg) for c in g["products"]]
    if early and not any(p.ads_early for p in P):
        early = None
    thu, thu_s = THU[day.weekday()], THU_SHORT[day.weekday()]
    base_days = ", ".join(vn(day - timedelta(days=7 * k)) for k in range(1, wk + 1))
    names = " · ".join(p.name for p in P)

    # ── file đầy đủ ──
    L = [f"# Báo cáo ngày — {names}", "", f"**{thu}, {day:%d/%m/%Y}**", ""] + ([f"> ⚠️ {note}", ""] if note else []) + [
         "> **Cách đọc**",
         f"> - Mọi chỉ số là của **ngày {vn(day)}**, so với **trung bình {wk} {thu_s} trước** ({base_days}). Ngày theo giờ UTC (khớp Power BI).",
         "> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).",
         "> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.",
         "> - Khung và ngưỡng: `config/chat_bot_kqkd.json`"]
    if early:
        L.append(f"> - Báo cáo ngày {vn(day)} vì doanh thu ngày {vn(early)} chưa load đủ. Số quảng cáo đã có của ngày {vn(early)} nằm ở các ô **\"Tín hiệu sớm\"**.")
    L += ["", "## 1. Tổng quan", ""]
    summ = summary_points(P, day)
    L += [f"- {s}" for s in summ] + [""]
    hdr = "| Ngày " + vn(day) + " | " + " | ".join(f"**{p.name}**" for p in P) + " |"
    L += [hdr, "|---|" + "---:|" * len(P)]

    def cell(p, k, money_fmt=True):
        if not p.cur:
            return "chưa có số"
        v = p.cur[k]
        s = (money(v) if money_fmt else num(v)) if k != "arpu" else ""
        return (s + " · " if s else "") + f"{FLAG[p.flags[k]]} {pct(p.cur[k], p.base[k]) if p.base else DASH}"
    L.append("| Doanh thu | " + " | ".join(cell(p, "Re") for p in P) + " |")
    L.append("| Số đơn | " + " | ".join(cell(p, "orders", False) for p in P) + " |")
    L.append("| ARPU | " + " | ".join(cell(p, "arpu") for p in P) + " |")
    L.append("| NU Ads | " + " | ".join(cell(p, "nu_ads", False) for p in P) + " |")
    L.append("| CPI iOS | " + " | ".join(cell(p, "cpi_ios") for p in P) + " |")
    L.append("| CPI Android | " + " | ".join(cell(p, "cpi_adr") for p in P) + " |")
    L.append("| Doanh thu tháng | " + " | ".join(f"{money(p.month['re'])} *({p.month['label']})*" for p in P) + " |")
    L.append("| Target tháng | " + " | ".join(money(p.month["target"]) if p.month["target"] else "chưa khai" for p in P) + " |")
    L.append("| Đạt target tháng | " + " | ".join(f"{FLAG[p.month['flag']]} {num(p.month['achieved'] * 100, 1)}%" if p.month["achieved"] else "⚪ —" for p in P) + " |")
    L.append("| Me/Re Ads tháng | " + " | ".join(f"{num(p.month['me_re'] * 100, 1)}%" if p.month["me_re"] else DASH for p in P) + " |")
    L.append("| Me/Re target tháng *(ME tổng)* | " + " | ".join(f"{num(p.month['me_re_target'] * 100, 1)}%" if p.month["me_re_target"] else DASH for p in P) + " |")
    L += ["", f"Thay đổi so với TB {wk} {thu_s} trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.", ""]
    if early:
        L += [f"**Tín hiệu sớm — ngày {vn(early)}** (doanh thu ngày này chưa load đủ; so với TB {wk} {THU_SHORT[early.weekday()]} trước):", "",
              f"| Ngày {vn(early)} | " + " | ".join(f"**{p.name}**" for p in P) + " |", "|---|" + "---:|" * len(P)]

        def es(p, f):
            r = p.ads_early
            if not r:
                return DASH
            a, b = sum(x.spend or 0 for x in r), sum(x.b_spend or 0 for x in r)
            i, bi_ = sum(x.inst or 0 for x in r), sum(x.b_inst or 0 for x in r)
            return f"{money(a)} · {pct(a, b)}" if f == "s" else f"{num(i)} · {pct(i, bi_)}"
        L.append("| Chi quảng cáo | " + " | ".join(es(p, "s") for p in P) + " |")
        L.append("| Install từ quảng cáo | " + " | ".join(es(p, "i") for p in P) + " |")
        L.append("")

    # cảnh báo
    L += ["## 2. Cảnh báo", "", "| # | Cờ | Sản phẩm | Vấn đề | Xem mục |", "|---|:--:|---|---|:--:|"]
    allx = sorted(((f, p.name, t + (f" *(tín hiệu sớm {vn(early)})*" if e and early else ""), 3 + i)
                   for i, p in enumerate(P) for f, t, e in p.alerts), key=lambda r: (ORDER[r[0]], r[3]))
    for n_, (f, nm, t, sec) in enumerate(allx, 1):
        L.append(f"| {n_} | {FLAG[f]} | {nm} | {t} | {sec} |")
    if not allx:
        L.append("| — | 🟢 | — | Không có cảnh báo | — |")
    L.append("")

    # từng sản phẩm
    for i, p in enumerate(P):
        s = 3 + i
        L += [f"## {s}. {p.name}", "", f"### {s}.1 Doanh thu", ""]
        if not p.cur:
            L += ["Chưa có số doanh thu của ngày này.", ""]
        else:
            c, b = p.cur, p.base or {}
            L += [f"| Chỉ số | Ngày {vn(day)} | TB {wk} {thu_s} trước | Thay đổi | Cờ |", "|--------|------:|------:|------:|:--:|",
                  f"| **Doanh thu** | {money(c['Re'])} | {money(b.get('Re'))} | {pct(c['Re'], b.get('Re'))} | {FLAG[p.flags['Re']]} |",
                  f"| · IAP | {money(c['IAP'])} | {money(b.get('IAP'))} | {pct(c['IAP'], b.get('IAP'))} |  |",
                  f"| · Chuyển khoản | {money(c['Transfer'])} | {money(b.get('Transfer'))} | {pct(c['Transfer'], b.get('Transfer'))} |  |",
                  f"| · Admob | {money(c['Admob'])} | {money(b.get('Admob'))} | {pct(c['Admob'], b.get('Admob'))} |  |",
                  f"| Số đơn | {num(c['orders'])} | {num(b.get('orders'))} | {pct(c['orders'], b.get('orders'))} | {FLAG[p.flags['orders']]} |",
                  f"| ARPU | {money(c['arpu'])} | {money(b.get('arpu'))} | {pct(c['arpu'], b.get('arpu'))} | {FLAG[p.flags['arpu']]} |",
                  (f"| User mới | {num(c['new'])} | {num(b.get('new'))} | {pct(c['new'], b.get('new'))} | 🟢 |" if c["new"] is not None
                   else "| User mới | chưa load | — | — | ⚪ |"), ""]
            dec = decompose(p)
            if dec:
                L += [f"**Chênh lệch doanh thu {signed_money(dec[0])}**, trong đó do số đơn {signed_money(dec[1])} · do ARPU {signed_money(dec[2])}.", ""]
        L += [f"### {s}.2 Thị trường × nền tảng", ""]
        if p.mp:
            L += [f"| | Thị trường | Nền tảng | Ngày {vn(day)} | TB {wk} {thu_s} trước | Chênh lệch |", "|---|---|---|---:|---:|---:|"]
            L += [f"| {a} | {MK_NAME.get(mk, mk)} | {PF_NAME.get(pf, pf)} | {money(cv)} | {money(bv)} | {signed_money(df)} |" for a, mk, pf, cv, bv, df in p.mp]
        else:
            L.append("Chưa đủ số để so.")
        L += ["", f"### {s}.3 Quảng cáo", ""]
        if p.cur:
            c, b = p.cur, p.base or {}
            L += ["**Theo nền tảng** *(Power BI: CPI = ME Ads Install ÷ User Ads của nền tảng)*", "",
                  f"| Nền tảng | ME Ads Install | NU Ads | NU Ads TB | CPI | CPI TB | Thay đổi CPI | Cờ |",
                  "|---|---:|---:|---:|---:|---:|---:|:--:|"]
            for nm, me, nu, ck in (("iOS", "me_ios", "nu_ios", "cpi_ios"), ("Android", "me_adr", "nu_adr", "cpi_adr")):
                L.append(f"| {nm} | {money(c[me])} | {num(c[nu])} | {num(b.get(nu))} | {money(c[ck])} | {money(b.get(ck))} "
                         f"| {pct(c[ck], b.get(ck))} | {FLAG[p.flags[ck]]} |")
            L.append(f"| **Tổng** | **{money(c['me_ads'])}** | **{num(c['nu_ads'])}** | {num(b.get('nu_ads'))} "
                     f"| {money(ratio(c['me_ads'], c['nu_ads']))} | {money(ratio(b.get('me_ads'), b.get('nu_ads')))} "
                     f"| {pct(ratio(c['me_ads'], c['nu_ads']), ratio(b.get('me_ads'), b.get('nu_ads')))} | |")
            L += ["", "**Theo kênh** *(số của từng nền tảng quảng cáo)*", ""]
        L += [
              f"*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*", ""]
        L += (ads_table(p.ads) if p.ads else ["Chưa có số quảng cáo của ngày này."]) + [""]
        if p.ads_early:
            L += [f"**Tín hiệu sớm — ngày {vn(early)}** (so với TB {wk} {THU_SHORT[early.weekday()]} trước):", ""] + ads_table(p.ads_early) + [""]
        L += [f"### {s}.4 Sản phẩm", "",
              "⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.", "",
              f"### {s}.5 Nhận định", ""]
        L += [f"- {x}" for x in insights(p, day)] + [""]

    s = 3 + len(P)
    L += [f"## {s}. Ghi chú dữ liệu", "",
          "- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).",
          "- NU Ads = `User Ads` của Power BI. CPI iOS/Android = `ME Ads Install` ÷ `User Ads` của từng nền tảng (Power BI); cờ CPI: +20% 🟡 · +50% 🔴 · −30% 🔵.",
          "- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.",
          "- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`" + (" — **chưa khai** cho: " + ", ".join(p.name for p in P if not p.month["target"]) if any(not p.month["target"] for p in P) else "") + ".",
          "- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.",
          f"- Dựng lúc {datetime.now():%Y-%m-%d %H:%M} (giờ máy)."]
    md = "\n".join(L) + "\n"

    # ── tin tóm tắt ──
    fname = f"{day:%Y-%m-%d}-kqkd-{g['slug']}.md"
    one = len(P) == 1
    T = [f"📊 **Báo cáo ngày {names} · {thu}, {day:%d/%m/%Y}**",
         f"So với trung bình {wk} {thu_s} trước ({base_days})"] + ([f"⚠️ {note}"] if note else []) + ["", "**Tổng quan**"]
    for p in P:
        if not p.cur:
            T.append(f"{p.name} — chưa có số")
            continue
        pb = p.base or {}
        if one:
            T.append(f"{FLAG[p.flags['Re']]} Doanh thu {pct(p.cur['Re'], pb.get('Re'))} ({money(p.cur['Re'])})")
            T.append(f"{FLAG[p.flags['orders']]} Số đơn {pct(p.cur['orders'], pb.get('orders'))} ({num(p.cur['orders'])})")
            T.append(f"{FLAG[p.flags['arpu']]} ARPU {pct(p.cur['arpu'], pb.get('arpu'))} ({money(p.cur['arpu'])})")
            if p.month["progress"]:
                T.append(f"{FLAG[p.month['flag']]} Đạt {num(p.month['achieved'] * 100, 1)}% target tháng"
                         f" ({money(p.month['re'])} / {money(p.month['target'])})")
            if p.ads:
                ts, bs = sum(x.spend or 0 for x in p.ads), sum(x.b_spend or 0 for x in p.ads)
                T.append(f"{FLAG[spend_flag(ts, bs)]} Chi quảng cáo {pct(ts, bs)} ({money(ts)})")
            if p.cur["nu_ads"] is not None:
                T.append(f"{FLAG[p.flags['nu_ads']]} NU Ads {pct(p.cur['nu_ads'], pb.get('nu_ads'))} ({num(p.cur['nu_ads'])})")
            for k, nm in (("cpi_ios", "iOS"), ("cpi_adr", "Android")):
                if p.cur[k] is not None:
                    T.append(f"{FLAG[p.flags[k]]} CPI {nm} {pct(p.cur[k], pb.get(k))} ({money(p.cur[k])})")
            continue
        line = (f"{p.name} · {money(p.cur['Re'])} {FLAG[p.flags['Re']]} {pct(p.cur['Re'], pb.get('Re'))}"
                f" · {num(p.cur['orders'])} đơn {FLAG[p.flags['orders']]} {pct(p.cur['orders'], pb.get('orders'))}")
        if p.month["progress"]:
            line += f" · đạt {FLAG[p.month['flag']]} {num(p.month['achieved'] * 100, 1)}% target tháng"
        T.append(line)
    if early and one and P[0].ads_early:
        es, eb = sum(x.spend or 0 for x in P[0].ads_early), sum(x.b_spend or 0 for x in P[0].ads_early)
        T.append(f"{FLAG[spend_flag(es, eb)]} Chi quảng cáo {vn(early)} (sớm) {pct(es, eb)} ({money(es)}) — so với TB {wk} {THU_SHORT[early.weekday()]} trước")
    elif early:
        T.append(f"Chi quảng cáo {vn(early)} (sớm): " + " · ".join(
            f"{p.name} {money(sum(x.spend or 0 for x in p.ads_early))}" for p in P if p.ads_early))
    T += ["", "**Cảnh báo**"]
    top = [r for r in allx if r[0] != "green"][:10]
    T += [f"{FLAG[f]} {'' if one else nm + ' — '}{t.replace('*', '')}" for f, nm, t, _ in top] or ["🟢 Không có cảnh báo"]
    if len(allx) > len(top):
        T.append(f"… còn {len(allx) - len(top)} mục — xem file, mục 2")
    T += ["", "**Nhận định**"] + [f"• {x}" for x in summ]
    T += ["", f"📎 Báo cáo đầy đủ: {fname}"]
    text = "\n".join(T)
    return {"day": day, "early": early, "md": md, "text": text, "fname": fname, "products": P, "group": g}


def spend_flag(cur, base) -> str:
    """Chi quảng cáo: lệch ≥30% so với TB → 🟡 (tăng/giảm ngân sách lớn cần biết lý do), còn lại 🟢."""
    c = chg(cur, base)
    return "na" if c is None else "yellow" if abs(c) >= 30 else "green"


def summary_points(P: list[Prod], day: date) -> list[str]:
    out = []
    one = len(P) == 1
    nm = (lambda p: "") if one else (lambda p: p.name + " ")
    moves = []
    for p in P:
        if p.cur and p.base:
            moves.append(f"{nm(p)}doanh thu {pct(p.cur['Re'], p.base['Re'])}, số đơn {pct(p.cur['orders'], p.base['orders'])}, ARPU {pct(p.cur['arpu'], p.base['arpu'])}")
    if moves:
        out.append("**Tình hình chung:** " + "; ".join(moves) + ".")
    if not one:
        prog = [f"{p.name} {num(p.month['achieved'] * 100, 1)}%" for p in P if p.month["progress"]]
        if prog:
            out.append("**Đạt target tháng:** " + " · ".join(prog) + ".")
    for p in P:
        reds = [t for f, t, _ in p.alerts if f == "red" and "target tháng" not in t]
        if reds:
            out.append(f"**{'Cần xử lý' if one else p.name}:** " + "; ".join(reds[:2]) + ".")
    for p in P:
        tot, btot = sum(x.spend or 0 for x in p.ads), sum(x.b_spend or 0 for x in p.ads)
        c = chg(tot, btot)
        if c is not None and abs(c) >= 30:
            out.append(f"**{nm(p)}Chi quảng cáo {pct(tot, btot)}:** " + ", ".join(f"{x.key} {pct(x.spend, x.b_spend)}" for x in p.ads) + ".")
    chk = [(t if one else f"{p.name}: {t}") for p in P for f, t, _ in p.alerts if f in ("blue", "na")]
    if chk:
        out.append("**Số liệu cần kiểm:** " + "; ".join(chk[:3]) + ".")
    return out


def write(rep: dict) -> Path:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    f = OUT_DIR / rep["fname"]
    f.write_text(rep["md"], encoding="utf-8")
    return f


# ── gửi ──────────────────────────────────────────────────────────
def split_chunks(md: str, limit: int) -> list[str]:
    parts, cur = [], ""
    for block in md.split("\n## "):
        block = block if not parts and not cur else "## " + block
        while len(block) > limit:
            cut = block.rfind("\n", 0, limit)
            cut = cut if cut > 0 else limit
            if cur:
                parts.append(cur)
                cur = ""
            parts.append(block[:cut])
            block = block[cut:].lstrip("\n")
        if len(cur) + len(block) + 1 > limit and cur:
            parts.append(cur)
            cur = block
        else:
            cur = cur + ("\n" if cur else "") + block
    if cur:
        parts.append(cur)
    return parts


def target_chats(client, g: dict, chat: str | None) -> list:
    from chat_bot import api  # noqa: PLC0415
    if chat:
        return [chat]
    pc = g.get("post_chats", "groups")
    if isinstance(pc, list):
        return pc
    return [api.chat_id_of(c) for c in client.chats() if api.chat_kind_of(c) not in {"private", "direct", "dm", "personal"}]


def send(rep: dict, chat: str | None = None) -> None:
    from chat_bot import api  # noqa: PLC0415
    client = api.BotClient()
    if not client.token.startswith("eupbot_"):
        raise SystemExit("Chưa có token bot: mở config/chat-bot-credentials.json, thay DAN_TOKEN_BOT_VAO_DAY bằng token dạng eupbot_… rồi chạy lại.")
    limit = int(client.cfg.get("max_message_chars", 3400))
    chats = target_chats(client, rep["group"], chat)
    if not chats:
        raise SystemExit("Bot chưa ở nhóm nào — thêm bot vào nhóm nhận báo cáo trước (Danh sách thành viên → Thêm bot).")
    import hashlib  # noqa: PLC0415
    # khoá chống gửi trùng gồm cả dấu vân tay nội dung: chạy lại y nguyên thì không đăng trùng, sửa khuôn/số thì gửi được bản mới
    key = f"kqkd/{rep['group']['slug']}/{rep['day']}/{hashlib.sha1(rep['text'].encode('utf-8')).hexdigest()[:10]}"
    mode = rep["group"].get("full_report", "file")
    for cid in chats:
        if mode == "file":
            fid = upload_file(client, cid, rep["fname"], rep["md"].encode("utf-8"), "text/markdown")
            post(client, cid, rep["text"][:limit], key=f"{key}/{cid}/summary+file", file_ids=[fid])
        else:
            res = post(client, cid, rep["text"][:limit], key=f"{key}/{cid}/summary")
            if mode == "thread":
                seq = (res or {}).get("seq") if isinstance(res, dict) else None
                for i, part in enumerate(split_chunks(rep["md"], limit)):
                    post(client, cid, part, key=f"{key}/{cid}/full/{i}", thread_seq=seq)
        print(f"Đã gửi vào chat {cid}")


def upload_file(client, chat_id, name: str, data: bytes, mime: str) -> str:
    """Đính kèm file (đo 17/11/2026): POST /bot/v1/files {chat_id, file_name, mime, size} → {file_id, url (PUT ký sẵn, sống 10 phút)}
    → PUT nội dung lên url (Content-Type = mime) → POST /bot/v1/files/<id>/complete → status 'ready'. Rồi gửi tin kèm file_ids."""
    import urllib.request  # noqa: PLC0415
    slot = client._call("POST", "/bot/v1/files", {"chat_id": chat_id, "file_name": name, "mime": mime, "size": len(data)})
    req = urllib.request.Request(slot["url"], data=data, method="PUT",
                                 headers={"Content-Type": slot.get("content_type") or mime, "Content-Length": str(len(data))})
    with urllib.request.urlopen(req, timeout=60):
        pass
    done = client._call("POST", f"/bot/v1/files/{slot['file_id']}/complete", {})
    if (done or {}).get("status") != "ready":
        raise SystemExit(f"Tải file lên chưa xong (trạng thái {done!r})")
    return slot["file_id"]


def post(client, chat_id, text: str, *, key: str, thread_seq=None, file_ids=None):
    """Gửi tin; client_msg_id = UUID v5 từ key → chạy lại cùng ngày không đăng trùng."""
    import uuid  # noqa: PLC0415
    body: dict = {"text": text, "client_msg_id": str(uuid.uuid5(uuid.NAMESPACE_URL, key))}
    if thread_seq is not None:
        body["thread_seq"] = thread_seq
    if file_ids:
        body["file_ids"] = file_ids
    return client._call("POST", f"/bot/v1/chats/{chat_id}/messages", body)


def refresh(products: list[str]) -> None:
    for c in products:
        print(f"Kéo số mới cho {c} …", flush=True)
        subprocess.run([sys.executable, str(ROOT / "scripts" / "refresh_data.py"), "--product", c, "--include", "fx,paid_ads,powerbi",
                        "--skip", "Meta — placement,TikTok — placement"], cwd=ROOT)


def scheduled(group: str, force: bool) -> None:
    cfg = load_cfg()
    g = cfg["groups"][group]
    stamp = STATE / f"kqkd_{group}_last.json"
    today = date.today()
    if not force and stamp.exists() and json.loads(stamp.read_text(encoding="utf-8")).get("sent_on") == str(today):
        print("Hôm nay đã gửi — bỏ qua.")
        return
    refresh(g["products"])
    sch = g.get("schedule", {})
    at = datetime.combine(today, datetime.min.time()).replace(hour=int(sch.get("hour", 9)), minute=int(sch.get("minute", 0)))
    wait = (at - datetime.now()).total_seconds()
    if wait > 0 and not force:
        time.sleep(wait)
    # Chờ đủ số: Power BI chậm `lag_days` ngày (hôm nay 18 → phải có số ngày 16). Chưa đủ thì kéo lại Power BI
    # mỗi `retry_minutes` phút và LÙI giờ gửi; quá `deadline` vẫn chưa đủ → gửi ngày gần nhất đủ số kèm cảnh báo.
    w = load_cfg().get("wait_for_data", {})
    target = today - timedelta(days=int(w.get("lag_days", 2)))
    hh, mm = (int(x) for x in str(w.get("deadline", "15:00")).split(":"))
    deadline = datetime.combine(today, datetime.min.time()).replace(hour=hh, minute=mm)
    note = None
    while True:
        bis = {c: load_bi(c, {target.year}) for c in g["products"]}
        missing = [name_of(c) for c, b in bis.items() if not day_complete(b, target)]
        if not missing:
            day = target
            break
        if datetime.now() >= deadline or force:
            day = None
            note = (f"Power BI chưa về đủ doanh thu ngày {vn(target)} ({', '.join(missing)}) tới {datetime.now():%H:%M} "
                    f"— báo cáo này dùng ngày gần nhất đã đủ số.")
            break
        print(f"{datetime.now():%H:%M} chưa đủ doanh thu ngày {vn(target)} ({', '.join(missing)}) — lùi giờ gửi, "
              f"kéo lại Power BI sau {w.get('retry_minutes', 30)} phút.", flush=True)
        time.sleep(int(w.get("retry_minutes", 30)) * 60)
        for c in g["products"]:
            subprocess.run([sys.executable, str(ROOT / "scripts" / "powerbi_api_pull.py"), "--product", c,
                            "--start", str(target - timedelta(days=7)), "--end", str(today)], cwd=ROOT)
    rep = build(group, day, note=note)
    print(f"Đã ghi {write(rep)}")
    send(rep)
    STATE.mkdir(parents=True, exist_ok=True)
    stamp.write_text(json.dumps({"sent_on": str(today), "day": str(rep["day"])}), encoding="utf-8")


def install(group: str) -> None:
    g = load_cfg()["groups"][group]
    sch = g.get("schedule", {})
    t0 = datetime(2000, 1, 1, int(sch.get("hour", 9)), int(sch.get("minute", 0))) - timedelta(minutes=int(sch.get("refresh_lead_minutes", 40)))
    lbl = f"chat-bot.kqkd.{group.lower()}"
    args = [sys.executable, str(Path(__file__).resolve()), "--group", group, "scheduled"]
    if sys.platform == "win32":
        r = subprocess.run(["schtasks", "/Create", "/F", "/TN", lbl, "/TR", subprocess.list2cmdline(args), "/SC", "DAILY", "/ST", f"{t0:%H:%M}"],
                           capture_output=True, text=True)
        if r.returncode != 0:
            raise SystemExit(f"Đặt lịch lỗi: {r.stderr.strip()}")
        # Mặc định Windows dừng tác vụ khi máy rút sạc: lượt đang chờ số Power BI (có thể tới 15:00) bị giết giữa
        # chừng và báo cáo hôm đó không gửi (sự cố 23/12/2026). Cho chạy cả khi dùng pin + chạy bù khi máy thức dậy.
        ps = (f"$s = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable "
              f"-ExecutionTimeLimit (New-TimeSpan -Hours 12); Set-ScheduledTask -TaskName '{lbl}' -Settings $s | Out-Null")
        r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True)
        if r.returncode != 0:
            raise SystemExit(f"Chỉnh cài đặt lịch lỗi: {r.stderr.strip()}")
    elif sys.platform == "darwin":
        import os
        import plistlib
        log = Path.home() / "Library" / "Logs" / f"{lbl}.log"
        plist = {"Label": lbl, "ProgramArguments": args, "WorkingDirectory": str(ROOT), "StandardOutPath": str(log), "StandardErrorPath": str(log),
                 "EnvironmentVariables": {"PYTHONIOENCODING": "utf-8", "PATH": "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"},
                 "StartCalendarInterval": {"Hour": t0.hour, "Minute": t0.minute}}
        target = Path.home() / "Library" / "LaunchAgents" / f"{lbl}.plist"
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("wb") as fh:
            plistlib.dump(plist, fh)
        subprocess.run(["launchctl", "bootout", f"gui/{os.getuid()}/{lbl}"], capture_output=True)
        subprocess.run(["launchctl", "bootstrap", f"gui/{os.getuid()}", str(target)], check=True)
    else:
        print(f"Thêm vào crontab:  {t0.minute} {t0.hour} * * * cd '{ROOT}' && {subprocess.list2cmdline(args)}")
        return
    print(f"Đã đặt lịch {lbl}: kéo số lúc {t0:%H:%M}, gửi lúc {int(sch.get('hour', 9)):02d}:{int(sch.get('minute', 0)):02d} mỗi ngày. Máy phải mở và có mạng.")


def uninstall(group: str) -> None:
    lbl = f"chat-bot.kqkd.{group.lower()}"
    if sys.platform == "win32":
        subprocess.run(["schtasks", "/Delete", "/F", "/TN", lbl], capture_output=True)
    elif sys.platform == "darwin":
        import os
        subprocess.run(["launchctl", "bootout", f"gui/{os.getuid()}/{lbl}"], capture_output=True)
        (Path.home() / "Library" / "LaunchAgents" / f"{lbl}.plist").unlink(missing_ok=True)
    print(f"Đã gỡ {lbl}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--group", required=True, help="mã nhóm trong config/chat_bot_kqkd.json, vd HA-HC")
    ap.add_argument("cmd", choices=["preview", "send", "chats", "scheduled", "install", "uninstall"])
    ap.add_argument("--day", help="ngày báo cáo YYYY-MM-DD (mặc định: ngày mới nhất đủ doanh thu)")
    ap.add_argument("--chat", help="chat_id nhận (mặc định: post_chats của nhóm)")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    if a.group not in load_cfg()["groups"]:
        raise SystemExit(f"Không có nhóm {a.group} trong {CFG_PATH.relative_to(ROOT)}")
    day = date.fromisoformat(a.day) if a.day else None
    if a.cmd == "preview":
        rep = build(a.group, day)
        print(f"Đã ghi {write(rep)}\n\n{rep['text']}")
    elif a.cmd == "send":
        rep = build(a.group, day)
        write(rep)
        send(rep, a.chat)
    elif a.cmd == "chats":
        from chat_bot import api  # noqa: PLC0415
        for c in api.BotClient().chats():
            print(api.chat_id_of(c), api.chat_kind_of(c), c.get("title") or c.get("name") or "")
    elif a.cmd == "scheduled":
        scheduled(a.group, a.force)
    elif a.cmd == "install":
        install(a.group)
    else:
        uninstall(a.group)


if __name__ == "__main__":
    main()
