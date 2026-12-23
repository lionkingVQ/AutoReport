#!/usr/bin/env python3
"""Soi xem campaign Apple Search Ads đã CHẶN (negative) hết brand của app anh em cùng nhà chưa.

Vì sao cần: nhiều app trong cùng một tài khoản ASA cùng đấu giá trên App Store. Nếu campaign
của app A không chặn từ khoá brand của app B (cùng chủ sở hữu) thì A trả tiền cho lượt tìm
vốn đã thuộc về B — tiền đi ra ngoài mà lượt tải vẫn ở trong nhà, CPI của A bị thổi lên và
báo cáo kênh của B bị ăn bớt.

Đọc (KHÔNG kéo mạng):
  - asa_pf_negatives_<apps>.csv   negative keyword hai cấp campaign + ad group
  - asa_pf_bids_<apps>.csv        keyword đang nhắm + cờ Search Match (campaign ENABLED)
  - asa_pf_searchterms_<apps>_<kỳ>.csv  lượt tìm thực tế (bằng chứng rò rỉ)

Ghi: Portfolio/Audited/asa-brand-negatives/

CLI:
  python scripts/asa_brand_negative_audit.py --apps MJ,TJ,MA,HJ
  python scripts/asa_brand_negative_audit.py --apps MJ,TJ,MA,HJ --searchterms-window 2026-04-01_2026-08-16
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "Portfolio" / "Raw Data" / "UA" / "Paid Ads" / "ASA Portfolio"
OUT = ROOT / "Portfolio" / "Audited" / "asa-brand-negatives"

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

def load_brands() -> tuple[dict[str, str], dict[str, list[str]]]:
    """Trả (mã app → tên nhóm thương hiệu, tên nhóm thương hiệu → danh sách token)."""
    cfg = json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8-sig"))
    app_brand: dict[str, str] = {}
    brand_tokens: dict[str, list[str]] = {}
    for code, entry in (cfg.get("projects") or {}).items():
        tokens = [t.lower().strip() for t in (entry.get("brand_tokens") or []) if t.strip()]
        if not tokens:
            continue
        brand = tokens[0]
        app_brand[code] = brand
        bucket = brand_tokens.setdefault(brand, [])
        for t in tokens:
            if t not in bucket:
                bucket.append(t)
        # Biến thể người dùng thật sự gõ (có dấu cách) khai trong registry, không gõ cứng ở đây.
        for alias in (entry.get("brand_search_aliases") or []):
            a = alias.lower().strip()
            if a and a not in bucket:
                bucket.append(a)
    return app_brand, brand_tokens


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        raise SystemExit(f"Thiếu file: {path}")
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def norm(text: str) -> str:
    return " ".join(text.lower().split())


def broad_tokens(negatives: list[dict[str, str]]) -> set[str]:
    """Tập token được chặn TRIỆT ĐỂ: negative BROAD viết đúng bằng chính token đó.

    Apple khớp negative theo TỪ, không theo chuỗi con. Negative BROAD "todai" KHÔNG chặn
    "todaii japanese" — hai từ khác nhau. Negative BROAD trên cụm dài hơn (vd "<brand>
    easy japanese") chỉ chặn lượt tìm chứa ĐỦ các từ đó; EXACT chỉ chặn đúng chuỗi gõ vào.
    Vì vậy một brand chỉ coi là chặn hết khi MỌI cách viết của nó đều có negative BROAD riêng.
    """
    return {norm(n["keyword"]) for n in negatives if (n["matchType"] or "").upper() == "BROAD"}


def partial_block(text: str, tokens: list[str]) -> bool:
    t = norm(text)
    return any(tok in t for tok in tokens)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apps", required=True, help="Mã app đã kéo chung một file, vd MJ,TJ,MA,HJ")
    ap.add_argument("--searchterms-window", default="", help="Hậu tố kỳ của file search term, vd 2026-04-01_2026-08-16")
    ap.add_argument("--label", default="", help="Hậu tố nhãn của bộ file raw (vd pop, yoy)")
    ap.add_argument("--active-only", action="store_true",
                    help="Chỉ xét campaign đang bật (ENABLED) + keyword đang chạy — bỏ hẳn campaign đã tắt")
    args = ap.parse_args(argv)

    codes = [c.strip().upper() for c in args.apps.split(",") if c.strip()]
    codes_token = "_".join(codes)
    suffix = f"_{args.label}" if args.label else ""
    out_tag = "_active" if args.active_only else ""

    app_brand, brand_tokens = load_brands()
    unknown = [c for c in codes if c not in app_brand]
    if unknown:
        raise SystemExit(f"Chưa khai brand_tokens trong config/projects.json cho: {', '.join(unknown)}")

    negatives = read_csv(RAW / f"asa_pf_negatives_{codes_token}{suffix}.csv")
    bids = read_csv(RAW / f"asa_pf_bids_{codes_token}{suffix}.csv")
    if args.active_only:
        negatives = [r for r in negatives if r["campaignStatus"] == "ENABLED"]
        active_ids = {r["campaignId"] for r in negatives}
        bids = [r for r in bids if r["campaignId"] in active_ids
                and (r.get("adGroupStatus") or "").upper() == "ENABLED"]
    searchterms: list[dict[str, str]] = []
    if args.searchterms_window:
        st_path = RAW / f"asa_pf_searchterms_{codes_token}_{args.searchterms_window}{suffix}.csv"
        if st_path.is_file():
            searchterms = read_csv(st_path)
            if args.active_only:
                searchterms = [r for r in searchterms if r["campaignId"] in active_ids]

    # ---- gom negative theo campaign
    camp_meta: dict[str, dict[str, str]] = {}
    camp_neg: dict[str, list[dict[str, str]]] = defaultdict(list)
    ag_neg: dict[str, dict[str, list[dict[str, str]]]] = defaultdict(lambda: defaultdict(list))
    ag_status: dict[str, dict[str, str]] = defaultdict(dict)
    for r in negatives:
        cid = r["campaignId"]
        camp_meta.setdefault(cid, {
            "app_code": r["app_code"], "market": r["market"],
            "campaignName": r["campaignName"], "campaignStatus": r["campaignStatus"],
        })
        if r["level"] == "campaign":
            if r["keyword"].strip():
                camp_neg[cid].append(r)
        else:
            agid = r["adGroupId"]
            ag_status[cid][agid] = r["adGroupStatus"]
            if r["keyword"].strip():
                ag_neg[cid][agid].append(r)

    # ---- cờ rủi ro từ file bid: Search Match bật / có keyword BROAD => campaign CÓ THỂ hứng
    # lượt tìm ngoài danh sách keyword, tức là rò rỉ sang brand khác là chuyện xảy ra được.
    risk: dict[str, dict[str, Any]] = defaultdict(lambda: {"search_match": False, "broad": False, "enabled": False})
    for r in bids:
        cid = r["campaignId"]
        risk[cid]["enabled"] = True
        if str(r.get("automatedKeywordsOptIn", "")).strip().lower() in ("true", "1"):
            risk[cid]["search_match"] = True
        if (r.get("matchType") or "").upper() == "BROAD" and (r.get("keywordStatus") or "").upper() == "ACTIVE":
            risk[cid]["broad"] = True

    # ---- ma trận campaign x brand khác
    rows: list[dict[str, Any]] = []
    for cid, meta in camp_meta.items():
        own = app_brand[meta["app_code"]]
        enabled_ags = [a for a, s in ag_status[cid].items() if s.upper() == "ENABLED"] or list(ag_status[cid])
        for brand, tokens in sorted(brand_tokens.items()):
            if brand == own:
                continue
            tokset = set(tokens)
            camp_broad = broad_tokens(camp_neg[cid])
            # Token nào cũng phải được chặn ở CẢ ad group đang bật (negative cấp campaign
            # phủ sẵn mọi ad group nên cộng vào từng ad group trước khi xét).
            covered_by_ag = {
                a: (camp_broad | broad_tokens(ag_neg[cid][a])) & tokset for a in enabled_ags
            }
            camp_covered = camp_broad & tokset
            if camp_covered == tokset:
                verdict, scope, missing = "BLOCKED", "campaign", []
            elif enabled_ags and all(v == tokset for v in covered_by_ag.values()):
                verdict, scope, missing = "BLOCKED", "all_adgroups", []
            else:
                if enabled_ags:
                    weakest = min(covered_by_ag.values(), key=len)
                else:
                    weakest = camp_covered
                missing = sorted(tokset - weakest)
                part = camp_covered or any(covered_by_ag.values())
                exact_only = any(partial_block(n["keyword"], tokens) for n in camp_neg[cid]) or any(
                    partial_block(n["keyword"], tokens) for a in enabled_ags for n in ag_neg[cid][a]
                )
                if part:
                    verdict = "PARTIAL"
                    scope = "thieu BROAD: " + ", ".join(missing)
                elif exact_only:
                    verdict, scope = "PARTIAL", "chi EXACT / cum dai"
                else:
                    verdict, scope = "MISSING", ""
            rows.append({
                "app_code": meta["app_code"], "market": meta["market"],
                "campaignId": cid, "campaignName": meta["campaignName"],
                "campaignStatus": meta["campaignStatus"],
                "other_brand": brand, "verdict": verdict, "scope": scope,
                "missing_broad": "|".join(missing),
                "campaign_negatives": len(camp_neg[cid]),
                "adgroups_enabled": len(enabled_ags),
                "search_match_on": risk[cid]["search_match"],
                "has_broad_keyword": risk[cid]["broad"],
                "in_bid_file": risk[cid]["enabled"],
            })

    OUT.mkdir(parents=True, exist_ok=True)
    matrix_path = OUT / f"coverage_matrix_{codes_token}{suffix}{out_tag}.csv"
    with matrix_path.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    # ---- danh sách việc: negative BROAD còn thiếu, chỉ cho campaign ĐANG BẬT
    actions = [
        {
            "app_code": r["app_code"], "market": r["market"], "campaignId": r["campaignId"],
            "campaignName": r["campaignName"], "other_brand": r["other_brand"],
            "them_negative_BROAD": r["missing_broad"].replace("|", ", "),
            "search_match_on": r["search_match_on"], "has_broad_keyword": r["has_broad_keyword"],
        }
        for r in rows
        if r["campaignStatus"] == "ENABLED" and r["verdict"] != "BLOCKED"
    ]
    for a in actions:
        if not a["them_negative_BROAD"]:
            a["them_negative_BROAD"] = ", ".join(brand_tokens[a["other_brand"]])
    act_path = OUT / f"actions_add_negatives_{codes_token}{suffix}{out_tag}.csv"
    with act_path.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(actions[0].keys()) if actions else
                           ["app_code", "market", "campaignId", "campaignName", "other_brand",
                            "them_negative_BROAD", "search_match_on", "has_broad_keyword"])
        w.writeheader()
        w.writerows(actions)

    # ---- campaign đang NHẮM thẳng brand nhà khác
    targeting: list[dict[str, Any]] = []
    for r in bids:
        own = app_brand.get(r["app_code"], "")
        kw = norm(r.get("keyword") or "")
        if not kw:
            continue
        if args.active_only and (r.get("keywordStatus") or "").upper() != "ACTIVE":
            continue
        for brand, tokens in brand_tokens.items():
            if brand == own:
                continue
            if any(tok in kw for tok in tokens):
                targeting.append({
                    "app_code": r["app_code"], "market": r["market"],
                    "campaignName": r["campaignName"], "adGroupName": r["adGroupName"],
                    "keyword": r["keyword"], "matchType": r["matchType"],
                    "keywordStatus": r["keywordStatus"], "keywordBid": r["keywordBid"],
                    "other_brand": brand,
                })
    tgt_path = OUT / f"targeting_other_brand_{codes_token}{suffix}{out_tag}.csv"
    with tgt_path.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["app_code", "market", "campaignName", "adGroupName",
                                           "keyword", "matchType", "keywordStatus", "keywordBid", "other_brand"])
        w.writeheader()
        w.writerows(targeting)

    # ---- rò rỉ thực tế: lượt tìm chứa brand nhà khác mà vẫn tính tiền
    leak: dict[tuple, dict[str, Any]] = {}
    for r in searchterms:
        own = app_brand.get(r["app_code"], "")
        st = norm(r.get("searchTermText") or "")
        if not st:
            continue
        for brand, tokens in brand_tokens.items():
            if brand == own:
                continue
            if not any(tok in st for tok in tokens):
                continue
            key = (r["app_code"], r["market"], r["campaignName"], st, brand)
            agg = leak.setdefault(key, {
                "app_code": r["app_code"], "market": r["market"], "campaignName": r["campaignName"],
                "searchTerm": r.get("searchTermText"), "other_brand": brand,
                "impressions": 0, "taps": 0, "spend": 0.0, "installs": 0,
            })
            for src, dst in (("impressions", "impressions"), ("taps", "taps"), ("totalInstalls", "installs")):
                try:
                    agg[dst] += int(float(r.get(src) or 0))
                except ValueError:
                    pass
            try:
                agg["spend"] += float(r.get("localSpend") or 0)
            except ValueError:
                pass
    leak_rows = sorted(leak.values(), key=lambda x: -x["spend"])
    leak_path = OUT / f"leakage_searchterms_{codes_token}{suffix}{out_tag}.csv"
    with leak_path.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["app_code", "market", "campaignName", "searchTerm",
                                           "other_brand", "impressions", "taps", "installs", "spend"])
        w.writeheader()
        for row in leak_rows:
            row["spend"] = round(row["spend"], 2)
            w.writerow(row)

    print(f"-> {matrix_path.relative_to(ROOT)}: {len(rows)} dong")
    print(f"-> {act_path.relative_to(ROOT)}: {len(actions)} dong")
    print(f"-> {tgt_path.relative_to(ROOT)}: {len(targeting)} dong")
    print(f"-> {leak_path.relative_to(ROOT)}: {len(leak_rows)} dong")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
