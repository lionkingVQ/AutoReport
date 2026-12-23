#!/usr/bin/env python3
"""Dựng items.csv (MỌI mục, đúng 13 cột theo hợp đồng) và _items_result.json (tập rút gọn: mục trong cửa sổ + tối đa 3 mục neo)."""
from __future__ import annotations

import csv
import datetime as dt
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import model as M  # noqa: E402
from creative_notes import CN  # noqa: E402
import build_outputs as B  # noqa: E402

OUT = M.OUT
SCR = M.SCR
RAWP = SCR + "/raw"
LIB = M.LIB
COLS = ["id", "date_utc", "in_window", "kind", "url", "summary", "text_seen", "metrics", "mentions_colora", "cta_offer", "tier", "evidence_paths", "note"]
W0, W1 = M.W0, M.W1
OFFER_NONE = "Không thấy giá/ưu đãi/giảm giá/dùng thử miễn phí trong chữ chính, lời thoại hay chữ trên màn hình"


def boundary(d: dt.datetime) -> bool:
    return abs((d - W0).total_seconds()) <= 12 * 3600 or abs((d - W1).total_seconds()) <= 12 * 3600


def in_win(d: dt.datetime) -> bool:
    return W0 <= d <= W1


def trunc(s, n):
    s = " ".join((s or "").split())
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def state_phrase(r):
    if r["active"]:
        return "vẫn Active lúc đọc 03/11"
    return f"dừng {B.d_vn(r['end_pt'])} (Library: Inactive)"


def cta_text(r, cn):
    claims = ", ".join(f"'{c}'" for c in cn.get("claims", [])) if cn else ""
    s = f"CTA 'Install now' → {r['link']} (App Store iOS); {OFFER_NONE}"
    if claims:
        s += f"; claim nghe/thấy: {claims}"
    return s


def group_note(r, groups, by_id):
    sha = r["file"]["sha16"] if r["file"] else None
    if not sha:
        return ""
    others = [i for i in groups[sha] if i != r["id"]]
    if not others:
        return "file video riêng (không ID nào khác dùng cùng file)"
    return f"cùng file video (sha {sha}) với {len(others)} ID: " + ", ".join(others[:8]) + ("…" if len(others) > 8 else "")


def geo_note(r):
    det = r["det"] or {}
    parts = [f"Library liệt kê dưới nước: {'+'.join(r['countries']) or '?'}"]
    for k, lab in (("eu", "minh bạch EU"), ("uk", "minh bạch UK")):
        x = det.get(k)
        if x:
            locs = ", ".join(n for n, _, _ in x["locs"])
            a = x.get("age") or {}
            parts.append(f"{lab}: {locs}; {x.get('gender')} {a.get('min')}–{a.get('max')}; total reach {x.get('reach')}")
    pb = B.payer_of(r)
    if pb:
        parts.append(pb + " (nhà quảng cáo tự khai, Meta không xác minh)")
    return "; ".join(parts)


def evid(r):
    sha = r["file"]["sha16"] if r["file"] else None
    ev = []
    if sha:
        ev += [f"{SCR}/sheets/{sha}_hook.jpg", f"{SCR}/extract/{sha}/manifest.json"]
    ev.append(f"{RAWP}/adetails_all/detail_{r['id']}.json")
    return ev


def make_row(r, mode, groups, by_id):
    """mode: 'start' | 'stop'"""
    sha = r["file"]["sha16"] if r["file"] else ""
    cn = CN.get(sha, {})
    label = cn.get("label", "?")
    fmt = B.FMT_VI.get(r["format"], r["format"])
    dur = (r["file"] or {}).get("duration_s")
    geo = "+".join(B.geo_codes(r))
    sect, reach, _ = B.reach_of(r)
    if mode == "start":
        d = r["start_utc"]
        sid = f"adm-{r['id']}"
        basis = "ngày bắt đầu chạy (Ad Library, 00:00 giờ PT)"
        summ = (f"Quảng cáo Meta [{label}] {fmt} {dur:.0f}s ({cn.get('lang', '?')}), nước {geo}, bắt đầu {B.d_vn(r['start_pt'])} (giờ PT), "
                f"{state_phrase(r)}; lớp {r['cls']} so với cửa sổ.")
    else:
        d = r["stop_utc"]
        sid = f"adm-{r['id']}-stop"
        basis = "ngày dừng (ngày cuối Library ghi, giờ PT)"
        summ = (f"Dừng chạy {B.d_vn(r['end_pt'])} (giờ PT) quảng cáo Meta [{label}] {fmt} {dur:.0f}s, nước {geo}; "
                f"bắt đầu {B.d_vn(r['start_pt'])}; lớp {r['cls']}.")
    text_seen = (f"“{trunc(cn.get('hook_quote', ''), 110)}” | chữ chính: “{trunc(r['body'], 120)}” | tiêu đề: “{r['title']}”")
    mets = [f"đọc 03/11: Library báo {B.STATE_VI[r['active']]}"]
    if reach is not None:
        reach_txt = f"{reach:,}".replace(",", ".")
        mets.append(f"{sect} total reach {reach_txt} (tích luỹ tới 03/11, không phải chi tiêu)")
    if r["impressions"]:
        mets.append(f"Impressions '{r['impressions']}' (Library, 03/11)")
    if r["total_active_time"] is not None:
        mets.append(f"Library: 'Total active time <1 hr' (total_active_time={r['total_active_time']})")
    if r["collation_count_all"]:
        mets.append(f"{r['collation_count_all']} QC dùng cùng creative+chữ (view ALL)")
    asset = r["asset"] or {}
    note = [f"[cơ sở ngày: {basis}; UTC {M.iso(d)}; Library chỉ cho ngày]"]
    note.append(f"lớp: {r['cls']} (a=chạy từ trước cửa sổ & còn chạy; b=bắt đầu trong cửa sổ; c=dừng trong cửa sổ; d=dừng trước cửa sổ; sau=bắt đầu sau 31/10)")
    if mode == "stop":
        note.append(f"ngày bắt đầu {M.iso(r['start_utc'])}")
    elif not r["active"] and r["end_pt"]:
        note.append(f"dừng {M.iso(r['stop_utc'])}")
    note.append(geo_note(r))
    note.append(group_note(r, groups, by_id))
    if asset.get("asset_age_days") is not None:
        a_ = asset["asset_age_days"]
        note.append(f"asset video tuổi {a_} ngày lúc cấp link (tạo khoảng {(dt.date(2026, 11, 3) - dt.timedelta(days=a_ + 1)).strftime('%d/%m')}–{(dt.date(2026, 11, 3) - dt.timedelta(days=a_)).strftime('%d/%m')}; siêu dữ liệu trong URL)")
    note.append(f"nền tảng: {'+'.join(r['platforms'] or [])}; nhãn AI của Meta: {r['ai_flag']}")
    # ---- bản gọn cho result.json ----
    state_short = "còn Active 03/11" if r["active"] else f"dừng {B.d_vn(r['end_pt'])}"
    if mode == "start":
        c_sum = f"[{label}] {fmt.split(' ')[0]} {dur:.0f}s {cn.get('lang', '?')}, nước {geo}; bắt đầu {B.d_vn(r['start_pt'])} (PT); {state_short}; lớp {r['cls']}."
    else:
        c_sum = f"Dừng {B.d_vn(r['end_pt'])} (PT) [{label}] nước {geo}; bắt đầu {B.d_vn(r['start_pt'])}; lớp {r['cls']}."
    c_text = f"“{trunc(cn.get('hook_quote', ''), 80)}” | “{r['title']}”"
    c_mets = [B.STATE_VI[r["active"]] + " 03/11"]
    if reach is not None:
        c_mets.append(f"{sect} reach {reach_txt} (tích luỹ)")
    if r["impressions"]:
        c_mets.append(f"Impressions '{r['impressions']}'")
    if r["total_active_time"] is not None and r["total_active_time"] < 3600:
        c_mets.append("Total active time <1 hr")
    claims2 = ", ".join(cn.get("claims", [])[:2])
    c_cta = "Install now → App Store id6755427681; không giá/ưu đãi" + (f"; {claims2}" if claims2 else "")
    det = r["det"] or {}
    c_note = [f"lớp {r['cls']}", f"Library: {'+'.join(B.geo_codes(r)) or '?'}"]
    for k in ("eu", "uk"):
        x = det.get(k)
        if x:
            a_ = x.get("age") or {}
            c_note.append(f"{x.get('gender')} {a_.get('min')}–{a_.get('max')}")
    if B.payer_of(r):
        c_note.append("payer AF10 S.R.L./benef. Didi Plums")
    if asset.get("asset_age_days") is not None:
        c_note.append(f"asset tạo {(dt.date(2026, 11, 3) - dt.timedelta(days=asset['asset_age_days'] + 1)).strftime('%d/%m')}–{(dt.date(2026, 11, 3) - dt.timedelta(days=asset['asset_age_days'])).strftime('%d/%m')}")
    if mode == "start" and not r["active"] and r["end_pt"]:
        c_note.append(f"dừng {B.d_vn(r['end_pt'])}")
    gn = group_note(r, groups, by_id)
    if "với" in gn:
        c_note.append("cùng video " + gn.split(" với ")[1].split(" ID")[0] + " ID khác")
    compact = {"summary": c_sum, "text_seen": c_text, "metrics": "; ".join(c_mets), "cta_offer": c_cta, "note": "; ".join(c_note),
               "evidence_paths": [x for x in evid(r) if "manifest.json" not in x]}
    return {
        "_compact": compact,
        "id": sid, "date_utc": M.iso(d), "in_window": in_win(d), "kind": "ad_meta", "url": LIB + r["id"], "summary": summ,
        "text_seen": text_seen, "metrics": "; ".join(mets), "mentions_colora": "yes", "cta_offer": cta_text(r, cn),
        "tier": "T1" if cn else "T2", "evidence_paths": evid(r), "note": " | ".join(x for x in note if x),
        "_boundary": boundary(d), "_basis": basis, "_cls": r["cls"], "_mode": mode,
    }


def vanished_rows():
    rows = []
    inv = "products/AA/Audited/research/gtm_us_coloring_20261017/paid/ads_inventory_20261017.csv"
    for aid, started, dur, lab in (("1077907595137622", "2026-10-07", 46.7, "creative ≈46,7 s (khớp độ dài EN-A)"),
                                   ("2853345585065605", "2026-10-08", 48.9, "creative ≈48,9 s (khớp độ dài EN-B)")):
        rows.append({
            "id": f"adm-{aid}-lastseen", "date_utc": "2026-10-17T00:00:00Z", "in_window": True, "kind": "ad_meta", "url": LIB + aid,
            "summary": (f"Quảng cáo Meta US từng thấy Active ngày 17/10 (bắt đầu {started}, video ≈{dur} s, tiêu đề 'The calm kind of creative') "
                        f"nhưng 03/11 không còn trong Ad Library: trang ID báo 'Ad isn't in the Ad Library'. Ngày dừng thật KHÔNG đọc được (khoảng 17/10–03/11)."),
            "text_seen": "tiêu đề: “The calm kind of creative” | chữ chính (17/10): “Unwind with cozy pages drawn by real artists on your iPhone and iPad, colors that…” | trang 03/11: “Ad isn't in the Ad Library”",
            "metrics": "17/10: Active (báo cáo trước, ads_inventory_20261017.csv); 03/11: không còn trong thư viện (đọc trang ID 03/11 08:06–08:08Z)",
            "mentions_colora": "yes", "cta_offer": "CTA 'Install now' → App Store (theo bản ghi 17/10)", "tier": "T2",
            "evidence_paths": [f"{RAWP}/web_id_{aid}/body_text.txt", inv],
            "note": ("[cơ sở ngày: ngày quan sát cuối còn Active (17/10/2026, bản ghi của đợt trước)] | không kết luận 'đã dừng' chắc chắn: Library không giữ quảng cáo ngoài EU/UK sau khi dừng, "
                     "và bản liệt kê 17/10 có thể chưa đủ (ID 1665237858281395 bắt đầu 08/10 nhưng không có trong bản 17/10) | " + lab),
            "_boundary": False, "_basis": "ngày quan sát cuối còn Active (17/10, đợt trước)", "_cls": "?", "_mode": "lastseen",
        })
    return rows


def vanished_ref_rows():
    rows = []
    base = "products/AA/Raw Data/UA/Competitor Ads/colora-20261007/manifest.csv"
    for aid, dur in (("970171499463005", 46.6), ("2179927342568126", 48.7)):
        rows.append({
            "id": f"adm-{aid}-ref", "date_utc": "2026-09-21T00:00:00Z", "in_window": False, "kind": "ad_meta", "url": LIB + aid,
            "summary": (f"Quảng cáo Meta US bắt đầu 21/09 (video ≈{dur} s) thấy trong lần kéo colora-20261007; không có trong bản liệt kê 17/10 và 03/11 báo 'Ad isn't in the Ad Library'. Ngày dừng không đọc được."),
            "text_seen": "chữ chính (lần kéo cũ): “Unwind with cozy pages drawn by real artists on your iPhone and iPad, colors that layer and blend like alcohol markers…”",
            "metrics": "lần kéo cũ: Active; 03/11: không còn", "mentions_colora": "yes", "cta_offer": "", "tier": "T2",
            "evidence_paths": [f"{RAWP}/web_id_{aid}/body_text.txt", base],
            "note": "[cơ sở ngày: ngày bắt đầu chạy 21/09/2026 (lần kéo cũ)] | chỉ để tham chiếu; ngày dừng thật không đọc được (trước 17/10)",
            "_boundary": False, "_basis": "ngày bắt đầu chạy (lần kéo cũ)", "_cls": "d?", "_mode": "ref",
        })
    return rows


def main():
    recs, groups = B.main()
    by_id = {r["id"]: r for r in recs}
    all_rows = []
    for r in recs:
        all_rows.append(make_row(r, "start", groups, by_id))
        if r["cls"] in ("b+c", "c"):
            all_rows.append(make_row(r, "stop", groups, by_id))
    all_rows += vanished_rows() + vanished_ref_rows()
    all_rows.sort(key=lambda x: (x["date_utc"], x["id"]))
    # ---- items.csv: đúng 13 cột ----
    with open(OUT / "items.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        for x in all_rows:
            row = {k: x[k] for k in COLS}
            row["evidence_paths"] = " | ".join(x["evidence_paths"])
            row["in_window"] = "true" if x["in_window"] else "false"
            w.writerow(row)
    # ---- tập rút gọn cho result.json ----
    sel = [x for x in all_rows if x["in_window"]]
    anchors_ids = ["adm-3111573325719270", "adm-1665237858281395", "adm-1386649530117990"]
    anchors = [x for x in all_rows if x["id"] in anchors_ids]
    result_items = []
    for x in sel + anchors:
        c = x.get("_compact")
        if c:
            item = {"id": x["id"], "date_utc": x["date_utc"], "in_window": x["in_window"], "kind": x["kind"], "url": x["url"], "summary": c["summary"],
                    "tier": x["tier"], "text_seen": c["text_seen"], "metrics": c["metrics"], "mentions_colora": x["mentions_colora"],
                    "cta_offer": c["cta_offer"], "evidence_paths": c["evidence_paths"], "note": c["note"], "date_basis": x["_basis"].split(" (")[0],
                    "boundary_flag": x["_boundary"]}
        else:  # mục lastseen/ref: đã gọn sẵn
            item = {"id": x["id"], "date_utc": x["date_utc"], "in_window": x["in_window"], "kind": x["kind"], "url": x["url"], "summary": x["summary"],
                    "tier": x["tier"], "text_seen": x["text_seen"], "metrics": x["metrics"], "mentions_colora": x["mentions_colora"],
                    "cta_offer": x["cta_offer"], "evidence_paths": x["evidence_paths"], "note": x["note"], "date_basis": x["_basis"],
                    "boundary_flag": x["_boundary"]}
        result_items.append(item)
    result_items.sort(key=lambda i: (i["date_utc"], i["id"]))
    (HERE / "_items_result.json").write_text(json.dumps(result_items, ensure_ascii=False, indent=1), encoding="utf-8")
    import collections
    print("items.csv:", len(all_rows), "dòng | in_window:", sum(1 for x in all_rows if x["in_window"]), "| result items:", len(result_items),
          "| anchors:", len(anchors), "| boundary:", sum(1 for x in all_rows if x["_boundary"]))
    print(collections.Counter(x["_mode"] for x in all_rows))


if __name__ == "__main__":
    main()
