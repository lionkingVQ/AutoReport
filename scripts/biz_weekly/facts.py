#!/usr/bin/env python3
"""facts.py — bộ tính số của BÁO CÁO KINH DOANH TUẦN cho một NHÓM app.

Đọc Business Metrics qua CHÍNH bộ đọc + cổng của `scripts/ua_weekly/build_bus.py`
(`collect(P, products)` → `verify` → `payload`) nên số khớp tuyệt đối với tab Business của báo
cáo UA tuần và bảng danh mục. Không có bộ đọc thứ hai trên cùng cây file.

Ghi `Portfolio/Audited/biz-weekly/<tuần>/<nhóm>_facts.json` gồm, cho từng app và cả nhóm:
  * headline: Re · IAP · Admob · Mobile · Web · Số đơn · User tổng/Ads/Organic · %CR_Tổng ·
    ARPPU · ME (7 khoản) · Me/Re · Me/Re NoAdmob · Lợi nhuận ròng · CPI · LTV proxy
    × (cur / pop / yoy) và Δ%.
  * phân rã Δ Re = ΔAdmob + ΔWeb + ΔTransfer, ΔTransfer = Δ do User + Δ do CR + Δ do ARPPU
    (chuỗi tuần tự của skill BA Marketing §8 — cộng KHÍT, không có phần dư).
  * CR mix-vs-rate theo ô nền tảng × thị trường (tỷ trọng user dịch hay CR trong ô đổi).
  * ARPPU mix-vs-price theo gói (cơ cấu gói dịch hay giá/đơn của gói đổi).
  * top ô nền tảng × thị trường theo đóng góp Δ Re · theo nền tảng · theo thị trường.
  * chi phí theo khoản · xu hướng N tuần · độ tươi dữ liệu user · tín hiệu đối chiếu
    (chi paid theo kênh, lượt cài store theo nguồn, action log).
  * cờ: biến động vượt `breakdown_pct` / `leader_pct` (config/routines/biz_weekly.json).

Dùng:
    python scripts/biz_weekly/facts.py --group <nhóm> --week 2026-W37
    python scripts/biz_weekly/facts.py --group <nhóm>            # tuần ISO vừa xong

PRODUCT-AGNOSTIC: nhóm app, ngưỡng và người yêu cầu đọc từ `config/routines/biz_weekly.json`.
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import os
import sys
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CONFIG = ROOT / "config" / "routines" / "biz_weekly.json"
PERIODS = ("cur", "pop", "yoy")

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")


def load_group(name: str) -> tuple[dict, dict]:
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    groups = cfg.get("groups") or {}
    if name not in groups:
        raise SystemExit(f"[biz_weekly] không có nhóm {name!r} trong {CONFIG.relative_to(ROOT)} "
                         f"(đang có: {', '.join(groups) or 'không nhóm nào'})")
    return groups[name], cfg.get("thresholds") or {}


def _bootstrap(products: list) -> None:
    """Nạp bộ đọc của ua_weekly. `common.py` giải đường dẫn một sản phẩm LÚC NẠP, nên cần một
    mã hợp lệ trước khi import; `build_bus._rebind` trỏ lại từng sản phẩm khi đọc."""
    os.environ.setdefault("PROJECT_CODE", products[0])
    for p in (ROOT / "scripts", ROOT / "scripts" / "ua_weekly"):
        if str(p) not in sys.path:
            sys.path.insert(0, str(p))


# ───────────────────────────────────────────────────────────── kỳ báo cáo
WEEKDAY = {"monday": 0, "tuesday": 1, "wednesday": 2, "thursday": 3, "friday": 4,
           "saturday": 5, "sunday": 6}


def _minus_year(d: date) -> date:
    try:
        return d.replace(year=d.year - 1)
    except ValueError:              # 29/02 → 28/02 năm trước
        return date(d.year - 1, 2, 28)


def biz_week_class(Period, yoy_mode: str = "calendar"):
    """Tuần báo cáo theo ngày bắt đầu KHAI trong config (`week_start`), vd Chủ nhật → Thứ 7.

    Kế thừa `ua_weekly.period.Period` ở chế độ khoảng ngày (build_bus đọc được nguyên như cũ).
    Cùng kỳ theo `yoy_mode` của nhóm:
      * `calendar` — CÙNG NGÀY DƯƠNG LỊCH năm trước (Leader MKT chốt 26/09/2026): 13–19/09/2026 so
        với 13–19/09/2025. Mốc cố định theo ngày (9.9, 11.11, Tết dương) rơi đúng vào kỳ so sánh;
        đổi lại, thứ trong tuần của hai kỳ lệch nhau 1–2 ngày.
      * `weeks52` — lùi 364 ngày, giữ đúng thứ trong tuần.
    Chuỗi xu hướng là các tuần CÙNG ngày bắt đầu, không phải tuần ISO."""
    from dataclasses import dataclass

    @dataclass(frozen=True)
    class BizWeek(Period):
        @property
        def yoy(self):
            if yoy_mode == "weeks52":
                return self.start - timedelta(days=364), self.end - timedelta(days=364)
            return _minus_year(self.start), _minus_year(self.end)

        def yoy_period(self) -> "BizWeek":
            a, b = self.yoy
            return BizWeek.from_range(f"{a.isoformat()}:{b.isoformat()}")

        def shift(self, days: int) -> "BizWeek":
            a, b = self.start + timedelta(days=days), self.end + timedelta(days=days)
            return BizWeek.from_range(f"{a.isoformat()}:{b.isoformat()}")

        @property
        def trend_weeks(self) -> list:
            return [self.shift(-7 * k).label for k in range(TREND_N - 1, -1, -1)]

        def as_meta(self) -> dict:
            m = Period.as_meta(self)
            m.update({"week": self.label, "mode": "tuan_tu_ngay", "yoy_mode": yoy_mode,
                      "yoy": [d.isoformat() for d in self.yoy],
                      "weeks": self.trend_weeks, "cur": [d.isoformat() for d in self.cur],
                      "pop": [d.isoformat() for d in self.pop]})
            return m

    return BizWeek


TREND_N = 8


def resolve_period(Period, spec: str | None, week_start: str, today: date | None = None,
                   yoy_mode: str = "calendar"):
    """`spec`: None (tuần gần nhất đã xong), ngày bắt đầu `YYYY-MM-DD`, hoặc khoảng `a:b`.
    `week_start = monday` giữ tuần ISO như cũ (mã `2026-W37` vẫn nhận)."""
    if week_start == "monday":
        return Period.from_iso_week(spec) if spec else Period.latest_complete(today)
    BW = biz_week_class(Period, yoy_mode)
    if spec and ":" in spec:
        return BW.from_range(spec)
    if spec:
        a = date.fromisoformat(spec)
        if a.weekday() != WEEKDAY[week_start]:
            raise SystemExit(f"[biz_weekly] {spec} không phải {week_start} — tuần báo cáo bắt đầu {week_start}.")
        return BW.from_range(f"{a.isoformat()}:{(a + timedelta(days=6)).isoformat()}")
    today = today or date.today()
    end_wd = (WEEKDAY[week_start] - 1) % 7            # ngày cuối tuần (vd Thứ 7 khi bắt đầu Chủ nhật)
    back = (today.weekday() - end_wd) % 7 or 7        # tuần phải KẾT THÚC trước hôm nay
    b = today - timedelta(days=back)
    return BW.from_range(f"{(b - timedelta(days=6)).isoformat()}:{b.isoformat()}")


def week_label_vn(label: str) -> str:
    """`2026-09-13_2026-09-19` → `13/09–19/09`; mã ISO giữ nguyên."""
    if "_" in label:
        a, b = label.split("_")
        return f"{a[8:10]}/{a[5:7]}–{b[8:10]}/{b[5:7]}"
    return label


# ───────────────────────────────────────────────────────────── số học an toàn
def _add(a, b):
    if a is None:
        return b
    if b is None:
        return a
    return a + b


def _div(a, b):
    if a is None or b in (None, 0):
        return None
    return a / b


def _sub(a, b):
    if a is None or b is None:
        return None
    return a - b


def pct(cur, base):
    if cur is None or base in (None, 0):
        return None
    return (cur - base) / abs(base) * 100


# ───────────────────────────────────────────────────────────── gom lát
CELL_FIELDS = ("re", "iap", "admob", "mobile", "web", "transfer", "orders", "orders_app",
               "users", "users_ads", "users_org", "me", "me_ads_i", "me_ads_ni", "me_tax")


def _sum_rows(rows: list, fields) -> dict:
    out = {f: {p: None for p in PERIODS} for f in fields}
    for row in rows:
        for f in fields:
            v = row.get(f) or {}
            for p in PERIODS:
                out[f][p] = _add(out[f][p], v.get(p))
    return out


def cells_of(res: dict, code: str, plat: str | None = None, mkt: str | None = None) -> list:
    out = []
    for key, row in res["cells"].items():
        c, pl, mk = key.split("|")
        if c != code or (plat and pl != plat) or (mkt and mk != mkt):
            continue
        out.append(row)
    return out


def base_block(res: dict, code: str) -> dict:
    """Mọi trường cộng được của một app: lát ô + chi phí cấp thị trường + cấp sản phẩm."""
    b = _sum_rows(cells_of(res, code), CELL_FIELDS)
    mk = [r for k, r in res["markets"].items() if k.split("|")[0] == code]
    pr = [r for k, r in res["products"].items() if k.split("|")[0] == code]
    b.update(_sum_rows(mk, ("me_book", "me_brand")))
    b.update(_sum_rows(pr, ("me_tool", "me_hr")))
    b["me_market"] = _sum_rows(mk, ("me",))["me"]
    b["me_product"] = _sum_rows(pr, ("me",))["me"]
    b["me_total"] = {p: _add(_add(b["me"][p], b["me_market"][p]), b["me_product"][p])
                     for p in PERIODS}
    return b


def derive(b: dict) -> dict:
    """Chỉ số dẫn xuất, công thức theo nguồn (terminology + revenue-scope.md)."""
    d = {}
    for p in PERIODS:
        g = {f: b[f][p] for f in b}
        arppu_num = _add(_add(g["iap"], g["mobile"]), g["web"])
        d.setdefault("cr_tong", {})[p] = _div(g["orders"], g["users"])
        d.setdefault("arppu", {})[p] = _div(arppu_num, g["orders"])
        d.setdefault("cr_app", {})[p] = _div(g["orders_app"], g["users"])
        d.setdefault("arppu_app", {})[p] = _div(g["transfer"], g["orders_app"])
        d.setdefault("me_re", {})[p] = _div(g["me_total"], g["re"])
        d.setdefault("me_re_noadmob", {})[p] = _div(g["me_total"], _sub(g["re"], g["admob"]))
        d.setdefault("net", {})[p] = _sub(_sub(g["re"], g["admob"]), g["me_total"])
        d.setdefault("cpi_ads", {})[p] = _div(g["me_ads_i"], g["users_ads"])
        d.setdefault("cpi_tong", {})[p] = _div(g["me_total"], g["users"])
        d.setdefault("ltv_proxy", {})[p] = _div(g["transfer"], g["users"])
        d.setdefault("share_ads", {})[p] = _div(g["users_ads"], g["users"])
        #: hiệu quả chi Ads đo trên ĐƠN, không trên lượt cài — CPI tăng mà chi phí mỗi đơn giảm
        #: thì user đắt hơn đang mua nhiều hơn (phản biện The Evil 25/09/2026)
        d.setdefault("cpo_ads", {})[p] = _div(g["me_ads_i"], g["orders"])
        d.setdefault("re_per_me_ads", {})[p] = _div(g["re"], g["me_ads_i"])
    return d


#: chỉ số có `ME Tool` / `Lương NS` trong mẫu — kỳ nào nguồn không có hai khoản đó thì so với kỳ
#: đó là so hai phạm vi chi phí khác nhau (đo 25/09/2026: Overhead 2025 không có cả hai khoản)
COST_SCOPE_METRICS = ("me_total", "me_re", "me_re_noadmob", "net", "cpi_tong")


def mask_cost_scope(block: dict) -> dict:
    """Xoá kỳ so sánh của chỉ số chi phí khi kỳ đó thiếu khoản cấp sản phẩm mà kỳ cur có."""
    prod = block.get("me_product") or {}
    for p in ("pop", "yoy"):
        if prod.get("cur") is not None and prod.get(p) is None:
            for m in COST_SCOPE_METRICS:
                if m in block:
                    block[m][p] = None
            block.setdefault("_khong_cung_pham_vi_chi_phi", []).append(p)
    return block


def with_delta(block: dict) -> dict:
    out = {}
    for f, v in block.items():
        if f.startswith("_"):
            out[f] = v
            continue
        out[f] = dict(v)
        out[f]["d_pop"] = pct(v.get("cur"), v.get("pop"))
        out[f]["d_yoy"] = pct(v.get("cur"), v.get("yoy"))
    return out


# ───────────────────────────────────────────────────────────── phân rã
def decomp_re(b: dict, base: str) -> dict | None:
    """Δ Re (cur − base) = ΔAdmob + ΔWeb + ΔUser + ΔCR + ΔARPPU (Transfer = U × CR_app × ARPPU_app)."""
    g1 = {f: b[f]["cur"] for f in b}
    g0 = {f: b[f][base] for f in b}
    if g1["re"] is None or g0["re"] is None:
        return None
    u0, u1 = g0["users"] or 0, g1["users"] or 0
    o0, o1 = g0["orders_app"] or 0, g1["orders_app"] or 0
    t0, t1 = g0["transfer"] or 0, g1["transfer"] or 0
    cr0 = o0 / u0 if u0 else 0
    cr1 = o1 / u1 if u1 else 0
    a0 = t0 / o0 if o0 else 0
    a1 = t1 / o1 if o1 else 0
    d_u = (u1 - u0) * cr0 * a0
    d_cr = u1 * (cr1 - cr0) * a0
    d_a = u1 * cr1 * (a1 - a0)
    d_tr = t1 - t0
    parts = {
        "admob": (g1["admob"] or 0) - (g0["admob"] or 0),
        "web": (g1["web"] or 0) - (g0["web"] or 0),
        "user": d_u, "cr": d_cr, "arppu": d_a,
        # transfer không khép U×CR×ARPPU khi một kỳ có đơn app mà không có user (hoặc ngược lại)
        "du_transfer": d_tr - (d_u + d_cr + d_a),
    }
    total = g1["re"] - g0["re"]
    parts["du_re"] = total - (parts["admob"] + parts["web"] + d_tr)
    return {"total": total, "parts": parts,
            "share": {k: (v / total * 100 if total else None) for k, v in parts.items()}}


def decomp_re_orders(b: dict, base: str) -> dict | None:
    """Phân rã của BẢN SỚM (User tổng tuần báo cáo chưa về đủ): Transfer = đơn app × ARPPU_app,
    nên Δ Re = ΔAdmob + ΔWeb + Δ do Số đơn + Δ do ARPPU — không đụng tới User tổng."""
    g1 = {f: b[f]["cur"] for f in b}
    g0 = {f: b[f][base] for f in b}
    if g1["re"] is None or g0["re"] is None:
        return None
    o0, o1 = g0["orders_app"] or 0, g1["orders_app"] or 0
    t0, t1 = g0["transfer"] or 0, g1["transfer"] or 0
    a0 = t0 / o0 if o0 else 0
    a1 = t1 / o1 if o1 else 0
    d_o = (o1 - o0) * a0
    d_a = o1 * (a1 - a0)
    d_tr = t1 - t0
    parts = {"admob": (g1["admob"] or 0) - (g0["admob"] or 0),
             "web": (g1["web"] or 0) - (g0["web"] or 0),
             "user": None, "cr": None, "don": d_o, "arppu": d_a,
             "du_transfer": d_tr - (d_o + d_a)}
    total = g1["re"] - g0["re"]
    parts["du_re"] = total - (parts["admob"] + parts["web"] + d_tr)
    return {"total": total, "parts": parts, "kieu": "don_x_arppu",
            "share": {k: (v / total * 100 if (total and v is not None) else None) for k, v in parts.items()}}


#: chỉ số phụ thuộc `User tổng` — ở BẢN SỚM (nguồn chưa về đủ user của tuần báo cáo) kỳ cur để trống
#: thay vì in một con số thiếu ~75% user (đo sáng Thứ 2 28/09/2026: MJ 21/09 mới có 687/≈2.900 user)
USER_METRICS = ("users", "users_ads", "users_org", "cr_tong", "cr_app", "cpi_ads", "cpi_tong",
                "ltv_proxy", "share_ads")
_ROW_USER_KEYS = ("users_cur", "cr_cur", "users_ads_cur", "cpi_ads_cur")


def mask_early(out: dict, blocks: dict) -> None:
    """Bản sớm: xoá mọi giá trị kỳ cur dựa trên `User tổng`, thay phân rã User × CR × ARPPU bằng
    Số đơn × ARPPU. Kỳ so sánh giữ nguyên (đã đủ ngày — run.py kiểm trước)."""
    def head(h):
        for m in USER_METRICS:
            if m in h:
                h[m] = {**h[m], "cur": None, "d_pop": None, "d_yoy": None}
    for code, e in out["products"].items():
        head(e["headline"])
        e["decomp"] = {base: decomp_re_orders(blocks[code], base) for base in ("pop", "yoy")}
        e["cr_mix_rate"] = {"pop": None, "yoy": None}
        for key in ("by_platform", "by_market", "by_market_yoy"):
            for r in e[key]:
                r.update({k: None for k in _ROW_USER_KEYS})
        for rows in e["top_cells"].values():
            for r in rows:
                r.update({k: None for k in _ROW_USER_KEYS})
        for v in e["cells_all"].values():
            if v.get("users"):
                v["users"] = {**v["users"], "cur": None}
        us = e["user_split"]
        us["cur"] = {k: None for k in us["cur"]}
        us["d_pop"] = {k: None for k in us["d_pop"]}
        us["d_yoy"] = {k: None for k in us["d_yoy"]}
        for r in e["daily"]["cur"]:
            r["user"] = None
    head(out["group"]["headline"])
    g = {f: {p: None for p in PERIODS} for f in next(iter(blocks.values()))}
    for b in blocks.values():
        for f, v in b.items():
            for p in PERIODS:
                g[f][p] = _add(g[f][p], v[p])
    out["group"]["decomp"] = {base: decomp_re_orders(g, base) for base in ("pop", "yoy")}
    for rows in out["trend"]["products"].values():
        rows[-1].update({"users": None, "cr_tong": None, "users_ads": None, "cpi_ads": None,
                         "cr_app": None})
    out["_ban_som"] = {
        "ngay_thieu_user": {c: e["freshness"]["ngay_thieu_user"] for c, e in out["products"].items()},
        "chi_so_cho": list(USER_METRICS)}


def cr_mix_rate(res: dict, code: str, base: str) -> dict | None:
    """CR_app = Σ w_i · CR_i theo ô (nền tảng × thị trường, chỉ ô app).
    Mix = Σ (w1 − w0)·CR0_i · Rate = Σ w1·(CR1_i − CR0_i). Cộng khít = CR1 − CR0."""
    rows = [(k, r) for k, r in res["cells"].items()
            if k.startswith(code + "|") and k.split("|")[1] != "Web"]
    U1 = sum(((r.get("users") or {}).get("cur") or 0) for _, r in rows)
    U0 = sum(((r.get("users") or {}).get(base) or 0) for _, r in rows)
    if not U1 or not U0:
        return None
    mix = rate = 0.0
    per = []
    for k, r in rows:
        u1 = (r.get("users") or {}).get("cur") or 0
        u0 = (r.get("users") or {}).get(base) or 0
        o1 = (r.get("orders_app") or {}).get("cur") or 0
        o0 = (r.get("orders_app") or {}).get(base) or 0
        c1 = o1 / u1 if u1 else 0
        c0 = o0 / u0 if u0 else 0
        w1, w0 = u1 / U1, u0 / U0
        m, rt = (w1 - w0) * c0, w1 * (c1 - c0)
        mix += m
        rate += rt
        per.append({"o": k, "w_cur": w1, "w_base": w0, "cr_cur": c1, "cr_base": c0,
                    "mix": m, "rate": rt})
    per.sort(key=lambda x: -abs(x["mix"] + x["rate"]))
    O1 = sum(((r.get("orders_app") or {}).get("cur") or 0) for _, r in rows)
    O0 = sum(((r.get("orders_app") or {}).get(base) or 0) for _, r in rows)
    return {"cr_cur": O1 / U1, "cr_base": O0 / U0, "mix": mix, "rate": rate, "top": per[:5]}


def arppu_mix_price(bb, data, code: str, base: str) -> dict | None:
    """ARPPU (IAP + Transfer theo sổ gói) = Σ s_k · p_k theo gói.
    Mix = Σ (s1 − s0)·p0 · Price = Σ s1·(p1 − p0). Chỉ gói có đơn ở cả hai kỳ vào phần giá."""
    win = bb.pkg_windows(data, code)
    if not win:
        return None
    i1, i0 = 0, PERIODS.index(base)
    by_pkg: dict = {}
    for (_mkt, _plat, sub), v in win.items():
        g = by_pkg.setdefault(sub, [0.0, 0.0, 0.0, 0.0])
        g[0] += v[i1] or 0
        g[1] += v[3 + i1] or 0
        g[2] += v[i0] or 0
        g[3] += v[3 + i0] or 0
    O1 = sum(g[1] for g in by_pkg.values())
    O0 = sum(g[3] for g in by_pkg.values())
    R1 = sum(g[0] for g in by_pkg.values())
    R0 = sum(g[2] for g in by_pkg.values())
    if not O1 or not O0:
        return None
    mix = price = 0.0
    rows = []
    for sub, (r1, o1, r0, o0) in by_pkg.items():
        s1, s0 = o1 / O1, o0 / O0
        p1 = r1 / o1 if o1 else None
        p0 = r0 / o0 if o0 else None
        # gói mới xuất hiện / biến mất: toàn bộ là mix, định giá theo giá kỳ còn lại
        m = (s1 - s0) * (p0 if p0 is not None else (p1 or 0))
        pr = s1 * (p1 - p0) if (p1 is not None and p0 is not None) else 0.0
        mix += m
        price += pr
        rows.append({"goi": sub, "don_cur": o1, "don_base": o0, "re_cur": r1, "re_base": r0,
                     "share_cur": s1, "share_base": s0, "gia_cur": p1, "gia_base": p0,
                     "mix": m, "price": pr})
    rows.sort(key=lambda x: -(x["re_cur"] + x["re_base"]))
    a1, a0 = R1 / O1, R0 / O0
    return {"arppu_cur": a1, "arppu_base": a0, "mix": mix, "price": price,
            "du": (a1 - a0) - (mix + price), "goi": rows[:8]}


def contrib_table(res: dict, code: str, key_fn, base: str, limit: int | None = None) -> list:
    """Gom lát app theo `key_fn(plat, mkt)`, xếp theo |Δ Re| so với `base`."""
    groups: dict = {}
    for key, row in res["cells"].items():
        c, pl, mk = key.split("|")
        if c != code:
            continue
        groups.setdefault(key_fn(pl, mk), []).append(row)
    total_d = 0.0
    out = []
    for g, rows in groups.items():
        s = _sum_rows(rows, ("re", "users", "orders", "orders_app", "transfer", "iap",
                             "mobile", "web", "users_ads", "me", "me_ads_i"))
        r1, r0 = s["re"]["cur"] or 0, s["re"][base] or 0
        total_d += r1 - r0
        out.append({"o": g, "re_cur": r1, "re_base": r0, "d_re": r1 - r0,
                    "users_cur": s["users"]["cur"], "users_base": s["users"][base],
                    "cr_cur": _div(s["orders"]["cur"], s["users"]["cur"]),
                    "cr_base": _div(s["orders"][base], s["users"][base]),
                    "arppu_cur": _div(_add(_add(s["iap"]["cur"], s["mobile"]["cur"]), s["web"]["cur"]),
                                      s["orders"]["cur"]),
                    "arppu_base": _div(_add(_add(s["iap"][base], s["mobile"][base]), s["web"][base]),
                                       s["orders"][base]),
                    "me_cur": s["me"]["cur"], "me_base": s["me"][base],
                    "orders_cur": s["orders"]["cur"], "orders_base": s["orders"][base],
                    "iap_cur": s["iap"]["cur"], "iap_base": s["iap"][base],
                    "mobile_cur": s["mobile"]["cur"], "mobile_base": s["mobile"][base],
                    "web_cur": s["web"]["cur"], "web_base": s["web"][base],
                    "users_ads_cur": s["users_ads"]["cur"], "users_ads_base": s["users_ads"][base],
                    "cpi_ads_cur": _div(s["me_ads_i"]["cur"], s["users_ads"]["cur"]),
                    "cpi_ads_base": _div(s["me_ads_i"][base], s["users_ads"][base]),
                    #: ô dưới SMALL_ORDERS đơn ở cả hai kỳ = nhiễu, không phải cơ chế
                    "mau_nho": max(s["orders"]["cur"] or 0, s["orders"][base] or 0) < SMALL_ORDERS})
    for r in out:
        r["share_d"] = (r["d_re"] / total_d * 100) if total_d else None
        r["d_pct"] = pct(r["re_cur"], r["re_base"])
    out.sort(key=lambda x: -abs(x["d_re"]))
    return out[:limit] if limit else out


# ───────────────────────────────────────────────────────────── đối chiếu ngoài BM
RAW_COLS = ("Re", "IAP", "Admob", "Mobile", "Web", "Số đơn", "User tổng", "User Ads", "User Organic",
            "New User Tổng", "Returning User", "ME Ads Install")
_RAW_CACHE: dict = {}


def raw_daily(bb, code: str, lo: date, hi: date):
    """Dòng NGÀY × thị trường × nền tảng của một app trong [lo, hi], đọc qua ĐÚNG bộ chọn file của
    build_bus (`_scan_files` + `ebm.find_bm_files`: file cả-năm thắng file quý, bỏ file lạ) — không
    glob riêng, vì glob thô cộng trùng file cả-năm với file quý và nhặt cả file `_camp*`.
    Dùng cho các cột build_bus không mang vào gói (`New User Tổng`, `Returning User`) và chuỗi ngày."""
    import pandas as pd
    key = (code, lo, hi)
    if key in _RAW_CACHE:
        return _RAW_CACHE[key]
    from period import Period
    bb._rebind(code)
    dummy = bb.Data(Period.from_date(lo))
    frames = []
    years = range(lo.year, hi.year + 1)
    for (mkt, plat), yrs in sorted(bb._scan_files(code, dummy).items()):
        for y in sorted(yrs):
            if y not in years:
                continue
            for f in bb.ebm.find_bm_files(mkt, plat, y):
                df = pd.read_csv(f, encoding="utf-8") if f.suffix == ".csv" else pd.read_excel(f)
                if "Date" not in df.columns:
                    continue
                df["Date"] = pd.to_datetime(df["Date"], errors="coerce", format="mixed")
                df = df[(df["Date"] >= pd.Timestamp(lo)) & (df["Date"] <= pd.Timestamp(hi))]
                cols = [c for c in RAW_COLS if c in df.columns]
                df = df[["Date"] + cols].copy()
                for c in cols:
                    df[c] = pd.to_numeric(df[c], errors="coerce")
                df["mkt"], df["plat"] = mkt, plat
                frames.append(df)
    out = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(columns=["Date", "mkt", "plat", *RAW_COLS])
    _RAW_CACHE[key] = out
    return out


def freshness(bb, code: str, a: date, b: date) -> dict:
    """Ngày nào trong kỳ `User tổng` CHƯA về đủ (nguồn trễ ~5 ngày — đo 25/09/2026).

    Ô thị trường nhỏ vốn trống `User tổng` quanh năm, nên đếm ô trống thô sẽ báo oan. Dấu hiệu
    trễ thật (đo trên ngày 20/09): số ô trống nhảy lên ≥ một nửa số dòng app VÀ tổng user của
    ngày tụt dưới một nửa trung vị các ngày trong kỳ. Ngày nào dính một trong hai là thiếu.
    """
    df = raw_daily(bb, code, a, b)
    df = df[df["plat"].isin(["iOS", "Adr"])]
    days = {}
    for d, grp in df.groupby(df["Date"].dt.strftime("%Y-%m-%d")):
        days[d] = [len(grp), int(grp["User tổng"].isna().sum()), float(grp["User tổng"].fillna(0).sum())]
    users = sorted(v[2] for v in days.values())
    med = users[len(users) // 2] if users else 0
    out = {d: {"dong": n, "trong_user": m, "user": u} for d, (n, m, u) in sorted(days.items())}
    bad = [d for d, v in out.items()
           if (v["dong"] and v["trong_user"] >= v["dong"] / 2) or (med and v["user"] < med / 2)]
    missing = [(a + timedelta(days=i)).isoformat() for i in range((b - a).days + 1)
               if (a + timedelta(days=i)).isoformat() not in out]
    return {"ngay": out, "ngay_thieu_user": sorted(bad + missing), "du": not (bad or missing),
            "trung_vi_user_ngay": med}


def user_split(bb, code: str, windows: dict) -> dict:
    """`User tổng` = `New User Tổng` + `Returning User` theo kỳ (cột build_bus không mang vào gói)."""
    out = {}
    for p, (a, b) in windows.items():
        df = raw_daily(bb, code, a, b)
        out[p] = {"new": float(df["New User Tổng"].sum()) if "New User Tổng" in df else None,
                  "returning": float(df["Returning User"].sum()) if "Returning User" in df else None}
    for k in ("new", "returning"):
        out.setdefault("d_pop", {})[k] = pct(out["cur"][k], out["pop"][k])
        out.setdefault("d_yoy", {})[k] = pct(out["cur"][k], out["yoy"][k])
    return out


def daily_series(bb, code: str, a: date, b: date) -> list:
    """Re / Số đơn / User tổng theo NGÀY (cả app, mọi thị trường) — để soi đỉnh ngày."""
    df = raw_daily(bb, code, a, b)
    g = df.groupby(df["Date"].dt.strftime("%Y-%m-%d"))[["Re", "Số đơn", "User tổng"]].sum()
    return [{"ngay": d, "re": float(r["Re"]), "don": float(r["Số đơn"]), "user": float(r["User tổng"])}
            for d, r in g.iterrows()]


RECONCILE_PCT = 10.0

#: tên kênh trong file Cleaned → khoá trong sổ độ phủ paid (scripts/paid_coverage.py)
LEDGER_KEYS = {"apple search ads": "asa", "google ads": "google_ads:campaign_daily",
               "tiktok ads": "tiktok", "facebook ads": "meta"}


def paid_by_channel(product, code: str, windows: dict, weeks: dict | None = None) -> dict:
    """Chi / install / CPI theo kênh từ `paid_ads_<MÃ>_all_cleaned.csv` (Extractor đã chuẩn hoá),
    kèm phân rã Δ CPI gộp (dòng install) = do cơ cấu kênh + do giá từng kênh, và chuỗi tuần.

    CPI gộp = Σ s_k · CPI_k (s_k = tỷ trọng install của kênh k). Cơ cấu = Σ (s1 − s0)·CPI0_k ·
    Giá = Σ s1·(CPI1_k − CPI0_k). Kênh mới/mất ở một kỳ: toàn bộ vào phần cơ cấu. Chỉ tính khi
    MỌI kênh phủ hết cả hai kỳ — thiếu kỳ là phân rã sai."""
    import pandas as pd
    f = product.raw_dir("UA", "Paid Ads", "Cleaned", code=code) / f"paid_ads_{code}_all_cleaned.csv"
    if not f.exists():
        return {"co_file": False}
    df = pd.read_csv(f, usecols=["date", "channel", "spend", "conversion", "type", "market"])
    df["date"] = df["date"].astype(str).str[:10]
    inst = df[df["type"] == "install"]
    last = df.groupby("channel")["date"].max().to_dict()
    # Độ phủ = max(ngày cuối có dòng, ngày cuối sổ độ phủ ghi OK). Kênh ngừng chi vài ngày cuối
    # kỳ thì ngày cuối có dòng tụt dù đã kéo đủ — chỉ sổ độ phủ phân biệt được hai chuyện đó.
    ledger_f = product.raw_dir("UA", "Paid Ads", code=code) / "_pull_coverage.json"
    try:
        ledger = (json.loads(ledger_f.read_text(encoding="utf-8")) or {}).get(code) or {}
    except (OSError, ValueError):
        ledger = {}
    for ch, key in LEDGER_KEYS.items():
        rec = ledger.get(key) or {}
        end = (rec.get("window") or {}).get("end")
        if end and rec.get("status") == "OK" and not rec.get("days_missing"):
            last[ch] = max(last.get(ch, ""), end)
    out = {"co_file": True, "ngay_cuoi": last, "kenh": {}, "cpi_decomp": {}, "tuan": {}}

    def agg(a, b, frame):
        w = frame[(frame["date"] >= a.isoformat()) & (frame["date"] <= b.isoformat())]
        g = w.groupby("channel").agg(spend=("spend", "sum"), install=("conversion", "sum"))
        days = w[w["spend"] > 0].groupby("channel")["date"].nunique().to_dict()
        n = (b - a).days + 1
        return {ch: {"spend": float(r.spend), "install": float(r.install),
                     "cpi": (float(r.spend) / float(r.install)) if r.install else None,
                     "ngay_co_so": int(days.get(ch, 0)), "ngay_ky": n}
                for ch, r in g.iterrows()}

    per = {p: agg(a, b, inst) for p, (a, b) in windows.items()}
    covered = {p: all(last.get(ch, "") >= b.isoformat() for ch in last
                      if (per[p].get(ch) or per["cur"].get(ch)))
               for p, (a, b) in windows.items()}
    for ch in sorted(set().union(*[set(v) for v in per.values()])):
        row = {p: per[p].get(ch, {"spend": 0.0, "install": 0.0, "cpi": None, "ngay_co_so": 0,
                                   "ngay_ky": (windows[p][1] - windows[p][0]).days + 1}) for p in windows}
        # Phủ kỳ = dữ liệu tới hết kỳ VÀ đủ ngày có chi trong kỳ. Ngày cuối đủ mà giữa kỳ thủng
        # (API trả 500 vài ngày) thì CPI tuần là số vài ngày đội lốt số cả tuần (The Evil 25/09/2026).
        row["phu_ky"] = (last.get(ch, "") >= windows["cur"][1].isoformat()
                         and row["cur"]["ngay_co_so"] >= row["cur"]["ngay_ky"])
        row["thung_ngay"] = {p: row[p]["ngay_ky"] - row[p]["ngay_co_so"] for p in windows}
        out["kenh"][ch] = row
    out["phu_ky"] = covered
    for base in ("pop", "yoy"):
        if not (covered["cur"] and covered[base]):
            out["cpi_decomp"][base] = None
            continue
        # kênh chi mà KHÔNG ghi nhận install nào ở cả hai kỳ (vd TikTok MH) không có CPI — tách ra,
        # nếu không phần chi của nó lọt vào CPI gộp thành một phần dư không tên
        # Kênh có chi mà 0 install TRONG MỘT KỲ không có CPI ở kỳ đó — bỏ chi của nó khỏi CPI gộp của
        # chính kỳ đó (không thì CPI gộp ≠ Σ tỷ trọng × CPI kênh và phân rã có phần dư — phản biện 26/09)
        c1 = {k: v for k, v in per["cur"].items() if v.get("install")}
        c0 = {k: v for k, v in per[base].items() if v.get("install")}
        zero = sorted((set(per["cur"]) - set(c1)) | (set(per[base]) - set(c0)))
        chi_khong_install = {p_: sum(v.get("spend", 0) for k, v in per[p_].items() if not v.get("install"))
                             for p_ in ("cur", base)}
        # kênh có ở kỳ gốc mà dữ liệu dừng trước cuối kỳ hiện tại = CHƯA KÉO, không phải "không chi"
        active = set().union(*[set(v) for v in per.values()])
        full = lambda p_, ch_: (per[p_].get(ch_) or {}).get("ngay_co_so", 0) >= (per[p_].get(ch_) or {}).get("ngay_ky", 99)
        if (any(last.get(ch, "") < windows["cur"][1].isoformat() for ch in active)
                # kênh có chi ở kỳ nào thì kỳ đó phải đủ ngày; kỳ KHÔNG có đồng chi nào = kênh chưa chạy
                # (cơ cấu kênh đổi thật, vào phần "cơ cấu"), khác với kỳ có chi mà thủng vài ngày
                or any(not full(p_, ch) for ch in active for p_ in ("cur", base)
                       if (per[p_].get(ch) or {}).get("spend"))):
            out["cpi_decomp"][base] = None
            continue
        I1 = sum(v["install"] for v in c1.values())
        I0 = sum(v["install"] for v in c0.values())
        S1 = sum(v["spend"] for v in c1.values())
        S0 = sum(v["spend"] for v in c0.values())
        if not I1 or not I0:
            out["cpi_decomp"][base] = None
            continue
        mix = price = 0.0
        rows = []
        for ch in set(c1) | set(c0):
            a1, a0 = c1.get(ch) or {}, c0.get(ch) or {}
            s1, s0 = (a1.get("install") or 0) / I1, (a0.get("install") or 0) / I0
            p1, p0 = a1.get("cpi"), a0.get("cpi")
            m = (s1 - s0) * (p0 if p0 is not None else (p1 or 0))
            pr = s1 * (p1 - p0) if (p1 is not None and p0 is not None) else 0.0
            mix += m
            price += pr
            rows.append({"kenh": ch, "share_cur": s1, "share_base": s0, "cpi_cur": p1, "cpi_base": p0,
                         "spend_cur": a1.get("spend", 0.0), "spend_base": a0.get("spend", 0.0),
                         "mix": m, "price": pr})
        rows.sort(key=lambda x: -abs(x["mix"] + x["price"]))
        out["cpi_decomp"][base] = {"cpi_cur": S1 / I1, "cpi_base": S0 / I0, "mix": mix, "price": price,
                                   "du": (S1 / I1 - S0 / I0) - (mix + price), "kenh": rows,
                                   "kenh_khong_install": zero, "chi_khong_install": chi_khong_install}
    for label, (a, b) in (weeks or {}).items():
        out["tuan"][label] = {"kenh": agg(a, b, inst),
                              "phu_ky": all(last.get(ch, "") >= b.isoformat() for ch in last)}
    return out


def store_installs(product, code: str, windows: dict) -> dict:
    """Lượt cài store theo nguồn: iOS (ASC Install by source) · Android (Play traffic source)."""
    import pandas as pd
    out = {"ios": {}, "android": {}}
    ios_dir = product.raw_dir("UA", "ASO", "App Store Connect", "Install", code=code)
    by_src: dict = {}
    # Hai loại file: `_api_ongoing_*` (báo cáo ONGOING — Apple chỉ sinh số TỪ NGÀY tạo yêu cầu)
    # và `_api_<tháng>_<tháng>` (ảnh-chụp ONE_TIME_SNAPSHOT — có lịch sử). Trước 28/09/2026 chỉ
    # đọc loại đầu, nên cùng kỳ 2025 luôn trống dù MTK/MH đã có ảnh-chụp.
    for f in sorted(glob.glob(str(ios_dir / "Install_iOS_*_api_*.csv"))):
        src = Path(f).name.split("_")[2]
        try:
            df = pd.read_csv(f)
        except (ValueError, OSError):
            continue
        df["Date"] = df["Date"].astype(str).str[:10]
        df = df.set_index("Date").sort_index()
        if "_api_ongoing_" in Path(f).name:
            # File ONGOING ghi 0 cho mọi ngày TRƯỚC khi yêu cầu được tạo (đo MJ: 2025-06..12 toàn 0,
            # số thật bắt đầu 2026-01-01) — đó là "chưa có số", không phải "0 lượt cài".
            nz = df.select_dtypes("number").sum(axis=1)
            first = nz[nz > 0].index.min() if (nz > 0).any() else None
            df = df[df.index >= first] if first is not None else df.iloc[0:0]
        cur = by_src.get(src)
        # file sau (tên xếp sau = khoảng mới hơn) ghi đè ngày trùng
        by_src[src] = df if cur is None else pd.concat([cur[~cur.index.isin(df.index)], df])
    for src, df in by_src.items():
        tot = df.select_dtypes("number").sum(axis=1)
        out["ios"][src] = {}
        for p, (a, b) in windows.items():
            sl = tot[(tot.index >= a.isoformat()) & (tot.index <= b.isoformat())]
            # kỳ không có ngày nào trên đĩa = KHÔNG CÓ SỐ (None), không phải 0
            out["ios"][src][p] = float(sl.sum()) if len(sl) else None
        out["ios"][src]["ngay_cuoi"] = max(tot.index) if len(tot) else None
    play_dir = product.raw_dir("UA", "ASO", "Play Console", "GCS", code=code)
    frames = []
    for f in sorted(glob.glob(str(play_dir / "PlayGCS_StorePerf_byTrafficSource_Daily_*.csv"))):
        try:
            frames.append(pd.read_csv(f, usecols=["Date", "Traffic source", "Store listing acquisitions"]))
        except (ValueError, OSError):
            continue
    if frames:
        df = pd.concat(frames).drop_duplicates()
        df["Date"] = df["Date"].astype(str).str[:10]
        last = df["Date"].max()
        for src, g in df.groupby("Traffic source"):
            out["android"][src] = {p: float(g[(g["Date"] >= a.isoformat()) & (g["Date"] <= b.isoformat())]
                                             ["Store listing acquisitions"].sum())
                                   for p, (a, b) in windows.items()}
            out["android"][src]["ngay_cuoi"] = last
    return out


def action_log(path: Path, products: list, windows: dict) -> dict:
    """Action log nhóm (team điền) + KB actions từng app — dòng nào CHẠM kỳ cur/pop/yoy."""
    rows = []
    if path.exists():
        with path.open(encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                a0 = (r.get("ngay_bat_dau") or "")[:10]
                b0 = (r.get("ngay_ket_thuc") or a0)[:10]
                hit = [p for p, (a, b) in windows.items() if a0 and a0 <= b.isoformat() and b0 >= a.isoformat()]
                if hit:
                    rows.append({**r, "ky": hit})
    kb = {}
    for code in products:
        d = ROOT / "products" / code / "knowledge-base" / "actions"
        kb[code] = sorted(p.name for p in d.glob("*.md")) if d.exists() else []
    return {"file": str(path.relative_to(ROOT)), "co_file": path.exists(), "dong": rows, "kb_actions": kb}


def calendar_hits(windows: dict) -> list:
    f = ROOT / "config" / "seasonal_calendar.json"
    if not f.exists():
        return []
    cal = json.loads(f.read_text(encoding="utf-8"))
    out = []
    for mkt, events in (cal.get("markets") or {}).items():
        for e in events or []:
            a0, b0 = e.get("ngay_bat_dau") or "", e.get("ngay_ket_thuc") or e.get("ngay_bat_dau") or ""
            for p, (a, b) in windows.items():
                if a0 and a0 <= b.isoformat() and b0 >= a.isoformat() and e.get("loai_moc") != "hoc_ky":
                    out.append({"thi_truong": mkt, "ky": p, "moc": e.get("ten_moc"),
                                "tu": a0, "den": b0, "trang_thai": e.get("trang_thai")})
    return out


# ───────────────────────────────────────────────────────────── dựng
def build(group_name: str, week: str | None, early: bool = False) -> dict:
    grp, th = load_group(group_name)
    products = list(grp["products"])
    _bootstrap(products)
    import build_bus as bb  # noqa: E402
    import product  # noqa: E402
    from period import Period  # noqa: E402

    P = resolve_period(Period, week, str(grp.get("week_start", "monday")).lower(),
                       yoy_mode=str(grp.get("yoy_mode", "calendar")).lower())
    data = bb.collect(P, products)
    errs, rec, part = bb.verify(data)
    if errs:
        raise SystemExit("[biz_weekly] Business Metrics chưa qua cổng của build_bus:\n  "
                         + "\n  ".join(errs[:20]))
    if part:
        raise SystemExit(f"[biz_weekly] app có tháng chưa kéo phủ hết kỳ: {part} — kéo lại "
                         f"Business Metrics (Extractor) rồi chạy lại.")
    res = bb.payload(data, part, rec)
    pay_errs, _ = bb.verify_payload(res)
    if early:
        # bản sớm: User tổng kỳ cur đang về dở (ô trống user mà cấu phần đã có) nên cổng 12b vấp ở
        # kỳ cur là đúng dự kiến — mọi chỉ số user kỳ cur bị để trống ở mask_early, không in ra
        pay_errs = [x for x in pay_errs if not (x.startswith("[cổng 12b]") and " kỳ cur:" in x)]
    if pay_errs:
        raise SystemExit("[biz_weekly] gói số không qua cổng:\n  " + "\n  ".join(pay_errs[:20]))

    windows = {"cur": P.cur, "pop": P.pop, "yoy": P.yoy}
    n_trend = int(th.get("trend_weeks", 8))
    global TREND_N
    TREND_N = n_trend
    tw = list(P.trend_weeks)[-n_trend:]
    week_windows = {w: _period_of(Period, P, w).cur for w in tw}
    top_n = int(th.get("top_cells", 5))
    out = {"_group": group_name, "_label": grp.get("label"), "_products": products,
           "_requested_by": grp.get("requested_by"), "_period": P.as_meta(),
           "_thresholds": th, "_coverage": res["_coverage"], "_reconcile": res["_reconcile"],
           "products": {}, "group": {}}

    blocks = {}
    for code in products:
        b = base_block(res, code)
        blocks[code] = b
        d = derive(b)
        e = {
            "headline": with_delta(mask_cost_scope({**b, **d})),
            "decomp": {base: decomp_re(b, base) for base in ("pop", "yoy")},
            "cr_mix_rate": {base: cr_mix_rate(res, code, base) for base in ("pop", "yoy")},
            "arppu_mix_price": {base: arppu_mix_price(bb, data, code, base) for base in ("pop", "yoy")},
            "top_cells": {base: contrib_table(res, code, lambda pl, mk: f"{mk} · {pl}", base, top_n)
                          for base in ("pop", "yoy")},
            #: mọi ô của app ở cả ba kỳ (gọn) — để câu chữ tra được bất kỳ ô nào, kể cả ô không vào top
            "cells_all": {k.split("|", 1)[1]: {f_: row.get(f_) for f_ in ("re", "orders", "users", "orders_app")}
                          for k, row in res["cells"].items() if k.startswith(code + "|")},
            "by_platform": contrib_table(res, code, lambda pl, mk: pl, "pop"),
            "by_market": contrib_table(res, code, lambda pl, mk: mk, "pop"),
            "by_market_yoy": contrib_table(res, code, lambda pl, mk: mk, "yoy"),
            "freshness": freshness(bb, code, *P.cur),
            "freshness_base": {per: freshness(bb, code, *getattr(P, per)) for per in ("pop", "yoy")},
            "user_split": user_split(bb, code, windows),
            "daily": {per: daily_series(bb, code, *getattr(P, per)) for per in ("cur", "pop", "yoy")},
            "paid": paid_by_channel(product, code, windows, week_windows),
            "store": store_installs(product, code, windows),
        }
        out["products"][code] = e

    # Đối chiếu tổng chi paid (dòng install) với `ME Ads Install` của Business Metrics cùng kỳ —
    # hai nguồn lệch nhiều là file paid còn thủng, và mọi phép tách theo kênh phía sau vô nghĩa.
    for code in products:
        e = out["products"][code]
        bm = blocks[code]["me_ads_i"]
        rec = {}
        for p in PERIODS:
            paid_sum = sum((v[p]["spend"] or 0) for v in (e["paid"].get("kenh") or {}).values())
            rec[p] = {"paid": paid_sum, "bm": bm[p], "lech_pct": pct(paid_sum, bm[p])}
        e["paid"]["doi_chieu_bm"] = rec
        # Tổng paid lệch BM quá RECONCILE_PCT ở một kỳ = file paid của kỳ đó chưa đáng tin → bỏ
        # phép tách CPI theo kênh cho phép so dùng kỳ đó (giữ lý do để báo cáo in ra).
        for base in ("pop", "yoy"):
            bad = [p for p in ("cur", base)
                   if rec[p]["lech_pct"] is not None and abs(rec[p]["lech_pct"]) > RECONCILE_PCT]
            if bad and (e["paid"].get("cpi_decomp") or {}).get(base):
                e["paid"]["cpi_decomp"][base] = None
                e["paid"].setdefault("ly_do_bo_decomp", {})[base] = (
                    f"tổng chi paid lệch ME Ads Install của Business Metrics quá {RECONCILE_PCT:.0f}% ở kỳ {', '.join(bad)}")
    g = {f: {p: None for p in PERIODS} for f in next(iter(blocks.values()))}
    for b in blocks.values():
        for f, v in b.items():
            for p in PERIODS:
                g[f][p] = _add(g[f][p], v[p])
    out["group"] = {"headline": with_delta(mask_cost_scope({**g, **derive(g)})),
                    "decomp": {base: decomp_re(g, base) for base in ("pop", "yoy")}}
    # trọng số đóng góp Δ Re của từng app vào Δ cả nhóm
    for base in ("pop", "yoy"):
        gd = (out["group"]["decomp"][base] or {}).get("total")
        for code in products:
            pd_ = (out["products"][code]["decomp"][base] or {}).get("total")
            out["products"][code].setdefault("share_of_group_d", {})[base] = (
                pd_ / gd * 100 if (gd and pd_ is not None) else None)

    out["trend"] = trend(bb, Period, P, products, n_trend)
    out["trend_prev_year"] = trend_prev_year(bb, Period, out["trend"]["weeks"], products, P)
    if early:
        mask_early(out, blocks)
    out["season"] = season_window(out, int(th.get("season_weeks", 4)))
    if early:
        # cửa sổ cộng dồn có tuần báo cáo → tổng user của cửa sổ cũng thiếu, để trống
        for agg in out["season"]["products"].values():
            for k in ("users", "users_ads"):
                agg[k] = {"cur": None, "prev": agg[k]["prev"], "d_pct": None}
    out["season_sensitivity"] = season_sensitivity(out)
    out["cross_app_spikes"] = cross_app_spikes(bb, products, P.pop[0], P.cur[1])
    out["excl_spike"] = excl_spike_days(out)
    out["band"] = band_stats(out)
    out["next_week"] = next_week(bb, Period, P, products)
    out["action_log"] = action_log(ROOT / grp.get("action_log", ""), products, windows) \
        if grp.get("action_log") else {"co_file": False}
    out["calendar"] = calendar_hits(windows)
    out["flags"] = flags(out, th)
    return out


def _period_of(Period, P, label: str):
    """Kỳ của một nhãn tuần trong chuỗi xu hướng — tuần ISO hay khoảng ngày theo kiểu của P."""
    if hasattr(P, "shift") and "_" in label:
        a, b = label.split("_")
        return type(P).from_range(f"{a}:{b}")
    return Period.from_iso_week(label)


def trend(bb, Period, P, products: list, n: int) -> dict:
    weeks = list(P.trend_weeks)[-n:]
    out = {"weeks": weeks, "nhan": [week_label_vn(w) for w in weeks], "products": {c: [] for c in products}}
    for w in weeks:
        Pw = _period_of(Period, P, w)
        dw = bb.collect(Pw, products)
        errs, recw, partw = bb.verify(dw)
        resw = bb.payload(dw, partw, recw)
        for code in products:
            b = base_block(resw, code)
            dd = derive(b)
            out["products"][code].append({
                "week": w, "nhan": week_label_vn(w), "state": "ok" if code not in partw else "partial",
                "re": b["re"]["cur"], "users": b["users"]["cur"], "orders": b["orders"]["cur"],
                "cr_tong": dd["cr_tong"]["cur"], "arppu": dd["arppu"]["cur"],
                "me_total": b["me_total"]["cur"], "me_re": dd["me_re"]["cur"],
                "me_ads_i": b["me_ads_i"]["cur"], "users_ads": b["users_ads"]["cur"],
                "cpi_ads": dd["cpi_ads"]["cur"], "orders_app": b["orders_app"]["cur"],
                "cr_app": dd["cr_app"]["cur"], "cpo_ads": dd["cpo_ads"]["cur"]})
    return out


SMALL_ORDERS = 20

def trend_prev_year(bb, Period, weeks: list, products: list, P=None) -> dict:
    """Cùng các tuần của năm trước (tuần ISO cùng số, hoặc lùi 364 ngày với tuần theo ngày bắt đầu)
    — để so CẢ MÙA, không so một tỷ lệ tuần lẻ."""
    prev = []
    for w in weeks:
        if "_" in w and P is not None and hasattr(P, "yoy_period"):
            prev.append(_period_of(Period, P, w).yoy_period().label)
        else:
            y, n = w.split("-W")
            prev.append(f"{int(y) - 1}-W{n}")
    out = {"weeks": prev, "nhan": [week_label_vn(w) for w in prev], "products": {c: [] for c in products}}
    for w in prev:
        dw = bb.collect(_period_of(Period, P, w) if P is not None else Period.from_iso_week(w), products)
        errs, recw, partw = bb.verify(dw)
        resw = bb.payload(dw, partw, recw)
        for code in products:
            b = base_block(resw, code)
            dd = derive(b)
            out["products"][code].append({
                "week": w, "nhan": week_label_vn(w), "re": b["re"]["cur"], "users": b["users"]["cur"], "orders": b["orders"]["cur"],
                "cr_tong": dd["cr_tong"]["cur"], "arppu": dd["arppu"]["cur"],
                "me_ads_i": b["me_ads_i"]["cur"], "users_ads": b["users_ads"]["cur"],
                "cpi_ads": dd["cpi_ads"]["cur"]})
    return out


def cross_app_spikes(bb, products: list, a: date, b: date, ratio: float = 1.8, floor: int = 10) -> list:
    """Ngày mà ≥2 app CÙNG vọt số đơn ở một thị trường (> `ratio` × trung vị ngày của app đó trong
    [a, b], và ≥ `floor` đơn). Một đỉnh chung nhiều app = nguyên nhân chung (ngày mua sắm, push
    chung) nhiều hơn là sự kiện riêng của một app — soi trước khi gán cho mốc riêng."""
    hits: dict = {}
    for code in products:
        df = raw_daily(bb, code, a, b)
        g = df.groupby([df["Date"].dt.strftime("%Y-%m-%d"), "mkt"])["Số đơn"].sum().reset_index()
        for mkt, gm in g.groupby("mkt"):
            med = float(gm["Số đơn"].median() or 0)
            for _, r in gm.iterrows():
                if r["Số đơn"] >= floor and med and r["Số đơn"] > ratio * med:
                    hits.setdefault((r["Date"], mkt), []).append(
                        {"app": code, "don": float(r["Số đơn"]), "trung_vi": med})
    return [{"ngay": d, "thi_truong": m, "apps": v} for (d, m), v in sorted(hits.items()) if len(v) >= 2]


def season_sensitivity(out: dict) -> dict:
    """Δ Re và Δ Số đơn so cùng kỳ theo NHIỀU cửa sổ — một kết luận "cả mùa" chỉ đứng được khi nó
    không đổi dấu theo cách chọn cửa sổ, và không nhờ một tuần gốc bất thường (bỏ-từng-tuần)."""
    res = {}
    for code, rows in out["trend"]["products"].items():
        prev = out["trend_prev_year"]["products"][code]
        n = len(rows)
        cand = {}
        for k in (2, 3, 4, 6, 8):
            if k <= n:
                c = rows[-k:]; p_ = prev[-k:]
                cand[f"{k} tuần"] = {m: pct(sum((r.get(m) or 0) for r in c), sum((r.get(m) or 0) for r in p_))
                                     for m in ("re", "orders")}
        loo = []
        c4, p4 = rows[-4:], prev[-4:]
        for i in range(len(c4)):
            cc = [r for j, r in enumerate(c4) if j != i]
            pp = [r for j, r in enumerate(p4) if j != i]
            loo.append({"bo_tuan": c4[i]["week"],
                        "re": pct(sum(r["re"] or 0 for r in cc), sum(r["re"] or 0 for r in pp)),
                        "orders": pct(sum(r["orders"] or 0 for r in cc), sum(r["orders"] or 0 for r in pp))})
        signs = {("+" if (v["re"] or 0) > 0 else "-") for v in cand.values()} | \
                {("+" if (v["re"] or 0) > 0 else "-") for v in loo}
        res[code] = {"cua_so": cand, "bo_tung_tuan": loo, "doi_dau": len(signs) > 1}
    return res


def excl_spike_days(out: dict, ratio: float = 2.0, floor: int = 10) -> dict:
    """Δ Re / Số đơn khi bỏ NGÀY VỌT của từng kỳ (số đơn ≥ `ratio` × trung vị ngày của ba kỳ gộp và
    ≥ `floor`), rồi so TRUNG BÌNH NGÀY của phần còn lại.

    Dò riêng từng kỳ vì ngày vọt của năm trước không rơi đúng vị trí của năm nay (phản biện
    26/09/2026: bỏ theo vị trí đã bỏ nhầm 16/09/2025 thay vì hai ngày vọt thật 17–18/09/2025)."""
    res = {}
    for code, e in out["products"].items():
        per = {}
        # Nền = trung vị ngày của CẢ BA kỳ gộp lại: tuần thấp tự dò theo trung vị của chính nó thì
        # ngày thường cũng thành "ngày vọt" (đã thử: MH tuần 13–19/09 bị bỏ 3/7 ngày thường)
        pool = sorted(r["don"] for p in ("cur", "pop", "yoy") for r in e["daily"][p])
        med = pool[len(pool) // 2] if pool else 0
        for p in ("cur", "pop", "yoy"):
            rows = e["daily"][p]
            spikes = [r["ngay"] for r in rows if med and r["don"] >= max(floor, ratio * med)]
            keep = [r for r in rows if r["ngay"] not in spikes]
            n = len(keep) or 1
            per[p] = {"ngay_vot": spikes, "so_ngay": len(keep),
                      "re_ngay": sum(r["re"] for r in keep) / n, "don_ngay": sum(r["don"] for r in keep) / n,
                      "don_trung_vi_3_ky": med}
        if not any(per[p]["ngay_vot"] for p in per):
            continue
        res[code] = {**per,
                     "d_pop": {k: pct(per["cur"][k], per["pop"][k]) for k in ("re_ngay", "don_ngay")},
                     "d_yoy": {k: pct(per["cur"][k], per["yoy"][k]) for k in ("re_ngay", "don_ngay")}}
    return res


def band_stats(out: dict) -> dict:
    """Dải 8 tuần của từng app (kể cả tuần báo cáo) + so tuần này với trung bình 7 tuần trước —
    để biết một biến động có nằm NGOÀI dải bình thường hay chỉ là dao động quen thuộc."""
    res = {}
    for code, rows in out["trend"]["products"].items():
        prev = rows[:-1]
        cur = rows[-1]
        d = {}
        for k in ("re", "orders", "cr_tong", "arppu", "users"):
            vals = [r[k] for r in rows if r.get(k) is not None]
            pv = [r[k] for r in prev if r.get(k) is not None]
            mean7 = sum(pv) / len(pv) if pv else None
            d[k] = {"min": min(vals) if vals else None, "max": max(vals) if vals else None,
                    "tb7": mean7, "so_tb7": pct(cur.get(k), mean7),
                    "ngoai_dai": (cur.get(k) is not None and pv and (cur[k] < min(pv) or cur[k] > max(pv)))}
        swings = [abs(pct(rows[i]["re"], rows[i - 1]["re"]) or 0) for i in range(1, len(rows))]
        d["so_lan_dao_dong_25"] = sum(1 for x in swings if x >= 25)
        res[code] = d
    return res


def next_week(bb, Period, P, products: list) -> dict:
    """Tuần NGAY SAU tuần báo cáo, chỉ Re + Số đơn (User còn trễ), khi nguồn đã phủ đủ 7 ngày Re.
    Dùng làm bằng chứng độc lập cho một kết luận "đang đi xuống / chỉ là nhịp mùa"."""
    from datetime import timedelta as _td
    a, b = P.cur[0] + _td(days=7), P.cur[1] + _td(days=7)
    ya, yb = P.yoy[0] + _td(days=7), P.yoy[1] + _td(days=7)
    out = {"tu": a.isoformat(), "den": b.isoformat(), "products": {}}
    for code in products:
        cur = raw_daily(bb, code, a, b)
        prv = raw_daily(bb, code, ya, yb)
        n = cur["Date"].dt.date.nunique() if len(cur) else 0
        if n < 7:
            out["products"][code] = {"du_ngay": False, "so_ngay": int(n)}
            continue
        rc, rp = float(cur["Re"].sum()), float(prv["Re"].sum())
        oc, op = float(cur["Số đơn"].sum()), float(prv["Số đơn"].sum())
        out["products"][code] = {"du_ngay": True, "re": rc, "re_yoy": rp, "d_yoy": pct(rc, rp),
                                 "don": oc, "don_yoy": op, "d_don_yoy": pct(oc, op)}
    return out


def season_window(out: dict, n: int) -> dict:
    """Cộng dồn N tuần gần nhất (kết thúc ở tuần báo cáo) so với cùng N tuần năm trước, từng app."""
    res = {"n_tuan": n, "products": {}}
    for code, rows in out["trend"]["products"].items():
        prev = out["trend_prev_year"]["products"][code]
        cur_rows, prev_rows = rows[-n:], prev[-n:]
        agg = {}
        for k in ("re", "users", "orders", "me_ads_i", "users_ads"):
            c = sum((r.get(k) or 0) for r in cur_rows)
            p_ = sum((r.get(k) or 0) for r in prev_rows)
            agg[k] = {"cur": c, "prev": p_, "d_pct": pct(c, p_)}
        agg["tuan"] = [r["week"] for r in cur_rows]
        res["products"][code] = agg
    return res


KEY_METRICS = ("re", "users", "cr_tong", "arppu", "orders", "me_total", "me_re", "users_org", "users_ads")


def flags(out: dict, th: dict) -> list:
    lo, hi = float(th.get("breakdown_pct", 5)), float(th.get("leader_pct", 20))
    res = []
    for code, e in out["products"].items():
        for m in KEY_METRICS:
            v = e["headline"].get(m) or {}
            dp = v.get("d_pop")
            if dp is None or abs(dp) <= lo:
                continue
            res.append({"app": code, "metric": m, "d_pop": dp, "d_yoy": v.get("d_yoy"),
                        "muc": "leader" if abs(dp) > hi else "breakdown"})
    return res


def out_dir(label: str) -> Path:
    return ROOT / "Portfolio" / "Audited" / "biz-weekly" / label


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--group", required=True, help="khoá nhóm trong config/routines/biz_weekly.json")
    ap.add_argument("--week", default=None,
                    help="ngày bắt đầu tuần YYYY-MM-DD, khoảng a:b, hoặc mã ISO khi week_start=monday "
                         "(mặc định: tuần gần nhất đã xong theo week_start của nhóm)")
    ap.add_argument("--ban-som", action="store_true",
                    help="bản sớm: User tổng tuần báo cáo chưa về đủ — để trống mọi chỉ số dựa trên user")
    a = ap.parse_args(argv)
    facts = build(a.group, a.week, early=a.ban_som)
    label = facts["_period"]["week"]
    d = out_dir(label)
    d.mkdir(parents=True, exist_ok=True)
    f = d / f"{a.group}_facts.json"
    f.write_text(json.dumps(facts, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    g = facts["group"]["headline"]
    print(f"[biz_weekly] {facts['_label']} · {label} {facts['_period']['cur']}")
    print(f"  Re nhóm: {g['re']['cur']:,.0f} VND · PoP {g['re']['d_pop']:+.1f}% · "
          f"YoY {(g['re']['d_yoy'] or 0):+.1f}%")
    for code, e in facts["products"].items():
        h = e["headline"]
        fr = e["freshness"]
        print(f"  {code}: Re {h['re']['cur']:,.0f} · PoP {h['re']['d_pop']:+.1f}% · "
              f"user {'đủ' if fr['du'] else 'THIẾU ' + ','.join(fr['ngay_thieu_user'])}")
    if facts.get("_ban_som"):
        print("  BẢN SỚM: User tổng / %CR / CPI của tuần báo cáo để trống, chờ nguồn về đủ")
    print(f"  cờ: {len(facts['flags'])} · ghi {f.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
