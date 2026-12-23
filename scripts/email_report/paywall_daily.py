#!/usr/bin/env python3
"""Email phễu Paywall HẰNG NGÀY — một màn hình: dòng chốt, một bảng 5 chỉ số, tối đa 3 điểm cần chú ý.

Số đọc thẳng GA4/BigQuery của ĐÚNG sản phẩm (dataset + dự án tính tiền khai ở config/projects.json),
chỉ quét ~15 ngày và có trần `--max-gb`. Ngày báo cáo chưa có bảng chính thức thì dùng bảng tạm (intraday).
Mặc định chỉ DỰNG (html + bản chữ + file .md trong Reports/Business); gửi khi thêm `--send`.

  python scripts/email_report/paywall_daily.py --product <MÃ>                    # báo cáo cho hôm qua, chỉ dựng
  python scripts/email_report/paywall_daily.py --product <MÃ> --date 2026-10-28 --send      # gửi tới người nhận khai ở config/report_recipients.json
  python scripts/email_report/paywall_daily.py --product <MÃ> --date 2026-10-28 --to a@x.com --send   # chỉ gửi địa chỉ chỉ định

Phễu: người vào paywall → bấm nâng cấp → (xem coupon → áp coupon, nếu sản phẩm có) → đơn Purchase / IAP.
Tên sự kiện GA4 thật và điểm chạm khai THEO SẢN PHẨM ở config/paywall_touchpoints.json (events, entry/paywall_screens, groups); thiếu khai báo thì báo lỗi.
Đếm user duy nhất mỗi ngày, mọi thị trường; so với hôm trước và trung bình 7 ngày liền trước.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import event_tracking_check  # noqa: E402
import product  # noqa: E402
import registry  # noqa: E402
from email_report.palette import Palette, PaletteError, load_palette  # noqa: E402
from email_report.shell import Col, Email, GROUP_NAME, SENDER_NAME, Row, delta_pct, delta_pp, num, pct, toned, tone_by_delta  # noqa: E402

# Vai trò sự kiện → khoá nội bộ của bộ dựng. Tên sự kiện GA4 thật của từng sản phẩm khai ở config/paywall_touchpoints.json → events.
# Bắt buộc: dau, new_app, click, purchase, iap. Tuỳ chọn: new_web; coupon_view + coupon_apply (cùng khai hoặc cùng bỏ).
ROLE_KEY = {"dau": "session_start", "new_app": "first_open", "new_web": "first_visit", "click": "upgrade_click",
            "coupon_view": "paywall_coupon", "coupon_apply": "paywall_coupon_apply", "purchase": "purchase", "iap": "in_app_purchase"}
REQUIRED_ROLES = ("dau", "new_app", "click", "purchase", "iap")
WINDOW_DAYS = 14          # lấy d-14..d: đủ cho TB 7 ngày liền trước + 1 ngày so sánh + kiểm kỷ lục
VN = timezone(timedelta(hours=7))
TONE_THRESHOLD = 15.0     # % — ngoài ngưỡng này mới tô đỏ/xanh
PURCHASE_NOISE = 25.0     # đơn mua ít (vài chục/ngày) nên ngưỡng rộng hơn
MIN_BASE = 30             # nền tảng có TB 7 ngày dưới mức này thì không nêu % (mẫu quá nhỏ)
MIN_SHOW_BUY = 100        # bảng đơn theo điểm chạm: điểm chạm không có đơn vẫn hiện nếu TB 7 ngày có từng này người vào paywall (đông người mà không ra đơn là thông tin)


# ── lấy dữ liệu ───────────────────────────────────────────────────────────────

def _client(code: str):
    from google.cloud import bigquery
    from google.oauth2 import service_account

    billing, dataset = registry.bq_defaults(code)
    key = registry.project(code).get("ga4_sa_key") or "config/sa-bigquery.json"
    cred = service_account.Credentials.from_service_account_file(str(ROOT / key))
    client = bigquery.Client(project=billing, credentials=cred)
    client = bigquery.Client(project=billing, credentials=cred, location=client.get_dataset(dataset).location)
    return client, dataset, bigquery


def _sources(client, dataset: str, days: list[date]) -> tuple[dict[date, str], list[date]]:
    """Mỗi ngày dùng bảng chính thức nếu có, không thì bảng tạm; trả (ngày → tên bảng, ngày thiếu)."""
    tables = {t.table_id for t in client.list_tables(dataset)}
    picked, missing = {}, []
    for d in days:
        s = d.strftime("%Y%m%d")
        if f"events_{s}" in tables:
            picked[d] = f"events_{s}"
        elif f"events_intraday_{s}" in tables:
            picked[d] = f"events_intraday_{s}"
        else:
            missing.append(d)
    return picked, missing


def pull(code: str, report_day: date, max_gb: float):
    rev = {actual: key for key, actual in event_map(code).items()}   # kiểm khai báo TRƯỚC khi quét BigQuery
    touch_cfg(code)
    client, dataset, bq = _client(code)
    days = [report_day - timedelta(days=i) for i in range(WINDOW_DAYS, -1, -1)]
    picked, missing = _sources(client, dataset, days)
    if report_day not in picked:
        raise SystemExit(f"Chưa có dữ liệu GA4 ngày {report_day:%d/%m/%Y} (cả bảng chính thức lẫn bảng tạm).")
    ev = ",".join(f"'{e}'" for e in rev)
    parts = [
        f"select date '{d:%Y-%m-%d}' d, platform, event_name, count(distinct user_pseudo_id) u, count(*) n "
        f"from `{dataset}.{t}` where event_name in ({ev}) group by 1,2,3"
        for d, t in picked.items()
    ]
    sql = " union all ".join(parts)
    cfg = bq.QueryJobConfig(maximum_bytes_billed=int(max_gb * 1e9))
    rows = [dict(r) for r in client.query(sql, job_config=cfg).result()]
    for r in rows:
        r["event_name"] = rev[r["event_name"]]      # tên GA4 thật → khoá nội bộ
    tp_rows = [dict(r) for r in client.query(_touch_sql(code, dataset, picked), job_config=cfg).result()]
    tcfg, buy_rows = touch_cfg(code), []
    if tcfg.get("purchase_has_source") and tcfg.get("purchase_source_param") and tcfg.get("entry"):   # sự kiện mua mang sẵn nguồn paywall → đo đơn theo điểm chạm
        buy_rows = [dict(r) for r in client.query(_buy_touch_sql(code, dataset, picked), job_config=cfg).result()]
    su_rows = []
    if not tcfg.get("entry"):   # mẫu số CR vào paywall của điểm chạm = người mở màn thuộc nhóm; sản phẩm đọc nguồn từ tham số sự kiện (`entry`) không có mẫu số này
        su_rows = [dict(r) for r in client.query(_screen_users_sql(code, dataset, picked), job_config=cfg).result()]
    return client, dataset, bq, picked, missing, rows, tp_rows, buy_rows, su_rows


def entry_orders(ctx_like: dict) -> dict[str, dict]:
    """Đơn mua theo điểm chạm gốc cho sản phẩm khai `entry_orders` ở config/paywall_touchpoints.json ({event, filter_param, filter_value, source_param}):
    user duy nhất của sự kiện `event` có `filter_param` = `filter_value` (vd popup mua thành công) theo giá trị `source_param`.
    Sản phẩm không khai, hoặc chưa có bản app nào gửi tham số nguồn, thì trả {} (bảng không hiện). Lỗi truy vấn cũng trả {}."""
    eo = touch_cfg(ctx_like["code"]).get("entry_orders")
    if not eo:
        return {}
    client, dataset, bq, picked, d, base = (ctx_like[k] for k in ("client", "dataset", "bq", "picked", "day", "base_days"))
    days = [d] + base
    if any(x not in picked for x in days):
        return {}
    q = lambda k: f"(select value.string_value from unnest(event_params) where key='{k}')"
    parts = [f"select date '{x:%Y-%m-%d}' d, platform, {q(eo['source_param'])} es, user_pseudo_id from `{dataset}.{picked[x]}` "
             f"where event_name='{eo['event']}' and platform in ('IOS','ANDROID') and {q(eo['filter_param'])}='{eo['filter_value']}' "
             f"and {q(eo['source_param'])} is not null" for x in days]
    sql = "select d, platform, es, count(distinct user_pseudo_id) u from (" + " union all ".join(parts) + ") group by 1,2,3"
    try:
        rows = [dict(r) for r in client.query(sql, job_config=bq.QueryJobConfig(maximum_bytes_billed=int(6e9))).result()]
    except Exception:
        return {}
    out: dict[str, dict] = {}
    for r in rows:
        cell = out.setdefault(r["es"], {"cur": 0, "base": 0.0, "ios": 0, "adr": 0})
        if r["d"] == d:
            cell["cur"] += r["u"]
            cell["ios" if r["platform"] == "IOS" else "adr"] += r["u"]
        else:
            cell["base"] += r["u"] / len(base)
    return {k: v for k, v in out.items() if v["cur"] or v["base"]}


def sku_orders(ctx_like: dict) -> list[dict]:
    """Đơn mua theo SKU, mỗi ngày × nền tảng × loại đơn: chuyển khoản = items[].item_id của `purchase`, IAP = `product_id` của
    `in_app_purchase`. Đếm số lần bắn (cùng cách đếm Đơn chuyển khoản / Đơn IAP ở bảng chốt). Đơn không mang SKU ghi '(không có SKU)'.
    Lỗi truy vấn trả [] (bảng không hiện)."""
    client, dataset, bq, picked, d, base = (ctx_like[k] for k in ("client", "dataset", "bq", "picked", "day", "base_days"))
    days = [x for x in [d] + base if x in picked]
    q = lambda k: f"(select value.string_value from unnest(event_params) where key='{k}')"
    parts = []
    for x in days:
        t = f"`{dataset}.{picked[x]}`"
        parts.append(f"select date '{x:%Y-%m-%d}' d, platform, 'ck' kind, ifnull((select any_value(item_id) from unnest(items)), '(không có SKU)') sku "
                     f"from {t} where event_name='purchase'")
        parts.append(f"select date '{x:%Y-%m-%d}' d, platform, 'iap' kind, ifnull({q('product_id')}, '(không có SKU)') sku "
                     f"from {t} where event_name='in_app_purchase'")
    sql = "select d, platform, kind, sku, count(*) n from (" + " union all ".join(parts) + ") group by 1,2,3,4"
    try:
        return [dict(r) for r in client.query(sql, job_config=bq.QueryJobConfig(maximum_bytes_billed=int(6e9))).result()]
    except Exception:
        return []


def branch_rows(ctx_like: dict) -> list[dict]:
    """Phễu của từng NHÁNH khai ở `branches` (config/paywall_touchpoints.json), mỗi ngày × nền tảng, chỉ app iOS + Android:
    người thấy popup → người bấm nút nâng cấp của popup → người vào paywall với `entry_source` = popup:<popup_id> → người thấy popup mua
    thành công cùng `entry_source` → đơn (số lần bắn sự kiện mua) của chính những người đó trong ngày, tách gói đích theo SKU.
    Popup mua thành công không mang SKU nên gói lấy từ `purchase` (items[].item_id) / `in_app_purchase` (product_id) cùng người cùng ngày.
    Sản phẩm không khai nhánh, thiếu `entry_orders`, hoặc lỗi truy vấn → []."""
    cfg = touch_cfg(ctx_like["code"])
    brs, eo, ecfg = cfg.get("branches") or [], cfg.get("entry_orders"), es_cfg(ctx_like["code"])
    if not brs or not eo or not ecfg:
        return []
    client, dataset, bq, picked, d, base = (ctx_like[k] for k in ("client", "dataset", "bq", "picked", "day", "base_days"))
    emap = {v: k for k, v in event_map(ctx_like["code"]).items()}
    buy_ev, iap_ev = emap.get("purchase"), emap.get("in_app_purchase")
    q = lambda k: f"(select value.string_value from unnest(event_params) where key='{k}')"
    screens = ",".join(f"'{x}'" for x in cfg["paywall_screens"])
    out = []
    for b in brs:
        es = f"popup:{b['popup_id']}"
        parts = []
        for x in [y for y in [d] + base if y in picked]:
            t = f"`{dataset}.{picked[x]}`"
            parts.append(
                f"select date '{x:%Y-%m-%d}' d, platform, user_pseudo_id u, event_name ev, {q('popup_id')} pid, {q('action')} act, "
                f"{q('firebase_screen')} scr, {q(ecfg['param'])} es, {q(eo['filter_param'])} fv, "
                f"coalesce({q('product_id')}, (select any_value(item_id) from unnest(items))) sku from {t} "
                f"where platform in ('IOS','ANDROID') and event_name in ('popup_show','popup_click','screen_view','{eo['event']}','{buy_ev}','{iap_ev}')")
        sql = f"""with e as ({' union all '.join(parts)}),
buyers as (select distinct d, platform, u from e where ev='{eo['event']}' and fv='{eo['filter_value']}' and es='{es}')
select d, platform,
 count(distinct if(ev='popup_show' and pid='{b['popup_id']}', u, null)) shown,
 count(distinct if(ev='popup_click' and pid='{b['popup_id']}' and act='{b['click_action']}', u, null)) clicked,
 count(distinct if(ev='screen_view' and scr in ({screens}) and es='{es}', u, null)) paywall,
 (select count(*) from buyers y where y.d=e.d and y.platform=e.platform) buyers,
 (select count(*) from e z join buyers y using (d, platform, u) where z.d=e.d and z.platform=e.platform and z.ev in ('{buy_ev}','{iap_ev}')) orders,
 (select count(*) from e z join buyers y using (d, platform, u) where z.d=e.d and z.platform=e.platform and z.ev in ('{buy_ev}','{iap_ev}')
   and regexp_contains(ifnull(z.sku,''), r'{b['target_sku_regex']}')) target
from e group by 1, 2"""
        try:
            rows = [dict(r) for r in client.query(sql, job_config=bq.QueryJobConfig(maximum_bytes_billed=int(8e9))).result()]
        except Exception as exc:
            print(f"[nhánh {b['label']}] không truy vấn được: {exc}")
            continue
        out.append({"cfg": b, "rows": rows})
    return out


def branch_view(ctx) -> list[dict]:
    """Bảng từng nhánh: mỗi bước một dòng (ngày báo cáo, TB 7 ngày, iOS, Android); TB 7 ngày chỉ tính các ngày từ `since` của nhánh."""
    d, base = ctx["day"], ctx["base_days"]
    steps = [("shown", "Thấy popup"), ("clicked", "Bấm nâng cấp trên popup"), ("paywall", "Vào paywall từ popup"),
             ("buyers", "Mua thành công (người)"), ("orders", "Đơn của người mua"), ("target", None)]
    out = []
    for br in ctx.get("branches") or []:
        b = br["cfg"]
        since = date.fromisoformat(b["since"]) if b.get("since") else None
        bdays = [x for x in base if not since or x >= since]
        rows = []
        for key, label in steps:
            label = label or f"Đơn {b['target_label']}"
            val = lambda day, plat=None: sum(r[key] for r in br["rows"] if r["d"] == day and (plat is None or r["platform"] == plat))
            rows.append(dict(key=key, label=label, cur=val(d), base=(sum(val(x) for x in bdays) / len(bdays)) if bdays else None,
                             ios=val(d, "IOS"), adr=val(d, "ANDROID")))
        by = {r["key"]: r for r in rows}
        rate = lambda a, c: 100 * by[a]["cur"] / by[c]["cur"] if by[c]["cur"] else None
        out.append(dict(label=b["label"], target=b["target_label"], popup=b["popup_id"], rows=rows, bdays=bdays,
                        cr_click=rate("clicked", "shown"), cr_buy=rate("buyers", "paywall"),
                        cr_target=100 * by["target"]["cur"] / by["shown"]["cur"] if by["shown"]["cur"] else None))
    return out


def feature_cfg(code: str) -> dict | None:
    """Khối `entry_source.feature_groups` (gom điểm chạm theo MÀN TÍNH NĂNG) của sản phẩm; None khi không khai."""
    return (es_cfg(code) or {}).get("feature_groups")


def _feature_case(fg: dict, col: str) -> str:
    """CASE gom tên màn (screen_name) thành nhãn màn tính năng; không khớp nhóm nào → other_label."""
    whens = "".join(f"when regexp_contains({col}, r'{g['regex']}') then '{g['label']}' " for g in fg["groups"])
    return f"case {whens}else '{fg['other_label']}' end"


def feature_rows(ctx_like: dict) -> dict:
    """Người vào paywall, người vào qua popup, người mua thành công và người dùng màn, theo MÀN TÍNH NĂNG, mỗi ngày × nền tảng (app iOS + Android).
    Màn tính năng của một lượt vào paywall:
    - `entry_source` là tên màn → màn đó;
    - `entry_source` = popup:<mã> → màn đang mở khi popup hiện = tham số `popup_source_param` của lần `popup_show` <mã> gần nhất
      của cùng người trong ngày (sheet: popup_show mang source = screen_view cuối);
    - noti:<loại> / deeplink / unknown / không gửi → nhóm riêng (không phải màn).
    Mua thành công = popup `entry_orders` (success_buy) mang `entry_source`, quy về màn theo cùng cách. Lỗi truy vấn → {}."""
    code = ctx_like["code"]
    fg, ecfg, eo, cfg = feature_cfg(code), es_cfg(code), touch_cfg(code).get("entry_orders"), touch_cfg(code)
    if not fg or not ecfg:
        return {}
    client, dataset, bq, picked, d, base = (ctx_like[k] for k in ("client", "dataset", "bq", "picked", "day", "base_days"))
    q = lambda k: f"(select value.string_value from unnest(event_params) where key='{k}')"
    screens = ",".join(f"'{x}'" for x in cfg["paywall_screens"])
    buy_pid = eo["filter_value"] if eo else "#"
    parts = [f"select date '{x:%Y-%m-%d}' d, platform, user_pseudo_id u, event_timestamp ts, event_name ev, {q('firebase_screen')} scr, "
             f"{q(ecfg['param'])} es, {q('popup_id')} pid, {q(fg.get('popup_source_param', 'source'))} src from `{dataset}.{picked[x]}` "
             f"where platform in ('IOS','ANDROID') and event_name in ('screen_view','popup_show')" for x in [d] + base if x in picked]
    specials = "".join(f"when es='{k}' then '{v}' " for k, v in ecfg.get("value_labels", {}).items())
    sql = f"""with e as ({' union all '.join(parts)}),
x as (select *, (ev='popup_show' and ifnull(pid,'')!='{buy_pid}') is_src from e where ev='popup_show' or scr in ({screens})),
y as (select *, last_value(if(is_src, src, null) ignore nulls) over (partition by d, u, if(is_src, concat('popup:', pid), es)
        order by ts rows between unbounded preceding and current row) lsrc from x),
z as (select d, platform, u, ev, starts_with(ifnull(es,''), 'popup:') via_popup,
        case when ifnull(es,'')='' then '#none' when starts_with(es, 'noti:') then '{fg['noti_label']}' {specials}
             when starts_with(es, 'popup:') and ifnull(lsrc,'')='' then '{fg['popup_nosrc_label']}'
             else {_feature_case(fg, "if(starts_with(es, 'popup:'), lsrc, es)")} end grp
      from y where (ev='screen_view' and scr in ({screens})) or (ev='popup_show' and pid='{buy_pid}' and ifnull(es,'')!=''))
select d, platform, grp, 'pw' m, count(distinct u) n from z where ev='screen_view' group by 1,2,3
union all select d, platform, grp, 'popup', count(distinct u) from z where ev='screen_view' and via_popup group by 1,2,3
union all select d, platform, grp, 'buy', count(distinct u) from z where ev='popup_show' group by 1,2,3
union all select d, platform, {_feature_case(fg, 'scr')} grp, 'su', count(distinct u) from e where ev='screen_view' and scr is not null group by 1,2,3"""
    try:
        rows = [dict(r) for r in client.query(sql, job_config=bq.QueryJobConfig(maximum_bytes_billed=int(12e9))).result()]
    except Exception as exc:
        print(f"[điểm chạm theo màn tính năng] không truy vấn được: {exc}")
        return {}
    out: dict = {"ALL": {}, "IOS": {}, "ANDROID": {}}
    for r in rows:
        for plat in (r["platform"], "ALL"):
            cell = out[plat].setdefault(r["grp"], {}).setdefault(r["m"], {})
            cell[r["d"]] = cell.get(r["d"], 0) + r["n"]
    return out


def feature_view(ctx, pw_total: dict, tbase: list[date]) -> list[dict]:
    """Bảng điểm chạm theo màn tính năng: mỗi màn một dòng (người, TB 7 ngày, % người vào, iOS/Android, qua popup, người dùng màn, CR vào paywall,
    đơn (người), CR ra đơn). Nhóm không phải màn (thông báo, deeplink, chưa gửi…) xếp cuối và không có mẫu số người dùng màn."""
    fr, fg = ctx.get("feature") or {}, feature_cfg(ctx["code"])
    if not fr or not fg:
        return []
    d, ecfg = ctx["day"], es_cfg(ctx["code"])
    screen_groups = {g["label"] for g in fg["groups"]}
    get = lambda plat, grp, m, day: fr[plat].get(grp, {}).get(m, {}).get(day, 0)
    b_avg = lambda grp, m: (sum(get("ALL", grp, m, b) for b in tbase) / len(tbase)) if tbase else None
    out = []
    for grp in fr["ALL"]:
        cur = get("ALL", grp, "pw", d)
        base = b_avg(grp, "pw")
        if not cur and not base:
            continue                                                       # màn không ai vào paywall (chỉ có dòng người dùng màn)
        su = get("ALL", grp, "su", d) if grp in screen_groups else None
        su_b = sum(get("ALL", grp, "su", b) for b in tbase) if grp in screen_groups else 0
        pw_b = sum(get("ALL", grp, "pw", b) for b in tbase)
        buy = get("ALL", grp, "buy", d)
        out.append(dict(label=grp, name=(ecfg["none_label"] if grp == "#none" else grp), cur=cur, base=base,
                        delta=chg(cur, base) if base is not None else None,
                        share=100 * cur / pw_total["cur"] if pw_total["cur"] else None,
                        ios=get("IOS", grp, "pw", d), adr=get("ANDROID", grp, "pw", d), popup=get("ALL", grp, "popup", d),
                        su=su, cr=100 * cur / su if su else None, cr_b=100 * pw_b / su_b if su_b else None,
                        orders=buy, cr_order=100 * buy / cur if cur and grp != "#none" else None, screen=grp in screen_groups))
    out.sort(key=lambda r: (not r["screen"], r["label"] == fg["other_label"], r["label"] == "#none", -r["cur"], -(r["base"] or 0)))
    return out


def feature_head(d: date) -> list[str]:
    return ["Màn tính năng", f"Người {d:%d/%m}", "TB 7 ngày", "So TB 7 ngày", "% người vào", "iOS", "Android", "Trong đó qua popup",
            "Người dùng màn", "CR vào paywall (TB 7 ngày)", "Đơn (người)", "CR ra đơn"]


def feature_table(res) -> list[list[str]]:
    t = res["pw_total"]
    rows = [["Tổng người vào paywall (app)", num(t["cur"]), num(t["base"], 1), delta_pct(t["cur"], t["base"]) or "—", "100%", num(t["ios"]),
             num(t["adr"]), "—", num(t["su"]), _cr(t["cr"], t["cr_b"]),
             num(t["orders"]), pct(t["cr_order"], 2) if t["cr_order"] is not None else "—"]]
    for r in res["feature"]:
        rows.append([r["name"], num(r["cur"]), num(r["base"], 1) if r["base"] is not None else "—",
                     (delta_pct(r["cur"], r["base"]) if r["base"] is not None else None) or "—",
                     pct(r["share"], 1) if r["share"] is not None else "—", num(r["ios"]), num(r["adr"]),
                     num(r["popup"]) if r["screen"] or r["label"] == res["feature_other"] else "—",
                     num(r["su"]) if r["su"] is not None else "—", _cr(r["cr"], r["cr_b"]) if r["su"] is not None else "—",
                     num(r["orders"]), pct(r["cr_order"], 2) if r["cr_order"] is not None else "—"])
    return rows


FEATURE_NOTE = ("Màn tính năng = nơi người dùng đang ở khi bấm mở paywall, gom từ tham số `entry_source` theo file event tracking: "
                "mở thẳng từ một màn thì lấy màn đó; mở từ popup (`popup:<mã>`) thì lấy màn đang hiện popup (tham số `source` của lần popup đó hiện "
                "gần nhất, cùng người cùng ngày). Gom màn thành nhóm theo tên màn khai ở `config/paywall_touchpoints.json` (`feature_groups`). "
                "Trong đó qua popup = người vào paywall từ màn đó nhưng qua một popup (popup khoá tính năng, popup chiến dịch…). "
                "Người dùng màn = người mở bất kỳ màn nào của nhóm trong ngày (mẫu số CR vào paywall). Đơn (người) = người thấy popup mua thành công "
                "(`success_buy`) quy về màn theo cùng cách, gồm cả IAP lẫn chuyển khoản. Thông báo đẩy, deeplink và bản app chưa gửi `entry_source` "
                "không phải màn nên xếp cuối. Một người có thể vào từ nhiều màn nên cột người không cộng ra tổng.")


BRANCH_HEAD = ["Bước", "Ngày báo cáo", "TB 7 ngày", "iOS", "Android"]


def branch_table(bv: dict) -> list[list[str]]:
    return [[r["label"], num(r["cur"]), num(r["base"], 1) if r["base"] is not None else "—", num(r["ios"]), num(r["adr"])] for r in bv["rows"]]


def branch_note(bv: dict) -> str:
    base_txt = (f"{bv['bdays'][-1]:%d/%m}–{bv['bdays'][0]:%d/%m} ({len(bv['bdays'])} ngày)" if bv["bdays"] else "chưa có ngày nào")
    return (f"Popup `{bv['popup']}` theo tab event của sheet event tracking; người = user duy nhất trong ngày. "
            f"Bấm ÷ thấy popup {pct(bv['cr_click'], 1) if bv['cr_click'] is not None else '—'}; mua thành công ÷ vào paywall "
            f"{pct(bv['cr_buy'], 1) if bv['cr_buy'] is not None else '—'}; đơn {bv['target']} ÷ người thấy popup "
            f"{pct(bv['cr_target'], 2) if bv['cr_target'] is not None else '—'}. "
            f"Mua thành công = popup `success_buy` mang `entry_source` = popup:{bv['popup']}; gói lấy từ SKU đơn mua cùng người cùng ngày "
            f"(gói {bv['target']} nhận theo tên SKU khai ở `config/paywall_touchpoints.json`). TB 7 ngày chỉ tính các ngày từ khi popup chạy: {base_txt}.")


def sku_group(code: str, sku: str) -> str:
    cfg = touch_cfg(code)
    for g in cfg.get("sku_groups", []):
        if re.search(g["regex"], sku or ""):
            return g["label"]
    return cfg.get("sku_other_label", "Gói khác")


def touch_cfg(code: str) -> dict:
    """Khai báo điểm chạm vào paywall của sản phẩm (config/paywall_touchpoints.json); thiếu khối thì báo lỗi."""
    block = json.loads((ROOT / "config" / "paywall_touchpoints.json").read_text(encoding="utf-8")).get(code)
    if not block:
        raise SystemExit(f"Chưa khai điểm chạm paywall của {code} trong config/paywall_touchpoints.json.")
    return block


def es_cfg(code: str) -> dict | None:
    """Khai báo điểm chạm theo file event tracking (khối `entry_source`) của sản phẩm; None khi sản phẩm không khai:
    điểm chạm khi đó đọc theo `entry` (tham số của sự kiện vào paywall) hoặc theo màn đứng ngay trước màn paywall."""
    return touch_cfg(code).get("entry_source")


def event_map(code: str) -> dict[str, str]:
    """Khoá nội bộ → tên sự kiện GA4 thật của sản phẩm (khối `events` ở config/paywall_touchpoints.json). Thiếu vai trò bắt buộc thì báo lỗi, KHÔNG mượn tên của sản phẩm khác."""
    ev = touch_cfg(code).get("events") or {}
    missing = [r for r in REQUIRED_ROLES if not ev.get(r)]
    if missing:
        raise SystemExit(f"Chưa khai sự kiện {', '.join(missing)} của {code} trong config/paywall_touchpoints.json (events).")
    if bool(ev.get("coupon_view")) != bool(ev.get("coupon_apply")):
        raise SystemExit(f"{code}: coupon_view và coupon_apply phải cùng khai hoặc cùng bỏ trống ở config/paywall_touchpoints.json (events).")
    out = {ROLE_KEY[r]: name for r, name in ev.items() if name and r in ROLE_KEY}
    if len(set(out.values())) != len(out):
        raise SystemExit(f"{code}: hai vai trò đang dùng chung một sự kiện ở config/paywall_touchpoints.json (events).")
    return out


def order_terms(code: str) -> dict:
    """Cách đếm và cách gọi đơn của sản phẩm (config/paywall_touchpoints.json → `orders`).
    Mặc định: chỉ đếm sự kiện mua (`Đơn Purchase`), đơn IAP đo song song nên KHÔNG cộng. `sum_with_iap` = true khi sheet event tracking
    xác nhận IAP không bắn sự kiện mua: hai loại đơn tách rời, tổng đơn = đơn mua + đơn IAP."""
    o = touch_cfg(code).get("orders") or {}
    total = bool(o.get("sum_with_iap"))
    buy = o.get("purchase_label") or "Đơn Purchase"
    kind = buy[4:].lower() if buy.startswith("Đơn ") else buy.lower()
    return dict(
        sum=total, buy=buy, buy_l=buy[:1].lower() + buy[1:], kind=kind, caveat=o.get("caveat") or "",
        tot="tổng đơn" if total else "đơn Purchase", Tot="Tổng đơn" if total else "Đơn Purchase",
        short=f"đơn ({kind} + IAP, app)" if total else "đơn Purchase (app)",
    )


def _group_label(cfg: dict) -> str:
    """CASE gom giá trị `prev` (màn trước paywall hoặc giá trị nguồn) thành nhãn nhóm điểm chạm của sản phẩm."""
    whens = "".join(f"when regexp_contains(prev, r'{g['regex']}') then '{g['label']}' " for g in cfg["groups"])
    return f"case when prev='' then '{cfg['none_label']}' {whens}else '{cfg['other_label']}' end"


def _buy_touch_sql(code: str, dataset: str, picked: dict[date, str]) -> str:
    """Đơn mua (số lần bắn sự kiện mua) mỗi ngày theo nguồn paywall mà CHÍNH sự kiện mua mang theo (`purchase_source_param`), cùng nhóm với điểm chạm vào paywall."""
    cfg = touch_cfg(code)
    q = lambda k: f"(select value.string_value from unnest(event_params) where key='{k}')"
    label, purchase = _group_label(cfg), event_map(code)["purchase"]
    parts = [
        f"select date '{d:%Y-%m-%d}' d, platform, {label} tp, count(distinct user_pseudo_id) u, count(*) n from ("
        f"select platform, user_pseudo_id, ifnull({q(cfg['purchase_source_param'])},'') prev from `{dataset}.{t}` "
        f"where event_name='{purchase}' and platform in ('IOS','ANDROID')) group by grouping sets ((platform, tp), (platform))"
        for d, t in picked.items()
    ]
    return " union all ".join(parts)


def _touch_sql(code: str, dataset: str, picked: dict[date, str]) -> str:
    """Người duy nhất mở màn paywall mỗi ngày theo ĐIỂM CHẠM của sản phẩm; dòng tp = NULL (grouping set) là tổng người vào paywall.
    Ba cách khai ở config/paywall_touchpoints.json:
    - `entry_source`: tham số `entry_source` theo file event tracking gửi kèm screen_view của màn paywall; không gửi (bản app cũ) → tp = '#none';
    - `entry` {event, param}: nguồn paywall có sẵn ở tham số của sự kiện vào paywall → đọc thẳng;
    - không khai hai khối trên: màn đứng ngay trước màn paywall, gom theo `groups`."""
    cfg, es = touch_cfg(code), es_cfg(code)
    q = lambda k: f"(select value.string_value from unnest(event_params) where key='{k}')"
    if es:
        screens = ",".join(f"'{s}'" for s in cfg["paywall_screens"])
        return " union all ".join(
            f"select date '{d:%Y-%m-%d}' d, platform, tp, count(distinct user_pseudo_id) u, count(*) n from ("
            f"select platform, user_pseudo_id, ifnull(nullif({q(es['param'])}, ''), '#none') tp from `{dataset}.{t}` "
            f"where event_name='screen_view' and platform in ('IOS','ANDROID') and {q('firebase_screen')} in ({screens})) "
            f"group by grouping sets ((platform, tp), (platform))"
            for d, t in picked.items())
    # `entry` = {event, param}: sản phẩm có sẵn nguồn paywall ở tham số của sự kiện vào paywall → đọc thẳng; không có thì dùng màn đứng trước màn paywall
    entry = cfg.get("entry")
    screens = "" if entry else ",".join(f"'{s}'" for s in cfg["paywall_screens"])
    label = _group_label(cfg)
    outer_where = "" if entry else f"where not regexp_contains(prev, r'{cfg['internal_regex']}') "

    def inner(t: str) -> str:
        if entry:
            return (f"select platform, user_pseudo_id, ifnull({q(entry['param'])},'') prev from `{dataset}.{t}` "
                    f"where event_name='{entry['event']}' and platform in ('IOS','ANDROID')")
        return (f"select platform, user_pseudo_id, ifnull({q('firebase_previous_screen')},'') prev from `{dataset}.{t}` "
                f"where event_name='screen_view' and platform in ('IOS','ANDROID') and {q('firebase_screen')} in ({screens})")

    parts = [
        f"select date '{d:%Y-%m-%d}' d, platform, {label} tp, count(distinct user_pseudo_id) u, count(*) n from ({inner(t)}) "
        f"{outer_where}group by grouping sets ((platform, tp), (platform))"
        for d, t in picked.items()
    ]
    return " union all ".join(parts)


def _screen_users_sql(code: str, dataset: str, picked: dict[date, str]) -> str:
    """Người duy nhất mở từng màn (screen_name) mỗi ngày — mẫu số CR vào paywall của điểm chạm có `entry_source` = tên màn đó."""
    q = lambda k: f"(select value.string_value from unnest(event_params) where key='{k}')"
    parts = [
        f"select date '{d:%Y-%m-%d}' d, platform, {q('firebase_screen')} tp, count(distinct user_pseudo_id) u from `{dataset}.{t}` "
        f"where event_name='screen_view' and platform in ('IOS','ANDROID') group by 1,2,3 having tp is not null"
        for d, t in picked.items()
    ]
    return " union all ".join(parts)


def screen_names(code: str) -> dict[str, str]:
    """Tên điểm chạm đọc từ TAB EVENT của bản chụp sheet event tracking mới nhất (tab khai ở config/event_tracking_sources.json):
    - màn: mỗi dòng `screen_view` → giá trị screen_name (cột Parameter, hoặc Parameter value khi Parameter = screen_name) : cột Trigger;
    - popup: định nghĩa tham số `popup_id` dạng "P7 giữa bài; P12 hết lượt ..." → khoá `popup:<tiền tố>_p7`.
    Tab param_screen_name chỉ dùng bù màn tab event chưa có. Không đọc được thì trả {}."""
    import csv

    tab = event_tracking_check.source_cfg(code).get("event_tab", "event")
    for snap in reversed(event_tracking_check._snapshots(code)):
        ev_file = snap / f"{tab}.csv"
        if not ev_file.exists():
            continue
        out: dict[str, str] = {}
        with ev_file.open(encoding="utf-8") as fh:
            rows = list(csv.reader(fh))
        head = next((r for r in rows if "Event" in r and "Trigger" in r and "Parameter" in r), None)
        if not head:
            return {}
        c_ev, c_tr, c_pa, c_pv, c_def = (head.index(k) for k in ("Event", "Trigger", "Parameter", "Parameter value", "Param definition"))
        event = ""
        for r in rows[rows.index(head) + 1:]:
            r = r + [""] * (len(head) - len(r))
            event = r[c_ev].strip() or event
            par, val, trig = r[c_pa].strip(), r[c_pv].strip(), r[c_tr].strip()
            if event == "screen_view":
                key = val if par == "screen_name" else par
                if re.fullmatch(r"[a-z][a-z0-9_]*", key or "") and trig and key != "screen_name":
                    out.setdefault(key, re.sub(r"^\[[^\]]*\]\s*", "", trig))
            if par == "popup_id":
                prefix = re.match(r"([a-z]+)_p\d", val)
                for m in re.finditer(r"\bP(\d+[a-z]?)(?:/P\d+)?\s+([^;()]+)", r[c_def]):
                    if prefix:
                        out.setdefault(f"popup:{prefix.group(1)}_p{m.group(1).lower()}", m.group(2).strip())
        for f in sorted(snap.glob("param_screen_name*.csv")):
            with f.open(encoding="utf-8") as fh:
                for row in csv.reader(fh):
                    cells = [c.strip() for c in row if c.strip()]
                    for k, c in enumerate(cells[:-1]):
                        if re.fullmatch(r"[a-z][a-z0-9_]*", c) and not cells[k + 1].isdigit():
                            out.setdefault(c, cells[k + 1])
                            break
        return out
    return {}


def tp_name(code: str, es: str, names: dict[str, str]) -> str:
    """Tên hiển thị của một giá trị `entry_source`: màn → mô tả trong sheet; popup:/noti: → loại + mã; giá trị đặc biệt theo cấu hình."""
    cfg = es_cfg(code)
    if es == "#none":
        return cfg["none_label"]
    if es == "#rest":
        return cfg["rest_label"]
    if es in cfg.get("value_labels", {}):
        return cfg["value_labels"][es]
    if es in names:                                            # popup có định nghĩa trong tab event (vd tutor_p7)
        desc = re.split(r"\s+—\s+|\s+\(", names[es])[0]
        desc = desc if len(desc) <= 70 else desc[:67].rstrip() + "…"
        return f"Popup `{es[len('popup:'):]}`: {desc}" if es.startswith("popup:") else f"{desc} (`{es}`)"
    if re.fullmatch(r"popup:[0-9a-f]{24}", es):                  # sheet: popup_id = <campaign id> cho popup ảnh + deeplink từ admin
        return f"Popup chiến dịch (admin) `{es[len('popup:'):]}`"
    for prefix, label in cfg.get("prefix_labels", {}).items():
        if es.startswith(prefix):
            return f"{label} `{es[len(prefix):]}`"
    return f"`{es}`"


def version_breakdown(client, dataset, bq, table: str, platform: str, event: str) -> list[tuple[str, int]]:
    sql = (
        f"select app_info.version v, count(distinct user_pseudo_id) u from `{dataset}.{table}` "
        f"where platform='{platform}' and event_name='{event}' group by 1 order by u desc limit 3"
    )
    cfg = bq.QueryJobConfig(maximum_bytes_billed=int(2e9))
    return [(r.v or "?", r.u) for r in client.query(sql, job_config=cfg).result()]


# ── tính chỉ số ───────────────────────────────────────────────────────────────

def daily(rows, platforms=None, sum_orders: bool = False) -> dict[date, dict[str, int]]:
    out: dict[date, dict[str, int]] = {}
    for r in rows:
        if platforms and r["platform"] not in platforms:
            continue
        out.setdefault(r["d"], {}).setdefault(r["event_name"], 0)
        out[r["d"]][r["event_name"]] += r["u"]
        out[r["d"]][r["event_name"] + "#n"] = out[r["d"]].get(r["event_name"] + "#n", 0) + r["n"]  # số lần bắn = số đơn
    for x in out.values():
        # tổng đơn dùng cho tỉ lệ ra đơn: cộng đơn IAP chỉ khi sản phẩm khai IAP không bắn sự kiện mua (`orders.sum_with_iap`), không thì chỉ đơn mua
        x["orders#n"] = x.get("purchase#n", 0) + (x.get("in_app_purchase#n", 0) if sum_orders else 0)
    return out


def avg(series: dict[date, dict[str, int]], days: list[date], event: str) -> float:
    return sum(series.get(d, {}).get(event, 0) for d in days) / len(days)


def chg(cur: float, base: float) -> float | None:
    return None if not base else (cur / base - 1) * 100


def build(code: str, report_day: date, max_gb: float):
    client, dataset, bq, picked, missing, rows, tp_rows, buy_rows, su_rows = pull(code, report_day, max_gb)
    prev1 = report_day - timedelta(days=1)
    base_days = [report_day - timedelta(days=i) for i in range(1, 8)]
    so = order_terms(code)["sum"]
    allp, ios, adr, web = daily(rows, sum_orders=so), daily(rows, {"IOS"}, so), daily(rows, {"ANDROID"}, so), daily(rows, {"WEB"}, so)
    g = lambda s, d, e: s.get(d, {}).get(e, 0)
    touch: dict[str, dict[date, dict[str, int]]] = {"ALL": {}, "IOS": {}, "ANDROID": {}}   # nhóm → ngày → người; "" = tổng vào paywall
    for r in tp_rows:
        label = r["tp"] or ""
        for plat in (r["platform"], "ALL"):
            cell = touch[plat].setdefault(label, {})
            cell[r["d"]] = cell.get(r["d"], 0) + r["u"]
    touch_buy: dict[str, dict[date, dict[str, int]]] = {"ALL": {}, "IOS": {}, "ANDROID": {}}   # nhóm → ngày → đơn (số lần bắn sự kiện mua)
    for r in buy_rows:
        label = r["tp"] or ""
        for plat in (r["platform"], "ALL"):
            cell = touch_buy[plat].setdefault(label, {})
            cell[r["d"]] = cell.get(r["d"], 0) + r["n"]
    screen_users: dict[str, dict[str, dict[date, int]]] = {"ALL": {}, "IOS": {}, "ANDROID": {}}   # nhóm → ngày → người mở các màn thuộc nhóm
    for r in su_rows:
        for plat in (r["platform"], "ALL"):
            cell = screen_users[plat].setdefault(r["tp"], {})
            cell[r["d"]] = cell.get(r["d"], 0) + r["u"]
    ctx = dict(
        touch_buy=touch_buy if buy_rows else None, screen_users=screen_users if su_rows else None,
        code=code, day=report_day, prev=prev1, base_days=base_days, picked=picked, missing=missing,
        series=allp, ios=ios, adr=adr, web=web, touch=touch, g=g, client=client, dataset=dataset, bq=bq,
        emap=event_map(code), has_coupon="paywall_coupon" in event_map(code), web_present=any(r["platform"] == "WEB" for r in rows),
        ot=order_terms(code),
    )
    ecfg = es_cfg(code)
    if ecfg:   # điểm chạm theo `entry_source`: TB 7 ngày của từng điểm chạm chỉ tính các ngày có độ phủ tham số đủ (bản app cũ không gửi)
        tot, none = touch["ALL"].get("", {}), touch["ALL"].get("#none", {})
        cov = {x: (100 * (tot[x] - none.get(x, 0)) / tot[x] if tot.get(x) else None) for x in [report_day] + base_days}
        ctx["tp_coverage"] = cov
        ctx["tp_base_days"] = [b for b in base_days if cov.get(b) is not None and cov[b] >= ecfg.get("min_coverage", 80)]
    else:
        ctx["tp_coverage"], ctx["tp_base_days"] = None, base_days
    ctx["entry"] = entry_orders(ctx)
    ctx["sku_rows"] = sku_orders(ctx) if touch_cfg(code).get("sku_groups") else []
    ctx["feature"] = feature_rows(ctx)   # điểm chạm gom theo màn tính năng, chỉ sản phẩm khai `entry_source.feature_groups`
    ctx["branches"] = branch_rows(ctx)   # bảng cơ cấu gói chỉ cho sản phẩm khai `sku_groups`
    return ctx


def new_users(series: dict[date, dict[str, int]], d: date) -> int:
    """Người dùng mới = first_open (app) + first_visit (web)."""
    x = series.get(d, {})
    return x.get("first_open", 0) + x.get("first_visit", 0)


def ratio(s, day, a="orders#n", b="upgrade_click"):
    return 100 * s.get(day, {}).get(a, 0) / s.get(day, {}).get(b, 0) if s.get(day, {}).get(b, 0) else None


def ratio_avg(s, days):
    num_, den = sum(s.get(d, {}).get("orders#n", 0) for d in days), sum(s.get(d, {}).get("upgrade_click", 0) for d in days)
    return 100 * num_ / den if den else None


def headline(up_d: float | None, buy_d: float | None) -> str:
    if up_d is None or buy_d is None:
        return "Chưa đủ dữ liệu 7 ngày trước để so sánh."
    if up_d >= TONE_THRESHOLD and buy_d <= PURCHASE_NOISE:
        return "Lượt bấm nâng cấp tăng nhưng đơn mua không tăng theo."
    if up_d >= TONE_THRESHOLD and buy_d > PURCHASE_NOISE:
        return "Lượt bấm nâng cấp và đơn mua cùng tăng."
    if up_d <= -TONE_THRESHOLD:
        return "Lượt bấm nâng cấp giảm rõ so với trung bình 7 ngày."
    if buy_d <= -PURCHASE_NOISE:
        return "Đơn mua giảm rõ so với trung bình 7 ngày."
    return "Phễu ổn định, không có biến động lớn so với trung bình 7 ngày."


SURGE = 40.0              # % — người vào paywall giảm quá ngưỡng này so với TB 7 ngày thì coi là sụt đầu phễu
ENTRY_UP = 25.0           # % — người vào paywall tăng quá ngưỡng này mà đơn mua tăng chưa tới một nửa mức đó thì coi là lượt vào không ra đơn
MAX_ACTIONS = 5


def owner(code: str, key: str) -> str:
    """PIC của nhóm việc (config/paywall_touchpoints.json → owners), dạng 'AnhDH (Leader MKT)'. Sản phẩm chưa khai khối owners thì ghi rõ chưa khai PIC, không đoán người."""
    owners = touch_cfg(code).get("owners")
    if not owners:
        return "Chưa khai PIC"
    o = owners.get(key)
    if not o:
        raise SystemExit(f"Chưa khai PIC '{key}' của {code} trong config/paywall_touchpoints.json (owners).")
    return f"{o['handle']} ({o['role']})"


def campaign_signals(ctx) -> list[str]:
    """Tín hiệu chiến dịch TRÙNG THỜI ĐIỂM với đột biến lượt vào paywall (không phải bằng chứng nhân quả): popup xuất hiện lần đầu trong
    cửa sổ 8 ngày và số người mở thông báo iOS. Lỗi truy vấn thì bỏ qua, không làm hỏng báo cáo."""
    cs = touch_cfg(ctx["code"]).get("campaign_signals")   # {popup_event, popup_param, notification_event}; sản phẩm không khai thì bỏ phần này
    if not cs:
        return []
    d, base = ctx["day"], ctx["base_days"]
    picked = ctx["picked"]
    days = [d] + base
    if any(x not in picked for x in days):
        return []
    q = lambda k: f"(select value.string_value from unnest(event_params) where key='{k}')"
    parts = [f"select date '{x:%Y-%m-%d}' d, event_name, {q(cs['popup_param'])} pid, user_pseudo_id from `{ctx['dataset']}.{picked[x]}` "
             f"where platform in ('IOS','ANDROID') and event_name in ('{cs['popup_event']}','{cs['notification_event']}')" for x in days]
    sql = ("select d, event_name, pid, count(distinct user_pseudo_id) u from (" + " union all ".join(parts) + ") group by 1,2,3")
    out: list[str] = []
    try:
        cfg = ctx["bq"].QueryJobConfig(maximum_bytes_billed=int(6e9))
        rows = [dict(r) for r in ctx["client"].query(sql, job_config=cfg).result()]
    except Exception:
        return []
    clicks: dict[str, dict[date, int]] = {}
    for r in rows:
        if r["event_name"] == cs["popup_event"] and r["pid"]:
            clicks.setdefault(r["pid"], {})[r["d"]] = r["u"]
    hot = []
    for pid, by_day in clicks.items():
        cur, avg_b = by_day.get(d, 0), sum(by_day.get(b, 0) for b in base) / len(base)
        if cur >= 100 and cur >= 3 * avg_b:
            hot.append((cur, pid, avg_b))
    for cur, pid, avg_b in sorted(hot, reverse=True)[:2]:
        out.append(f"popup `{pid}` {num(cur)} user bấm so với TB 7 ngày {num(avg_b, 1)}" + (" (chưa xuất hiện trong 7 ngày trước)" if not avg_b else ""))
    noti = {r["d"]: r["u"] for r in rows if r["event_name"] == cs["notification_event"]}
    noti_b = sum(noti.get(b, 0) for b in base) / len(base)
    if noti.get(d, 0) >= 100 and noti.get(d, 0) >= 2 * noti_b:
        out.append(f"user iOS mở thông báo {num(noti[d])} so với TB 7 ngày {num(noti_b, 1)}")
    return out


def buy_evals(bt: list[dict]) -> list[str]:
    """Đánh giá đơn theo điểm chạm: đơn trong ngày nằm ở đâu, và điểm chạm nào ra đơn cao/thấp nhất theo TB 7 ngày (đơn một ngày quá ít để xếp hạng)."""
    tot, rows = bt[0], bt[1:]
    got = sorted((r for r in rows if r["od"]), key=lambda r: -r["od"])
    if tot["od"]:
        out = [f"Đơn theo điểm chạm: {num(tot['od'])} đơn Purchase (app) trong ngày, gồm " + ", ".join(f"{r['label']} {num(r['od'])}" for r in got[:4])
               + (f", và {len(got) - 4} điểm chạm khác" if len(got) > 4 else "") + "."]
    else:
        out = ["Đơn theo điểm chạm: không có đơn Purchase (app) trong ngày."]
    big = [r for r in rows if r["ppl_b"] >= MIN_SHOW_BUY and r["cr_b"] is not None]
    if len(big) >= 2 and tot["cr_b"]:
        hi, lo = max(big, key=lambda r: r["cr_b"]), min(big, key=lambda r: r["cr_b"])
        out.append(f"Trong các điểm chạm có từ {MIN_SHOW_BUY} người vào/ngày (TB 7 ngày, đơn ÷ người vào): cao nhất {hi['label']} {pct(hi['cr_b'], 2)} ({num(hi['od_b'], 1)} đơn/ngày trên {num(hi['ppl_b'])} người), "
                   f"thấp nhất {lo['label']} {pct(lo['cr_b'], 2)} ({num(lo['od_b'], 1)} đơn/ngày trên {num(lo['ppl_b'])} người); chung {pct(tot['cr_b'], 2)}.")
    return out


def assess(ctx, users, tp_rows, pw_total, buy_touch=None) -> tuple[list[str], list[dict]]:
    """Đánh giá phễu + việc nên làm xếp theo ưu tiên. Mọi câu truy được về số trong báo cáo; ngưỡng dùng chung với phần còn lại."""
    d, base, g, code = ctx["day"], ctx["base_days"], ctx["g"], ctx["code"]
    ot = ctx["ot"]   # cách đếm + cách gọi đơn của sản phẩm
    ios, adr = ctx["ios"], ctx["adr"]
    app = lambda ev, day: g(ios, day, ev) + g(adr, day, ev)
    app_b = lambda ev: sum(app(ev, b) for b in base) / len(base)
    ratio_ = lambda a, b: 100 * a / b if b else None
    pw, pw_b = pw_total["cur"], pw_total["base"]
    pur, pur_b = app("orders#n", d), app_b("orders#n")
    cp, cp_b = app("paywall_coupon", d), app_b("paywall_coupon")
    ap, ap_b = app("paywall_coupon_apply", d), app_b("paywall_coupon_apply")
    conv, conv_b = ratio_(pur, pw), ratio_(pur_b, pw_b)
    pw_days = {b: ctx["touch"]["ALL"].get("", {}).get(b, 0) for b in base}
    pw_med = statistics.median(pw_days.values())
    spikes = sorted(b for b, v in pw_days.items() if pw_med and v > 1.5 * pw_med)      # ngày đột biến kéo TB 7 ngày lên
    pw_ref = pw_med if spikes else pw_b                                               # nền so sánh: trung vị khi TB bị kéo
    pw_d, pur_d, cp_d, ap_d = chg(pw, pw_ref), chg(pur, pur_b), chg(cp, cp_b), chg(ap, ap_b)
    surge = pw_d is not None and pw_d >= ENTRY_UP and (pur_d is None or pur_d <= pw_d / 2)
    top = None
    if pw_d is not None:
        moved = [r for r in tp_rows if r["base"] is not None and r["label"] != "#none"]
        top = max(moved, key=lambda r: abs(r["cur"] - r["base"]), default=None)

    ev: list[str] = []
    if surge:
        ev.append("Kết luận: lượt vào paywall tăng nhiều nhưng đơn mua không tăng theo, phần lượt vào tăng thêm chưa chuyển thành đơn trong ngày.")
    elif conv is not None and conv_b and chg(conv, conv_b) <= -PURCHASE_NOISE:
        ev.append("Kết luận: lượt vào paywall bình thường nhưng tỉ lệ ra đơn giảm rõ, vấn đề nằm ở cuối phễu.")
    elif pw_d is not None and pw_d <= -ENTRY_UP:
        ev.append("Kết luận: lượt vào paywall giảm rõ so với nền bình thường, vấn đề nằm ở đầu phễu.")
    else:
        ev.append("Kết luận: phễu ổn định, từng bước nằm trong biên dao động của 7 ngày liền trước.")
    up_n, up_nb = g(ctx["series"], d, "upgrade_click"), avg(ctx["series"], base, "upgrade_click")
    ev.append(f"Đầu phễu: {num(pw)} người vào paywall (app), {delta_pct(pw, pw_b) or '—'} so với TB 7 ngày; chiếm "
              f"{pct(pw_total['rate'], 1)} DAU app (TB 7 ngày {pct(pw_total['rate_b'], 1)}). Bấm nâng cấp (mọi nền tảng) {num(up_n)} user "
              f"({delta_pct(up_n, up_nb) or '—'}).")
    if spikes:
        ev.append(f"Nền so sánh bị kéo lên bởi ngày đột biến {', '.join(f'{b:%d/%m}' for b in spikes)} (người vào paywall "
                  f"{', '.join(num(pw_days[b]) for b in spikes)} so với trung vị {num(pw_med)}); so với trung vị 7 ngày, hôm nay {delta_pct(pw, pw_med) or '—'}.")
    if top and abs(top["cur"] - top["base"]) >= 100 and pw_d is not None and abs(pw_d) >= 15:
        diff, tot = top["cur"] - top["base"], pw - pw_b
        ev.append(f"Nguồn của chênh lệch: điểm chạm {top['name']} {'+' if diff > 0 else '−'}{num(abs(diff))} người so với TB 7 ngày"
                  + (f", bằng {pct(100 * diff / tot, 0)} tổng chênh lệch." if tot and diff / tot > 0 else "."))
    sig = campaign_signals(ctx) if surge else []
    if sig:
        ev.append("Tín hiệu trùng thời điểm (chưa phải bằng chứng nhân quả): " + "; ".join(sig) + ".")
    if ctx["has_coupon"]:
        ev.append(f"Giữa phễu (app): xem coupon {num(cp)} user ({delta_pct(cp, cp_b) or '—'}), áp coupon {num(ap)} user ({delta_pct(ap, ap_b) or '—'}); "
                  f"áp ÷ xem coupon {pct(ratio_(ap, cp), 1)} (TB 7 ngày {pct(ratio_(ap_b, cp_b), 1)}).")
    else:
        up_a, up_ab = app("upgrade_click", d), app_b("upgrade_click")
        ev.append(f"Giữa phễu (app): bấm nâng cấp {num(up_a)} user ({delta_pct(up_a, up_ab) or '—'}), bằng {pct(ratio_(up_a, pw), 1)} "
                  f"người vào paywall (TB 7 ngày {pct(ratio_(up_ab, pw_b), 1)}).")
    ev.append(f"Cuối phễu: {num(pur)} {ot['short']} trên {num(pw)} người vào paywall = {pct(conv, 2)} "
              f"(TB 7 ngày {pct(conv_b, 2)}).")
    plat_conv = []
    for name, ser, key in (("iOS", ios, "IOS"), ("Android", adr, "ANDROID")):
        pv, pb = ctx["touch"][key].get("", {}).get(d, 0), sum(ctx["touch"][key].get("", {}).get(b, 0) for b in base) / len(base)
        pc, pcb = g(ser, d, "orders#n"), avg(ser, base, "orders#n")
        plat_conv.append((name, pv, pc, ratio_(pc, pv), ratio_(pcb, pb)))
    ev.append(f"Theo nền tảng ({ot['tot']} ÷ người vào paywall): " + "; ".join(
        f"{n} {pct(c, 2)} ({num(pc)} đơn / {num(pv)} người; TB 7 ngày {pct(cb, 2)})" for n, pv, pc, c, cb in plat_conv) + ".")
    if buy_touch:
        ev += buy_evals(buy_touch)

    acts: list[dict] = []
    mk, pd = owner(code, "marketing"), owner(code, "product")
    if surge and top:
        acts.append(dict(
            pri=1, group="marketing", pic=mk,
            action=(f"Đối chiếu lịch popup và thông báo đẩy ngày {d:%d/%m} với điểm chạm {top['name']}: xác nhận lượt vào tăng là chiến dịch có chủ đích; "
                    "nếu chiến dịch còn chạy thì xem lại ưu đãi và nội dung vì đơn chưa tăng theo."),
            basis=(f"{top['name']}: {num(top['cur'])} người so với TB 7 ngày {num(top['base'], 1)} ({delta_pct(top['cur'], top['base']) or '—'}); "
                   f"tổng vào paywall {delta_pct(pw, pw_b)}, {ot['tot']} app {delta_pct(pur, pur_b) or '—'}."
                   + (" Trùng thời điểm: " + "; ".join(sig) + "." if sig else "")),
            due=(f"Báo cáo 2 ngày sau: người vào paywall ÷ DAU app về quanh {pct(pw_total['rate_b'], 1)}, "
                 f"hoặc {ot['tot']} ÷ người vào paywall về ≥ {pct(conv_b, 2)}.")))
    elif conv is not None and conv_b and not surge and chg(conv, conv_b) <= -PURCHASE_NOISE:
        acts.append(dict(
            pri=1, group="product", pic=pd,
            action="Rà luồng cuối phễu từ màn paywall đến thanh toán thành công (chọn gói, chọn cách trả, lỗi thanh toán) trên bản app đang chạy.",
            basis=f"{ot['Tot']} ÷ người vào paywall {pct(conv, 2)} so với TB 7 ngày {pct(conv_b, 2)}; lượt vào paywall {delta_pct(pw, pw_b) or '—'}.",
            due=f"Báo cáo 3 ngày sau: {ot['tot']} ÷ người vào paywall về ≥ {pct(conv_b, 2)}."))
    if pw_d is not None and pw_d <= -ENTRY_UP:
        acts.append(dict(
            pri=1, group="product", pic=pd,
            action="Kiểm tra vị trí và điều kiện hiện nút nâng cấp, popup khoá tính năng ở các điểm chạm giảm nhiều nhất (có đổi giao diện hay bản phát hành mới không).",
            basis=f"Người vào paywall {num(pw)} so với {'trung vị' if spikes else 'TB'} 7 ngày {num(pw_ref, 1)} ({delta_pct(pw, pw_ref)}).",
            due=f"Báo cáo 2 ngày sau: người vào paywall ÷ DAU app về ≥ {pct(pw_total['rate_b'], 1)}."))
    if ctx["has_coupon"] and cp_d is not None and cp_d >= 20 and (ap_d is None or ap_d <= 10):
        acts.append(dict(
            pri=2, group="marketing", pic=mk,
            action="Rà ưu đãi coupon / flash sale đang hiển thị: người xem tăng nhưng người áp không tăng, xem điều kiện áp mã và mức giảm có đủ hấp dẫn không.",
            basis=f"Xem coupon {num(cp)} user ({delta_pct(cp, cp_b)}), áp coupon {num(ap)} user ({delta_pct(ap, ap_b) or '—'}) so với TB 7 ngày.",
            due=f"Báo cáo 3 ngày sau: áp ÷ xem coupon về ≥ {pct(ratio_(ap_b, cp_b), 1)}."))
    ios_c, adr_c = plat_conv[0], plat_conv[1]
    if ios_c[3] and adr_c[3] is not None and adr_c[1] >= 100 and adr_c[3] < 0.5 * ios_c[3]:
        acts.append(dict(
            pri=2, group="product", pic=pd,
            action="Rà luồng mua trên Android (từ paywall đến thanh toán) vì tỉ lệ ra đơn thấp hơn một nửa iOS. Mẫu đơn nhỏ, cần xem thêm vài ngày trước khi kết luận lỗi.",
            basis=(f"Android {pct(adr_c[3], 2)} ({num(adr_c[2])} đơn / {num(adr_c[1])} người) so với iOS {pct(ios_c[3], 2)} "
                   f"({num(ios_c[2])} đơn / {num(ios_c[1])} người); TB 7 ngày Android {pct(adr_c[4], 2)}, iOS {pct(ios_c[4], 2)}."),
            due=f"Sau 7 ngày: Android ≥ 50% tỉ lệ iOS (hiện {pct(100 * adr_c[3] / ios_c[3], 0)})."))
    nu = users[0]
    if nu["nu_b"] >= MIN_BASE and chg(nu["nu"], nu["nu_b"]) is not None and chg(nu["nu"], nu["nu_b"]) <= -25:
        acts.append(dict(
            pri=2, group="marketing", pic=mk,
            action="Kiểm tra nguồn cài mới giảm (quảng cáo, ASO, tự nhiên) để biết lượng user mới vào phễu có đang thiếu không.",
            basis=f"NU {num(nu['nu'])} so với TB 7 ngày {num(nu['nu_b'], 1)} ({delta_pct(nu['nu'], nu['nu_b'])}).",
            due=f"Báo cáo 3 ngày sau: NU về ≥ {num(0.85 * nu['nu_b'])}/ngày."))
    tbase = ctx["tp_base_days"]
    for r in tp_rows:
        r["med"] = statistics.median(ctx["touch"]["ALL"].get(r["label"], {}).get(b, 0) for b in tbase) if tbase else 0
    skip = ("#none",) if es_cfg(code) else (touch_cfg(code)["none_label"], touch_cfg(code)["other_label"])   # dòng không phải một điểm chạm thật
    drops = [r for r in tp_rows if r["med"] >= MIN_BASE and chg(r["cur"], r["med"]) <= -SURGE and r["label"] not in skip]
    if drops:
        names = ", ".join(r["name"] for r in drops[:3])
        acts.append(dict(
            pri=3, group="product", pic=pd,
            action=f"Xem lại vị trí và điều kiện hiện nút nâng cấp ở điểm chạm giảm: {names}. Số người nhỏ, chỉ hành động nếu còn thấp thêm 2 ngày nữa.",
            basis="; ".join(f"{r['name']} {num(r['cur'])} so với trung vị 7 ngày {num(r['med'], 1)} ({delta_pct(r['cur'], r['med'])})" for r in drops[:3]) + ".",
            due="Báo cáo 3 ngày sau: các điểm chạm này về quanh TB 7 ngày, hoặc xác nhận có thay đổi chủ đích."))
    tcfg = touch_cfg(code)
    if not tcfg.get("purchase_has_source"):   # sản phẩm đã gắn nguồn vào sự kiện mua thì không cần việc này
        eo = tcfg.get("entry_orders")
        if not eo:   # chưa có cách nào đo đơn theo điểm chạm
            acts.append(dict(
                pri=2 if surge else 3, group="product", pic=pd,
                action=f"Gắn nguồn (màn gọi, mã popup, loại thông báo) vào sự kiện `{ctx['emap']['purchase']}` cùng team dev để đo đơn mua theo điểm chạm. Hiện chỉ đo được người vào paywall theo điểm chạm.",
                basis="GA4 chưa gắn đơn mua với điểm chạm nên chưa trả lời được điểm chạm nào ra đơn.",
                due="Có đơn Purchase theo điểm chạm trong báo cáo hằng ngày sau khi bản app có tham số mới phát hành."))
        elif not ctx.get("entry"):   # đã khai tham số nguồn mới nhưng bản app chưa gửi
            acts.append(dict(
                pri=2 if surge else 3, group="product", pic=pd,
                action=f"Xác nhận ngày phát hành bản app gửi tham số `{eo['source_param']}` (điểm chạm gốc của đơn mua) theo khai báo mới trong sheet event tracking; từ bản đó báo cáo tự có đơn mua theo điểm chạm.",
                basis=f"Chưa có sự kiện nào mang `{eo['source_param']}` trên GA4 tới ngày báo cáo, nên chưa trả lời được điểm chạm nào ra đơn.",
                due="Báo cáo đầu tiên sau phát hành có bảng đơn mua theo điểm chạm gốc."))
    acts.sort(key=lambda a: a["pri"])
    acts = acts[:MAX_ACTIONS]
    for i, a in enumerate(acts, 1):
        a["n"] = i
    return ev, acts


def analyse(ctx) -> dict:
    s, d, p, base, g = ctx["series"], ctx["day"], ctx["prev"], ctx["base_days"], ctx["g"]
    rows = []
    emap, ot = ctx["emap"], ctx["ot"]
    spec = [("Bấm nâng cấp", "upgrade_click")]
    if ctx["has_coupon"]:
        spec += [("Xem coupon", "paywall_coupon"), ("Áp coupon", "paywall_coupon_apply")]
    spec += [(f"{ot['buy']} (`{emap['purchase']}`)", "purchase#n"), (f"Đơn IAP (`{emap['in_app_purchase']}`)", "in_app_purchase#n")]
    for label, ev in spec:
        cur, prv, b = g(s, d, ev), g(s, p, ev), avg(s, base, ev)
        rows.append(dict(label=label, cur=cur, prv=prv, base=b, delta=chg(cur, b),
                         thr=TONE_THRESHOLD if ev in ("upgrade_click", "paywall_coupon", "paywall_coupon_apply") else PURCHASE_NOISE,
                         dec=0))
    r_cur, r_prv, r_base = ratio(s, d), ratio(s, p), ratio_avg(s, base)
    rows.append(dict(label=f"{ot['Tot']} ÷ người bấm", cur=r_cur, prv=r_prv, base=r_base, pp=True, dec=1))

    plat = []
    for name, ser in (("iOS", ctx["ios"]), ("Android", ctx["adr"])):
        plat.append(dict(
            name=name, up=g(ser, d, "upgrade_click"), up_b=avg(ser, base, "upgrade_click"),
            buy=g(ser, d, "purchase#n"), buy_b=avg(ser, base, "purchase#n"),
            iap=g(ser, d, "in_app_purchase#n"), iap_b=avg(ser, base, "in_app_purchase#n"),
        ))

    users = []
    for name, ser in (("Tất cả", s), ("iOS", ctx["ios"]), ("Android", ctx["adr"])) + ((("Web", ctx["web"]),) if ctx["web_present"] else ()):
        nu = lambda day: new_users(ser, day)
        users.append(dict(
            name=name, dau=g(ser, d, "session_start"), dau_prv=g(ser, p, "session_start"), dau_b=avg(ser, base, "session_start"),
            nu=nu(d), nu_prv=nu(p), nu_b=sum(nu(b) for b in base) / len(base),
        ))

    touch = ctx["touch"]
    cfg, ecfg = touch_cfg(ctx["code"]), es_cfg(ctx["code"])   # ecfg = khối `entry_source` (điểm chạm theo file event tracking), None ở sản phẩm khác
    names = screen_names(ctx["code"]) if ecfg else {}
    tbase = ctx["tp_base_days"]
    tp_avg = lambda ser: (sum(ser.get(b, 0) for b in tbase) / len(tbase)) if tbase else None
    labels = [l for l in touch["ALL"] if l]
    entry = ctx.get("entry") or {}
    tp_rows = [dict(label=l, name=tp_name(ctx["code"], l, names) if ecfg else l, cur=touch["ALL"][l].get(d, 0), prv=touch["ALL"][l].get(p, 0),
                    base=tp_avg(touch["ALL"][l]), ios=touch["IOS"].get(l, {}).get(d, 0), adr=touch["ANDROID"].get(l, {}).get(d, 0),
                    orders=entry.get(l, {}).get("cur", 0) if ecfg else 0) for l in labels]
    tp_rows.sort(key=(lambda r: (r["label"] == "#none", -r["cur"], -(r["base"] or 0))) if ecfg
                 else (lambda r: (r["label"] == cfg["other_label"], -r["cur"])))
    pw_total = dict(cur=touch["ALL"].get("", {}).get(d, 0), prv=touch["ALL"].get("", {}).get(p, 0), base=tp_avg(touch["ALL"].get("", {})),
                    ios=touch["IOS"].get("", {}).get(d, 0), adr=touch["ANDROID"].get("", {}).get(d, 0))
    app_dau = users[1]["dau"] + users[2]["dau"]
    pw_total["rate"] = 100 * pw_total["cur"] / app_dau if app_dau else None
    app_dau_b = users[1]["dau_b"] + users[2]["dau_b"]
    pw_total["rate_b"] = 100 * pw_total["base"] / app_dau_b if app_dau_b else None
    su_all = (ctx.get("screen_users") or {}).get("ALL", {})
    for r in tp_rows:
        r["delta"] = chg(r["cur"], r["base"]) if r["base"] is not None else None
        r["share"] = 100 * r["cur"] / pw_total["cur"] if pw_total["cur"] else None
        su = su_all.get(r["label"], {})
        r["su"] = su.get(d, 0) if su else None                       # người mở màn có tên = entry_source (mẫu số)
        r["cr"] = 100 * r["cur"] / r["su"] if r["su"] else None
        su_b, num_b = sum(su.get(b, 0) for b in tbase), sum(touch["ALL"][r["label"]].get(b, 0) for b in tbase)
        r["cr_b"] = 100 * num_b / su_b if su_b else None
        r["cr_order"] = 100 * r["orders"] / r["cur"] if r["cur"] else None
    tp_view = tp_rows
    if ecfg:   # `entry_source` có nhiều giá trị (mỗi popup, mỗi loại thông báo): giữ top_n điểm chạm, phần còn lại gộp một dòng
        top_n = int(ecfg.get("top_n", 15))
        named = [r for r in tp_rows if r["label"] != "#none"]
        keep, rest = named[:top_n], named[top_n:]
        if rest:
            agg = dict(label="#rest", name=f"{ecfg['rest_label']} ({len(rest)})", su=None, cr=None, cr_b=None,
                       **{k: sum(r[k] for r in rest) for k in ("cur", "prv", "ios", "adr", "orders")},
                       base=(sum(r["base"] for r in rest) if tbase else None))
            agg["delta"] = chg(agg["cur"], agg["base"]) if agg["base"] is not None else None
            agg["share"] = 100 * agg["cur"] / pw_total["cur"] if pw_total["cur"] else None
            agg["cr_order"] = 100 * agg["orders"] / agg["cur"] if agg["cur"] else None
            keep.append(agg)
        tp_view = keep + [r for r in tp_rows if r["label"] == "#none"]
    pw_total["delta"] = chg(pw_total["cur"], pw_total["base"])
    pw_total.update(su=app_dau, cr=pw_total["rate"], cr_b=pw_total["rate_b"])
    pw_total["orders"] = sum(v["cur"] for v in entry.values())
    pw_total["cr_order"] = 100 * pw_total["orders"] / pw_total["cur"] if pw_total["cur"] else None

    plat_cr = []
    for name, ser, key in (("iOS", ctx["ios"], "IOS"), ("Android", ctx["adr"], "ANDROID"), ("App (iOS + Android)", None, None)):
        day_sum = lambda dd, ev: (g(ctx["ios"], dd, ev) + g(ctx["adr"], dd, ev)) if ser is None else g(ser, dd, ev)
        pw_day = lambda dd: (touch["IOS"].get("", {}).get(dd, 0) + touch["ANDROID"].get("", {}).get(dd, 0)) if ser is None else touch[key].get("", {}).get(dd, 0)
        agg = lambda days: (sum(day_sum(x, "session_start") for x in days), sum(pw_day(x) for x in days), sum(day_sum(x, "orders#n") for x in days))
        (dau_c, pw_c, od_c), (dau_b2, pw_b2, od_b2) = agg([d]), agg(base)
        rt = lambda a, b: 100 * a / b if b else None
        plat_cr.append(dict(name=name, dau=dau_c, pw=pw_c, orders=od_c, cr_pw=rt(pw_c, dau_c), cr_pw_b=rt(pw_b2, dau_b2),
                            cr_order=rt(od_c, pw_c), cr_order_b=rt(od_b2, pw_b2), cr_all=rt(od_c, dau_c), cr_all_b=rt(od_b2, dau_b2)))
    buy_touch = None
    tb = ctx["touch_buy"]
    if tb:   # đơn mua theo điểm chạm: dòng đầu là tổng (app), sau đó từng điểm chạm; đơn mỗi nguồn cộng lại bằng tổng vì mỗi đơn chỉ mang một nguồn
        def _brow(label: str) -> dict:
            od, od_b = tb["ALL"].get(label, {}).get(d, 0), tp_avg(tb["ALL"].get(label, {}))
            pc, pb = touch["ALL"].get(label, {}).get(d, 0), tp_avg(touch["ALL"].get(label, {}))
            return dict(label=label or "Tổng (app)", ppl=pc, ppl_b=pb, od=od, od_b=od_b,   # tỉ lệ chỉ in khi mẫu số đủ (MIN_BASE), dưới đó chỉ in số đơn
                        cr=100 * od / pc if pc >= MIN_BASE else None, cr_b=100 * od_b / pb if pb >= MIN_BASE else None)
        names = [r["label"] for r in tp_rows] + [l for l in tb["ALL"] if l and l not in {r["label"] for r in tp_rows}]
        body = [r for r in (_brow(l) for l in names) if r["od"] or r["od_b"] or r["ppl_b"] >= MIN_SHOW_BUY]
        body.sort(key=lambda r: (r["label"] == cfg["other_label"], -r["od_b"], -r["ppl_b"]))
        buy_touch = [_brow("")] + body
    if not ctx["has_coupon"]:   # không có coupon thì đầu phễu (người vào paywall) lên đầu bảng chỉ số để phễu không cụt
        rows.insert(0, dict(label="Người vào paywall (app)", cur=pw_total["cur"], prv=pw_total["prv"], base=pw_total["base"],
                            delta=pw_total["delta"], thr=TONE_THRESHOLD, dec=0))

    notes = []
    window = [d - timedelta(days=i) for i in range(1, WINDOW_DAYS + 1)]
    for label, ev in (("Lượt bấm nâng cấp", "upgrade_click"),) + ((("Lượt áp coupon", "paywall_coupon_apply"),) if ctx["has_coupon"] else ()):
        cur = g(s, d, ev)
        if cur and cur > max(g(s, w, ev) for w in window):
            notes.append(f"{label} cao nhất {WINDOW_DAYS} ngày gần đây ({num(cur)} user).")
    for pl in plat:
        c = chg(pl["up"], pl["up_b"])
        if c is None or pl["up_b"] < MIN_BASE:
            continue
        if c >= 40:
            line = f"{pl['name']} bấm nâng cấp tăng: {num(pl['up'])} so với TB 7 ngày {num(pl['up_b'])} ({delta_pct(pl['up'], pl['up_b'])})."
            try:
                top = version_breakdown(ctx["client"], ctx["dataset"], ctx["bq"], ctx["picked"][d],
                                        "IOS" if pl["name"] == "iOS" else "ANDROID", emap["upgrade_click"])
                total = sum(u for _, u in top)
                if top and total and top[0][1] / total >= 0.6:
                    line += f" Phần lớn đến từ bản {top[0][0]} ({num(top[0][1])} user)."
            except Exception:
                pass
            if pl["buy"] <= pl["buy_b"] * 1.25:
                line += " Đơn mua của nền tảng này chưa tăng theo."
            notes.append(line)
        elif c <= -30:
            notes.append(f"{pl['name']} bấm nâng cấp giảm {num(abs(c))}%: {num(pl['up'])} so với TB 7 ngày {num(pl['up_b'])}.")
    for r in tp_rows:
        if r["label"] != "#none" and r["delta"] is not None and r["base"] >= MIN_BASE and abs(r["delta"]) >= 40:
            notes.append(f"Điểm chạm {r['name']} {'tăng' if r['delta'] > 0 else 'giảm'}: {num(r['cur'])} người vào paywall "
                         f"so với TB 7 ngày {num(r['base'], 1)} ({delta_pct(r['cur'], r['base'])}).")
    all_u = users[0]
    if all_u["nu_b"] >= MIN_BASE and abs(chg(all_u["nu"], all_u["nu_b"]) or 0) >= 25:
        notes.append(f"Người dùng mới {'tăng' if all_u['nu'] > all_u['nu_b'] else 'giảm'}: {num(all_u['nu'])} so với TB 7 ngày "
                     f"{num(all_u['nu_b'], 1)} ({delta_pct(all_u['nu'], all_u['nu_b'])}).")
    notes = notes[:3] or ["Không có điểm bất thường."]

    evals, actions = assess(ctx, users, tp_rows, pw_total, buy_touch)

    up_d = chg(g(s, d, "upgrade_click"), avg(s, base, "upgrade_click"))
    buy_d = chg(g(s, d, "orders#n"), avg(s, base, "orders#n"))
    head = headline(up_d, buy_d)
    subject = (f"[{ctx['code']}] Phễu Paywall {d:%d/%m}: bấm {num(g(s, d, 'upgrade_click'))} "
               f"({delta_pct(g(s, d, 'upgrade_click'), avg(s, base, 'upgrade_click')) or '—'}), "
               f"{ot['buy_l']} {num(g(s, d, 'purchase#n'))}, IAP {num(g(s, d, 'in_app_purchase#n'))}")
    provisional = ctx["picked"][d].startswith("events_intraday")
    entry_cfg = touch_cfg(ctx["code"]).get("entry")
    if ot["sum"]:   # IAP không bắn sự kiện mua → hai loại đơn tách rời, cộng lại thành tổng đơn
        orders_txt = (f"{ot['buy']} = số lần bắn `{emap['purchase']}`, Đơn IAP = số lần bắn `{emap['in_app_purchase']}` "
                      f"(sheet event tracking: IAP không bắn `{emap['purchase']}`, nên hai loại đơn tách rời và cộng lại thành Tổng đơn). "
                      + (ot["caveat"] + " " if ot["caveat"] else ""))
    else:
        orders_txt = (f"Đơn Purchase / Đơn IAP = số lần bắn sự kiện `{emap['purchase']}` / `{emap['in_app_purchase']}`, "
                      "hai sự kiện đo song song nên không cộng với nhau. ")
    nu_txt =f"`{emap['first_open']}` (app)" + (f" hoặc `{emap['first_visit']}` (web)" if "first_visit" in emap else "")
    if ecfg:
        touch_txt = f"Điểm chạm = tham số `{ecfg['param']}` theo file event tracking"
    elif entry_cfg:
        touch_txt = f"Điểm chạm = giá trị tham số `{entry_cfg['param']}` của sự kiện `{entry_cfg['event']}`"
    else:
        touch_txt = "Điểm chạm = màn đang mở ngay trước khi vào màn paywall"
    caveat = (f"Nguồn: GA4, mọi thị trường; so với trung bình 7 ngày liền trước. DAU = user có `{emap['session_start']}`; NU = user có {nu_txt}. "
              f"{touch_txt}, chỉ đo app iOS + Android; một người có thể "
              f"vào từ nhiều điểm nên cột người không cộng ra tổng. {'Bấm nâng cấp, xem/áp coupon' if ctx['has_coupon'] else 'Người vào paywall, bấm nâng cấp'} = user duy nhất; "
              + orders_txt
              + "Không khớp 1–1 với `Số đơn` của Business Metrics."
              + (" Số hôm nay lấy từ bảng GA4 tạm (chưa chốt), có thể lệch nhẹ." if provisional else ""))
    entry_rows_ = sorted(([k, v] for k, v in (ctx.get("entry") or {}).items()), key=lambda kv: -kv[1]["cur"])
    sku, sku_grp = sku_mix(ctx)
    fgc = feature_cfg(ctx["code"])
    return dict(feature=feature_view(ctx, pw_total, tbase), feature_other=fgc["other_label"] if fgc else None, branches=branch_view(ctx), sku=sku, sku_grp=sku_grp, cov=ctx["tp_coverage"], tbase=tbase, es_on=bool(ecfg),
                rows=rows, plat=plat, plat_cr=plat_cr, su_on=bool(su_all), cr_note=cr_note(ctx, bool(buy_touch)), users=users, touch=tp_view,
                pw_total=pw_total, evals=evals, actions=actions, entry=entry_rows_,
                notes=notes, head=head, subject=subject, caveat=caveat, buy_touch=buy_touch)


def sku_mix(ctx) -> tuple[list[dict], list[dict]]:
    """Cơ cấu đơn theo SKU và theo gói (nhóm SKU) của ngày báo cáo, kèm TB 7 ngày. Tỷ trọng = đơn của dòng ÷ tổng đơn có trong bảng."""
    d, base, code = ctx["day"], ctx["base_days"], ctx["code"]
    plat_key = {"IOS": "ios", "ANDROID": "adr", "WEB": "web"}
    by_sku: dict[str, dict] = {}
    for r in ctx.get("sku_rows") or []:
        c = by_sku.setdefault(r["sku"], dict(sku=r["sku"], grp=sku_group(code, r["sku"]), cur=0, base=0.0, ios=0, adr=0, web=0, ck=0, iap=0))
        if r["d"] == d:
            c["cur"] += r["n"]
            c[plat_key.get(r["platform"], "web")] += r["n"]
            c[r["kind"]] += r["n"]
        elif r["d"] in base:
            c["base"] += r["n"] / len(base)
    skus = [v for v in by_sku.values() if v["cur"] or v["base"]]
    tot, tot_b = sum(v["cur"] for v in skus), sum(v["base"] for v in skus)
    grp: dict[str, dict] = {}
    for v in skus:
        v["share"] = 100 * v["cur"] / tot if tot else None
        v["share_b"] = 100 * v["base"] / tot_b if tot_b else None
        g = grp.setdefault(v["grp"], dict(label=v["grp"], cur=0, base=0.0, ios=0, adr=0, web=0, ck=0, iap=0))
        for k in ("cur", "base", "ios", "adr", "web", "ck", "iap"):
            g[k] += v[k]
    for g in grp.values():
        g["share"] = 100 * g["cur"] / tot if tot else None
        g["share_b"] = 100 * g["base"] / tot_b if tot_b else None
    order = lambda x: (-x["cur"], -x["base"])
    if skus:
        total = dict(label="Tổng đơn", sku="Tổng đơn", grp="", cur=tot, base=tot_b, share=100.0 if tot else None, share_b=100.0 if tot_b else None,
                     **{k: sum(v[k] for v in skus) for k in ("ios", "adr", "web", "ck", "iap")})
        return [total] + sorted(skus, key=order), [total] + sorted(grp.values(), key=order)
    return [], []


SKU_GRP_HEAD = ["Gói", "Đơn ngày báo cáo", "Tỷ trọng", "TB 7 ngày", "Tỷ trọng TB 7 ngày", "iOS", "Android", "Web", "Chuyển khoản", "IAP"]
SKU_HEAD = ["SKU", "Gói", "Đơn ngày báo cáo", "Tỷ trọng", "TB 7 ngày", "iOS", "Android", "Web", "Chuyển khoản", "IAP"]
SKU_NOTE = ("Đơn = số lần bắn sự kiện mua (cùng cách đếm bảng chốt): chuyển khoản lấy SKU ở items[].item_id của `purchase`, IAP lấy `product_id` của "
            "`in_app_purchase`; iOS/Android/Web là nền tảng của thiết bị bắn sự kiện. Gói gom theo tên SKU (có `full` = Master) khai ở "
            "`config/paywall_touchpoints.json`. Tỷ lệ theo affiliate/saler chưa có: GA4 không gửi mã giới thiệu hay mã coupon kèm đơn, "
            "Power BI (bảng doanh thu 4E) không có cột affiliate/saler; số liệu này nằm ở hệ thống quản lý đơn nội bộ chưa nối vào báo cáo.")


def _sp(v) -> str:
    return pct(v, 1) if v is not None else "—"


def sku_grp_rows(res) -> list[list[str]]:
    return [[g["label"], num(g["cur"]), _sp(g["share"]), num(g["base"], 1), _sp(g["share_b"]), num(g["ios"]), num(g["adr"]), num(g["web"]),
             num(g["ck"]), num(g["iap"])] for g in res["sku_grp"]]


def sku_rows(res) -> list[list[str]]:
    return [[v["sku"], v["grp"], num(v["cur"]), _sp(v["share"]), num(v["base"], 1), num(v["ios"]), num(v["adr"]), num(v["web"]),
             num(v["ck"]), num(v["iap"])] for v in res["sku"] if v["cur"] or v["sku"] == "Tổng đơn"]


# ── dựng email + markdown ─────────────────────────────────────────────────────

def _cell(r, key):
    v = r[key]
    return pct(v, 1) if r.get("pp") else num(v, r.get("dec", 0))


def _delta_cell(r):
    if r.get("pp"):
        dd = delta_pp(r["cur"], r["base"]) if r["cur"] is not None and r["base"] is not None else None
        raw = None if dd is None else r["cur"] - r["base"]
        return toned(dd or "—", tone_by_delta(raw, 0.5)) if dd else "—"
    dd = delta_pct(r["cur"], r["base"])
    return toned(dd, tone_by_delta(r["delta"], r["thr"])) if dd else "—"


USERS_HEAD = ["Nền tảng", "DAU", "So hôm trước", "So TB 7 ngày", "NU", "So hôm trước", "So TB 7 ngày"]


def users_rows(res) -> list[list[str]]:
    return [[u["name"], num(u["dau"]), delta_pct(u["dau"], u["dau_prv"]) or "—", delta_pct(u["dau"], u["dau_b"]) or "—",
             num(u["nu"]), delta_pct(u["nu"], u["nu_prv"]) or "—", delta_pct(u["nu"], u["nu_b"]) or "—"] for u in res["users"]]


def touch_head(d: date, res=None) -> list[str]:
    es_on = bool(res and res.get("es_on"))
    head = ["Điểm chạm (`entry_source`)" if es_on else "Điểm chạm (màn trước paywall)",
            f"Người {d:%d/%m}", "TB 7 ngày", "So TB 7 ngày", "% người vào", "iOS", "Android"]
    head += ["Người dùng màn", "CR vào paywall (TB 7 ngày)"] if res and res.get("su_on") else []   # mẫu số CR: người mở màn trùng tên điểm chạm
    return head + (["Đơn (người)", "CR ra đơn"] if es_on else [])   # đơn theo điểm chạm ngay trong bảng khi điểm chạm đọc theo `entry_source`


def _cr(cur, base, dec: int = 1) -> str:
    return "—" if cur is None else f"{pct(cur, dec)} ({pct(base, dec) if base is not None else '—'})"


def touch_rows(res) -> list[list[str]]:
    t, su_on, es_on = res["pw_total"], res.get("su_on"), res.get("es_on")
    rows = [["Tổng người vào paywall (app)", num(t["cur"]), num(t["base"], 1), delta_pct(t["cur"], t["base"]) or "—", "100%", num(t["ios"]), num(t["adr"])]
            + ([num(t["su"]), _cr(t["cr"], t["cr_b"])] if su_on else [])
            + ([num(t["orders"]), pct(t["cr_order"], 2) if t["cr_order"] is not None else "—"] if es_on else [])]
    for r in res["touch"]:
        rows.append([r["name"], num(r["cur"]), num(r["base"], 1) if r["base"] is not None else "—",
                     (delta_pct(r["cur"], r["base"]) if r["base"] is not None else None) or "—",
                     pct(r["share"], 1) if r["share"] is not None else "—", num(r["ios"]), num(r["adr"])]
                    + ([num(r["su"]) if r["su"] is not None else "—", _cr(r["cr"], r["cr_b"])] if su_on else [])
                    + ([num(r["orders"]), pct(r["cr_order"], 2) if r["cr_order"] is not None and r["label"] != "#none" else "—"] if es_on else []))
    return rows


PLAT_CR_HEAD = ["Nền tảng", "DAU", "Người vào paywall", "CR vào paywall (TB 7 ngày)", "Tổng đơn", "CR ra đơn (TB 7 ngày)", "CR tổng (TB 7 ngày)"]


def plat_cr_rows(res) -> list[list[str]]:
    return [[p["name"], num(p["dau"]), num(p["pw"]), _cr(p["cr_pw"], p["cr_pw_b"]), num(p["orders"]), _cr(p["cr_order"], p["cr_order_b"], 2),
             _cr(p["cr_all"], p["cr_all_b"], 2)] for p in res["plat_cr"]]


def cr_note(ctx, buy_by_touch: bool) -> str:
    ot = ctx["ot"]
    if es_cfg(ctx["code"]):   # điểm chạm theo `entry_source`: CR ra đơn từng điểm chạm nằm ngay trong bảng điểm chạm
        return (f"CR vào paywall = người vào paywall ÷ DAU cùng ngày. CR ra đơn = {ot['tot']}" + (" (chuyển khoản + IAP)" if ot["sum"] else "")
                + " ÷ người vào paywall. CR tổng = " + ot["tot"] + " ÷ DAU. TB 7 ngày = tổng 7 ngày ÷ tổng 7 ngày liền trước. "
                "CR ra đơn theo từng điểm chạm nằm ở bảng điểm chạm.")
    tail = "" if buy_by_touch else " CR ra đơn theo từng điểm chạm chưa tính được vì GA4 chưa gắn đơn mua với điểm chạm."
    return (f"CR vào paywall = người vào paywall ÷ người dùng (DAU, hoặc người mở các màn thuộc điểm chạm đó, cùng ngày). CR ra đơn = {ot['tot']} "
            f"÷ người vào paywall. CR tổng = {ot['tot']} ÷ DAU. TB 7 ngày = tổng 7 ngày ÷ tổng 7 ngày liền trước.{tail}")


ENTRY_HEAD = ["Điểm chạm gốc của đơn mua", "Đơn (người) ngày báo cáo", "TB 7 ngày", "iOS", "Android"]


def entry_rows(res) -> list[list[str]]:
    return [[k, num(v["cur"]), num(v["base"], 1), num(v["ios"]), num(v["adr"])] for k, v in res["entry"]]


def entry_note(ctx) -> str:
    return touch_cfg(ctx["code"])["entry_orders"].get("note", "")


PLAN_HEAD = ["#", "Ưu tiên", "Việc nên làm", "Căn cứ", "PIC", "Mốc đánh giá"]


def plan_rows(res) -> list[list[str]]:
    return [[str(a["n"]), f"P{a['pri']}", a["action"], a["basis"], a["pic"], a["due"]] for a in res["actions"]]


def buy_head(d: date) -> list[str]:
    return ["Điểm chạm", f"Người vào {d:%d/%m}", f"Đơn {d:%d/%m}", "Đơn TB 7 ngày", "Đơn ÷ người vào", "TB 7 ngày"]


def buy_rows(res) -> list[list[str]]:
    return [[r["label"], num(r["ppl"]), num(r["od"]), num(r["od_b"], 1), pct(r["cr"], 2), pct(r["cr_b"], 2)] for r in res["buy_touch"]]


def buy_note(ctx) -> str:
    cfg = touch_cfg(ctx["code"])
    return (f"Đơn theo điểm chạm = số lần bắn `{ctx['emap']['purchase']}` theo tham số `{cfg['purchase_source_param']}` của chính sự kiện đó, cùng nhóm với bảng điểm chạm; "
            "mỗi đơn chỉ mang một nguồn nên đơn các dòng cộng lại bằng dòng tổng, còn tỉ lệ từng điểm chạm thường thấp hơn dòng tổng vì một người được tính ở mọi điểm chạm họ đi qua. Đơn ÷ người vào = đơn trong ngày ÷ người mở paywall từ cùng điểm chạm trong ngày "
            "(đơn có thể phát sinh ở phiên hoặc ngày khác với lượt xem nên là tỉ lệ gần đúng); TB 7 ngày = tổng đơn ÷ tổng người của 7 ngày liền trước. "
            "Đơn mỗi ngày chỉ vài chục, một đơn lệch cũng làm tỉ lệ nhảy mạnh: tỉ lệ chỉ in khi có từ "
            f"{MIN_BASE} người vào, và điểm chạm không có đơn chỉ hiện khi TB 7 ngày có từ {MIN_SHOW_BUY} người vào trở lên.")


def touch_line(res) -> str:
    t = res["pw_total"]
    if t["rate"] is None:
        return ""
    line = (f"Người vào paywall ÷ DAU app (iOS + Android): {pct(t['rate'], 1)}"
            + (f", TB 7 ngày {pct(t['rate_b'], 1)}." if t["rate_b"] is not None else "."))
    if not res.get("es_on"):
        return line
    cov_d = res["cov"].get(max(res["cov"])) if res["cov"] else None
    base_txt = (f"{res['tbase'][-1]:%d/%m}–{res['tbase'][0]:%d/%m} ({len(res['tbase'])} ngày)" if res["tbase"] else "chưa có ngày nào đủ độ phủ")
    return (line
            + (f" Độ phủ `entry_source` ngày báo cáo: {pct(cov_d, 1)} người vào paywall." if cov_d is not None else "")
            + f" TB 7 ngày của từng điểm chạm chỉ tính các ngày có độ phủ đủ: {base_txt}.")


def touch_text(res) -> str:
    """Chú thích dưới bảng điểm chạm: sản phẩm đọc điểm chạm theo `entry_source` có thêm đoạn giải thích các cột; sản phẩm khác chỉ có dòng tỉ lệ vào paywall."""
    line = touch_line(res)
    return f"{TOUCH_NOTE} {line}".strip() if res.get("es_on") else line


TOUCH_NOTE = ("Điểm chạm theo file event tracking: tham số `entry_source` gửi kèm màn paywall = nơi người dùng bấm mở paywall (tên theo tab "
              "event (cột Trigger của dòng screen_view, định nghĩa popup_id); `popup:<mã>` nếu mở từ popup; `noti:<loại>` nếu từ thông báo đẩy; deeplink; unknown), giữ nguyên suốt phiên mua. "
              "Người dùng màn = người mở màn có cùng tên trong ngày (mẫu số CR vào paywall; popup, thông báo, deeplink không có mẫu số). "
              "Đơn (người) = người thấy popup mua thành công (`success_buy`) mang cùng `entry_source`, gồm cả IAP lẫn chuyển khoản; "
              "CR ra đơn = Đơn ÷ người vào paywall từ điểm chạm đó. Một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng.")


def neutral_palette(code: str) -> Palette:
    """Bảng màu TRUNG TÍNH cho sản phẩm chưa khai màu thương hiệu — không mượn màu của sản phẩm khác."""
    return Palette(
        code=code, brand=registry.project(code).get("name", code), main="#3D5A80", banner="#2B3F5C", main_dark="#2B3F5C",
        head_bg="#E8EDF3", border="#CBD5E1", zebra="#F6F8FA", bg_outer="#F1F3F5", accent="#3D5A80", accent_tint="#E8EDF3",
        accent_ink="#1F2D40", ink="#1F2933", muted="#5B6770", font_stack="Arial,Helvetica,sans-serif",
        notes=["sản phẩm chưa khai màu thương hiệu → dùng bảng màu trung tính"],
    )


def render(ctx, res):
    try:
        pal = load_palette(ctx["code"])
    except PaletteError:
        pal = neutral_palette(ctx["code"])
    d = ctx["day"]
    mail = Email(pal, kicker=f"{GROUP_NAME} · {pal.brand}", title=f"Phễu Paywall {d:%d/%m/%Y}",
                 subtitle="So với hôm trước và trung bình 7 ngày liền trước", role="Performance Analyst (AI)",
                 subject=res["subject"])
    mail.greeting("Chào team,")
    mail.callout(res["head"])
    cols = [Col("Chỉ số (mỗi ngày)", 28), Col(f"{d:%d/%m}", 14, "right"), Col(f"{ctx['prev']:%d/%m}", 14, "right"),
            Col("TB 7 ngày", 16, "right"), Col("So TB 7 ngày", 28, "right")]
    mail.table(cols, [Row([r["label"], _cell(r, "cur"), _cell(r, "prv"), _cell(r, "base"), _delta_cell(r)]) for r in res["rows"]])
    mail.section("Đánh giá phễu paywall")
    mail.bullets(res["evals"])
    mail.section("Việc nên làm (xếp theo thứ tự ưu tiên)")
    mail.table([Col("#", 4), Col("Ưu tiên", 8), Col("Việc nên làm", 40), Col("Căn cứ", 34), Col("PIC", 18), Col("Mốc đánh giá", 30)],
               [Row(r) for r in plan_rows(res)])
    mail.section("Người dùng hoạt động (DAU) và người dùng mới (NU)")
    ucols = [Col(USERS_HEAD[0], 16)] + [Col(h, 14, "right") for h in USERS_HEAD[1:]]
    mail.table(ucols, [Row(r) for r in users_rows(res)])
    if res.get("feature"):
        mail.section("Điểm chạm vào paywall theo màn tính năng")
        mail.table([Col(feature_head(d)[0], 26)] + [Col(h_, 9, "right") for h_ in feature_head(d)[1:]], [Row(r) for r in feature_table(res)])
        mail.note(FEATURE_NOTE)
    mail.section("Chi tiết điểm chạm (`entry_source`)" if res.get("feature") else "Điểm chạm vào paywall")
    w0, w = (30, 10) if res.get("es_on") else (34, 12)   # bảng điểm chạm theo `entry_source` có 11 cột nên hẹp hơn
    tcols = [Col(touch_head(d, res)[0], w0)] + [Col(h, w, "right") for h in touch_head(d, res)[1:]]
    mail.table(tcols, [Row(r) for r in touch_rows(res)])
    mail.note(touch_text(res))
    mail.section("CR theo nền tảng")
    mail.table([Col(PLAT_CR_HEAD[0], 20)] + [Col(h_, 16, "right") for h_ in PLAT_CR_HEAD[1:]], [Row(r) for r in plat_cr_rows(res)])
    mail.note(res["cr_note"])
    if res["sku_grp"]:
        mail.section("Cơ cấu gói mua theo SKU")
        mail.table([Col(SKU_GRP_HEAD[0], 20)] + [Col(h_, 10, "right") for h_ in SKU_GRP_HEAD[1:]], [Row(r) for r in sku_grp_rows(res)])
        mail.table([Col(SKU_HEAD[0], 24), Col(SKU_HEAD[1], 16)] + [Col(h_, 9, "right") for h_ in SKU_HEAD[2:]], [Row(r) for r in sku_rows(res)])
        mail.note(SKU_NOTE)
    for bv in res["branches"]:
        mail.section(f"Nhánh {bv['label']} → đơn {bv['target']}")
        mail.table([Col(BRANCH_HEAD[0], 34)] + [Col(h_, 14, "right") for h_ in BRANCH_HEAD[1:]], [Row(r) for r in branch_table(bv)])
        mail.note(branch_note(bv))
    if res.get("buy_touch"):
        mail.section("Đơn mua theo điểm chạm")
        mail.table([Col(buy_head(d)[0], 34)] + [Col(h, 14, "right") for h in buy_head(d)[1:]], [Row(r) for r in buy_rows(res)])
        mail.note(buy_note(ctx))
    if res["entry"] and not res.get("es_on"):   # điểm chạm theo `entry_source` đã có cột đơn trong bảng điểm chạm
        mail.section("Đơn mua theo điểm chạm gốc")
        mail.table([Col(ENTRY_HEAD[0], 34)] + [Col(h_, 14, "right") for h_ in ENTRY_HEAD[1:]], [Row(r) for r in entry_rows(res)])
        mail.note(entry_note(ctx))
    mail.section("Theo nền tảng")
    pcols = [Col("Nền tảng", 16), Col("Bấm (nay / TB 7 ngày)", 28, "right"), Col(f"{ctx['ot']['buy']} (nay / TB)", 28, "right"),
             Col("Đơn IAP (nay / TB)", 28, "right")]
    mail.table(pcols, [Row([p["name"], f"{num(p['up'])} / {num(p['up_b'])}", f"{num(p['buy'])} / {num(p['buy_b'], 1)}",
                            f"{num(p['iap'])} / {num(p['iap_b'], 1)}"]) for p in res["plat"]])
    mail.section("Cần chú ý")
    mail.bullets(res["notes"])
    mail.note(res["caveat"])
    return mail


def markdown(ctx, res, requested_by: str) -> str:
    d = ctx["day"]
    out = [
        f"# BÁO CÁO PHỄU PAYWALL — {registry.project(ctx['code']).get('name', ctx['code'])}, {d:%d/%m/%Y}", "",
        f"**Sản phẩm:** {registry.project(ctx['code']).get('name', ctx['code'])} ({ctx['code']})",
        f"**Ngày báo cáo:** {datetime.now(VN):%Y-%m-%d}",
        f"**Yêu cầu bởi:** {requested_by}",
        "**Phân tích bởi:** scripts/email_report/paywall_daily.py (GA4 trực tiếp)",
        f"**Period so sánh:** {ctx['prev']:%d/%m} · TB 7 ngày {ctx['base_days'][-1]:%d/%m}–{ctx['base_days'][0]:%d/%m} | YoY: không có",
        "**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)",
        "**Scope:** mọi thị trường × nền tảng", "", "---", "",
        "## 0. Chốt", "", f"**{res['head']}**", "",
        f"| Chỉ số (mỗi ngày) | {d:%d/%m} | {ctx['prev']:%d/%m} | TB 7 ngày | So TB 7 ngày |", "|---|---:|---:|---:|---:|",
    ]
    for r in res["rows"]:
        dd = _delta_cell(r)
        out.append(f"| {r['label']} | {_cell(r, 'cur')} | {_cell(r, 'prv')} | {_cell(r, 'base')} | {str(dd)} |")
    md_table = lambda head, rows, left=False: (["| " + " | ".join(head) + " |", "|---|" + ("---|" if left else "---:|") * (len(head) - 1)]
                                   + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows])
    sec = iter(range(1, 20))
    h = lambda title: ["", f"## {next(sec)}. {title}", ""]
    out += h("Đánh giá phễu paywall") + [f"- {e}" for e in res["evals"]]
    out += h("Việc nên làm (xếp theo thứ tự ưu tiên)") + md_table(PLAN_HEAD, plan_rows(res), left=True)
    out += ["", "P1 = làm ngay trong ngày hoặc ngày mai, P2 = trong tuần, P3 = theo dõi thêm rồi mới làm. PIC do cấu hình `config/paywall_touchpoints.json` khai theo nhóm việc; mốc đánh giá được đọc lại bằng báo cáo hằng ngày kỳ sau."]
    out += h("Người dùng hoạt động (DAU) và người dùng mới (NU)") + md_table(USERS_HEAD, users_rows(res))
    if res.get("feature"):
        out += h("Điểm chạm vào paywall theo màn tính năng") + md_table(feature_head(d), feature_table(res)) + ["", FEATURE_NOTE]
    out += h("Chi tiết điểm chạm (`entry_source`)" if res.get("feature") else "Điểm chạm vào paywall") + md_table(touch_head(d, res), touch_rows(res))
    if touch_text(res):
        out += ["", touch_text(res)]
    out += h("CR theo nền tảng") + md_table(PLAT_CR_HEAD, plat_cr_rows(res)) + ["", res["cr_note"]]
    if res["sku_grp"]:
        out += h("Cơ cấu gói mua theo SKU") + md_table(SKU_GRP_HEAD, sku_grp_rows(res)) + ["", "**Chi tiết SKU (ngày báo cáo):**", ""] \
            + md_table(SKU_HEAD, sku_rows(res)) + ["", SKU_NOTE]
    for bv in res["branches"]:
        out += h(f"Nhánh {bv['label']} → đơn {bv['target']}") + md_table(BRANCH_HEAD, branch_table(bv)) + ["", branch_note(bv)]
    if res.get("buy_touch"):   # sản phẩm đo được đơn theo điểm chạm thì chèn thêm một mục, sản phẩm khác giữ nguyên số mục
        out += h("Đơn mua theo điểm chạm") + md_table(buy_head(d), buy_rows(res)) + ["", f"_{buy_note(ctx)}_"]
    if res["entry"] and not res.get("es_on"):
        out += h("Đơn mua theo điểm chạm gốc") + md_table(ENTRY_HEAD, entry_rows(res)) + ["", f"_{entry_note(ctx)}_"]
    out += h("Theo nền tảng") + [f"| Nền tảng | Bấm (nay / TB 7 ngày) | {ctx['ot']['buy']} (nay / TB) | Đơn IAP (nay / TB) |", "|---|---:|---:|---:|"]
    for p in res["plat"]:
        out.append(f"| {p['name']} | {num(p['up'])} / {num(p['up_b'])} | {num(p['buy'])} / {num(p['buy_b'], 1)} | {num(p['iap'])} / {num(p['iap_b'], 1)} |")
    out += h("Cần chú ý") + [f"- {n}" for n in res["notes"]] + ["", f"_{res['caveat']}_", ""]
    return "\n".join(out)


# ── email theo bố cục trang Artifact (thẻ chỉ số + biểu đồ bằng bảng HTML) ────

_SANS, _SERIF = "Arial,Helvetica,sans-serif", "Georgia,'Times New Roman',serif"
_INK, _MUTED, _LINE, _BG = "#1F2933", "#5B6770", "#D5DBE1", "#F4F5F7"
_GOOD, _BAD, _A1, _A2, _BAR = "#14612B", "#9B1C1C", "#3D5A80", "#C77D12", "#CBD5E1"
_TONE = {"good": _GOOD, "bad": _BAD}


def _e(text) -> str:
    import html

    return html.escape(str(text))


def _card(title: str, note: str, inner: str, pad: int = 16) -> str:
    head = f'<div style="font:600 15px {_SANS};color:{_INK};">{_e(title)}</div>' if title else ""
    sub = f'<div style="font:12px {_SANS};color:{_MUTED};margin:2px 0 10px;">{_e(note)}</div>' if note else ""
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:1px solid {_LINE};'
            f'border-radius:6px;background:#FFFFFF;margin-bottom:12px;"><tr><td style="padding:{pad}px;">{head}{sub}{inner}</td></tr></table>')


def _kpi(r) -> str:
    label = r["label"].split(" (")[0]
    fmt = (lambda v, d=0: pct(v, 1)) if r.get("pp") else (lambda v, d=0: num(v, d))
    if r.get("pp"):
        diff = None if r["cur"] is None or r["base"] is None else r["cur"] - r["base"]
        dtxt = delta_pp(r["cur"], r["base"]) if diff is not None else None
        tone = tone_by_delta(diff, 0.5)
    else:
        dtxt, tone = delta_pct(r["cur"], r["base"]), tone_by_delta(r["delta"], r["thr"])
    color = _TONE.get(tone or "", _MUTED)
    delta = f"{dtxt} so với TB 7 ngày" if dtxt else "—"
    return (f'<td width="33%" valign="top" style="padding:0 6px 12px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" '
            f'style="border:1px solid {_LINE};border-radius:6px;background:#FFFFFF;"><tr><td style="padding:12px 14px;">'
            f'<div style="font:12px {_SANS};color:{_MUTED};">{_e(label)}</div>'
            f'<div style="font:400 28px {_SERIF};color:{_INK};margin-top:4px;">{_e(fmt(r["cur"]))}</div>'
            f'<div style="font:13px {_SANS};color:{color};margin-top:2px;">{_e(delta)}</div>'
            f'<div style="font:11px {_SANS};color:{_MUTED};margin-top:6px;">Hôm trước {_e(fmt(r["prv"]))} · TB 7 ngày {_e(fmt(r["base"], 1))}</div>'
            f'</td></tr></table></td>')


def _funnel(res) -> str:
    rows = [r for r in res["rows"] if not r.get("pp") and "IAP" not in r["label"]]
    top = max([r["cur"] for r in rows] + [r["base"] or 0 for r in rows] + [1])
    out = []
    for r in rows:
        w1, w2 = max(2, round(250 * r["cur"] / top)), max(2, round(250 * (r["base"] or 0) / top))
        out.append(
            f'<tr><td width="28%" style="font:13px {_SANS};color:{_INK};padding:6px 8px 6px 0;" valign="top">{_e(r["label"].split(" (")[0])}</td>'
            f'<td style="padding:6px 0;"><div style="background:{_A1};height:14px;width:{w1}px;border-radius:2px;font-size:0;line-height:0;">&nbsp;</div>'
            f'<div style="font:13px {_SANS};color:{_INK};margin:2px 0;">{_e(num(r["cur"]))}</div>'
            f'<div style="background:{_BAR};height:5px;width:{w2}px;border-radius:2px;font-size:0;line-height:0;">&nbsp;</div>'
            f'<div style="font:11px {_SANS};color:{_MUTED};margin-top:2px;">TB 7 ngày {_e(num(r["base"] or 0, 1))}</div></td></tr>')
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0">{"".join(out)}</table>'


def _bars(days, series, height: int = 110) -> str:
    """Biểu đồ cột bằng bảng HTML; series = [(khoá, màu)], ngày mới nhất ở bên phải."""
    top = max([d[k] for d in days for k, _ in series] + [1])
    cells = []
    for i, d in enumerate(days):
        last = i == len(days) - 1
        bars = "".join(
            f'<td valign="bottom" style="padding:0 1px;"><div style="font:10px {_SANS};color:{_INK};text-align:center;">{d[k] if (last or len(series) > 1) else ""}</div>'
            f'<div style="background:{(c if (last or len(series) > 1) else _BAR)};height:{max(1, round(height * d[k] / top))}px;width:100%;min-width:6px;'
            f'font-size:0;line-height:0;">&nbsp;</div></td>' for k, c in series)
        cells.append(f'<td valign="bottom" style="padding:0 2px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>{bars}</tr></table>'
                     f'<div style="font:9px {_SANS};color:{_MUTED};text-align:center;margin-top:3px;">{d["lbl"]}</div></td>')
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="table-layout:fixed;"><tr>{"".join(cells)}</tr></table>'


def _table(head: list[str], rows: list[list[str]], bold_first_row: bool = False, text: bool = False) -> str:
    """text=True: bảng chữ dài (mọi cột canh trái, được xuống dòng, đầu cột trên cùng)."""
    th = "".join(f'<th align="{"left" if (i == 0 or text) else "right"}" style="font:600 11px {_SANS};color:{_MUTED};padding:8px 8px;border-bottom:1px solid {_LINE};">{_e(h)}</th>' for i, h in enumerate(head))
    body = ""
    for n, row in enumerate(rows):
        w = "600" if (bold_first_row and n == 0) else "400"
        tds = "".join(f'<td align="{"left" if (i == 0 or text) else "right"}" valign="top" style="font:{w} {12 if text else 13}px {_SANS};color:{_INK};padding:8px;border-bottom:1px solid {_LINE};{"white-space:nowrap;" if (i and not text) else ""}">{_e(c)}</td>' for i, c in enumerate(row))
        body += f"<tr>{tds}</tr>"
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>{th}</tr>{body}</table>'


def render_page_email(ctx, res, page_url: str | None) -> str:
    d0 = ctx["day"]
    days = []
    for d in sorted(ctx["series"])[-15:]:
        x = ctx["series"][d]
        days.append({"day": d, "lbl": f"{d.day}/{d.month}", "dau": x.get("session_start", 0), "up": x.get("upgrade_click", 0),
                     "cp": x.get("paywall_coupon", 0), "ap": x.get("paywall_coupon_apply", 0),
                     "pur": x.get("purchase#n", 0), "iap": x.get("in_app_purchase#n", 0)})
    kpis = [_kpi(r) for r in res["rows"]]
    grid = "".join(f"<tr>{''.join(kpis[i:i + 3])}</tr>" for i in (0, 3))
    notes = "".join(f'<li style="margin-bottom:5px;">{_e(n)}</li>' for n in res["notes"])
    plat_rows = [[p["name"], num(p["up"]), num(p["up_b"], 1), num(p["buy"]), num(p["buy_b"], 1), num(p["iap"]), num(p["iap_b"], 1)] for p in res["plat"]]
    def daily_table(series, tkey: str) -> list[list[str]]:
        rows = []
        for d in reversed(days):
            x = series.get(d["day"], {})
            up, pur = x.get("upgrade_click", 0), x.get("orders#n", 0)   # tỉ lệ ra đơn tính trên tổng đơn theo cách đếm của sản phẩm
            cells = [f"{d['day']:%d/%m/%Y}", num(x.get("session_start", 0)), num(new_users(series, d["day"])), num(up),
                     num(ctx["touch"][tkey].get("", {}).get(d["day"], 0))]
            if ctx["has_coupon"]:
                cells += [num(x.get("paywall_coupon", 0)), num(x.get("paywall_coupon_apply", 0))]
            rows.append(cells + [num(x.get("purchase#n", 0)), num(x.get("in_app_purchase#n", 0)), pct(100 * pur / up, 1) if up else "—"])
        return rows

    ot = ctx["ot"]
    daily_head = (["Ngày", "DAU", "NU", "Bấm nâng cấp", "Vào paywall"] + (["Xem coupon", "Áp coupon"] if ctx["has_coupon"] else [])
                  + [ot["buy"], "Đơn IAP", "Tổng đơn ÷ bấm" if ot["sum"] else "Purchase ÷ bấm"])
    link =(f'<p style="margin:14px 0 0;font:13px {_SANS};"><a href="{_e(page_url)}" style="color:{_A1};">Mở trang tương tác (biểu đồ, lọc theo nền tảng)</a></p>' if page_url else "")
    legend = (f'<div style="font:11px {_SANS};color:{_MUTED};margin-top:8px;"><span style="color:{_A1};">■</span> {_e(ot["kind"].capitalize())} &nbsp; <span style="color:{_A2};">■</span> IAP</div>')
    body = (
        f'<div style="font:400 26px {_SERIF};color:{_INK};">Phễu Paywall {_e(registry.project(ctx["code"]).get("name", ctx["code"]))}</div>'
        f'<div style="font:14px {_SANS};color:{_MUTED};margin:2px 0 0;">Ngày {d0:%d/%m/%Y} · so với hôm trước và trung bình 7 ngày liền trước · mọi thị trường</div>'
        f'<div style="font:500 16px {_SANS};color:{_INK};margin:10px 0 14px;">{_e(res["head"])}</div>'
        f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-right:-6px;">{grid}</table>'
        + _card("Cần chú ý", "Tự rút ra từ số liệu của ngày báo cáo.", f'<ul style="margin:0;padding-left:18px;font:13px {_SANS};color:{_INK};">{notes}</ul>')
        + _card("Đánh giá phễu paywall", "Tự rút ra từ số liệu của ngày báo cáo, so với trung bình 7 ngày liền trước.",
                f'<ul style="margin:0;padding-left:18px;font:13px {_SANS};color:{_INK};">' + "".join(f'<li style="margin-bottom:5px;">{_e(e)}</li>' for e in res["evals"]) + "</ul>")
        + _card("Việc nên làm, xếp theo thứ tự ưu tiên", "P1 làm ngay, P2 trong tuần, P3 theo dõi thêm rồi mới làm. PIC khai ở cấu hình theo nhóm việc.",
                _table(PLAN_HEAD, plan_rows(res), text=True), pad=12)
        + _card("Phễu ngày báo cáo", "Thanh dày là ngày báo cáo, thanh mảnh là trung bình 7 ngày liền trước.", _funnel(res))
        + _card("Người dùng hoạt động (DAU) và người dùng mới (NU)", "User duy nhất; so sánh với hôm trước và trung bình 7 ngày liền trước.",
                _table(USERS_HEAD, users_rows(res)), pad=12)
        + (_card("Điểm chạm vào paywall theo màn tính năng", "Nơi người dùng đang ở khi bấm mở paywall (mở từ popup thì lấy màn đang hiện popup), chỉ app iOS + Android.",
                 _table(feature_head(d0), feature_table(res), bold_first_row=True)
                 + f'<div style="font:12px {_SANS};color:{_MUTED};margin-top:8px;">{_e(FEATURE_NOTE)}</div>', pad=12) if res.get("feature") else "")
        + _card("Chi tiết điểm chạm (`entry_source`)" if res.get("feature") else "Điểm chạm vào paywall",
                ("Theo tham số `entry_source` khai trong file event tracking, chỉ app iOS + Android. Một người có thể vào từ nhiều điểm." if res.get("es_on")
                 else "Màn đang mở ngay trước khi người dùng vào màn paywall, chỉ app iOS + Android. Một người có thể vào từ nhiều điểm."),
                _table(touch_head(d0, res), touch_rows(res), bold_first_row=True)
                + (f'<div style="font:12px {_SANS};color:{_MUTED};margin-top:8px;">{_e(touch_text(res))}</div>' if touch_text(res) else ""), pad=12)
        + _card("CR theo nền tảng", "Từ người dùng đến người vào paywall rồi đến đơn mua, ngày báo cáo và trung bình 7 ngày liền trước (trong ngoặc).",
                _table(PLAT_CR_HEAD, plat_cr_rows(res), bold_first_row=False)
                + f'<div style="font:12px {_SANS};color:{_MUTED};margin-top:8px;">{_e(res["cr_note"])}</div>', pad=12)
        + (_card("Cơ cấu gói mua theo SKU", "Đơn của ngày báo cáo theo gói và theo SKU, kèm tỷ trọng và trung bình 7 ngày liền trước.",
                 _table(SKU_GRP_HEAD, sku_grp_rows(res), bold_first_row=True)
                 + '<div style="height:12px"></div>' + _table(SKU_HEAD, sku_rows(res), bold_first_row=True)
                 + f'<div style="font:12px {_SANS};color:{_MUTED};margin-top:8px;">{_e(SKU_NOTE)}</div>', pad=12) if res["sku_grp"] else "")
        + "".join(_card(f"Nhánh {bv['label']} → đơn {bv['target']}", "Từ popup hết lượt đến paywall rồi đến đơn mua, ngày báo cáo và trung bình 7 ngày.",
                        _table(BRANCH_HEAD, branch_table(bv), bold_first_row=False)
                        + f'<div style="font:12px {_SANS};color:{_MUTED};margin-top:8px;">{_e(branch_note(bv))}</div>', pad=12) for bv in res["branches"])
        + (_card("Đơn mua theo điểm chạm", "Đơn Purchase mang sẵn nguồn paywall; cùng nhóm điểm chạm với bảng trên. Đơn ÷ người vào là tỉ lệ gần đúng.",
                 _table(buy_head(d0), buy_rows(res), bold_first_row=True), pad=12) if res.get("buy_touch") else "")
        + (_card("Đơn mua theo điểm chạm gốc", entry_note(ctx),
                 _table(ENTRY_HEAD, entry_rows(res), bold_first_row=False), pad=12) if res["entry"] and not res.get("es_on") else "")
        + _card("Bấm nâng cấp theo ngày", "User duy nhất mỗi ngày, 15 ngày gần nhất.", _bars(days, [("up", _A1)]))
        + _card(f"{ot['buy']} và đơn IAP theo ngày",
                "Số lần bắn sự kiện; hai loại đơn tách rời, cộng lại là tổng đơn." if ot["sum"] else "Số lần bắn sự kiện, hai sự kiện đo song song nên không cộng với nhau.",
                _bars(days, [("pur", _A1), ("iap", _A2)]) + legend)
        + _card("Theo nền tảng", "Ngày báo cáo so với trung bình 7 ngày liền trước.",
                _table(["Nền tảng", "Bấm nâng cấp", "Bấm, TB 7 ngày", ot["buy"], f"{ot['kind'].capitalize()}, TB", "Đơn IAP", "IAP, TB"], plat_rows), pad=12)
        + _card("Bảng số theo ngày · Tất cả nền tảng", "15 ngày gần nhất, ngày mới nhất ở trên cùng.",
                _table(daily_head, daily_table(ctx["series"], "ALL"), bold_first_row=True), pad=12)
        + _card("Bảng số theo ngày · iOS", "15 ngày gần nhất, ngày mới nhất ở trên cùng.",
                _table(daily_head, daily_table(ctx["ios"], "IOS"), bold_first_row=True), pad=12)
        + _card("Bảng số theo ngày · Android", "15 ngày gần nhất, ngày mới nhất ở trên cùng.",
                _table(daily_head, daily_table(ctx["adr"], "ANDROID"), bold_first_row=True), pad=12)
        + f'<div style="font:11px {_SANS};color:{_MUTED};margin-top:4px;">{_e(res["caveat"])}</div>' + link
        + f'<div style="font:italic 12px Georgia,serif;color:{_MUTED};margin-top:18px;">-- <br>Thanks &amp; Best Regards,<br><b>Performance Analyst (AI)</b><br>{_e(SENDER_NAME)}</div>')
    return (f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{_e(res["subject"])}</title></head><body style="margin:0;padding:0;background:{_BG};">'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{_BG};"><tr><td align="center" style="padding:16px 8px;">'
            f'<table role="presentation" width="760" cellpadding="0" cellspacing="0" style="max-width:760px;width:100%;"><tr><td>{body}</td></tr></table>'
            f'</td></tr></table></body></html>')


# ── người nhận / người gửi ────────────────────────────────────────────────────

def recipients(code: str, kind: str = "paywall_daily") -> tuple[list[str], str | None, str | None]:
    """(danh sách email nhận, địa chỉ gửi, tên hiển thị) từ config/report_recipients.json — theo sản phẩm, không mượn của sản phẩm khác."""
    path = ROOT / "config" / "report_recipients.json"
    block = (json.loads(path.read_text(encoding="utf-8")).get(code) or {}).get(kind)
    if not block or not block.get("to"):
        raise SystemExit(f"Chưa khai người nhận `{kind}` của {code} trong config/report_recipients.json (hoặc truyền --to).")
    return [r["email"] for r in block["to"]], block.get("from"), block.get("from_name")


def page_url_of(code: str, kind: str = "paywall_daily") -> str | None:
    path = ROOT / "config" / "report_recipients.json"
    if not path.exists():   # file người nhận chỉ nằm cục bộ trên máy (không đưa vào repo): máy chưa có thì dựng bản không có liên kết trang
        return None
    return ((json.loads(path.read_text(encoding="utf-8")).get(code) or {}).get(kind) or {}).get("page_url")


# ── xuất JSON cho trang Artifact ──────────────────────────────────────────────

def export_json(ctx, res, out: Path) -> list[Path]:
    """Ba file JSON (daily, summary, notes) cho trang Artifact 'Phễu Paywall' đọc."""
    import json

    out.mkdir(parents=True, exist_ok=True)
    daily_rows = []
    for plat, ser in (("ALL", ctx["series"]), ("IOS", ctx["ios"]), ("ANDROID", ctx["adr"]), ("WEB", ctx["web"])):
        for d in sorted(ctx["series"]):
            x = ser.get(d, {})
            daily_rows.append({
                "day": d.isoformat(), "platform": plat, "active_users": x.get("session_start", 0), "new_users": new_users(ser, d),
                "paywall_view": ctx["touch"].get(plat, {}).get("", {}).get(d, 0),
                "upgrade_click": x.get("upgrade_click", 0), "paywall_coupon": x.get("paywall_coupon", 0),
                "coupon_apply": x.get("paywall_coupon_apply", 0), "purchase_orders": x.get("purchase#n", 0),
                "iap_orders": x.get("in_app_purchase#n", 0), "total_orders": x.get("orders#n", 0),
            })
    summary = [{"report_day": ctx["day"].isoformat(), "headline": res["head"], "caveat": res["caveat"],
                "source_table": ctx["picked"][ctx["day"]], "generated_at": datetime.now(VN).isoformat(timespec="minutes")}]
    notes = [{"n": i + 1, "text": t} for i, t in enumerate(res["notes"])]
    su_by = ctx.get("screen_users")   # người dùng các màn thuộc điểm chạm (mẫu số CR); chỉ có ở sản phẩm xác định điểm chạm bằng màn trước paywall hoặc `entry_source`
    ecfg = es_cfg(ctx["code"])
    names = screen_names(ctx["code"]) if ecfg else {}
    touch_rows_ = []
    for plat, by_label in ctx["touch"].items():
        for label, series in by_label.items():
            if not label:
                continue
            su = su_by[plat].get(label, {}) if su_by else {}
            for d in sorted(set(series) | set(su)):
                row = {"day": d.isoformat(), "platform": plat, "touchpoint": label}
                if ecfg:
                    row["touchpoint_name"] = tp_name(ctx["code"], label, names)
                row["users"] = series.get(d, 0)
                if su_by:
                    row["screen_users"] = su.get(d)
                touch_rows_.append(row)
    if ctx.get("touch_buy"):   # sản phẩm đo được đơn theo điểm chạm: thêm số đơn vào từng dòng điểm chạm
        for row in touch_rows_:
            row["orders"] = ctx["touch_buy"].get(row["platform"], {}).get(row["touchpoint"], {}).get(date.fromisoformat(row["day"]), 0)
    plan = ([{"kind": "eval", "n": i + 1, "text": t} for i, t in enumerate(res["evals"])]
            + [{"kind": "action", "n": a["n"], "priority": f"P{a['pri']}", "action": a["action"], "basis": a["basis"], "pic": a["pic"], "due": a["due"]}
               for a in res["actions"]])
    files = []
    sku_json = [{"day": r["d"].isoformat(), "platform": r["platform"], "kind": r["kind"], "sku": r["sku"],
                 "package": sku_group(ctx["code"], r["sku"]), "orders": r["n"]} for r in ctx.get("sku_rows") or []]
    for name, data in (("sku", sku_json), ("daily", daily_rows), ("summary", summary), ("notes", notes), ("touch", touch_rows_), ("plan", plan)):
        path = out / f"paywall_{ctx['code']}_{name}.json"
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        files.append(path)
    return files


# ── main ──────────────────────────────────────────────────────────────────────

def main() -> int:
    ap = argparse.ArgumentParser(description="Dựng (và gửi nếu --send) email phễu Paywall hằng ngày.")
    ap.add_argument("--product", "-P", required=True, help="Mã sản phẩm")
    ap.add_argument("--date", help="Ngày báo cáo YYYY-MM-DD (mặc định: hôm qua, giờ VN)")
    ap.add_argument("--to", nargs="+", help="Người nhận (mặc định: danh sách khai ở config/report_recipients.json)")
    ap.add_argument("--send", action="store_true", help="Gửi thật qua scripts/send_email.py")
    ap.add_argument("--requested-by", help="Trường 'Yêu cầu bởi' trong file .md (mặc định: `requested_by` của sản phẩm ở config/paywall_touchpoints.json)")
    ap.add_argument("--no-md", action="store_true", help="Chỉ dựng html/txt (+ JSON nếu có --json-out), KHÔNG ghi file .md vào Reports — dùng để xem trước")
    ap.add_argument("--max-gb", type=float, default=5.0, help="Trần byte quét BigQuery (GB)")
    ap.add_argument("--out", help="Thư mục ghi html/txt (mặc định: tmp/paywall_daily/<MÃ>)")
    ap.add_argument("--json-out", help="Thư mục ghi 3 file JSON (daily, summary, notes) cho trang Artifact")
    args = ap.parse_args()
    code = registry.argv_product(["--product", args.product]) or args.product
    day = date.fromisoformat(args.date) if args.date else datetime.now(VN).date() - timedelta(days=1)

    # Việc của người làm báo cáo, KHÔNG đưa vào báo cáo (Leader MKT chốt 05/11/2026): đọc lại sheet event tracking rồi in tóm tắt ra màn hình để người chạy đọc
    try:
        event_tracking_check.source_cfg(code)
    except SystemExit:
        pass                                          # sản phẩm chưa khai sheet event tracking (config/event_tracking_sources.json) → không có bước này
    else:
        print("\n".join(event_tracking_check.summary_lines(event_tracking_check.check(code))))   # luôn đọc lại trước khi làm báo cáo (không ném lỗi)
    ctx = build(code, day, args.max_gb)
    res = analyse(ctx)
    mail = render(ctx, res)

    out = Path(args.out) if args.out else ROOT / "tmp" / "paywall_daily" / code
    out.mkdir(parents=True, exist_ok=True)
    html_path, txt_path = out / f"paywall_daily_{code}_{day:%Y%m%d}.html", out / f"paywall_daily_{code}_{day:%Y%m%d}.txt"
    html_path.write_text(render_page_email(ctx, res, page_url_of(code)), encoding="utf-8")
    txt_path.write_text(mail.render_text(), encoding="utf-8")

    if args.no_md:
        print(f"Đã dựng (không ghi .md): {html_path}\nTiêu đề: {res['subject']}\nChốt: {res['head']}")
    else:
        requested_by = args.requested_by or touch_cfg(code).get("requested_by")
        if not requested_by:
            raise SystemExit(f"Thiếu 'Yêu cầu bởi' cho {code}: truyền --requested-by hoặc khai `requested_by` ở config/paywall_touchpoints.json.")
        report_dir = product.reports_dir("Business", code=code, ensure=True)
        md_path = report_dir / f"all_business_all_{datetime.now(VN):%Y%m%d}_paywall-funnel-daily_{day:%Y-%m-%d}.md"
        md_path.write_text(markdown(ctx, res, requested_by), encoding="utf-8")
        print(f"Đã dựng: {html_path}\n         {md_path}\nTiêu đề: {res['subject']}\nChốt: {res['head']}")

    if args.json_out:
        for f in export_json(ctx, res, Path(args.json_out)):
            print(f"JSON: {f}")

    if args.send:
        to, sender, sender_name = recipients(code) if not args.to else (args.to, None, None)
        cmd = [sys.executable, str(ROOT / "scripts" / "send_email.py"), "--to", *to, "--subject", res["subject"],
               "--html-file", str(html_path), "--body-file", str(txt_path)]
        if sender and sender_name:
            cmd += ["--from-name", f"{sender_name} <{sender}>"]
        return subprocess.call(cmd)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
