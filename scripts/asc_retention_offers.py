#!/usr/bin/env python3
"""Đọc / tạo Retention Offer iOS (App Store Connect) cho các gói subscription cùng chu kỳ.

Vì sao có file này: Retention Offer là offer Apple tự hiện khi người dùng huỷ gói
(không đi qua màn Premium của app). Công cụ MCP asc-mcp KHÔNG có lệnh nào cho nó,
nhưng REST API có (`/v1/retentionOffers`) và khoá của sản phẩm gọi được.
Quy tắc đặt tên mã + cách làm: knowledge-base/methodology/store-pricing-operations.md §7.

Dùng:
  python scripts/asc_retention_offers.py --product AA list
  python scripts/asc_retention_offers.py --product AA create --period yearly            # chạy thử, KHÔNG ghi
  python scripts/asc_retention_offers.py --product AA create --period yearly --apply    # ghi thật
  python scripts/asc_retention_offers.py --product AA create --period monthly --mode pay_up_front \
      --offer-id artasy_sub_retention_1m_30off --price-from artasy_sub_monthly --apply

Mặc định: FREE_TRIAL 1 tháng, mã `<tiền tố>_<chu kỳ>_retention_1m_free` (đúng ví dụ ở quy tắc
đặt tên), điều kiện đã trả ≥1 tháng và chờ ≥3 tháng giữa hai lần nhận. Gói nào đã có offer cùng
mã thì bỏ qua (chạy lại không tạo trùng). Mỗi lần --apply ghi nhật ký vào
products/<MÃ>/Finalized/pricing/_logs/.

  python scripts/asc_retention_offers.py --product AA message --period yearly \
      --name "1Y retention offer" --copy-from "1M retention offer" --apply   # message + gắn gói

Việc script KHÔNG làm được: gắn offer vào retention message — API chưa mở bước đó, phải bấm
ở mục "Subscriptions & Offers" của message trên web (xem §7 của file quy tắc).
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

# strict_product_scope: chốt mã sản phẩm TRƯỚC khi nạp registry/product
_argv = sys.argv
for _i, _a in enumerate(_argv):
    if _a == "--product" and _i + 1 < len(_argv):
        os.environ["PROJECT_CODE"] = _argv[_i + 1]
    elif _a.startswith("--product="):
        os.environ["PROJECT_CODE"] = _a.split("=", 1)[1]

sys.path.insert(0, str(ROOT / "scripts"))
import asc_pull  # noqa: E402  (tái dùng cách ký token + chọn nhà Apple theo sản phẩm)
import registry  # noqa: E402

API = "https://api.appstoreconnect.apple.com"
PERIODS = {"weekly": "ONE_WEEK", "monthly": "ONE_MONTH", "yearly": "ONE_YEAR"}
MODES = {"free": "FREE_TRIAL", "pay_up_front": "PAY_UP_FRONT", "pay_as_you_go": "PAY_AS_YOU_GO"}


class Api:
    def __init__(self) -> None:
        self.key_id, self.p8, self.issuer = asc_pull.load_asc_cfg()
        self.token = ""
        self.refresh()

    def refresh(self) -> None:
        self.token = asc_pull.make_token(self.key_id, self.p8, self.issuer)

    def call(self, method: str, path: str, body: dict | None = None) -> tuple[int, dict]:
        # Apple đôi lúc trả 401 chập chờn dù token hợp lệ → ký lại và thử tối đa 6 lần
        st, out = 0, {}
        for _ in range(8):
            req = urllib.request.Request(
                API + path, method=method,
                data=json.dumps(body).encode() if body is not None else None,
                headers={"Authorization": f"Bearer {self.token}", "Content-Type": "application/json"})
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    raw = r.read().decode("utf-8")
                    st, out = r.status, (json.loads(raw) if raw else {})
            except urllib.error.HTTPError as e:
                raw = e.read().decode("utf-8", "replace")
                try:
                    out = json.loads(raw)
                except Exception:
                    out = {"raw": raw[:500]}
                st = e.code
            if st == 429:  # chạm hạn mức của Apple → lùi dần rồi thử lại
                time.sleep(8 * (_ + 1))
                continue
            if st != 401:
                return st, out
            time.sleep(2)
            self.refresh()
        return st, out


def b64(o: dict) -> str:
    return base64.urlsafe_b64encode(json.dumps(o, separators=(",", ":")).encode()).decode().rstrip("=")


def unb64(s: str) -> dict:
    return json.loads(base64.urlsafe_b64decode(s + "=" * (-len(s) % 4)))


def list_subs(api: Api, app_id: str) -> list[dict]:
    st, g = api.call("GET", f"/v1/apps/{app_id}/subscriptionGroups?limit=50")
    if st != 200:
        raise SystemExit(f"Không đọc được nhóm gói: {st} {g}")
    subs: list[dict] = []
    for grp in g["data"]:
        st, s = api.call("GET", f"/v1/subscriptionGroups/{grp['id']}/subscriptions?limit=200")
        if st != 200:
            raise SystemExit(f"Không đọc được gói: {st} {s}")
        for x in s["data"]:
            a = x["attributes"]
            subs.append({"id": x["id"], "productId": a["productId"], "period": a["subscriptionPeriod"],
                         "state": a["state"]})
    return subs


def offers_of(api: Api, sub_id: str) -> list[dict]:
    st, r = api.call("GET", f"/v1/subscriptions/{sub_id}/retentionOffers")
    if st != 200:
        raise SystemExit(f"Không đọc được retention offer của gói {sub_id}: {st} {r}")
    return [{"id": o["id"], **o["attributes"]} for o in r["data"]]


def offer_prices(api: Api, offer_id: str) -> dict[str, str]:
    st, r = api.call("GET", f"/v1/retentionOffers/{offer_id}/prices?limit=200")
    if st != 200:
        raise SystemExit(f"Không đọc được giá offer: {st} {r}")
    return {d["relationships"]["territory"]["data"]["id"]:
            unb64(d["relationships"]["subscriptionPricePoint"]["data"]["id"])["p"] for d in r["data"]}


def all_territories(api: Api) -> list[str]:
    st, r = api.call("GET", "/v1/territories?limit=200")
    if st != 200:
        raise SystemExit(f"Không đọc được danh sách nước: {st} {r}")
    return [t["id"] for t in r["data"]]


def _paged(api: Api, path: str) -> tuple[list[dict], list[dict]]:
    data, inc, url = [], [], path
    while url:
        st, r = api.call("GET", url)
        if st != 200:
            raise SystemExit(f"Đọc lỗi {st} {r}")
        data += r["data"]
        inc += r.get("included", [])
        nxt = r.get("links", {}).get("next", "")
        url = nxt.replace(API, "") if nxt else ""
    return data, inc


def current_prices(api: Api, sub_id: str) -> dict[str, float]:
    """Giá niêm yết HIỆN HÀNH theo nước (bản ghi mới nhất có startDate <= hôm nay, hoặc bản gốc startDate rỗng)."""
    data, inc = _paged(api, f"/v1/subscriptions/{sub_id}/prices?limit=200&include=subscriptionPricePoint,territory")
    pts = {i["id"]: float(i["attributes"]["customerPrice"]) for i in inc if i["type"] == "subscriptionPricePoints"}
    best: dict[str, tuple[str, float]] = {}
    today = date.today().isoformat()
    for d in data:
        sd = d["attributes"].get("startDate") or "0000-00-00"
        if sd > today:
            continue
        rel = d.get("relationships", {})
        if not (rel.get("territory", {}).get("data") and rel.get("subscriptionPricePoint", {}).get("data")):
            continue  # bản ghi giá thiếu nước/bậc (vd bản đã hết hiệu lực) → bỏ
        t = rel["territory"]["data"]["id"]
        pid = rel["subscriptionPricePoint"]["data"]["id"]
        if pid in pts and (t not in best or sd >= best[t][0]):
            best[t] = (sd, pts[pid])
    return {t: v[1] for t, v in best.items()}


def tier_table(api: Api, sub_id: str, terrs: list[str]) -> dict[str, list[tuple[float, str]]]:
    """Mọi bậc giá của từng nước: [(giá, mã bậc)]. Mã bậc dùng chung giữa các gói nên đọc một lần từ một gói."""
    from concurrent.futures import ThreadPoolExecutor

    def one(t: str):
        data, _ = _paged(api, f"/v1/subscriptions/{sub_id}/pricePoints?filter[territory]={t}&limit=200")
        return t, sorted((float(d["attributes"]["customerPrice"]), unb64(d["id"])["p"]) for d in data)
    import tempfile
    cache = Path(tempfile.gettempdir()) / f"asc_tiers_{sub_id}_{date.today().isoformat()}.json"
    if cache.exists():
        return {t: [(a, b) for a, b in v] for t, v in json.loads(cache.read_text(encoding="utf-8")).items()}
    with ThreadPoolExecutor(3) as ex:
        res = dict(ex.map(one, terrs))
    cache.write_text(json.dumps(res), encoding="utf-8")
    return res


def discounted_prices(cur: dict[str, float], tiers: dict[str, list[tuple[float, str]]], pct: int):
    """Mỗi nước: bậc giá gần nhất với giá hiện hành × (1 − pct%). Trả (nước → mã bậc, nhật ký lệch)."""
    out, dev = {}, []
    for t, price in sorted(cur.items()):
        if t not in tiers or not tiers[t]:
            continue
        target = price * (1 - pct / 100)
        val, pp = min(tiers[t], key=lambda x: abs(x[0] - target))
        out[t] = pp
        dev.append({"territory": t, "current": price, "target": round(target, 2), "chosen": val,
                    "ratio": round(val / price, 4) if price else None})
    return out, dev


def build_body(sub_id: str, a: dict, prices: dict[str, str | None]) -> dict:
    """prices: nước → mã bậc giá (offer trả tiền) hoặc None (offer FREE_TRIAL chỉ cần khai nước)."""
    rel, inc = [], []
    for i, (terr, pp) in enumerate(prices.items()):
        lid = f"${{p{i}}}"
        rel.append({"type": "retentionOfferPrices", "id": lid})
        r = {"territory": {"data": {"type": "territories", "id": terr}}}
        if pp is not None:
            r["subscriptionPricePoint"] = {"data": {"type": "subscriptionPricePoints",
                                                    "id": b64({"s": sub_id, "t": terr, "p": pp})}}
        inc.append({"type": "retentionOfferPrices", "id": lid, "relationships": r})
    body = {"data": {"type": "retentionOffers", "attributes": a, "relationships": {
        "subscription": {"data": {"type": "subscriptions", "id": sub_id}},
        "prices": {"data": rel}}}}
    if inc:
        body["included"] = inc
    return body


def cmd_list(api: Api, app_id: str, args) -> None:
    for s in list_subs(api, app_id):
        if args.period != "all" and s["period"] != PERIODS[args.period]:
            continue
        offs = offers_of(api, s["id"])
        txt = "; ".join(f"{o['offerId']} [{o['offerMode']} {o['periodCount']}×{o['duration']}]" for o in offs) or "—"
        print(f"{s['productId']:<34} {s['period']:<10} {txt}")


def cmd_create(api: Api, app_id: str, args) -> None:
    mode = MODES[args.mode]
    subs = [s for s in list_subs(api, app_id) if s["period"] == PERIODS[args.period]]
    if not subs:
        raise SystemExit(f"Không có gói chu kỳ {args.period}.")
    prefix = args.prefix or next((s["productId"] for s in subs if s["productId"].count("_") == 2
                                  and s["productId"].endswith(args.period)), None)
    if not prefix:
        raise SystemExit("Không suy ra được mã gốc cho offer-id; truyền --offer-id.")
    offer_id = args.offer_id or f"{prefix}_retention_{args.periods}{'m' if args.duration == 'ONE_MONTH' else 'y'}_{args.mode if mode == 'FREE_TRIAL' else 'offer'}"
    ref = args.reference_name or "1M retention offer"
    prices: dict[str, str | None] = {}
    if mode == "FREE_TRIAL":
        terrs = args.territories.split(",") if args.territories else all_territories(api)
        prices = {t: None for t in terrs}
    elif args.discount_pct:
        pass  # giá tính theo từng gói ở vòng lặp bên dưới
    else:
        if not args.price_from:
            raise SystemExit("Offer có trả tiền cần --price-from <productId gói mẫu đã có offer cùng mã>.")
        src = next((s for s in list_subs(api, app_id) if s["productId"] == args.price_from), None)
        o = next((o for o in offers_of(api, src["id"]) if o["offerId"] == offer_id), None) if src else None
        if not o:
            raise SystemExit(f"Gói mẫu {args.price_from} chưa có offer {offer_id}.")
        prices = offer_prices(api, o["id"])
    tiers = None
    if args.discount_pct:
        if mode == "FREE_TRIAL":
            raise SystemExit("--discount-pct chỉ dùng với --mode pay_up_front|pay_as_you_go")
        # QUY ƯỚC (user chốt 12/11/2026): "giảm X%" LUÔN là so với GIÁ GỐC = giá gói base_ cùng chu kỳ,
        # không phải giá hiện hành của gói đang bán.
        base = next((x for x in subs if x["productId"].startswith("base_")), None)
        if base is None:
            raise SystemExit("Không có gói base_ cùng chu kỳ để làm giá gốc — báo user, đừng tự lấy giá gói khác.")
        base_cur = current_prices(api, base["id"])
        print(f"Giá gốc = {base['productId']} ({len(base_cur)} nước). Đọc bảng bậc giá từng nước (một lần, vài phút)…")
        terrs = all_territories(api)
        tiers = tier_table(api, base["id"], terrs)
    attrs = {"referenceName": ref, "offerId": offer_id, "duration": args.duration, "offerMode": mode,
             "periodCount": args.periods,
             "customerEligibilityPaidSubscriptionDurationInMonths": args.eligible_months,
             "customerEligibilityWaitBetweenOffersInMonths": args.wait_months}
    print(f"Offer: {offer_id} | {mode} {args.periods}×{args.duration} | {len(subs)} gói {args.period}"
          f"{' | CHẠY THỬ (thêm --apply để ghi)' if not args.apply else ''}")
    log = {"job": f"retention_offers_{args.period}", "date": date.today().isoformat(), "requested_by": args.requested_by,
           "store": "ios", "rule": f"mọi gói chu kỳ {args.period}, kể cả base_/trial/sale/offer", "method": "POST /v1/retentionOffers",
           "attributes": attrs, "changes": [], "caveat": "Offer chưa gắn vào retention message (API chưa mở bước này).",
           "rollback": {"how": "DELETE /v1/retentionOffers/{id} — id ghi ở changes[].offerResourceId"}}
    before = {s["productId"]: offers_of(api, s["id"]) for s in subs}
    for s in subs:
        have = [o for o in before[s["productId"]] if o["offerId"] == offer_id]
        if have:
            print(f"  = {s['productId']}: đã có, bỏ qua")
            log["changes"].append({"productId": s["productId"], "result": "skipped_exists"})
            continue
        if not args.apply:
            print(f"  + {s['productId']}: sẽ tạo")
            if tiers is not None:
                sp, dev = discounted_prices(base_cur, tiers, args.discount_pct)
                rs = [d["ratio"] for d in dev if d["ratio"]]
                print(f"    {len(sp)} nước, tỉ lệ giá offer/giá gói: {min(rs):.3f}–{max(rs):.3f}")
            continue
        sp = prices
        if tiers is not None:
            sp, dev = discounted_prices(base_cur, tiers, args.discount_pct)
            log.setdefault("price_choice", {})[s["productId"]] = dev
            rs = [d["ratio"] for d in dev if d["ratio"]]
            print(f"    {len(sp)} nước, tỉ lệ giá offer/giá gói: {min(rs):.3f}–{max(rs):.3f}")
        st, r = api.call("POST", "/v1/retentionOffers", build_body(s["id"], attrs, sp))
        ok = st == 201
        print(f"  {'+' if ok else '!'} {s['productId']}: {'đã tạo' if ok else f'LỖI {st} {json.dumps(r, ensure_ascii=False)[:300]}'}")
        log["changes"].append({"productId": s["productId"], "result": "created" if ok else f"error_{st}",
                               "offerResourceId": r.get("data", {}).get("id") if ok else None})
    if not args.apply:
        return
    log["verified"] = {}
    for s in subs:
        log["verified"][s["productId"]] = any(o["offerId"] == offer_id for o in offers_of(api, s["id"]))
    print("Đọc lại:", {k: ("có" if v else "THIẾU") for k, v in log["verified"].items()})
    out = ROOT / "products" / os.environ["PROJECT_CODE"] / "Finalized" / "pricing" / "_logs"
    out.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d")
    (out / f"retention_offers_{args.period}_{stamp}_BEFORE.json").write_text(
        json.dumps(before, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / f"retention_offers_{args.period}_{stamp}.json").write_text(
        json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Nhật ký: {out}")


def cmd_delete(api: Api, app_id: str, args) -> None:
    """Xoá offer theo mã ở mọi gói cùng chu kỳ (làm lại offer). Lưu bản chụp trước khi xoá."""
    subs = [x for x in list_subs(api, app_id) if x["period"] == PERIODS[args.period]]
    todo = [(x, o) for x in subs for o in offers_of(api, x["id"]) if o["offerId"] == args.offer_id]
    print(f"Xoá offer {args.offer_id}: {len(todo)} gói{'' if args.apply else ' | CHẠY THỬ (thêm --apply để xoá)'}")
    snap = []
    for x, o in todo:
        snap.append({"productId": x["productId"], **o})
        if not args.apply:
            print(f"  - {x['productId']}: sẽ xoá")
            continue
        st, r = api.call("DELETE", f"/v1/retentionOffers/{o['id']}")
        print(f"  - {x['productId']}: {'đã xoá' if st in (200, 202, 204) else f'LỖI {st} {r}'}")
    if args.apply and snap:
        out = ROOT / "products" / os.environ["PROJECT_CODE"] / "Finalized" / "pricing" / "_logs"
        out.mkdir(parents=True, exist_ok=True)
        (out / f"retention_offers_deleted_{args.offer_id}_{datetime.now(timezone.utc).strftime('%Y%m%d')}.json").write_text(
            json.dumps(snap, ensure_ascii=False, indent=1), encoding="utf-8")


def sub_message(api: Api, sub_id: str) -> str | None:
    st, r = api.call("GET", f"/v1/subscriptions/{sub_id}/relationships/retentionMessage")
    return (r.get("data") or {}).get("id") if st == 200 else None


def cmd_message(api: Api, app_id: str, args) -> None:
    """Tạo retention message (chữ + ảnh copy từ message mẫu) rồi gắn mọi gói cùng chu kỳ vào."""
    st, r = api.call("GET", f"/v1/apps/{app_id}/retentionMessages?limit=50")
    if st != 200:
        raise SystemExit(f"Không đọc được message: {st} {r}")
    msgs = {m["attributes"]["referenceName"]: m["id"] for m in r["data"]}
    src_id = msgs.get(args.copy_from) or (args.copy_from if args.copy_from in msgs.values() else None)
    if not src_id:
        raise SystemExit(f"Không thấy message mẫu '{args.copy_from}'. Có: {list(msgs)}")
    st, vs = api.call("GET", f"/v1/retentionMessages/{src_id}/versions")
    ver = vs["data"][0]["id"]
    st, locs = api.call("GET", f"/v1/retentionMessageVersions/{ver}/localizations")
    locs = [l["attributes"] for l in locs["data"]]
    st, pl = api.call("GET", f"/v1/retentionMessageVersions/{ver}/placement")
    image_id = None
    if (pl.get("data") or {}).get("id"):
        st, pr = api.call("GET", f"/v1/appAssetLibraryPlacements/{pl['data']['id']}?include=image")
        image_id = pr["data"]["relationships"]["image"]["data"]["id"]
    subs = [s for s in list_subs(api, app_id) if s["period"] == PERIODS[args.period]]
    cur = {s["productId"]: sub_message(api, s["id"]) for s in subs}
    inv = {v: k for k, v in msgs.items()}
    print(f"Message: '{args.name}' ← chữ + ảnh từ '{inv[src_id]}' ({len(locs)} ngôn ngữ, ảnh {'có' if image_id else 'không'})"
          f"{'' if args.apply else ' | CHẠY THỬ (thêm --apply để ghi)'}")
    for s in subs:
        old = cur[s["productId"]]
        note = f"đang ở message '{inv.get(old, old)}' → sẽ chuyển sang message mới" if old and old != msgs.get(args.name) else "chưa có message"
        print(f"  {s['productId']}: {note}")
    if not args.apply:
        return
    mid = msgs.get(args.name)
    created = False
    if not mid:
        st, r = api.call("POST", "/v1/retentionMessages", {"data": {"type": "retentionMessages",
            "attributes": {"referenceName": args.name},
            "relationships": {"app": {"data": {"type": "apps", "id": app_id}}}}})
        if st != 201:
            raise SystemExit(f"Tạo message lỗi {st} {r}")
        mid, created = r["data"]["id"], True
        st, r = api.call("POST", "/v1/retentionMessageVersions", {"data": {"type": "retentionMessageVersions",
            "relationships": {"retentionMessage": {"data": {"type": "retentionMessages", "id": mid}}}}})
        if st != 201:
            raise SystemExit(f"Tạo version lỗi {st} {r}")
        nv = r["data"]["id"]
        for l in locs:
            st, r = api.call("POST", "/v1/retentionMessageLocalizations", {"data": {"type": "retentionMessageLocalizations",
                "attributes": {"locale": l["locale"], "header": l["header"], "body": l["body"]},
                "relationships": {"retentionMessageVersion": {"data": {"type": "retentionMessageVersions", "id": nv}}}}})
            print(f"  chữ {l['locale']}: {'ok' if st == 201 else f'LỖI {st} {r}'}")
        if image_id:
            st, r = api.call("POST", "/v1/appAssetLibraryPlacements", {"data": {"type": "appAssetLibraryPlacements",
                "attributes": {"placementType": "RETENTION_MESSAGE_ASSET"},
                "relationships": {"image": {"data": {"type": "appAssetLibraryImages", "id": image_id}},
                                  "retentionMessageVersion": {"data": {"type": "retentionMessageVersions", "id": nv}}}}})
            print(f"  ảnh: {'ok' if st == 201 else f'LỖI {st} {r}'}")
    res = {}
    for s in subs:
        st, r = api.call("PATCH", f"/v1/subscriptions/{s['id']}/relationships/retentionMessage",
                         {"data": {"type": "retentionMessages", "id": mid}})
        res[s["productId"]] = sub_message(api, s["id"]) == mid
        print(f"  gắn {s['productId']}: {'ok' if res[s['productId']] else f'LỖI {st} {r}'}")
    out = ROOT / "products" / os.environ["PROJECT_CODE"] / "Finalized" / "pricing" / "_logs"
    out.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d")
    (out / f"retention_message_{args.period}_{stamp}.json").write_text(json.dumps({
        "job": f"retention_message_{args.period}", "date": date.today().isoformat(), "requested_by": args.requested_by,
        "message": {"id": mid, "name": args.name, "created_new": created, "copied_from": inv[src_id], "image_id": image_id},
        "subscriptions_before": cur, "verified_attached": res,
        "caveat": "Trạng thái PREPARE_FOR_SUBMISSION, chưa nộp duyệt. Offer chưa gắn vào message — bấm tay ở web.",
        "rollback": "PATCH lại relationships/retentionMessage về message trong subscriptions_before; DELETE /v1/retentionMessages/{id}"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Nhật ký: {out}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", required=True, help="Mã sản phẩm (vd AA)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    l = sub.add_parser("list")
    l.add_argument("--period", choices=[*PERIODS, "all"], default="all")
    d = sub.add_parser("delete", help="xoá offer theo mã ở mọi gói cùng chu kỳ")
    d.add_argument("--period", choices=list(PERIODS), required=True)
    d.add_argument("--offer-id", required=True)
    d.add_argument("--apply", action="store_true")
    m = sub.add_parser("message", help="tạo retention message (copy chữ+ảnh từ message mẫu) và gắn mọi gói cùng chu kỳ")
    m.add_argument("--period", choices=list(PERIODS), required=True)
    m.add_argument("--name", required=True, help="Tên nội bộ của message mới, vd '1Y retention offer'")
    m.add_argument("--copy-from", required=True, help="Tên (hoặc id) message mẫu để lấy chữ + ảnh")
    m.add_argument("--requested-by", default="chưa khai")
    m.add_argument("--apply", action="store_true")
    c = sub.add_parser("create")
    c.add_argument("--period", choices=list(PERIODS), required=True)
    c.add_argument("--mode", choices=list(MODES), default="free")
    c.add_argument("--duration", default="ONE_MONTH", choices=["ONE_WEEK", "ONE_MONTH", "TWO_MONTHS", "THREE_MONTHS", "SIX_MONTHS", "ONE_YEAR"])
    c.add_argument("--periods", type=int, default=1)
    c.add_argument("--offer-id")
    c.add_argument("--prefix", help="Mã gốc gói chính, vd artasy_sub_yearly (mặc định tự suy)")
    c.add_argument("--reference-name")
    c.add_argument("--eligible-months", type=int, default=1)
    c.add_argument("--wait-months", type=int, default=3)
    c.add_argument("--discount-pct", type=int, help="Offer trả tiền: giá = GIÁ GỐC (gói base_ cùng chu kỳ) × (1 − %%), chọn bậc giá Apple gần nhất, theo từng nước; mọi gói cùng một giá")
    c.add_argument("--price-from", help="productId gói mẫu đã có offer cùng mã, lấy bảng giá từ đó (offer có trả tiền)")
    c.add_argument("--territories", help="Offer FREE: danh sách mã nước cách nhau dấu phẩy (mặc định: mọi nước Apple có)")
    c.add_argument("--requested-by", default="chưa khai")
    c.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    app_id = registry.project_field("asc_app_id")
    api = Api()
    {"list": cmd_list, "create": cmd_create, "message": cmd_message, "delete": cmd_delete}[args.cmd](api, app_id, args)


if __name__ == "__main__":
    main()
