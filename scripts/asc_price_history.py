#!/usr/bin/env python3
"""Pull the App Store price-change log (subscriptions + one-time IAPs) per market.

WHY this exists: the app-store-connect MCP's asc_list_subscriptions only returns a
price SAMPLE (1 row per reference territory, or 10 alphabetical rows in verbose
mode), so it cannot answer "khi nào thị trường X đổi giá". Apple's
`/v1/subscriptions/{id}/prices` keeps every price entry with its `startDate`
(null = the price in force since the product was created), which IS the price
change log. Google Play exposes no equivalent (current snapshot only) — per
Leader MKT (14/08/2026) price changes are applied on both platforms in the same
wave, so iOS is used as the source of truth for CHANGE DATES.

Auth: same individual ASC key as scripts/asc_pull.py (read from .mcp.json).

Output (CSV, one row per price entry):
  Raw Data/Business Metrics/Price History/{mã dự án}_iosPriceHistory_{markets}_{stamp}.csv
    market,territory,product_kind,product_id,product_name,period,state,
    start_date,customer_price,currency,proceeds,preserved

CLI:
  python scripts/asc_price_history.py                       # core markets
  python scripts/asc_price_history.py --markets JP,ID
  python scripts/asc_price_history.py --changes-only        # bỏ dòng startDate rỗng
"""
from __future__ import annotations
import argparse, csv, json, sys, time, urllib.parse, urllib.request, urllib.error
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from registry import market_codes, project_field  # noqa: E402
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()
FP = file_prefix(PROJECT)

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://api.appstoreconnect.apple.com/v1"
OUT_DIR = raw_dir("Business Metrics", "Price History", code=PROJECT)

# ISO-3166 alpha2 -> alpha3 (Apple territory ids). Geography, not product data.
ISO3 = {
    "JP": "JPN", "VN": "VNM", "TW": "TWN", "ID": "IDN", "US": "USA",
    "HK": "HKG", "TH": "THA", "KR": "KOR", "MM": "MMR", "NP": "NPL",
    "SG": "SGP", "MY": "MYS", "PH": "PHL", "IN": "IND", "CN": "CHN",
    "GB": "GBR", "DE": "DEU", "FR": "FRA", "AU": "AUS", "CA": "CAN",
    "NL": "NLD", "CH": "CHE", "SE": "SWE",
}


# Chìa App Store Connect: dùng CHUNG bộ chọn nhà Apple + ký JWT của asc_pull.py (chọn đúng
# nhà theo `asc_account` của sản phẩm; chìa TEAM ký claim `iss`, chìa individual ký
# `sub:"user"`). Bản chép riêng trước đây luôn ký kiểu individual → nhà dùng chìa team
# (vd apple-4) nhận 401 NOT_AUTHORIZED, đọc như sai quyền chứ không như sai loại chìa.
from asc_pull import load_asc_cfg, make_token  # noqa: E402


class Client:
    def __init__(self, token: str):
        self.token = token

    def get_json(self, url: str, tries: int = 5) -> dict:
        st, body = 0, b""
        for i in range(tries):
            req = urllib.request.Request(url, headers={"Authorization": f"Bearer {self.token}"})
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    st, body = r.status, r.read()
            except urllib.error.HTTPError as e:
                st, body = e.code, e.read()
            try:
                j = json.loads(body)
            except Exception:
                j = {}
            if isinstance(j, dict) and "data" in j:
                return j
            sys.stderr.write(f"[retry {i+1}/{tries}] {st} {body[:160]!r}\n")
            time.sleep(5)
        raise SystemExit(f"ASC API fail after {tries}: status={st} body={body[:300]!r}")

    def get_all(self, url: str) -> tuple[list[dict], list[dict]]:
        data: list[dict] = []
        included: list[dict] = []
        seen: set[str] = set()
        while url:
            if url in seen:
                break
            seen.add(url)
            j = self.get_json(url)
            data.extend(j.get("data", []))
            included.extend(j.get("included", []))
            url = j.get("links", {}).get("next") or ""
        return data, included


def subscriptions(cl: Client, app_id: str) -> list[dict]:
    groups, _ = cl.get_all(f"{BASE}/apps/{app_id}/subscriptionGroups?limit=200")
    out = []
    for g in groups:
        subs, _ = cl.get_all(
            f"{BASE}/subscriptionGroups/{g['id']}/subscriptions?limit=200"
            "&fields[subscriptions]=name,productId,state,subscriptionPeriod"
        )
        for s in subs:
            a = s.get("attributes", {})
            out.append({
                "id": s["id"], "product_id": a.get("productId", ""),
                "name": a.get("name", ""), "state": a.get("state", ""),
                "period": a.get("subscriptionPeriod", ""),
            })
    return out


def sub_prices(cl: Client, sub_id: str, territories: list[str]) -> list[dict]:
    q = urllib.parse.urlencode({
        "filter[territory]": ",".join(territories),
        "include": "subscriptionPricePoint,territory",
        "limit": "200",
    })
    data, included = cl.get_all(f"{BASE}/subscriptions/{sub_id}/prices?{q}")
    pp = {i["id"]: i.get("attributes", {}) for i in included if i["type"] == "subscriptionPricePoints"}
    rows = []
    for d in data:
        a = d.get("attributes", {})
        rel = d.get("relationships", {})
        terr = (rel.get("territory", {}).get("data") or {}).get("id", "")
        ppid = (rel.get("subscriptionPricePoint", {}).get("data") or {}).get("id", "")
        p = pp.get(ppid, {})
        rows.append({
            "territory": terr, "start_date": a.get("startDate") or "",
            "preserved": a.get("preserved", ""),
            "customer_price": p.get("customerPrice", ""), "proceeds": p.get("proceeds", ""),
        })
    return rows


def iaps(cl: Client, app_id: str) -> list[dict]:
    data, _ = cl.get_all(
        f"{BASE}/apps/{app_id}/inAppPurchasesV2?limit=200"
        "&fields[inAppPurchases]=name,productId,state,inAppPurchaseType"
    )
    return [{
        "id": d["id"], "product_id": d.get("attributes", {}).get("productId", ""),
        "name": d.get("attributes", {}).get("name", ""),
        "state": d.get("attributes", {}).get("state", ""),
        "period": d.get("attributes", {}).get("inAppPurchaseType", ""),
    } for d in data]


def iap_prices(cl: Client, iap_id: str, territories: list[str]) -> list[dict]:
    """One-time IAP price schedule: manualPrices carry startDate, automaticPrices don't."""
    rows: list[dict] = []
    for rel in ("manualPrices", "automaticPrices"):
        q = urllib.parse.urlencode({
            "filter[territory]": ",".join(territories),
            "include": "inAppPurchasePricePoint,territory",
            "limit": "200",
        })
        url = f"{BASE}/inAppPurchasePriceSchedules/{iap_id}/{rel}?{q}"
        try:
            data, included = cl.get_all(url)
        except SystemExit:
            continue
        pp = {i["id"]: i.get("attributes", {}) for i in included if i["type"] == "inAppPurchasePricePoints"}
        for d in data:
            a = d.get("attributes", {})
            r = d.get("relationships", {})
            terr = (r.get("territory", {}).get("data") or {}).get("id", "")
            ppid = (r.get("inAppPurchasePricePoint", {}).get("data") or {}).get("id", "")
            p = pp.get(ppid, {})
            rows.append({
                "territory": terr, "start_date": a.get("startDate") or "",
                "preserved": f"{rel}",
                "customer_price": p.get("customerPrice", ""), "proceeds": p.get("proceeds", ""),
            })
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--markets", default=",".join(market_codes()))
    ap.add_argument("--changes-only", action="store_true")
    ap.add_argument("--skip-iap", action="store_true")
    args = ap.parse_args()

    codes = [m.strip().upper() for m in args.markets.split(",") if m.strip()]
    missing = [c for c in codes if c not in ISO3]
    if missing:
        raise SystemExit(f"Chưa khai ISO3 cho thị trường: {missing} — bổ sung vào ISO3 trong script.")
    terr_of = {ISO3[c]: c for c in codes}
    territories = list(terr_of)

    app_id = project_field("asc_app_id")
    key_id, p8, issuer_id = load_asc_cfg()
    cl = Client(make_token(key_id, p8, issuer_id))

    rows: list[dict] = []
    subs = subscriptions(cl, app_id)
    sys.stderr.write(f"[subs] {len(subs)} sản phẩm subscription\n")
    for i, s in enumerate(subs, 1):
        for p in sub_prices(cl, s["id"], territories):
            if p["territory"] not in terr_of:
                continue
            rows.append({
                "market": terr_of[p["territory"]], "territory": p["territory"],
                "product_kind": "subscription", "product_id": s["product_id"],
                "product_name": s["name"], "period": s["period"], "state": s["state"],
                "start_date": p["start_date"], "customer_price": p["customer_price"],
                "currency": "", "proceeds": p["proceeds"], "preserved": p["preserved"],
            })
        if i % 10 == 0:
            sys.stderr.write(f"[subs] {i}/{len(subs)}\n")

    if not args.skip_iap:
        one = iaps(cl, app_id)
        sys.stderr.write(f"[iap] {len(one)} sản phẩm một-lần\n")
        for s in one:
            for p in iap_prices(cl, s["id"], territories):
                if p["territory"] not in terr_of:
                    continue
                rows.append({
                    "market": terr_of[p["territory"]], "territory": p["territory"],
                    "product_kind": "one_time", "product_id": s["product_id"],
                    "product_name": s["name"], "period": s["period"], "state": s["state"],
                    "start_date": p["start_date"], "customer_price": p["customer_price"],
                    "currency": "", "proceeds": p["proceeds"], "preserved": p["preserved"],
                })

    if args.changes_only:
        rows = [r for r in rows if r["start_date"]]

    rows.sort(key=lambda r: (r["market"], r["product_id"], r["start_date"]))
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    stamp = date.today().strftime("%Y%m%d")
    out = OUT_DIR / f"{FP}iosPriceHistory_{'-'.join(codes)}_{stamp}.csv"
    with out.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=[
            "market", "territory", "product_kind", "product_id", "product_name",
            "period", "state", "start_date", "customer_price", "currency", "proceeds", "preserved",
        ])
        w.writeheader()
        w.writerows(rows)

    changed = [r for r in rows if r["start_date"]]
    print(f"OK {out}  ({len(rows)} dòng giá, {len(changed)} dòng có ngày hiệu lực)")
    by_market: dict[str, dict[str, int]] = {}
    for r in changed:
        by_market.setdefault(r["market"], {}).setdefault(r["start_date"], 0)
        by_market[r["market"]][r["start_date"]] += 1
    for m in sorted(by_market):
        pairs = ", ".join(f"{d} ({n})" for d, n in sorted(by_market[m].items()))
        print(f"  {m}: {pairs}")


if __name__ == "__main__":
    main()
