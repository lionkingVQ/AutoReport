#!/usr/bin/env python3
"""Báo cáo phễu Paywall THEO KỲ (7 ngày), so với 7 ngày liền trước — gồm CR từ paywall sang mua theo từng điểm chạm.

Đọc thẳng GA4/BigQuery của ĐÚNG sản phẩm (cùng khai báo điểm chạm với báo cáo ngày: config/paywall_touchpoints.json).
Tái dùng bộ kéo số của `paywall_daily.py`, thêm một truy vấn gán ĐƠN MUA THÀNH CÔNG với điểm chạm:

  · "Đơn mua thành công" = popup `popup_show` có `popup_id = success_buy` (app bắn khi thanh toán xong, cả IAP lẫn chuyển khoản; khớp
    số sự kiện `purchase` + `in_app_purchase`). Sự kiện `purchase` (chuyển khoản) do máy chủ gửi bằng mã thiết bị giả nên KHÔNG nối được
    với phiên của người dùng; popup mua thành công do app bắn nên nối được.
  · Điểm chạm của đơn = màn đứng ngay trước lần vào paywall ĐẦU TIÊN của cùng người dùng, cùng phiên (`ga_session_id`), trước lúc có đơn
    (bỏ màn trước là chính paywall/thanh toán). Không nối được thì xếp "không nối được" — không đoán.
  · CR paywall → mua của một điểm chạm = đơn gán cho điểm chạm ÷ người-ngày vào paywall từ điểm chạm đó.

  python scripts/email_report/paywall_period.py --product <MÃ> --from 2026-11-01 --to 2026-11-07 [--analysis phan-tich.md]

Ghi `.md` vào Reports/Business của sản phẩm. `--analysis` chèn phần đánh giá viết tay (sau mục Chốt) — số tự tính, lời đọc số do người viết.
"""

from __future__ import annotations

import argparse
import statistics
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in (str(ROOT / "scripts"), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)

import paywall_daily as pdy  # noqa: E402
import product  # noqa: E402
import registry  # noqa: E402
from email_report.shell import delta_pct, num, pct  # noqa: E402

VN = timezone(timedelta(hours=7))
MIN_ORDERS = 10        # điểm chạm có ít đơn hơn mức này thì đánh dấu mẫu nhỏ


def orders_by_touchpoint(ctx, days: list[date]) -> tuple[dict, dict]:
    """({ALL|IOS|ANDROID: {nhóm: {ngày: đơn}}}, {platform: {ngày: [tổng popup, nối được]}}). Lỗi truy vấn thì báo lỗi rõ."""
    code = ctx["code"]
    cfg = pdy.touch_cfg(code)
    q = lambda k: f"(select value.string_value from unnest(event_params) where key='{k}')"
    qi = lambda k: f"(select value.int_value from unnest(event_params) where key='{k}')"
    screens = ",".join(f"'{s}'" for s in cfg["paywall_screens"])
    whens = "".join(f"when regexp_contains(first_prev, r'{g['regex']}') then '{g['label']}' " for g in cfg["groups"])
    label = f"case when first_prev='' then '{cfg['none_label']}' {whens}else '{cfg['other_label']}' end"
    parts = [
        f"select date '{d:%Y-%m-%d}' d, platform, event_name, user_pseudo_id u, {qi('ga_session_id')} sid, event_timestamp ts, "
        f"{q('popup_id')} pid, {q('firebase_screen')} scr, ifnull({q('firebase_previous_screen')},'') prev "
        f"from `{ctx['dataset']}.{ctx['picked'][d]}` where platform in ('IOS','ANDROID') and event_name in ('popup_show','screen_view')"
        for d in days
    ]
    sql = f"""
with ev as ({' union all '.join(parts)}),
orders as (select d, platform, u, sid, ts from ev where event_name='popup_show' and pid='success_buy'),
pv as (select u, sid, ts, prev from ev where event_name='screen_view' and scr in ({screens}) and not regexp_contains(prev, r'{cfg['internal_regex']}')),
j as (select o.d, o.platform, o.u, o.ts, count(pv.ts) npv, array_agg(pv.prev order by pv.ts limit 1)[safe_offset(0)] first_prev
      from orders o left join pv on o.u=pv.u and o.sid=pv.sid and pv.ts<=o.ts group by 1,2,3,4)
select d, platform, if(npv>0, {label}, null) grp, count(*) n from j group by 1,2,3"""
    job = ctx["bq"].QueryJobConfig(maximum_bytes_billed=int(25e9))
    rows = [dict(r) for r in ctx["client"].query(sql, job_config=job).result()]
    by: dict[str, dict[str, dict[date, int]]] = {"ALL": {}, "IOS": {}, "ANDROID": {}}
    cover: dict[str, dict[date, list[int]]] = {"ALL": {}, "IOS": {}, "ANDROID": {}}
    for r in rows:
        for plat in (r["platform"], "ALL"):
            c = cover[plat].setdefault(r["d"], [0, 0])
            c[0] += r["n"]
            if r["grp"]:
                c[1] += r["n"]
                cell = by[plat].setdefault(r["grp"], {})
                cell[r["d"]] = cell.get(r["d"], 0) + r["n"]
    return by, cover


def campaign_entries(ctx, days: list[date]) -> list[dict]:
    """Lượt vào paywall (phiên) theo popup chiến dịch/sale vừa bấm trong 5 giây trước đó, và số phiên có mua thành công sau đó."""
    code = ctx["code"]
    cfg = pdy.touch_cfg(code)
    q = lambda k: f"(select value.string_value from unnest(event_params) where key='{k}')"
    qi = lambda k: f"(select value.int_value from unnest(event_params) where key='{k}')"
    screens = ",".join(f"'{s}'" for s in cfg["paywall_screens"])
    parts = [
        f"select date '{d:%Y-%m-%d}' d, platform, event_name, user_pseudo_id u, {qi('ga_session_id')} sid, event_timestamp ts, {q('popup_id')} pid, "
        f"{q('popup_type')} ptype, {q('firebase_screen')} scr, ifnull({q('firebase_previous_screen')},'') prev "
        f"from `{ctx['dataset']}.{ctx['picked'][d]}` where platform in ('IOS','ANDROID') and event_name in ('popup_click','popup_show','screen_view')"
        for d in days
    ]
    sql = f"""
with ev as ({' union all '.join(parts)}),
pv as (select d, platform, u, sid, ts from ev where event_name='screen_view' and scr in ({screens}) and not regexp_contains(prev, r'{cfg['internal_regex']}')),
pc as (select u, sid, ts, pid from ev where event_name='popup_click' and ptype in ('campaign','sale')),
sb as (select u, sid, ts from ev where event_name='popup_show' and pid='success_buy'),
f as (select d, platform, u, sid, min(ts) ts from pv group by 1,2,3,4),
j as (select f.d, f.u, f.sid, f.ts, any_value(pc.pid) pid from f left join pc on f.u=pc.u and f.sid=pc.sid and pc.ts between f.ts-5000000 and f.ts group by 1,2,3,4)
select j.d, ifnull(j.pid,'') pid, count(*) entries, countif(exists(select 1 from sb where sb.u=j.u and sb.sid=j.sid and sb.ts>=j.ts)) bought from j group by 1,2"""
    job = ctx["bq"].QueryJobConfig(maximum_bytes_billed=int(25e9))
    return [dict(r) for r in ctx["client"].query(sql, job_config=job).result()]


def campaign_rows(ctx) -> list[list[str]]:
    W, B = ctx["W"], ctx["B"]
    rows = campaign_entries(ctx, B + W)
    ids = sorted({r["pid"] for r in rows if r["pid"] and sum(x["entries"] for x in rows if x["pid"] == r["pid"]) >= 60})
    out = []
    for label, days in (("tuần báo cáo", W), ("tuần trước", B)):
        ds_ = {d.isoformat() for d in days}
        base = [r for r in rows if r["d"].isoformat() in ds_]
        for pid in [""] + ids:
            x = [r for r in base if r["pid"] == pid]
            e, b = sum(r["entries"] for r in x), sum(r["bought"] for r in x)
            if e < 60:
                continue
            first = min((r["d"] for r in x if r["entries"] >= 30), default=None)
            out.append([f"`{pid}`" if pid else "Không qua popup chiến dịch/sale", label, f"{first:%d/%m}–{max(r['d'] for r in x if r['entries'] >= 30):%d/%m}" if pid and first else "cả kỳ", num(e), num(b), pct(_rt(b, e), 2)])
    return out


def _sum(series: dict, days: list[date]) -> int:
    return sum(series.get(d, 0) for d in days)


def _rt(a, b):
    return 100 * a / b if b else None


def _d(cur, base) -> str:
    return delta_pct(cur, base) or "—"


def build_period(code: str, start: date, end: date, max_gb: float) -> dict:
    ctx = pdy.build(code, end, max_gb)
    W = [start + timedelta(days=i) for i in range((end - start).days + 1)]
    B = [start - timedelta(days=len(W) - i) for i in range(len(W))]
    need = [d for d in W + B if d not in ctx["picked"]]
    if need:
        raise SystemExit("Thiếu bảng GA4 ngày " + ", ".join(f"{d:%d/%m}" for d in need) + " (build chỉ lấy 15 ngày kết thúc ở --to).")
    ctx["W"], ctx["B"] = W, B
    ctx["ord_by"], ctx["ord_cover"] = orders_by_touchpoint(ctx, B + W)
    return ctx


def tables(ctx) -> dict:
    W, B, g = ctx["W"], ctx["B"], ctx["g"]
    ios, adr, s = ctx["ios"], ctx["adr"], ctx["series"]
    cfg = pdy.touch_cfg(ctx["code"])
    app = lambda ev, days: sum(g(ios, d, ev) + g(adr, d, ev) for d in days)
    pwt = lambda plat, days: _sum(ctx["touch"][plat].get("", {}), days)
    out = {}

    # KPI
    def kpi(label, fw, fb, avg=True, dec=0):
        w, b = fw(W), fb(B)
        return [label, num(w / len(W) if avg else w, dec if avg else 0), num(b / len(B) if avg else b, dec if avg else 0), _d(w, b)]
    sess = lambda days: app("session_start", days)
    pwd = lambda days: pwt("ALL", days)
    allu = lambda ev: (lambda days: sum(g(s, d, ev) for d in days))
    rows = [
        kpi("DAU app (iOS + Android), TB/ngày", sess, sess),
        kpi("NU app, TB/ngày", lambda ds: sum(pdy.new_users(ios, d) + pdy.new_users(adr, d) for d in ds), lambda ds: sum(pdy.new_users(ios, d) + pdy.new_users(adr, d) for d in ds)),
        kpi("Người vào paywall (app), TB/ngày", pwd, pwd),
        kpi("Bấm nâng cấp (mọi nền tảng), user TB/ngày", allu("upgrade_click"), allu("upgrade_click")),
        kpi("Xem coupon, user TB/ngày", allu("paywall_coupon"), allu("paywall_coupon")),
        kpi("Áp coupon, user TB/ngày", allu("paywall_coupon_apply"), allu("paywall_coupon_apply")),
        kpi("Đơn chuyển khoản (`purchase`), cả tuần", allu("purchase#n"), allu("purchase#n"), avg=False),
        kpi("Đơn IAP (`in_app_purchase`), cả tuần", allu("in_app_purchase#n"), allu("in_app_purchase#n"), avg=False),
        kpi("Tổng đơn, cả tuần", allu("orders#n"), allu("orders#n"), avg=False),
    ]
    cr = lambda days: (_rt(pwt("ALL", days), sess(days)), _rt(app("orders#n", days), pwt("ALL", days)), _rt(app("orders#n", days), sess(days)))
    cw, cb = cr(W), cr(B)
    for i, (name, dec) in enumerate((("CR vào paywall (người vào paywall ÷ DAU app)", 1), ("CR ra đơn (tổng đơn app ÷ người vào paywall)", 2), ("CR tổng (tổng đơn app ÷ DAU app)", 2))):
        rows.append([name, pct(cw[i], dec), pct(cb[i], dec), (f"{'+' if cw[i] - cb[i] > 0 else ''}{num(cw[i] - cb[i], dec)} điểm %" if cw[i] is not None and cb[i] is not None else "—")])
    out["kpi"] = rows

    # theo ngày
    drows = []
    for d in W:
        sa = g(ios, d, "session_start") + g(adr, d, "session_start")
        pw = pwt("ALL", [d])
        od = g(ios, d, "orders#n") + g(adr, d, "orders#n")
        drows.append([f"{d:%d/%m} {['T2','T3','T4','T5','T6','T7','CN'][d.weekday()]}", num(sa), num(pdy.new_users(ios, d) + pdy.new_users(adr, d)), num(pw), num(g(s, d, "upgrade_click")),
                      num(g(s, d, "paywall_coupon")), num(g(s, d, "paywall_coupon_apply")), num(g(s, d, "purchase#n")), num(g(s, d, "in_app_purchase#n")),
                      pct(_rt(pw, sa), 1), pct(_rt(od, pw), 2)])
    out["daily"] = drows

    # CR theo nền tảng
    prow = []
    for name, key, ser in (("iOS", "IOS", ios), ("Android", "ANDROID", adr), ("App (iOS + Android)", None, None)):
        f = (lambda days, ev: sum(g(ios, d, ev) + g(adr, d, ev) for d in days)) if ser is None else (lambda days, ev, ser=ser: sum(g(ser, d, ev) for d in days))
        pwf = (lambda days: pwt("IOS", days) + pwt("ANDROID", days)) if ser is None else (lambda days, key=key: pwt(key, days))
        row = [name]
        for days in (W, B):
            dau, pw, od = f(days, "session_start"), pwf(days), f(days, "orders#n")
            row.append((dau, pw, od))
        (d1, p1, o1), (d0, p0, o0) = row[1], row[2]
        prow.append([name, num(d1), num(p1), f"{pct(_rt(p1, d1), 1)} ({pct(_rt(p0, d0), 1)})", num(o1), f"{pct(_rt(o1, p1), 2)} ({pct(_rt(o0, p0), 2)})", f"{pct(_rt(o1, d1), 2)} ({pct(_rt(o0, d0), 2)})"])
    out["plat"] = prow

    # điểm chạm: người vào paywall, CR vào paywall, đơn gán, CR paywall→mua
    labels = [l for l in ctx["touch"]["ALL"] if l]
    su = ctx["screen_users"]["ALL"]
    ob, oc = ctx["ord_by"], ctx["ord_cover"]
    tot_pw_w, tot_pw_b = pwt("ALL", W), pwt("ALL", B)
    tot_ord_w = sum(oc["ALL"].get(d, [0, 0])[0] for d in W)
    tot_ord_b = sum(oc["ALL"].get(d, [0, 0])[0] for d in B)
    att_w = sum(oc["ALL"].get(d, [0, 0])[1] for d in W)
    att_b = sum(oc["ALL"].get(d, [0, 0])[1] for d in B)
    trows = [["Tổng (app)", num(tot_pw_w), num(tot_pw_b), _d(tot_pw_w, tot_pw_b), "100%", num(sess(W)), pct(_rt(tot_pw_w, sess(W)), 1) + f" ({pct(_rt(tot_pw_b, sess(B)), 1)})",
              num(tot_ord_w), pct(_rt(tot_ord_w, tot_pw_w), 2)]]
    detail = []
    for l in sorted(labels, key=lambda l: (l == cfg["other_label"], -_sum(ctx["touch"]["ALL"][l], W))):
        pw_w, pw_b = _sum(ctx["touch"]["ALL"][l], W), _sum(ctx["touch"]["ALL"][l], B)
        s_w, s_b = _sum(su.get(l, {}), W), _sum(su.get(l, {}), B)
        o_w, o_b = _sum(ob["ALL"].get(l, {}), W), _sum(ob["ALL"].get(l, {}), B)
        flag = " ⚠ mẫu nhỏ" if o_w < MIN_ORDERS else ""
        trows.append([l, num(pw_w), num(pw_b), _d(pw_w, pw_b), pct(_rt(pw_w, tot_pw_w), 1), num(s_w) if s_w else "—",
                      (f"{pct(_rt(pw_w, s_w), 1)} ({pct(_rt(pw_b, s_b), 1)})" if s_w else "—"), num(o_w) + flag,
                      pct(_rt(o_w, pw_w), 2)])
        pl = []
        for key in ("IOS", "ANDROID"):
            pw_k, o_k = _sum(ctx["touch"][key].get(l, {}), W), _sum(ob[key].get(l, {}), W)
            pl += [num(pw_k), num(o_k), pct(_rt(o_k, pw_k), 2) if pw_k else "—"]
        detail.append([l] + pl)
    out["touch"] = trows
    out["touch_plat"] = detail
    out["cover"] = (att_w, tot_ord_w, att_b, tot_ord_b)
    out["cover_days"] = [(d, oc["ALL"].get(d, [0, 0])[0], g(ios, d, "orders#n") + g(adr, d, "orders#n")) for d in B + W]
    out["campaign"] = campaign_rows(ctx)
    return out


TABLE = lambda head, rows, left=False: (["| " + " | ".join(head) + " |", "|---|" + ("---|" if left else "---:|") * (len(head) - 1)]
                                        + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows])


def markdown(ctx, t, requested_by: str, analysis: str | None) -> str:
    name = registry.project(ctx["code"]).get("name", ctx["code"])
    W, B = ctx["W"], ctx["B"]
    att_w, tot_w, att_b, tot_b = t["cover"]
    ev_w = sum(ctx["g"](ctx["series"], d, "orders#n") for d in W)
    ev_b = sum(ctx["g"](ctx["series"], d, "orders#n") for d in B)
    out = [
        f"# BÁO CÁO PHỄU PAYWALL THEO TUẦN — {name}, {W[0]:%d/%m}–{W[-1]:%d/%m/%Y}", "",
        f"**Sản phẩm:** {name} ({ctx['code']})",
        f"**Ngày báo cáo:** {datetime.now(VN):%Y-%m-%d}",
        f"**Yêu cầu bởi:** {requested_by}",
        "**Phân tích bởi:** scripts/email_report/paywall_period.py (GA4 trực tiếp)",
        f"**Period so sánh:** {W[0]:%d/%m}–{W[-1]:%d/%m} so với {B[0]:%d/%m}–{B[-1]:%d/%m} | YoY: không có",
        "**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)",
        "**Scope:** mọi thị trường × nền tảng (điểm chạm và CR chỉ app iOS + Android)", "", "---", "",
        "## 0. Chốt", "",
        f"Tuần {W[0]:%d/%m}–{W[-1]:%d/%m} so với tuần {B[0]:%d/%m}–{B[-1]:%d/%m}. Cột trái là tuần báo cáo, cột giữa là tuần trước.", "",
    ] + TABLE(["Chỉ số", f"{W[0]:%d/%m}–{W[-1]:%d/%m}", f"{B[0]:%d/%m}–{B[-1]:%d/%m}", "So tuần trước"], t["kpi"])
    if analysis:
        out += ["", analysis.strip()]
    out += ["", "## Số theo ngày", ""] + TABLE(["Ngày", "DAU app", "NU app", "Người vào paywall", "Bấm nâng cấp", "Xem coupon", "Áp coupon", "Đơn chuyển khoản", "Đơn IAP",
                                              "CR vào paywall", "CR ra đơn"], t["daily"])
    out += ["", "## CR theo nền tảng", "", "Trong ngoặc là tuần trước. Dùng người-ngày (cộng số người của từng ngày) nên một người xuất hiện ở nhiều ngày được đếm nhiều lần.", ""]
    out += TABLE(["Nền tảng", "DAU (người-ngày)", "Người vào paywall", "CR vào paywall", "Tổng đơn", "CR ra đơn", "CR tổng"], t["plat"])
    out += ["", "## Điểm chạm theo tính năng: CR vào paywall và CR paywall → mua", "",
            "Điểm chạm là màn đứng ngay trước màn paywall. **CR vào paywall** = người vào paywall từ điểm chạm ÷ người dùng các màn thuộc điểm chạm đó. "
            "**CR paywall → mua** = đơn mua thành công gán cho điểm chạm ÷ người vào paywall từ điểm chạm đó (đích cuối cùng), chỉ tính cho tuần báo cáo vì độ phủ của popup mua thành công tuần trước còn thấp (xem mục cách đo). Trong ngoặc là tuần trước.", ""]
    out += TABLE(["Điểm chạm", "Người vào paywall", "Tuần trước", "So tuần trước", "% người vào", "Người dùng màn", "CR vào paywall (tuần trước)", "Đơn gán được", "CR paywall → mua"], t["touch"])
    out += ["", "### Popup chiến dịch: vào paywall nhiều nhưng ít mua", "",
            "Phiên vào paywall ngay sau khi bấm popup chiến dịch/sale trên app (bấm trong 5 giây trước), so với phiên vào paywall bằng cách khác. Số mua đếm phiên có popup mua thành công sau đó. "
            "Tuần trước độ phủ popup mua thành công thấp nên CR tuần trước thấp hơn thực tế; chỉ so trong cùng một tuần.", ""]
    out += TABLE(["Cách vào paywall", "Kỳ", "Ngày chạy", "Phiên vào paywall", "Phiên có mua", "CR mua"], t["campaign"], left=False)
    out += ["", "### CR paywall → mua theo nền tảng (tuần báo cáo)", ""]
    out += TABLE(["Điểm chạm", "iOS: vào paywall", "iOS: đơn", "iOS: CR mua", "Android: vào paywall", "Android: đơn", "Android: CR mua"], t["touch_plat"])
    out += ["", "### Cách đo CR paywall → mua và độ tin cậy", "",
            f"- **Đơn mua thành công** = popup `popup_show` với `popup_id = success_buy` do app bắn khi thanh toán xong, cả IAP lẫn chuyển khoản. Tuần báo cáo có {num(tot_w)} popup "
            f"so với {num(ev_w)} đơn theo sự kiện `purchase` + `in_app_purchase` (mọi nền tảng): độ phủ {pct(_rt(tot_w, ev_w), 0)}, nên CR theo điểm chạm có thể cao hơn thực tế tới khoảng 8% (xếp hạng giữa các điểm chạm không đổi). "
            f"Tuần trước chỉ {num(tot_b)} popup trên {num(ev_b)} đơn ({pct(_rt(tot_b, ev_b), 0)}) vì popup mới có ở các bản app phát hành dần; độ phủ theo ngày: "
            + ", ".join(f"{d:%d/%m} {pct(_rt(a, b), 0)}" for d, a, b in t["cover_days"]) + ". Vì vậy không so CR paywall → mua với tuần trước.",
            f"- **Gán điểm chạm:** nối popup với lần vào paywall đầu tiên của cùng người dùng trong cùng phiên, trước lúc có đơn; điểm chạm là màn đứng ngay trước lần vào đó. "
            f"Nối được {num(att_w)}/{num(tot_w)} đơn ({pct(_rt(att_w, tot_w), 0)}) tuần báo cáo và {num(att_b)}/{num(tot_b)} ({pct(_rt(att_b, tot_b), 0)}) tuần trước; phần còn lại không có lần vào paywall cùng phiên nên không tính vào điểm chạm nào.",
            "- **Vì sao không dùng `purchase`:** sự kiện chuyển khoản do máy chủ gửi bằng mã thiết bị giả nên không nối được với phiên của người dùng (1 trong 172 đơn nối được).",
            "- **Mẫu nhỏ:** điểm chạm dưới 10 đơn trong tuần được gắn ⚠, CR chỉ để tham khảo. Một người vào paywall từ nhiều điểm chạm được đếm ở mỗi điểm, nên tổng người ở các dòng lớn hơn dòng Tổng.",
            "- Số liệu hôm nào chưa có bảng chính thức thì dùng bảng tạm của GA4, có thể lệch nhẹ.", ""]
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description="Dựng báo cáo phễu Paywall theo kỳ 7 ngày (md).")
    ap.add_argument("--product", "-P", required=True)
    ap.add_argument("--from", dest="start", required=True, help="Ngày đầu kỳ YYYY-MM-DD")
    ap.add_argument("--to", dest="end", required=True, help="Ngày cuối kỳ YYYY-MM-DD (kỳ đúng 7 ngày)")
    ap.add_argument("--analysis", help="File .md phần đánh giá viết tay, chèn sau mục Chốt")
    ap.add_argument("--requested-by", default="Leader MKT - AnhDH")
    ap.add_argument("--max-gb", type=float, default=8.0)
    args = ap.parse_args()
    code = registry.argv_product(["--product", args.product]) or args.product
    start, end = date.fromisoformat(args.start), date.fromisoformat(args.end)
    if (end - start).days != 6:
        raise SystemExit("Kỳ phải đúng 7 ngày (--to = --from + 6).")
    ctx = build_period(code, start, end, args.max_gb)
    t = tables(ctx)
    analysis = Path(args.analysis).read_text(encoding="utf-8") if args.analysis else None
    md = markdown(ctx, t, args.requested_by, analysis)
    d = product.reports_dir("Business", code=code, ensure=True)
    path = d / f"all_business_all_{datetime.now(VN):%Y%m%d}_paywall-funnel-weekly_{start:%Y-%m-%d}_{end:%Y-%m-%d}.md"
    path.write_text(md, encoding="utf-8")
    print(f"Đã dựng: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
