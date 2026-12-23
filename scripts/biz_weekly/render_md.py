#!/usr/bin/env python3
"""render_md.py — dựng KHUNG báo cáo kinh doanh tuần (.md) từ `<nhóm>_facts.json`.

Máy điền header + MỌI bảng số theo form A→F (skill BA Marketing, đã chỉnh theo luật repo).
Phần diễn giải (Chốt, động lực, Fact/Inference/Hypothesis, hành động) để trống dưới dạng
`<!-- VIẾT: ... -->` cho skill `business-weekly` viết — số KHÔNG được gõ tay vào báo cáo.

Dùng:
    python scripts/biz_weekly/render_md.py --group <nhóm> --week 2026-W37
    → Portfolio/Audited/biz-weekly/<tuần>/<nhóm>_draft.md
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")


# ───────────────────────────────────────────────────────────── định dạng số kiểu Việt
def _vn(x: float, nd: int = 0) -> str:
    s = f"{x:,.{nd}f}"
    return s.replace(",", "§").replace(".", ",").replace("§", ".")


def money(x) -> str:
    """VND → 'tr' (triệu) một chữ số thập phân; dưới 1 triệu in nguyên số."""
    if x is None:
        return "—"
    if abs(x) >= 1e9:
        return _vn(x / 1e9, 2) + " tỷ"
    if abs(x) >= 1e6:
        return _vn(x / 1e6, 1) + " tr"
    return _vn(x, 0)


def signed_money(x) -> str:
    if x is None:
        return "—"
    return ("+" if x > 0 else "") + money(x)


def num(x) -> str:
    return "—" if x is None else _vn(x, 0)


def rate(x, nd: int = 2) -> str:
    return "—" if x is None else _vn(x * 100, nd) + "%"


def dpct(x) -> str:
    if x is None:
        return "—"
    return ("+" if x > 0 else "") + _vn(x, 1) + "%"


def dpp(cur, base) -> str:
    """Chênh điểm phần trăm của hai tỉ lệ."""
    if cur is None or base is None:
        return "—"
    v = (cur - base) * 100
    # "điểm %" (chênh hai tỷ lệ) — viết tắt "đ%" dễ đọc nhầm thành "đồng"
    return ("+" if v > 0 else "") + _vn(v, 2) + " điểm %"


RATIOS = {"cr_tong", "me_re", "me_re_noadmob", "share_ads", "cr_app"}
MONEY = {"re", "iap", "admob", "mobile", "web", "transfer", "me_total", "me", "me_market", "cpo_ads",
         "me_product", "net", "arppu", "cpi_ads", "cpi_tong", "ltv_proxy", "me_ads_i",
         "me_ads_ni", "me_tax", "me_book", "me_brand", "me_tool", "me_hr"}

#: tên chỉ số GIỮ NGUYÊN VĂN nguồn (config/terminology.json) — không dịch
#: ĐƠN VỊ từng chỉ số — in kèm tên chỉ số ở MỌI bảng. Tên chỉ số giữ nguyên văn nguồn; đơn vị
#: đứng trong ngoặc sau tên. "tr" = triệu VND, "tỷ" = tỷ VND.
UNIT = {
    "re": "VND", "iap": "VND", "admob": "VND", "mobile": "VND", "web": "VND", "transfer": "VND",
    "orders": "đơn", "orders_app": "đơn", "users": "người", "users_ads": "người", "users_org": "người",
    "cr_tong": "%", "cr_app": "%", "arppu": "VND/đơn", "me_total": "VND", "me": "VND", "me_ads_i": "VND",
    "me_ads_ni": "VND", "me_tax": "VND", "me_book": "VND", "me_brand": "VND", "me_tool": "VND",
    "me_hr": "VND", "me_market": "VND", "me_product": "VND", "me_re": "%", "me_re_noadmob": "%",
    "net": "VND", "cpi_ads": "VND/user", "cpi_tong": "VND/user", "share_ads": "%",
    "ltv_proxy": "VND/user", "cpo_ads": "VND/đơn", "re_per_me_ads": "lần",
}
_NAME = {
    "re": "Re", "iap": "IAP", "admob": "Admob", "mobile": "Mobile", "web": "Web",
    "transfer": "Transfer", "orders": "Số đơn", "users": "User tổng", "users_ads": "User Ads",
    "users_org": "User Organic", "cr_tong": "%CR_Tổng", "arppu": "ARPPU",
    "me_total": "ME (7 khoản)", "me": "ME Ads (Install + Non-Install + Thuế)",
    "me_ads_i": "ME Ads Install", "me_ads_ni": "ME Ads Non-Install", "me_tax": "Thuế",
    "me_book": "ME Booking", "me_brand": "ME Branding", "me_tool": "ME Tool", "me_hr": "Lương NS",
    "me_re": "Me/Re", "me_re_noadmob": "Me/Re NoAdmob", "net": "Lợi nhuận ròng (Re − Admob − ME)",
    "cpi_ads": "CPI Ads", "cpi_tong": "CPI tổng", "share_ads": "Tỷ trọng User Ads",
    "ltv_proxy": "LTV proxy (Transfer / User tổng)", "cpo_ads": "ME Ads Install / Số đơn",
    "re_per_me_ads": "Re / ME Ads Install",
}
LABEL = {k: (f"{v} ({UNIT[k]})" if k in UNIT and UNIT[k] != "%" else v) for k, v in _NAME.items()}


def fmt(metric, v) -> str:
    if metric in RATIOS:
        return rate(v)
    if metric in MONEY:
        return money(v)
    return num(v)


def delta(metric, h, base) -> str:
    if metric in RATIOS:
        return dpp(h["cur"], h[base])
    return dpct(h.get("d_" + base))


def row(metric, h, extra: str = "") -> str:
    return (f"| {LABEL.get(metric, metric)} | {fmt(metric, h['cur'])} | {fmt(metric, h['pop'])} | "
            f"{delta(metric, h, 'pop')} | {fmt(metric, h['yoy'])} | {delta(metric, h, 'yoy')} |{extra}")


def md_period(p: dict) -> tuple[str, str, str]:
    def rng(a, b):
        a, b = date.fromisoformat(a), date.fromisoformat(b)
        return f"{a:%d/%m}–{b:%d/%m/%Y}"
    return rng(*p["cur"]), rng(*p["pop"]), rng(*p["yoy"])


# ───────────────────────────────────────────────────────────── các khối
HEAD_METRICS = ("re", "iap", "admob", "mobile", "web", "orders", "users", "users_ads", "users_org",
                "cr_tong", "arppu", "me_total", "me_re", "me_re_noadmob", "net")


def block_summary(f: dict) -> list:
    L = ["| App | Re tuần (VND) | WoW | YoY | Me/Re | Trọng số Δ Re nhóm (WoW) | Điều số cho thấy | Việc cần kiểm |",
         "|---|---:|---:|---:|---:|---:|---|---|"]
    for code, e in f["products"].items():
        h = e["headline"]
        share = e.get("share_of_group_d", {}).get("pop")
        L.append(f"| {code} | {money(h['re']['cur'])} | {dpct(h['re']['d_pop'])} | "
                 f"{dpct(h['re']['d_yoy'])} | {rate(h['me_re']['cur'])} | "
                 f"{'—' if share is None else _vn(share, 0) + '%'} | <!-- VIẾT --> | <!-- D# --> |")
    g = f["group"]["headline"]
    L.append(f"| **Nhóm** | **{money(g['re']['cur'])}** | **{dpct(g['re']['d_pop'])}** | "
             f"**{dpct(g['re']['d_yoy'])}** | **{rate(g['me_re']['cur'])}** | 100% | | |")
    return L


def block_headline(f: dict) -> list:
    codes = list(f["products"])
    L = []
    for title, e in [("Cả nhóm", f["group"])] + [(c, f["products"][c]) for c in codes]:
        h = e["headline"]
        L += [f"**{title}**", "",
              "| Chỉ số | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |",
              "|---|---:|---:|---:|---:|---:|"]
        L += [row(m, h[m]) for m in HEAD_METRICS]
        L.append("")
    return L


#: Δ ròng nhỏ hơn mức này (tính theo % Re kỳ gốc) thì "% của Δ" không mang nghĩa (chia cho một số
#: gần 0 ra −1.233% / +1.782% — phản biện The Evil 25/09/2026) → chỉ in đóng góp tuyệt đối
SMALL_NET_PCT = 5.0


def _share_ok(e: dict, base: str) -> bool:
    h = e["headline"]["re"]
    d = (e["decomp"].get(base) or {}).get("total")
    return bool(h.get(base)) and d is not None and abs(d) / abs(h[base]) * 100 >= SMALL_NET_PCT


def block_decomp(e: dict) -> list:
    L = ["| Phần đóng góp vào Δ Re (VND) | Δ so tuần trước | % của Δ | Δ so cùng kỳ | % của Δ |", "|---|---:|---:|---:|---:|"]
    okp, oky = _share_ok(e, "pop"), _share_ok(e, "yoy")
    dp, dy = e["decomp"]["pop"] or {}, e["decomp"]["yoy"] or {}
    if "don_x_arppu" in (dp.get("kieu"), dy.get("kieu")):
        # bản sớm: User tổng chưa về đủ → Transfer = đơn app × ARPPU, không tách User × CR
        names = [("don", "Phần do Số đơn app thay đổi"),
                 ("arppu", "Phần do ARPPU (Transfer / đơn app) thay đổi")]
    else:
        names = [("user", "Phần do User tổng thay đổi"), ("cr", "Phần do CR (đơn app / User tổng) thay đổi"),
                 ("arppu", "Phần do ARPPU (Transfer / đơn app) thay đổi")]
    names += [("admob", "Phần do Admob thay đổi"), ("web", "Phần do Web thay đổi")]
    for k, name in names:
        a = (dp.get("parts") or {}).get(k)
        b = (dy.get("parts") or {}).get(k)
        sa = (dp.get("share") or {}).get(k)
        sb = (dy.get("share") or {}).get(k)
        L.append(f"| {name} | {signed_money(a)} | {'—' if (sa is None or not okp) else _vn(sa, 0) + '%'} | "
                 f"{signed_money(b)} | {'—' if (sb is None or not oky) else _vn(sb, 0) + '%'} |")
    L.append(f"| **Δ Re** | **{signed_money(dp.get('total'))}** | {'100%' if okp else '—'} | "
             f"**{signed_money(dy.get('total'))}** | {'100%' if oky else '—'} |")
    if not (okp and oky):
        L.append("")
        L.append(f"Cột % để trống ở kỳ có Δ ròng dưới {_vn(SMALL_NET_PCT, 0)}% Re kỳ gốc — chia cho một "
                 f"Δ gần 0 cho ra tỷ lệ không mang nghĩa; đọc cột VND.")
    return L


def block_cells(rows: list, base_name: str, share_ok: bool = True) -> list:
    L = [f"| Ô (thị trường · nền tảng) | Re tuần (VND) | Re {base_name} (VND) | Δ Re (VND) | % của Δ app | User tổng (người) | %CR_Tổng | ARPPU (VND/đơn) |",
         "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in rows:
        u = (f"{num(r['users_cur'])} ({num(r['users_base'])})" if r["users_cur"] is not None else "— (Web)")
        tag = " *(mẫu nhỏ)*" if r.get("mau_nho") else ""
        L.append(f"| {r['o']}{tag} | {money(r['re_cur'])} | {money(r['re_base'])} | {signed_money(r['d_re'])} | "
                 f"{'—' if (r['share_d'] is None or not share_ok) else _vn(r['share_d'], 0) + '%'} | {u} | "
                 f"{rate(r['cr_cur'])} ({rate(r['cr_base'])}) | {money(r['arppu_cur'])} ({money(r['arppu_base'])}) |")
    return L


def block_mix(e: dict) -> list:
    L = []
    m = e["cr_mix_rate"].get("pop")
    if m:
        L.append(f"- **CR app** {rate(m['cr_base'])} → {rate(m['cr_cur'])}: do dịch tỷ trọng ô "
                 f"{dpp(m['mix'], 0)} · do CR trong từng ô {dpp(m['rate'], 0)}.")
    a = e["arppu_mix_price"].get("pop")
    if a:
        L.append(f"- **ARPPU theo gói** {money(a['arppu_base'])} → {money(a['arppu_cur'])}: do cơ cấu gói "
                 f"{signed_money(a['mix'])} · do giá/đơn của gói {signed_money(a['price'])}.")
        L += ["", "| Gói | Số đơn tuần (tuần trước) | Giá/đơn tuần (tuần trước) |", "|---|---:|---:|"]
        for g in a["goi"][:5]:
            L.append(f"| {g['goi']} | {num(g['don_cur'])} ({num(g['don_base'])}) | "
                     f"{money(g['gia_cur'])} ({money(g['gia_base'])}) |")
    return L


def block_platform_market(e: dict) -> list:
    L = ["| Nền tảng | Re tuần (VND) | Δ Re WoW (VND) | WoW |", "|---|---:|---:|---:|"]
    for r in e["by_platform"]:
        L.append(f"| {r['o']} | {money(r['re_cur'])} | {signed_money(r['d_re'])} | {dpct(r['d_pct'])} |")
    L += ["", "| Thị trường (5 ô Δ lớn nhất) | Re tuần (VND) | Δ Re WoW (VND) | WoW |", "|---|---:|---:|---:|"]
    for r in e["by_market"][:5]:
        L.append(f"| {r['o']} | {money(r['re_cur'])} | {signed_money(r['d_re'])} | {dpct(r['d_pct'])} |")
    return L


def block_ua(e: dict, cur_end: str) -> list:
    h = e["headline"]
    L = ["| Chỉ số | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |", "|---|---:|---:|---:|---:|---:|"]
    L += [row(m, h[m]) for m in ("users", "users_ads", "users_org", "share_ads", "cpi_ads")]
    st = e.get("store") or {}
    lines = []
    for os_, src in (("iOS", st.get("ios") or {}), ("Android", st.get("android") or {})):
        for s, v in src.items():
            full = (v.get("ngay_cuoi") or "") >= cur_end
            lines.append(f"| {os_} · {s} | {num(v['cur']) if full else 'chưa đủ kỳ'} | {num(v['pop'])} | "
                         f"{num(v['yoy'])} | {v.get('ngay_cuoi') or '—'} |")
    if lines:
        L += ["", "| Lượt cài store theo nguồn (lượt) | Tuần | Tuần trước | Cùng kỳ | Dữ liệu tới |",
              "|---|---:|---:|---:|---|"] + lines
    return L


def block_cost(e: dict) -> list:
    h = e["headline"]
    L = ["| Khoản chi (VND) | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |", "|---|---:|---:|---:|---:|---:|"]
    L += [row(m, h[m]) for m in ("me_ads_i", "me_ads_ni", "me_tax", "me_book", "me_brand",
                                 "me_tool", "me_hr", "me_total", "me_re", "me_re_noadmob",
                                 "net", "cpi_tong", "ltv_proxy", "cpo_ads")]
    h2 = e["headline"]["re_per_me_ads"]
    L.append(f"| Re / ME Ads Install (lần) | {_vn(h2['cur'] or 0, 2)} | {_vn(h2['pop'] or 0, 2)} | {dpct(h2.get('d_pop'))} | "
             f"{_vn(h2['yoy'] or 0, 2)} | {dpct(h2.get('d_yoy'))} |")
    return L


def block_trend(f: dict) -> list:
    weeks = f["trend"]["weeks"]
    L = []
    for code, rows in f["trend"]["products"].items():
        L += [f"**{code}**", "", "| Chỉ số | " + " | ".join(F.week_label_vn(w) for w in weeks) + " |",
              "|---|" + "---:|" * len(weeks)]
        L.append("| Re (VND) | " + " | ".join(money(r["re"]) for r in rows) + " |")
        L.append("| User tổng (người) | " + " | ".join(num(r["users"]) for r in rows) + " |")
        L.append("| %CR_Tổng | " + " | ".join(rate(r["cr_tong"]) for r in rows) + " |")
        L.append("| ARPPU (VND/đơn) | " + " | ".join(money(r["arppu"]) for r in rows) + " |")
        L.append("| Me/Re | " + " | ".join(rate(r["me_re"]) for r in rows) + " |")
        L.append("")
    return L


def block_flags(f: dict) -> list:
    L = ["| App | Chỉ số | WoW | YoY | Mức |", "|---|---|---:|---:|---|"]
    for x in sorted(f["flags"], key=lambda x: -abs(x["d_pop"])):
        L.append(f"| {x['app']} | {LABEL.get(x['metric'], x['metric'])} | {dpct(x['d_pop'])} | "
                 f"{dpct(x['d_yoy'])} | {'>' + str(f['_thresholds'].get('leader_pct', 20)) + '% — cần giải thích' if x['muc'] == 'leader' else 'tách nền tảng × thị trường'} |")
    return L


def block_data_notes(f: dict) -> list:
    L = []
    cur_end = f["_period"]["cur"][1]
    for code, e in f["products"].items():
        fr = e["freshness"]
        if not fr["du"]:
            L.append(f"- {code}: `User tổng` chưa về đủ ngày {', '.join(fr['ngay_thieu_user'])} — "
                     f"%CR_Tổng và phân rã theo User của các ngày này chưa dùng được.")
        paid = e.get("paid") or {}
        stale = [ch for ch, v in (paid.get("kenh") or {}).items() if not v.get("phu_ky")]
        if stale:
            L.append(f"- {code}: paid ads chưa phủ hết kỳ ở {', '.join(stale)} "
                     f"(dữ liệu tới {', '.join(paid['ngay_cuoi'][c] for c in stale)}; kỳ kết thúc {cur_end}).")
        h = e["headline"]
        if "yoy" in (h.get("_khong_cung_pham_vi_chi_phi") or []):
            L.append(f"- {code}: cùng kỳ năm trước KHÔNG có `ME Tool` / `Lương NS` → `ME (7 khoản)`, "
                     f"Me/Re, Lợi nhuận ròng, CPI tổng để trống cột YoY; so YoY chi phí dùng dòng ME Ads.")
    al = f.get("action_log") or {}
    if not al.get("dong"):
        L.append(f"- Action log tuần trống (`{al.get('file', '')}`, KB actions từng app cũng trống) — "
                 f"mọi nguyên nhân trong báo cáo chỉ dựa trên dữ liệu và mốc bên ngoài đã kiểm.")
    return L


def block_season(f: dict) -> list:
    n = f["season"]["n_tuan"]
    L = [f"| App | Re {n} tuần (VND) | Cùng {n} tuần năm trước (VND) | Δ | Số đơn (đơn) | Δ | User tổng (người) | Δ | ME Ads Install (VND) | Δ | User Ads (người) | Δ |",
         "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for c, d in f["season"]["products"].items():
        L.append(f"| {c} | {money(d['re']['cur'])} | {money(d['re']['prev'])} | {dpct(d['re']['d_pct'])} | "
                 f"{num(d['orders']['cur'])} | {dpct(d['orders']['d_pct'])} | {num(d['users']['cur'])} | "
                 f"{dpct(d['users']['d_pct'])} | {money(d['me_ads_i']['cur'])} | {dpct(d['me_ads_i']['d_pct'])} | "
                 f"{num(d['users_ads']['cur'])} | {dpct(d['users_ads']['d_pct'])} |")
    wk = next(iter(f["season"]["products"].values()))["tuan"]
    L += ["", f"Cửa sổ: {wk[0]} → {wk[-1]} so với cùng các tuần ISO năm trước."]
    return L


def block_sensitivity(f: dict) -> list:
    ss = f.get("season_sensitivity") or {}
    if not ss:
        return []
    keys = list(next(iter(ss.values()))["cua_so"])
    L = ["| App | " + " | ".join(f"Re {k}" for k in keys) + " | Bỏ từng tuần (Re) | Đổi dấu? |",
         "|---|" + "---:|" * len(keys) + "---|---|"]
    for c, v in ss.items():
        loo = " · ".join(f"bỏ {F.week_label_vn(x['bo_tuan'])}: {dpct(x['re'])}" for x in v["bo_tung_tuan"])
        L.append(f"| {c} | " + " | ".join(dpct(v["cua_so"][k]["re"]) for k in keys) + f" | {loo} | "
                 f"{'CÓ — kết luận phụ thuộc cửa sổ' if v['doi_dau'] else 'không'} |")
    return L


def block_user_split(e: dict) -> list:
    u = e.get("user_split") or {}
    if not u:
        return []
    L = ["| User (người) | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |", "|---|---:|---:|---:|---:|---:|"]
    for k, name in (("new", "New User Tổng"), ("returning", "Returning User")):
        L.append(f"| {name} | {num(u['cur'][k])} | {num(u['pop'][k])} | {dpct(u['d_pop'][k])} | "
                 f"{num(u['yoy'][k])} | {dpct(u['d_yoy'][k])} |")
    return L


def block_paid_channels(e: dict) -> list:
    paid = e.get("paid") or {}
    if not paid.get("co_file"):
        return ["Không có file paid ads đã chuẩn hoá."]
    L = ["| Kênh (install) | Ngày có chi (tuần / tuần trước / cùng kỳ) | Chi tuần (VND) | Install (lượt) | CPI (VND/install) | CPI tuần trước | CPI cùng kỳ |",
         "|---|---|---:|---:|---:|---:|---:|"]
    for ch, v in sorted(paid["kenh"].items()):
        c = v["cur"]
        full = v.get("phu_ky")
        days = " / ".join(f"{v[p].get('ngay_co_so', 0)}/{v[p].get('ngay_ky', 7)}" for p in ("cur", "pop", "yoy"))
        def ok(p_):
            return v[p_].get("ngay_co_so", 0) >= v[p_].get("ngay_ky", 7)
        L.append(f"| {ch} | {days} | {money(c['spend']) if full else 'chưa đủ kỳ'} | {num(c['install']) if full else '—'} | "
                 f"{money(c['cpi']) if full else '—'} | {money(v['pop']['cpi']) if ok('pop') else '—'} | "
                 f"{money(v['yoy']['cpi']) if ok('yoy') else '—'} |")
    rec = paid.get("doi_chieu_bm") or {}
    if rec:
        L.append("")
        L.append("Đối chiếu tổng chi paid (dòng install) với `ME Ads Install` của Business Metrics: " + " · ".join(
            f"{name} {money(rec[p]['paid'])} so với {money(rec[p]['bm'])} ({dpct(rec[p]['lech_pct'])})"
            for p, name in (("cur", "tuần này"), ("pop", "tuần trước"), ("yoy", "cùng kỳ")) if p in rec) + ".")
    for base, name in (("pop", "tuần trước"), ("yoy", "cùng kỳ")):
        d = (paid.get("cpi_decomp") or {}).get(base)
        if d:
            L.append("")
            L.append(f"CPI gộp dòng install so {name}: {money(d['cpi_base'])} → {money(d['cpi_cur'])} = do cơ cấu kênh "
                     f"{signed_money(d['mix'])} + do giá từng kênh {signed_money(d['price'])}.")
        else:
            why = (paid.get("ly_do_bo_decomp") or {}).get(base) or "có kênh chưa đủ ngày dữ liệu ở một trong hai kỳ"
            L.append("")
            L.append(f"Phân rã CPI so {name}: chưa tính — {why}.")
    return L


def block_market_yoy(e: dict, n: int = 6) -> list:
    L = ["| Thị trường | Re tuần (VND) | Δ Re YoY (VND) | IAP (VND) | Mobile (VND) | Web, cùng kỳ (VND) | User Ads, cùng kỳ (người) | CPI Ads, cùng kỳ (VND/user) |",
         "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in e["by_market_yoy"][:n]:
        tag = " *(mẫu nhỏ)*" if r.get("mau_nho") else ""
        L.append(f"| {r['o']}{tag} | {money(r['re_cur'])} | {signed_money(r['d_re'])} | {money(r['iap_cur'])} | "
                 f"{money(r['mobile_cur'])} | {money(r['web_cur'])} ({money(r['web_base'])}) | "
                 f"{num(r['users_ads_cur'])} ({num(r['users_ads_base'])}) | "
                 f"{money(r['cpi_ads_cur'])} ({money(r['cpi_ads_base'])}) |")
    return L


def block_trend_prev(f: dict) -> list:
    tp = f.get("trend_prev_year") or {}
    if not tp:
        return []
    weeks = tp["weeks"]
    L = []
    for code, rows in tp["products"].items():
        cur = f["trend"]["products"][code]
        L += [f"**{code} — cùng tuần năm trước**", "", "| Chỉ số | " + " | ".join(F.week_label_vn(w) for w in weeks) + " |",
              "|---|" + "---:|" * len(weeks)]
        L.append("| Re năm trước (VND) | " + " | ".join(money(r["re"]) for r in rows) + " |")
        L.append("| Re năm nay (VND) | " + " | ".join(money(r["re"]) for r in cur) + " |")
        L.append("| User tổng năm trước (người) | " + " | ".join(num(r["users"]) for r in rows) + " |")
        L.append("| CPI Ads năm trước (VND/user) | " + " | ".join(money(r["cpi_ads"]) for r in rows) + " |")
        L.append("| CPI Ads năm nay (VND/user) | " + " | ".join(money(r.get("cpi_ads")) for r in cur) + " |")
        L.append("")
    return L


def block_spikes(f: dict) -> list:
    sp = f.get("cross_app_spikes") or []
    if not sp:
        return ["Không có ngày nào ≥2 app cùng vọt số đơn ở một thị trường."]
    L = ["| Ngày | Thị trường | App (số đơn / trung vị ngày) |", "|---|---|---|"]
    for x in sp:
        L.append(f"| {x['ngay']} | {x['thi_truong']} | " + " · ".join(
            f"{a['app']} {num(a['don'])}/{_vn(a['trung_vi'], 1)}" for a in x["apps"]) + " |")
    return L


def render(f: dict, today: date) -> str:
    cur, pop, yoy = md_period(f["_period"])
    week = f["_period"]["week"]
    codes = ", ".join(f["_products"])
    cur_end = f["_period"]["cur"][1]
    L = [f"# [BÁO CÁO KINH DOANH TUẦN] — {f['_label']} — {week} ({cur})", "",
         f"**Sản phẩm:** So sánh danh mục — {codes}",
         f"**Ngày báo cáo:** {today:%d/%m/%Y}",
         f"**Yêu cầu bởi:** {f['_requested_by']}",
         "**Phân tích bởi:** <!-- VIẾT: tên skill/người -->",
         f"**Period so sánh:** PoP [{pop}] | YoY [{yoy}]",
         "**Nguồn dữ liệu:** Business Metrics (Power BI, hạt ngày) · Cơ cấu gói (Power BI) · Paid Ads "
         "4 kênh (Cleaned) · Lượt cài store (App Store Connect, Play Console) · Action log nhóm",
         "**Scope:** Re = IAP + Admob + Mobile + Web · ME = 7 khoản (Ads Install, Ads Non-Install, Thuế, "
         "Booking, Branding, Tool, Lương NS) · tuần ISO Thứ 2 – Chủ nhật",
         "", "---", ""]
    if f.get("_ban_som"):
        miss = sorted({d for v in f["_ban_som"]["ngay_thieu_user"].values() for d in v})
        span = f"{miss[0][8:10]}/{miss[0][5:7]}–{miss[-1][8:10]}/{miss[-1][5:7]}" if miss else "—"
        L += ["> **BẢN SỚM.** `User tổng` của tuần báo cáo chưa về đủ từ nguồn (các ngày " + span + "), nên "
              "User tổng / User Ads / User Organic, %CR_Tổng, CPI và phần tách theo User × CR của tuần này để "
              "trống, không suy luận từ các chỉ số đó. Doanh thu, Số đơn, ARPPU và chi phí đã đủ. Phân rã Δ Re "
              "tạm tách theo Số đơn × ARPPU. Báo cáo sẽ được dựng lại khi nguồn về đủ user.", ""]
    L += ["## 0. Action log tuần", "",
         "<!-- VIẾT: bảng App | Loại | Việc | Ngày | Thị trường × nền tảng — từ action log + mốc bên ngoài đã kiểm -->",
         "", "## A. Tóm tắt — điều số đã chứng minh", "",
         "<!-- VIẾT: 3–5 ý, CHỈ điều số đã chứng minh (đứng được ở mọi cửa sổ của season_sensitivity) -->", ""]
    L += block_summary(f)
    L += ["", "## B. Phân tích top-down", "", "### B1. Revenue", ""]
    L += block_headline(f)
    for code, e in f["products"].items():
        L += [f"#### {code} — phân rã Δ Re", ""] + block_decomp(e) + [""]
        L += block_mix(e) + [""]
        L += block_platform_market(e) + [""]
        L += [f"Ô đóng góp Δ lớn nhất (so tuần trước):", ""] + block_cells(e["top_cells"]["pop"], "tuần trước", _share_ok(e, "pop")) + [""]
        L += ["<!-- VIẾT: Fact → Inference cho app này -->", ""]
    L += ["#### Theo thị trường so cùng kỳ", ""]
    for code, e in f["products"].items():
        L += [f"**{code}**", ""] + block_market_yoy(e) + [""]
    L += ["### B2. User Acquisition", ""]
    for code, e in f["products"].items():
        L += [f"#### {code}", ""] + block_ua(e, cur_end) + [""] + block_user_split(e) + [""] \
            + block_paid_channels(e) + ["", "<!-- VIẾT -->", ""]
    L += ["### B3. Conversion Rate", "", "<!-- VIẾT: dựa trên dòng CR mix-vs-rate ở B1 -->", "",
          "### B4. ME/Re", ""]
    for code, e in f["products"].items():
        L += [f"#### {code}", ""] + block_cost(e) + [""]
    L += ["Chưa có ngưỡng Me/Re nào được chốt cho các app này (`revenue-scope.md` từng app) — mục này "
          "chỉ nêu số đo và xu hướng.", "", "### B5. Xu hướng 8 tuần", ""]
    L += block_trend(f)
    L += ["#### Cộng dồn mùa so cùng kỳ", ""] + block_season(f) + [""]
    L += ["#### Độ nhạy theo cửa sổ", ""] + block_sensitivity(f) + [""]
    L += block_trend_prev(f)
    L += ["#### Ngày nhiều app cùng vọt số đơn", ""] + block_spikes(f) + [""]
    L += ["## C. Tín hiệu cần chú ý", "",
          "| # | App | Tín hiệu (đã chứng minh bằng số) | Mức |",
          "|---|---|---|---|", "<!-- VIẾT: chỉ điều số chứng minh; không nêu nguyên nhân ở đây -->", "",
          "Biến động vượt ngưỡng (máy lọc):", ""] + block_flags(f)
    L += ["", "## D. Việc cần kiểm tuần này", "",
          "| # | Câu hỏi | Các giả thuyết cạnh tranh | Dữ liệu phân biệt được | Người phụ trách | Hạn |",
          "|---|---|---|---|---|---|", "<!-- VIẾT: mỗi giả thuyết chưa loại được phương án khác đi vào đây -->", "",
          "## E. Hành động", "",
          "<!-- VIẾT: CHỈ hành động có cơ chế đã kiểm (action log xác nhận, hoặc dữ liệu đã loại giả thuyết cạnh tranh). "
          "Không có thì ghi rõ 'Tuần này chưa có hành động nào đủ bằng chứng'. -->", "",
          "## F. Data Gaps", ""]
    L += block_data_notes(f)
    L += ["", "| # | Dữ liệu cần | Nguồn | Lý do cần | Ai cung cấp |", "|---|---|---|---|---|",
          "<!-- VIẾT -->", "",
          "## Câu hỏi chờ Leader MKT", "", "<!-- VIẾT: biến động >20% chưa giải thích được -->", ""]
    return "\n".join(L)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--group", required=True)
    ap.add_argument("--week", required=True)
    a = ap.parse_args(argv)
    d = F.out_dir(a.week)
    f = json.loads((d / f"{a.group}_facts.json").read_text(encoding="utf-8"))
    out = d / f"{a.group}_draft.md"
    out.write_text(render(f, date.today()), encoding="utf-8")
    print(f"[biz_weekly] khung báo cáo → {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
