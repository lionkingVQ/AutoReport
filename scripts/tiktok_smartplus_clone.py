"""Nhân bản creative chưa có lượt tải của một camp TikTok Smart+ sang camp mới.

Chạy: python scripts/tiktok_smartplus_clone.py --product AA --src-campaign <ID> --name <tên camp mới> --budget 200000
Thêm --dry-run để chỉ xem sẽ chuyển creative nào (không ghi gì lên TikTok).

Quy tắc đã chốt với UA (03/11/2026):
- Chọn creative có conversion = 0 (lifetime) ở camp nguồn; mỗi video chỉ giữ 1 lần.
- Mỗi ad = 1 video (ad nhiều video ở camp nguồn bị tách).
- Giữ nguyên nhóm quảng cáo (đối tượng, vị trí, dayparting...) của camp nguồn; ngày bắt đầu = hôm nay.
- Camp nguồn KHÔNG bị đụng tới. Camp/adgroup/ad mới bật chạy ngay (trừ khi --no-enable).
Bẫy: tạo camp Smart+ qua MCP `tiktok_create_campaign` ra camp thường (MANUAL/SKAN) — phải gọi /smart_plus/*.
Ngân sách tối thiểu lúc tạo là 500.000₫ nên tạo ở mức đó rồi hạ về --budget.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://business-api.tiktok.com/open_api/v1.3"
MIN_CREATE_BUDGET = 500000
ADGROUP_KEEP = [
    "adgroup_name", "app_id", "attribution_event_count", "bid_type", "billing_event", "budget",
    "budget_mode", "click_attribution_window", "comment_disabled", "conversion_bid_price", "dayparting",
    "deep_bid_type", "engaged_view_attribution_window", "favorite_counts_disabled", "like_counts_disabled",
    "is_hfss", "min_budget", "optimization_event", "optimization_event_type", "optimization_goal", "pacing",
    "placement_type", "placements", "promotion_type", "schedule_type", "search_result_enabled",
    "share_disabled", "skip_learning_phase", "targeting_optimization_mode", "targeting_spec",
    "video_download_disabled", "view_attribution_window", "catalog_id", "custom_conversion_id",
]


class Api:
    def __init__(self, token: str):
        self.token = token

    def _call(self, req: urllib.request.Request) -> dict:
        try:
            return json.load(urllib.request.urlopen(req, timeout=60))
        except urllib.error.HTTPError as e:
            return json.load(e)

    def get(self, path: str, params: dict) -> dict:
        q = {k: json.dumps(v) if isinstance(v, (list, dict)) else v for k, v in params.items()}
        req = urllib.request.Request(f"{BASE}{path}?{urllib.parse.urlencode(q)}", headers={"Access-Token": self.token})
        return self._call(req)

    def post(self, path: str, body: dict, retries: int = 6) -> dict:
        body = dict(body, request_id=str(int(time.time() * 1000)))
        for _ in range(retries):
            req = urllib.request.Request(
                BASE + path, data=json.dumps(body).encode(),
                headers={"Access-Token": self.token, "Content-Type": "application/json"},
            )
            r = self._call(req)
            if r.get("code") == 41021:  # quá nhiều ghi đồng thời
                time.sleep(4)
                body["request_id"] = str(int(time.time() * 1000))
                continue
            break
        if r.get("code") != 0:
            raise SystemExit(f"TikTok lỗi ở {path}: [{r.get('code')}] {r.get('message')}")
        return r["data"]

    def rows(self, path: str, params: dict) -> list[dict]:
        r = self.get(path, dict(params, page_size=100))
        if r.get("code") != 0:
            raise SystemExit(f"TikTok lỗi ở {path}: [{r.get('code')}] {r.get('message')}")
        return r["data"]["list"]


def advertiser_of(product: str) -> str:
    projects = json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8"))
    projects = projects.get("projects", projects)
    adv = (projects.get(product) or {}).get("tiktok_advertiser_id")
    if not adv:
        raise SystemExit(f"{product}: chưa khai tiktok_advertiser_id trong config/projects.json — không có nguồn TikTok.")
    return str(adv)


def video_key(creative: dict) -> str:
    info = creative["creative_info"]
    return str(info.get("tiktok_item_id") or (info.get("video_info") or {}).get("video_id") or creative["smart_plus_creative_id"])


def main() -> None:
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    ap =argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", required=True, help="mã sản phẩm, vd AA")
    ap.add_argument("--src-campaign", required=True)
    ap.add_argument("--name", required=True, help="tên camp mới")
    ap.add_argument("--budget", type=int, required=True, help="ngân sách ngày của camp mới (₫)")
    ap.add_argument("--no-enable", action="store_true", help="tạo xong để tắt, không bật")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    creds = json.loads((ROOT / "config" / "tiktok-credentials.json").read_text(encoding="utf-8"))
    api, adv = Api(creds["access_token"]), advertiser_of(a.product)
    src = a.src_campaign
    flt = {"advertiser_id": adv, "filtering": {"campaign_ids": [src]}}

    camp = api.rows("/smart_plus/campaign/get/", flt)[0]
    adgroups = api.rows("/smart_plus/adgroup/get/", flt)
    ads = api.rows("/smart_plus/ad/get/", flt)
    report = api.get("/report/integrated/get/", {
        "advertiser_id": adv, "report_type": "BASIC", "data_level": "AUCTION_AD", "dimensions": ["ad_id"],
        "metrics": ["conversion"], "query_lifetime": True, "page_size": 200,
        "filtering": [{"field_name": "campaign_ids", "filter_type": "IN", "filter_value": json.dumps([src])}],
    })["data"]["list"]
    conv = {r["dimensions"]["ad_id"]: float(r["metrics"]["conversion"]) for r in report}

    seen: set[str] = set()
    plan: list[tuple[dict, dict, dict]] = []  # (adgroup, ad, creative)
    for ag in adgroups:
        for ad in ads:
            if ad["adgroup_id"] != ag["adgroup_id"]:
                continue
            for c in ad["creative_list"]:
                if conv.get(c["smart_plus_creative_id"], 0) == 0 and video_key(c) not in seen:
                    seen.add(video_key(c))
                    plan.append((ag, ad, c))
    print(f"Camp nguồn {camp['campaign_name']}: {len(plan)} video chưa có lượt tải sẽ chuyển sang '{a.name}'")
    for ag, ad, c in plan:
        print(f"  [{ag['adgroup_name']}] {ad['ad_name']}  ({video_key(c)})")
    if a.dry_run or not plan:
        return

    new = api.post("/smart_plus/campaign/create/", {
        "advertiser_id": adv, "campaign_name": a.name, "objective_type": "APP_PROMOTION",
        "app_promotion_type": camp["app_promotion_type"], "campaign_type": camp["campaign_type"],
        "app_id": camp["app_id"], "bid_align_type": camp["bid_align_type"],
        "budget_mode": "BUDGET_MODE_DYNAMIC_DAILY_BUDGET", "budget": max(a.budget, MIN_CREATE_BUDGET),
        "budget_optimize_on": True, "operation_status": "DISABLE",
    })
    new_id = new["campaign_id"]
    if a.budget < MIN_CREATE_BUDGET:
        api.post("/smart_plus/campaign/update/", {"advertiser_id": adv, "campaign_id": new_id, "budget": a.budget})

    now = dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7, minutes=1)  # múi giờ Asia/Bangkok của tài khoản
    start, end = now.strftime("%Y-%m-%d %H:%M:%S"), now.replace(year=now.year + 10).strftime("%Y-%m-%d %H:%M:%S")
    new_ag: dict[str, str] = {}
    new_ads: list[str] = []
    for ag, ad, c in plan:
        if ag["adgroup_id"] not in new_ag:
            body = {k: ag[k] for k in ADGROUP_KEEP if k in ag}
            body.update(
                advertiser_id=adv, campaign_id=new_id, operation_status="DISABLE",
                schedule_start_time=start, schedule_end_time=end,
            )
            if ag.get("tiktok_subplacements"):
                body["tiktok_subplacements"] = [x for x in ag["tiktok_subplacements"] if x]
            gid = api.post("/smart_plus/adgroup/create/", body)["adgroup_id"]
            # TikTok tự thêm PLACEMENT_GLOBAL_APP_BUNDLE khi tạo; gửi lại để thử về đúng vị trí gốc
            api.post("/smart_plus/adgroup/update/", {"advertiser_id": adv, "adgroup_id": gid, "placements": ag["placements"]})
            new_ag[ag["adgroup_id"]] = gid
        r = api.post("/smart_plus/ad/create/", {
            "advertiser_id": adv, "adgroup_id": new_ag[ag["adgroup_id"]], "ad_name": ad["ad_name"],
            "ad_configuration": ad["ad_configuration"], "ad_text_list": ad["ad_text_list"],
            "creative_list": [{"creative_info": c["creative_info"]}],
            "operation_status": "DISABLE",
        })
        new_ads.append(r["smart_plus_ad_id"])

    if not a.no_enable:
        api.post("/smart_plus/ad/status/update/", {"advertiser_id": adv, "smart_plus_ad_ids": new_ads, "operation_status": "ENABLE"})
        api.post("/smart_plus/adgroup/status/update/", {"advertiser_id": adv, "adgroup_ids": list(new_ag.values()), "operation_status": "ENABLE"})
        api.post("/smart_plus/campaign/status/update/", {"advertiser_id": adv, "campaign_ids": [new_id], "operation_status": "ENABLE"})
    print(f"Xong: camp {new_id} · {len(new_ag)} nhóm · {len(new_ads)} ad · budget {a.budget:,}₫ · {'đã bật' if not a.no_enable else 'đang tắt'}")


if __name__ == "__main__":
    sys.exit(main())
