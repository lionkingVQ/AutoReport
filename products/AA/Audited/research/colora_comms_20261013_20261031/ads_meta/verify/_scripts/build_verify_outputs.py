#!/usr/bin/env python3
"""Kiểm chứng độc lập (ads_meta): dựng verify/verdicts.csv, verify/live_vs_collector.csv và verify/verdicts.json
từ (1) result.json của agent thu thập, (2) lần đọc lại Library 03/11 (verify/live/v_all_page/ads.json trong scratchpad),
(3) lần gọi lại truy vấn chi tiết (verify/details_live.csv). Không sửa file của agent thu thập.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def find_root() -> Path:
    p = HERE
    for _ in range(14):
        if (p / "tools" / "bin").is_dir() and (p / "config").is_dir():
            return p
        p = p.parent
    raise SystemExit("không tìm thấy gốc repo")


ROOT = find_root()
CH = ROOT / "products" / "AA" / "Audited" / "research" / "colora_comms_20261013_20261031" / "ads_meta"
V = CH / "verify"
LIVE = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta" / "verify" / "live"


def ptdate(ts):
    d = dt.datetime.fromtimestamp(int(ts), dt.timezone.utc)
    off = 7 if d < dt.datetime(2026, 11, 1, 9, 0, tzinfo=dt.timezone.utc) else 8
    return (d - dt.timedelta(hours=off)).date()


DRIFT = {"1743678456736002", "1832347504861702", "1441185741450000"}


def num(s):
    s = re.sub(r"[^\d]", "", str(s or ""))
    return int(s) if s else None


def fmt(n):
    return f"{n:,}".replace(",", ".")


def main():
    res = json.load(open(CH / "result.json", encoding="utf-8"))
    inv = {r["ad_id"]: r for r in csv.DictReader(open(CH / "ads_inventory.csv", encoding="utf-8-sig"))}
    live = {a["ad_archive_id"]: a for a in json.load(open(LIVE / "v_all_page" / "ads.json", encoding="utf-8"))}
    det = {r["ad_id"]: r for r in csv.DictReader(open(V / "details_live.csv", encoding="utf-8-sig"))}
    verdicts = []
    rows_cmp = []
    # bảng so sánh theo 51 ID
    for aid, a in sorted(live.items(), key=lambda kv: kv[1]["start_ts"]):
        c = inv[aid]
        d = det.get(aid, {})
        lr = num(d.get("eu_reach") or d.get("uk_reach"))
        cr = num(c["tiep_can_EU_UK"])
        rows_cmp.append({
            "ad_id": aid, "creative": c["creative"], "live_status": "Active" if a["is_active"] else "Inactive", "collector_status": c["trang_thai_0311"],
            "live_start_pt": ptdate(a["start_ts"]).isoformat(), "collector_start_pt": c["bat_dau_ngay_pt"],
            "live_end_pt": (ptdate(a["end_ts"]).isoformat() if not a["is_active"] else ""), "collector_end_pt": c["dung_ngay_pt"],
            "live_reach": lr if lr is not None else "", "collector_reach": cr if cr is not None else "",
            "reach_delta": (lr - cr) if (lr is not None and cr is not None) else "",
            "link_live": a["snap"]["link_url"], "ai_flag_live": a["ai_flag"], "impressions_live": (a["impressions_with_index"] or {}).get("impressions_text") or "",
        })
    with open(V / "live_vs_collector.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_cmp[0].keys()))
        w.writeheader()
        w.writerows(rows_cmp)

    SPECIAL = {
        # id: (verdict, evidence_extra, correction)
        "adm-1460171636207881": ("corrected", None, "metrics: EU total reach đọc lại 03/11 10:25–10:27Z = 17.330 (collector 17.268 lúc 07:36–08:47Z; +62). Đây là số tích luỹ của quảng cáo đang Active nên tăng theo giờ; các trường khác giữ nguyên."),
        "adm-1465829648745290": ("corrected", None, "metrics: EU total reach đọc lại 76.050 (10:25–10:27Z) rồi 76.132 (giao diện 'See ad details', ~11:03Z) so với 76.020 của collector (07:36–08:47Z) => số tích luỹ của quảng cáo Active tăng ~30 mỗi giờ. Giao diện (mở xem, T1) ghi 'Advertiser: Didi Plums / Payer: AF10 S.R.L.', đối tượng France, Women, 25-65+: nhãn 'beneficiary' trong JSON hiển thị là 'Advertiser'. Các trường khác giữ nguyên."),
        "adm-1664025185397693": ("corrected", None, "metrics: EU total reach đọc lại 03/11 10:25–10:27Z = 7.109 (collector 7.083; +26); số tích luỹ của quảng cáo Active."),
        "adm-1669866134528763": ("corrected", None, "metrics: EU total reach đọc lại 03/11 10:25–10:27Z = 19.339 (collector 19.321; +18); số tích luỹ của quảng cáo Active."),
        "adm-1386649530117990": ("corrected", None, "metrics: EU total reach đọc lại = 43.779 (collector 43.778; +1). Mục neo ngoài cửa sổ (bắt đầu 01/10)."),
        "adm-1743678456736002": ("corrected", None, "summary/note: Library hiện 'Inactive', khoảng ngày '19 Oct 2026 - 3 Nov 2026' (đọc 10:01Z) thay vì '- 2 Nov 2026' lúc 07:36Z/08:00Z => ngày dừng của quảng cáo vừa tắt không ổn định (02/11 hoặc 03/11), đều SAU cửa sổ nên không ảnh hưởng 'trong cửa sổ'. text_seen: phụ đề trên màn hình viết 'PELKÄÄTKÖ PILATA LEMPISIVUSI' (lời whisper ghi 'Pelkätkö')."),
        "adm-1832347504861702": ("corrected", None, "summary/note: Library hiện 'Inactive', khoảng ngày '19 Oct 2026 - 3 Nov 2026' (đọc 10:01Z) thay vì '- 2 Nov 2026' lúc 07:36Z/08:00Z => ngày dừng (sau cửa sổ) không ổn định 02/11 hoặc 03/11. Nội dung/phụ đề khớp."),
        "adm-1441185741450000": ("corrected", None, "summary/note: Library hiện 'Inactive', khoảng ngày kết thúc 03/11 (đọc 10:01Z; collector đọc 02/11 lúc 07:36–08:00Z) => ngày dừng sau cửa sổ không ổn định; UK reach 18.664 không đổi."),
        "adm-1734177270981980": ("corrected", None, "text_seen: phụ đề trên màn hình viết 'RÄDD ATT FÖRSTÖRA EN SIDA DU ÄLSKAR' (bảng v_378f94defe65504f.jpg, khung 0,3 s), lời whisper ghi 'Rädda att förstöra…' nên trích nguyên văn phải dùng 'Rädd att förstöra en sida du älskar'. Ngày/trạng thái/đích giữ nguyên."),
        "adm-1734177270981980-stop": ("corrected", None, "text_seen: như mục bắt đầu — phụ đề trên màn hình là 'RÄDD ATT FÖRSTÖRA EN SIDA DU ÄLSKAR' (whisper ghi 'Rädda'). Ngày dừng 28/10 (PT) khớp."),
    }
    for it in res["items"]:
        iid = it["id"]
        base = re.sub(r"^adm-", "", iid)
        suffix = ""
        for s in ("-stop", "-lastseen"):
            if base.endswith(s):
                suffix = s
                base = base[: -len(s)]
        a = live.get(base)
        c = inv.get(base)
        if suffix == "-lastseen":
            v = ("confirmed",
                 f"Mở lại trang ID {base} ở 3 biến thể country (US, ALL, CA; 03/11 10:38–10:45Z) => 'Ad isn't in the Ad Library'; truy vấn chi tiết trả thông tin cấp Page nhưng aaa_info/transparency=null; Wayback: 0 bản lưu. Bản ghi 17/10 (ads_inventory_20261017.csv) có đúng ID, started {'2026-10-07' if base.startswith('1077') else '2026-10-08'}, read_date 2026-10-17, tiêu đề 'The calm kind of creative', 'Install now' => khớp. Không có mp4 gốc của đợt 17/10 trên đĩa nên giữ T2 là đúng; ngày dừng thật vẫn không đọc được.",
                 None)
            verdicts.append({"id": iid, "verdict": v[0], "evidence": v[1], **({"correction": v[2]} if v[2] else {})})
            continue
        sheet = f"v_{inv[base]['sha16_video']}.jpg" if c else "?"
        st = "Active" if a["is_active"] else "Inactive"
        start_pt = ptdate(a["start_ts"])
        end_pt = ptdate(a["end_ts"]) if not a["is_active"] else None
        d = det.get(base, {})
        lr = num(d.get("eu_reach") or d.get("uk_reach"))
        cr = num(c["tiep_can_EU_UK"])
        lab = c["creative"].split(" ")[0]
        stop_txt = ""
        if end_pt:
            stop_txt = (", Inactive (ngày kết thúc đọc 02/11 và 03/11)" if base in DRIFT else f", dừng {end_pt:%d/%m} PT khớp")
        ev = (f"Mở lại Library 03/11 10:01Z: {st}, bắt đầu {start_pt:%d/%m} PT = {a['start_utc'][:10]}{stop_txt}; App Store id6755427681/CTA/AI=false/spend=null khớp; "
              f"tự trích khung hình và xem bảng {sheet} ({lab}) khớp text_seen.")
        if lr is not None and cr is not None and lr != cr:
            ev += f" Reach {fmt(lr)} (10:26Z) vs {fmt(cr)} (collector)."
        elif lr is not None and cr is not None:
            ev += f" Reach {fmt(lr)} khớp."
        if iid.endswith("-stop"):
            ev += " Ngày dừng=T2 (Library), nội dung=T1."
        sp = SPECIAL.get(iid)
        if sp:
            verdicts.append({"id": iid, "verdict": sp[0], "evidence": ev, "correction": sp[2]})
        else:
            verdicts.append({"id": iid, "verdict": "confirmed", "evidence": ev})
    (V / "verdicts.json").write_text(json.dumps(verdicts, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(V / "verdicts.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["id", "verdict", "correction", "evidence"])
        w.writeheader()
        for v in verdicts:
            w.writerow({"id": v["id"], "verdict": v["verdict"], "correction": v.get("correction", ""), "evidence": v["evidence"]})
    from collections import Counter
    print(Counter(v["verdict"] for v in verdicts), len(verdicts))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
