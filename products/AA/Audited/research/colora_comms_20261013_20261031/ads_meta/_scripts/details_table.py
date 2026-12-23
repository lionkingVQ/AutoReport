#!/usr/bin/env python3
"""Đọc các chi tiết minh bạch đã lưu (adetails_*/detail_<id>.json) và in bảng gọn theo từng Library ID."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from adlib_parse import RAW  # noqa: E402


def load_details(tag: str = "adetails_all") -> dict:
    out = {}
    for f in sorted((RAW / tag).glob("detail_*.json")):
        j = json.loads(f.read_text(encoding="utf-8"))
        try:
            d = json.loads(j["text"])["data"]["ad_library_main"]["ad_details"]
        except Exception:
            d = None
        out[j["ad_archive_id"]] = d
    return out


def summarize(d: dict | None) -> dict:
    if not d:
        return {"parsed": False}
    aaa = d.get("aaa_info") or {}
    tbl = d.get("transparency_by_location") or {}
    eu = tbl.get("eu_transparency")
    uk = tbl.get("uk_transparency")
    br = tbl.get("br_transparency")
    s = {"parsed": True, "payer_benef": aaa.get("payer_beneficiary_data"), "targets_eu": aaa.get("targets_eu"),
         "taken_down": aaa.get("is_ad_taken_down"), "violations": d.get("violation_types")}

    def sect(x):
        if not x:
            return None
        r = {"targets": x.get("targets_eu", x.get("targets_uk")),
             "locs": [(l.get("name"), l.get("type"), l.get("excluded")) for l in (x.get("location_audience") or [])],
             "gender": x.get("gender_audience"), "age": x.get("age_audience"),
             "reach": x.get("eu_total_reach", x.get("uk_total_reach", x.get("total_reach")))}
        byc = {}
        for c in x.get("age_country_gender_reach_breakdown") or []:
            tot = 0
            for b in c.get("age_gender_breakdowns") or []:
                tot += sum(v or 0 for k, v in b.items() if k in ("male", "female", "unknown"))
            byc[c.get("country")] = tot
        r["reach_by_country"] = byc
        r["raw_keys"] = sorted(x.keys())
        return r
    s["eu"] = sect(eu)
    s["uk"] = sect(uk)
    s["br"] = sect(br)
    adv = (d.get("advertiser") or {})
    pi = ((adv.get("ad_library_page_info") or {}).get("page_info") or {})
    s["adv"] = {"page_name": pi.get("page_name"), "ig_username": pi.get("ig_username"), "ig_followers": pi.get("ig_followers"),
                "likes": pi.get("likes"), "category": pi.get("page_category"), "verification": pi.get("page_verification"),
                "about": ((adv.get("page") or {}).get("about") or {}).get("text")}
    return s


if __name__ == "__main__":
    tag = sys.argv[1] if len(sys.argv) > 1 else "adetails_all"
    det = load_details(tag)
    for aid, d in det.items():
        s = summarize(d)
        print(aid, json.dumps({k: v for k, v in s.items() if k not in ("adv",)}, ensure_ascii=False))
    advs = {json.dumps(summarize(d).get("adv"), ensure_ascii=False, sort_keys=True) for d in det.values() if d}
    print("ADV variants:", len(advs))
    for a in advs:
        print(a)
