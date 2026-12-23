"""asa_settings_snapshot — ẢNH CHỤP CÓ NGÀY cài đặt Apple Search Ads của MỘT sản phẩm (CHỈ ĐỌC).

    python scripts/asa_settings_snapshot.py --product <MÃ>                    # ghi ảnh chụp hôm nay (múi giờ org)
    python scripts/asa_settings_snapshot.py --product <MÃ> --date 2026-11-07
    python scripts/asa_settings_snapshot.py --product <MÃ> --dry-run          # chỉ in tóm tắt, không ghi
    python scripts/asa_settings_snapshot.py --selftest                        # chuyển payload giả → dòng CSV (offline)

Ghi: products/<MÃ>/Raw Data/UA/Paid Ads/ASA/asa_settings_<MÃ>_<YYYY-MM-DD>.csv (asa_autopilot.paths.snapshot_path).
Chỉ ĐỌC (liệt kê camp → ad group → từ khoá targeting → negative cấp camp + cấp ad group → ad/CPP) qua client đọc của
scripts/asa_pull.py (`--api auto`: Ads Platform API v1 trước, v5 dự phòng tới 25/01/2027; `--api v1|v5`). Lọc camp theo
adamId của sản phẩm (registry `asa_adam_id`) — camp app khác không vào file.
Cột: level, campaign_id, adgroup_id, keyword_id, name, status, serving_status, bid, default_bid, cpa_goal,
daily_budget, search_match, currency, adam_id, countries, keyword, match_type, market, ctype, modified_at, deleted,
product_page_id, creative_type (dòng level=ad), targeting (JSON đối tượng của ad group).
Kèm: asa_product_pages_<MÃ>_<ngày>.csv — Custom Product Page Apple Ads thấy được cho app (v1 /product-pages/query).
Chìa API theo `asa_credentials` của sản phẩm (asa_pull._default_config_for). Không bao giờ in chìa/token."""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))
if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass

from asa_autopilot import facts as F  # noqa: E402
from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import paths  # noqa: E402

PAGE = 1000


# ----------------------------------------------------------------------------------------------- chuyển payload
def _money(v: Any) -> tuple[str, str]:
    if isinstance(v, dict):
        a = v.get("amount", v.get("value"))
        return ("" if a is None else str(a)), str(v.get("currency") or "")
    return ("" if v is None else str(v)), ""


def _attrs(item: dict) -> dict:
    """v5 trả phẳng; một số payload bọc trong 'attributes' — gộp lại."""
    a = item.get("attributes") if isinstance(item.get("attributes"), dict) else {}
    return {**a, **{k: v for k, v in item.items() if k != "attributes"}}


def _status(v: Any) -> str:
    return F._status(v) or ""


def _row(**kw: Any) -> dict:
    r = {c: "" for c in F.SNAPSHOT_COLUMNS}
    r.update({k: ("" if v is None else v) for k, v in kw.items()})
    return r


def campaign_adam(c: dict) -> str:
    c = _attrs(c)
    adam = c.get("adamId")
    if adam is None:
        po = c.get("promotedObject") or c.get("app") or {}
        if isinstance(po, dict):
            adam = po.get("adamId", po.get("id"))
    return F._sid(adam)


def _targeting_json(a: dict) -> str:
    tg = a.get("targetingDimensions") if a.get("targetingDimensions") is not None else a.get("targeting")
    if not isinstance(tg, dict) or not tg:
        return ""
    return json.dumps(tg, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def rows_from_payloads(campaigns: list[dict], adgroups: dict[str, list[dict]],
                       keywords: dict[tuple[str, str], list[dict]], negatives_campaign: dict[str, list[dict]],
                       negatives_adgroup: dict[tuple[str, str], list[dict]], *, adam_id: str,
                       taxonomy: list, ads: Optional[dict[tuple[str, str], list[dict]]] = None) -> list[dict]:
    """Payload GET (đã gom) → dòng snapshot. Camp có adamId khác sản phẩm bị loại kèm mọi con của nó."""
    rows: list[dict] = []
    for raw in campaigns:
        c = _attrs(raw)
        cid = F._sid(c.get("id"))
        if not cid or campaign_adam(c) != str(adam_id):
            continue
        name = str(c.get("name") or "")
        budget, cur = _money(c.get("dailyBudgetAmount"))
        countries = [str(x).upper() for x in (c.get("countriesOrRegions") or [])]
        market = F.market_from_name(name) or (countries[0] if len(countries) == 1 else "")
        ctype = F.ctype_of("", name, taxonomy).value
        rows.append(_row(level="campaign", campaign_id=cid, name=name, status=_status(c.get("status")),
                         serving_status=c.get("servingStatus") or c.get("displayStatus") or "",
                         daily_budget=budget, currency=cur, adam_id=campaign_adam(c), countries=";".join(countries),
                         market=market, ctype=ctype, modified_at=c.get("modificationTime") or "",
                         deleted=bool(c.get("deleted", False))))
        for nraw in negatives_campaign.get(cid, []):
            n = _attrs(nraw)
            rows.append(_row(level="negative", campaign_id=cid, keyword_id=F._sid(n.get("id")),
                             name=n.get("text") or "", keyword=n.get("text") or "",
                             match_type=str(n.get("matchType") or "").upper(), status=_status(n.get("status")),
                             currency=cur, market=market, ctype=ctype, modified_at=n.get("modificationTime") or "",
                             deleted=bool(n.get("deleted", False))))
        for araw in adgroups.get(cid, []):
            a = _attrs(araw)
            agid = F._sid(a.get("id"))
            if not agid:
                continue
            dbid, cur_a = _money(a.get("defaultBidAmount") or a.get("defaultBid"))
            cpa, _ = _money(a.get("cpaGoal"))
            rows.append(_row(level="adgroup", campaign_id=cid, adgroup_id=agid, name=a.get("name") or "",
                             status=_status(a.get("status")), serving_status=a.get("servingStatus") or "",
                             default_bid=dbid, cpa_goal=cpa, search_match=a.get("automatedKeywordsOptIn"),
                             currency=cur_a or cur, market=market, ctype=ctype,
                             modified_at=a.get("modificationTime") or "", deleted=bool(a.get("deleted", False)),
                             targeting=_targeting_json(a)))
            for draw in (ads or {}).get((cid, agid), []):
                d = _attrs(draw)
                rows.append(_row(level="ad", campaign_id=cid, adgroup_id=agid, keyword_id=F._sid(d.get("id")),
                                 name=d.get("name") or "", status=_status(d.get("status")),
                                 serving_status=d.get("servingStatus") or d.get("displayStatus") or "",
                                 product_page_id=d.get("productPageId") or "", creative_type=d.get("creativeType") or "",
                                 currency=cur, market=market, ctype=ctype,
                                 modified_at=d.get("modificationTime") or "", deleted=bool(d.get("deleted", False))))
            for kraw in keywords.get((cid, agid), []):
                k = _attrs(kraw)
                bid, cur_k = _money(k.get("bidAmount"))
                rows.append(_row(level="keyword", campaign_id=cid, adgroup_id=agid, keyword_id=F._sid(k.get("id")),
                                 name=k.get("text") or "", keyword=k.get("text") or "",
                                 match_type=str(k.get("matchType") or "").upper(), status=_status(k.get("status")),
                                 bid=bid, currency=cur_k or cur, market=market, ctype=ctype,
                                 modified_at=k.get("modificationTime") or "", deleted=bool(k.get("deleted", False))))
            for nraw in negatives_adgroup.get((cid, agid), []):
                n = _attrs(nraw)
                rows.append(_row(level="negative", campaign_id=cid, adgroup_id=agid, keyword_id=F._sid(n.get("id")),
                                 name=n.get("text") or "", keyword=n.get("text") or "",
                                 match_type=str(n.get("matchType") or "").upper(), status=_status(n.get("status")),
                                 currency=cur, market=market, ctype=ctype,
                                 modified_at=n.get("modificationTime") or "", deleted=bool(n.get("deleted", False))))
    return rows


def write_rows(path: Path, rows: list[dict]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".csv.tmp")
    with tmp.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=F.SNAPSHOT_COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    tmp.replace(path)
    return path


# ----------------------------------------------------------------------------------------------- đọc API (GET)
def _paged(get: Callable[[str, dict], Any], path: str) -> list[dict]:
    out: list[dict] = []
    offset = 0
    while True:
        payload = get(path, {"offset": offset, "limit": PAGE})
        data = payload.get("data") if isinstance(payload, dict) else None
        rows = [r for r in (data or []) if isinstance(r, dict)]
        out.extend(rows)
        total = ((payload.get("pagination") or {}).get("totalResults") if isinstance(payload, dict) else None)
        offset += len(rows)
        if not rows or (total is not None and offset >= int(total)) or (total is None and len(rows) < PAGE):
            break
    return out


def fetch(code: str, *, api: str = "auto") -> dict[str, Any]:
    """Đọc toàn bộ cài đặt của các camp thuộc adamId sản phẩm. CHỈ ĐỌC (GET / POST */query của v1)."""
    os.environ["PROJECT_CODE"] = code               # asa_pull chốt sản phẩm lúc import (strict scope)
    import registry
    import asa_pull                                 # import trễ: cần PROJECT_CODE đã đặt
    org = registry.project_field("asa_org_id", code)
    adam = registry.project_field("asa_adam_id", code)
    client = asa_pull.make_client(asa_pull.load_config(asa_pull._default_config_for(code)), api=api)

    def get(path: str, params: dict) -> Any:
        return client.request_json("GET", path, step=f"snapshot {path}", org_id=str(org), params=params)

    camps = [c for c in _paged(get, "/campaigns") if campaign_adam(c) == str(adam)]
    adgroups: dict[str, list[dict]] = {}
    keywords: dict[tuple[str, str], list[dict]] = {}
    neg_c: dict[str, list[dict]] = {}
    neg_a: dict[tuple[str, str], list[dict]] = {}
    ads: dict[tuple[str, str], list[dict]] = {}
    for c in camps:
        cid = F._sid(_attrs(c).get("id"))
        adgroups[cid] = _paged(get, f"/campaigns/{cid}/adgroups")
        neg_c[cid] = _paged(get, f"/campaigns/{cid}/negativekeywords")
        for a in adgroups[cid]:
            agid = F._sid(_attrs(a).get("id"))
            keywords[(cid, agid)] = _paged(get, f"/campaigns/{cid}/adgroups/{agid}/targetingkeywords")
            neg_a[(cid, agid)] = _paged(get, f"/campaigns/{cid}/adgroups/{agid}/negativekeywords")
            ads[(cid, agid)] = _paged(get, f"/campaigns/{cid}/adgroups/{agid}/ads")
    pages: list[dict] = []
    pages_note = ""
    if hasattr(client, "v1_query_all"):
        try:
            pages = client.v1_query_all("/product-pages/query",
                                        [{"field": "adamId", "operator": "EQUALS", "value": str(adam)}],
                                        org_id=str(org), step="snapshot product-pages")
        except Exception as e:  # noqa: BLE001 — thiếu danh sách CPP chỉ làm S7 bỏ qua (diag A13), không hỏng snapshot
            pages_note = f"không đọc được danh sách CPP: {type(e).__name__}: {str(e).splitlines()[0][:200]}"
    else:
        pages_note = "--api v5: không có danh sách CPP (chỉ v1 có /product-pages)"
    return {"campaigns": camps, "adgroups": adgroups, "keywords": keywords, "neg_c": neg_c, "neg_a": neg_a,
            "ads": ads, "pages": pages, "pages_note": pages_note, "org": str(org), "adam": str(adam),
            "api_calls": dict(getattr(client, "calls", {}) or {}), "fallbacks": list(getattr(client, "fallbacks", []))}


def page_rows(pages: list[dict], adam_id: str) -> list[dict]:
    out = []
    for p in pages:
        if F._sid(p.get("adamId")) != str(adam_id):
            continue
        out.append({"cpp_id": str(p.get("id") or ""), "name": p.get("name") or "", "state": p.get("state") or "",
                    "adam_id": str(adam_id)})
    return [r for r in out if r["cpp_id"]]


def write_pages(path: Path, rows: list[dict]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".csv.tmp")
    with tmp.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=F.PRODUCT_PAGE_COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    tmp.replace(path)
    return path


def _today(code: str) -> date:
    try:
        from asa_autopilot import config
        tz = config.load_control(code).get("org_timezone") or "UTC"
        from zoneinfo import ZoneInfo
        return datetime.now(timezone.utc).astimezone(ZoneInfo(tz)).date()
    except Exception:  # noqa: BLE001 — chưa có control file: ngày UTC
        return datetime.now(timezone.utc).date()


# ----------------------------------------------------------------------------------------------- selftest
def selftest() -> int:
    ok = total = 0

    def chk(label: str, cond: bool) -> None:
        nonlocal ok, total
        total += 1
        ok += bool(cond)
        print(f"  {'ok  ' if cond else 'FAIL'} {label}")

    tax = [["Brand", "brand"], ["Competitor", "compet"], ["Category", "categor"], ["Discovery", "disco"]]
    camps = [{"id": 11, "name": "M1_ZZ_Brand", "adamId": 900000001, "status": "ENABLED", "servingStatus": "RUNNING",
              "dailyBudgetAmount": {"amount": "12.5", "currency": "USD"}, "countriesOrRegions": ["M1"]},
             {"id": 12, "name": "M1_YY_Category", "adamId": 900000002, "status": "ENABLED",
              "dailyBudgetAmount": {"amount": "50", "currency": "USD"}, "countriesOrRegions": ["M1"]},
             {"id": 13, "name": "Odd name", "promotedObject": {"adamId": "900000001"}, "status": "PAUSED",
              "dailyBudgetAmount": {"amount": "5", "currency": "USD"}, "countriesOrRegions": ["M2"]}]
    ags = {"11": [{"id": 111, "name": "Exact", "status": "ENABLED", "defaultBidAmount": {"amount": "1.1"},
                   "cpaGoal": None, "automatedKeywordsOptIn": False}],
           "12": [{"id": 121, "name": "YY", "status": "ENABLED"}]}
    kws = {("11", "111"): [{"id": 1111, "text": "ZZApp", "matchType": "EXACT", "status": "ACTIVE",
                            "bidAmount": {"amount": "0.9", "currency": "USD"}}],
           ("12", "121"): [{"id": 1211, "text": "learn xx", "matchType": "EXACT", "status": "ACTIVE"}]}
    neg_c = {"11": [{"id": 9, "text": "free", "matchType": "EXACT", "status": "ACTIVE"}]}
    neg_a = {("11", "111"): [{"id": 10, "text": "pdf", "matchType": "EXACT", "status": "ACTIVE"}]}
    ags["11"][0]["targetingDimensions"] = {"appDownloaders": {"included": [], "excluded": []},
                                           "deviceClass": {"included": ["IPHONE"]}}
    ads = {("11", "111"): [{"id": 5551, "name": "cpp M1", "status": "ENABLED", "creativeType": "CUSTOM_PRODUCT_PAGE",
                            "productPageId": "pp-1"}],
           ("12", "121"): [{"id": 5552, "name": "lạ", "status": "ENABLED", "productPageId": "pp-x"}]}
    rows = rows_from_payloads(camps, ags, kws, neg_c, neg_a, adam_id="900000001", taxonomy=tax, ads=ads)
    lv = [r["level"] for r in rows]
    ad = [r for r in rows if r["level"] == "ad"]
    chk("A6: dòng ad mang CPP (productPageId + creativeType), chỉ ad của camp sản phẩm",
        len(ad) == 1 and ad[0]["product_page_id"] == "pp-1" and ad[0]["creative_type"] == "CUSTOM_PRODUCT_PAGE"
        and ad[0]["keyword_id"] == "5551")
    ag111 = next(r for r in rows if r["level"] == "adgroup" and r["adgroup_id"] == "111")
    chk("A6: ad group mang JSON đối tượng (targeting)", json.loads(ag111["targeting"])["deviceClass"]["included"]
        == ["IPHONE"])
    pr = page_rows([{"id": "pp-1", "name": "CPP M1", "state": "VISIBLE", "adamId": 900000001},
                    {"id": "pp-9", "name": "app khác", "state": "VISIBLE", "adamId": 900000002}], "900000001")
    chk("A6: danh sách CPP chỉ giữ CPP của app sản phẩm", [r["cpp_id"] for r in pr] == ["pp-1"])
    lv = [r["level"] for r in rows if r["level"] != "ad"]
    chk("loại camp app khác (12) và mọi con của nó", all(r["campaign_id"] != "12" for r in rows))
    chk("giữ camp nhận adamId qua promotedObject (13)", any(r["campaign_id"] == "13" for r in rows))
    chk("đủ cấp campaign/adgroup/keyword/negative", set(lv) == {"campaign", "adgroup", "keyword", "negative"})
    c11 = next(r for r in rows if r["level"] == "campaign" and r["campaign_id"] == "11")
    chk("ngân sách + tiền tệ + thị trường + loại camp", c11["daily_budget"] == "12.5" and c11["currency"] == "USD"
        and c11["market"] == "M1" and c11["ctype"] == "BRAND" and c11["countries"] == "M1")
    c13 = next(r for r in rows if r["level"] == "campaign" and r["campaign_id"] == "13")
    chk("thị trường suy từ countries khi tên không có tiền tố", c13["market"] == "M2" and c13["ctype"] == "UNKNOWN")
    k = next(r for r in rows if r["level"] == "keyword")
    chk("từ khoá: ACTIVE → ENABLED, bid, tiền tệ", k["status"] == "ENABLED" and k["bid"] == "0.9"
        and k["currency"] == "USD" and k["keyword_id"] == "1111")
    chk("negative cấp camp không có adgroup_id", any(r["level"] == "negative" and r["adgroup_id"] == ""
                                                     for r in rows))
    chk("đủ cột snapshot", all(list(r.keys()) == F.SNAPSHOT_COLUMNS for r in rows))
    print(f"{ok}/{total}")
    return 0 if ok == total else 1


def main(argv: Optional[list[str]] = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product")
    ap.add_argument("--date", help="ngày ảnh chụp YYYY-MM-DD (mặc định hôm nay theo múi giờ org)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--api", choices=("auto", "v1", "v5"), default="auto",
                    help="auto: Ads Platform API v1 trước, v5 dự phòng tới 25/01/2027 · v1 · v5 (từ chối từ 26/01/2027)")
    ap.add_argument("--out", help="ghi ảnh chụp vào đường dẫn này (so sánh/thử) thay cho Raw Data")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not a.product:
        print("Thiếu --product <MÃ>", file=sys.stderr)
        return 2
    code = a.product.strip().upper()
    day = date.fromisoformat(a.date) if a.date else _today(code)
    got = fetch(code, api=a.api)
    adam = got["adam"]
    rows = rows_from_payloads(got["campaigns"], got["adgroups"], got["keywords"], got["neg_c"], got["neg_a"],
                              adam_id=adam, taxonomy=F.taxonomy_for(code), ads=got["ads"])
    prow = page_rows(got["pages"], adam)
    by_level: dict[str, int] = {}
    for r in rows:
        by_level[r["level"]] = by_level.get(r["level"], 0) + 1
    out = Path(a.out) if a.out else paths.snapshot_path(code, day)
    pout = (out.with_name(out.name.replace(M.SNAPSHOT_PREFIX, M.PRODUCT_PAGES_PREFIX)) if a.out
            else paths.product_pages_path(code, day))
    api_note = f"API {a.api}: {got['api_calls']}" + (f"; đọc bằng v5 ở: {got['fallbacks']}" if got["fallbacks"] else "")
    if a.dry_run:
        print(f"[dry-run] {code} {day}: {by_level}, CPP {len(prow)} → sẽ ghi {out} + {pout.name} ({api_note})")
        return 0
    write_rows(out, rows)
    if prow or not got["pages_note"]:
        write_pages(pout, prow)
    print(f"{code} {day}: {by_level}, CPP {len(prow)} → {out}" + (f" + {pout.name}" if prow else "")
          + (f" [{got['pages_note']}]" if got["pages_note"] else "") + f" ({api_note})")
    return 0



if __name__ == "__main__":
    sys.exit(main())
