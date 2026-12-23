#!/usr/bin/env python3
"""Dựng các bảng đầu ra của kênh ads_meta từ bản thô đã lưu (không mở lại trang nào):
  ads_inventory.csv, creative_groups.csv, daily_active_count.csv, items.csv, _items_result.json (tập mục rút gọn cho result.json)
"""
from __future__ import annotations

import collections
import csv
import datetime as dt
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import model as M  # noqa: E402
from creative_notes import CN, BODY_COMMON_VI  # noqa: E402

OUT = M.OUT
SCR = M.SCR
RELSHEET = SCR + "/sheets"
ISO_OF = {"Austria": "AT", "Germany": "DE", "Ireland": "IE", "France": "FR", "Spain": "ES", "Netherlands": "NL",
          "Finland": "FI", "Sweden": "SE", "United Kingdom": "GB"}
STATE_VI = {True: "Active", False: "Inactive"}
FMT_VI = {"VIDEO": "video", "DCO": "DCO (quảng cáo động, 2 thẻ)"}


def d_vn(d):  # dd/mm
    return d.strftime("%d/%m")


def geo_codes(r):
    codes = set(r["countries"])
    det = r["det"] or {}
    for sect in ("eu", "uk"):
        x = det.get(sect)
        if x:
            for name, typ, excl in x["locs"]:
                if name in ISO_OF:
                    codes.add(ISO_OF[name])
    return sorted(codes)


def bucket(r):
    c = set(geo_codes(r))
    order = [("US+GB+CA+AU", {"US", "GB", "CA", "AU"}), ("GB+CA+AU", {"GB", "CA", "AU"}), ("CA+AU", {"CA", "AU"}),
             ("IE+NZ", {"IE", "NZ"}), ("DE+AT+CH", {"DE", "AT", "CH"})]
    for name, s in order:
        if c == s:
            return name
    if len(c) == 1:
        return next(iter(c))
    return "+".join(sorted(c))


def reach_of(r):
    det = r["det"] or {}
    for sect in ("eu", "uk"):
        x = det.get(sect)
        if x and x.get("reach") is not None:
            return sect.upper(), x["reach"], x.get("reach_by_country")
    return None, None, None


def targeting_of(r):
    det = r["det"] or {}
    for sect in ("eu", "uk"):
        x = det.get(sect)
        if x:
            a = x.get("age") or {}
            return f"{x.get('gender') or '?'} {a.get('min')}–{a.get('max')}"
    return ""


def payer_of(r):
    pb = (r["det"] or {}).get("payer_benef")
    if pb:
        return "; ".join(f"payer {x.get('payer')} / beneficiary {x.get('beneficiary')}" for x in pb)
    return ""


def main():
    recs = M.load_all()
    by_id = {r["id"]: r for r in recs}
    groups = collections.defaultdict(list)
    for r in recs:
        if r["file"]:
            groups[r["file"]["sha16"]].append(r["id"])
    # ---------- ads_inventory.csv ----------
    cols = ["ad_id", "library_url", "lop_so_voi_cua_so", "trang_thai_0311", "bat_dau_utc", "bat_dau_ngay_pt", "dung_utc", "dung_ngay_pt",
            "so_ngay_hoat_dong_trong_cua_so_pt", "collation_id", "so_qc_cung_creative_view_ALL", "creative", "sha16_video", "dinh_dang",
            "do_dai_s", "tieu_de", "chu_chinh", "cta", "link_dich", "nen_tang", "ngon_ngu", "nuoc_Library_liet_ke", "nuoc_minh_bach_EU_UK",
            "nhom_dia_ly", "gioi_tinh_tuoi_EU_UK", "tiep_can_EU_UK", "tiep_can_theo_nuoc", "payer_beneficiary", "impressions_nhan",
            "tong_thoi_gian_chay_Library", "nhan_AI_Meta", "asset_id", "tuoi_asset_ngay_0311", "ngay_tao_asset_uoc_tinh", "evidence_sheet", "evidence_detail_json"]
    rows = []
    for r in recs:
        sha = r["file"]["sha16"] if r["file"] else ""
        cn = CN.get(sha, {})
        sect, reach, rbc = reach_of(r)
        # số ngày hoạt động trong cửa sổ (theo ngày PT)
        n_days = sum(1 for d in M.day_range(dt.date(2026, 10, 13), dt.date(2026, 10, 31)) if M.active_on(r, d))
        asset = r["asset"] or {}
        age = asset.get("asset_age_days")
        created = (f"{(dt.date(2026, 11, 3) - dt.timedelta(days=age + 1)).isoformat()}..{(dt.date(2026, 11, 3) - dt.timedelta(days=age)).isoformat()}") if age is not None else ""
        det = r["det"] or {}
        locs = []
        for s_ in ("eu", "uk"):
            if det.get(s_):
                locs += [n for n, _, _ in det[s_]["locs"]]
        rows.append({
            "ad_id": r["id"], "library_url": M.LIB + r["id"], "lop_so_voi_cua_so": r["cls"],
            "trang_thai_0311": STATE_VI[r["active"]], "bat_dau_utc": M.iso(r["start_utc"]), "bat_dau_ngay_pt": r["start_pt"].isoformat(),
            "dung_utc": M.iso(r["stop_utc"]) if r["stop_utc"] else "", "dung_ngay_pt": (r["end_pt"].isoformat() if (not r["active"] and r["end_pt"]) else ""),
            "so_ngay_hoat_dong_trong_cua_so_pt": n_days, "collation_id": r["collation_id"], "so_qc_cung_creative_view_ALL": r["collation_count_all"] or "",
            "creative": cn.get("label", ""), "sha16_video": sha, "dinh_dang": r["format"], "do_dai_s": (r["file"] or {}).get("duration_s", ""),
            "tieu_de": r["title"], "chu_chinh": r["body"], "cta": r["cta"], "link_dich": r["link"], "nen_tang": "+".join(r["platforms"] or []),
            "ngon_ngu": cn.get("lang", ""), "nuoc_Library_liet_ke": "+".join(r["countries"]), "nuoc_minh_bach_EU_UK": "+".join(locs),
            "nhom_dia_ly": bucket(r), "gioi_tinh_tuoi_EU_UK": targeting_of(r), "tiep_can_EU_UK": reach if reach is not None else "",
            "tiep_can_theo_nuoc": json.dumps(rbc, ensure_ascii=False) if rbc else "", "payer_beneficiary": payer_of(r),
            "impressions_nhan": r["impressions"] or "", "tong_thoi_gian_chay_Library": r["total_active_time"] if r["total_active_time"] is not None else "",
            "nhan_AI_Meta": r["ai_flag"], "asset_id": asset.get("asset_id", ""), "tuoi_asset_ngay_0311": age if age is not None else "",
            "ngay_tao_asset_uoc_tinh": created,
            "evidence_sheet": f"{RELSHEET}/{sha}_hook.jpg" if sha else "", "evidence_detail_json": f"{SCR}/raw/adetails_all/detail_{r['id']}.json",
        })
    with open(OUT / "ads_inventory.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    # ---------- daily_active_count.csv ----------
    buckets = sorted({bucket(r) for r in recs})
    dcols = ["ngay_PT", "so_qc_dang_chay_theo_Library_0311", "qc_moi_bat_dau", "qc_dung", "cong_them_2_ID_thay_Active_17_10_nay_khong_con_trong_Library"] + [f"nhom_{b}" for b in buckets]
    drows = []
    for d in M.day_range(dt.date(2026, 10, 13), dt.date(2026, 10, 31)):
        act = [r for r in recs if M.active_on(r, d)]
        row = {"ngay_PT": d.isoformat(), "so_qc_dang_chay_theo_Library_0311": len(act),
               "qc_moi_bat_dau": sum(1 for r in recs if r["start_pt"] == d),
               "qc_dung": sum(1 for r in recs if (not r["active"]) and r["end_pt"] == d),
               "cong_them_2_ID_thay_Active_17_10_nay_khong_con_trong_Library": 2 if d <= dt.date(2026, 10, 17) else ""}
        for b in buckets:
            row[f"nhom_{b}"] = sum(1 for r in act if bucket(r) == b)
        drows.append(row)
    with open(OUT / "daily_active_count.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=dcols)
        w.writeheader()
        w.writerows(drows)
    # ---------- creative_groups.csv ----------
    gcols = ["sha16", "creative", "ngon_ngu", "ho_hook", "do_dai_s", "kich_thuoc", "tuoi_asset_ngay_0311", "ngay_tao_asset_uoc_tinh", "so_qc", "ad_ids",
             "bat_dau_som_nhat_utc", "bat_dau_muon_nhat_utc", "con_active_0311", "nhom_dia_ly", "hook_nguyen_van", "hook_mo_ta_khung_hinh_VI",
             "am_thanh", "claim", "loi_thoai_whisper", "evidence_sheet_hook", "evidence_sheet_full", "evidence_manifest"]
    grows = []
    for sha, ids in sorted(groups.items(), key=lambda kv: min(by_id[i]["start_ts"] for i in kv[1])):
        cn = CN.get(sha, {})
        mp = M.MEDIA / "extract" / sha / "manifest.json"
        transcript = ""
        if mp.exists():
            mj = json.loads(mp.read_text(encoding="utf-8"))
            transcript = " ".join(s["text"] for s in mj["transcript"]["segments"])
            if "không có lời đọc" in (cn.get("audio") or "") or "chỉ có nhạc" in (cn.get("audio") or ""):
                transcript = f"[KHÔNG có lời đọc; whisper trả chuỗi rác trên nền nhạc: '{transcript}']"
        f0 = by_id[ids[0]]["file"]
        asset = by_id[ids[0]]["asset"] or {}
        age = asset.get("asset_age_days")
        grows.append({
            "sha16": sha, "creative": cn.get("label", ""), "ngon_ngu": cn.get("lang", ""), "ho_hook": cn.get("family", ""),
            "do_dai_s": f0.get("duration_s"), "kich_thuoc": f0.get("wh"), "tuoi_asset_ngay_0311": age if age is not None else "",
            "ngay_tao_asset_uoc_tinh": (f"{(dt.date(2026, 11, 3) - dt.timedelta(days=age + 1)).isoformat()}..{(dt.date(2026, 11, 3) - dt.timedelta(days=age)).isoformat()}") if age is not None else "",
            "so_qc": len(ids), "ad_ids": " ".join(sorted(ids, key=lambda i: by_id[i]["start_ts"])),
            "bat_dau_som_nhat_utc": M.iso(min(by_id[i]["start_utc"] for i in ids)), "bat_dau_muon_nhat_utc": M.iso(max(by_id[i]["start_utc"] for i in ids)),
            "con_active_0311": sum(1 for i in ids if by_id[i]["active"]), "nhom_dia_ly": " | ".join(sorted({bucket(by_id[i]) for i in ids})),
            "hook_nguyen_van": cn.get("hook_quote", ""), "hook_mo_ta_khung_hinh_VI": cn.get("hook_vi", ""), "am_thanh": cn.get("audio", ""),
            "claim": "; ".join(cn.get("claims", [])), "loi_thoai_whisper": transcript,
            "evidence_sheet_hook": f"{RELSHEET}/{sha}_hook.jpg", "evidence_sheet_full": f"{RELSHEET}/{sha}_full.jpg",
            "evidence_manifest": f"{SCR}/extract/{sha}/manifest.json",
        })
    with open(OUT / "creative_groups.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=gcols)
        w.writeheader()
        w.writerows(grows)
    print("ads_inventory:", len(rows), "dòng; creative_groups:", len(grows), "; daily:", len(drows))
    return recs, groups


if __name__ == "__main__":
    main()
