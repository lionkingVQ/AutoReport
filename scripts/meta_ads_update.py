#!/usr/bin/env python3
"""Meta Ads — ĐỔI vị trí hiển thị (placement) của ad set ĐANG CÓ: chỉ Instagram / thêm Facebook / về tự động.

Công cụ GHI duy nhất của repo cho Meta Ads (MCP `meta-ads` vẫn `META_READONLY=true` và không có
tool sửa targeting). Không tạo/xoá campaign, ad set, ad; không đổi ngân sách hay trạng thái.

An toàn:
- Mặc định CHẠY THỬ: gửi lên Meta với `validate_only` (Meta kiểm hợp lệ, KHÔNG áp dụng).
  Chỉ thêm `--apply` mới ghi thật.
- In "trước → sau" từng ad set; ad set đã đúng ý muốn thì BỎ QUA (không ghi → không bị duyệt lại).
- Ghi xong đọc lại và so với giá trị yêu cầu; lệch thì exit 1.
- Chọn ad set tường minh: `--adset-id` · `--campaign-id` (các ad set ACTIVE của campaign) ·
  `--all-active` (mọi ad set ACTIVE của `--account`). Thêm `--include-paused` nếu muốn cả ad set đang tạm dừng.
- Tự chờ khi Meta giới hạn tốc độ ghi ad set (lỗi 613: 1 lệnh / 30 giây).

Chọn nền tảng (`--platforms`):
  instagram              chỉ Instagram, đủ 7 vị trí (ghi đè bằng `--ig-positions a,b,c`)
  instagram,facebook     (các nền tảng hợp lệ: facebook, instagram, audience_network, messenger, threads)
                         nền tảng ngoài Instagram để Meta tự chọn vị trí mặc định
  auto                   về Advantage+ placements (Meta tự chọn tất cả) — đường lùi của lệnh trên

Meta đòi `explore` đi cùng `explore_home` (lỗi 2490392), nên danh sách mặc định có cả hai.
Sửa ad set khiến quảng cáo vào trạng thái IN_PROCESS (duyệt lại) một lúc — hiện tượng bình thường.

Chìa: `config/meta-credentials.json` (System User, scope ads_management).

Ví dụ:
  python scripts/meta_ads_update.py --adset-id <ID_AD_SET> --platforms instagram
  python scripts/meta_ads_update.py --campaign-id <ID_CAMPAIGN> --platforms instagram --apply
  python scripts/meta_ads_update.py --account act_<ID> --all-active --platforms auto
"""
import argparse
import json
import sys
import time
from pathlib import Path

import requests

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent.parent
CRED = ROOT / "config" / "meta-credentials.json"
API_VERSION = "v23.0"
G = f"https://graph.facebook.com/{API_VERSION}"
VALID_PLATFORMS = ("facebook", "instagram", "audience_network", "messenger", "threads")
IG_POSITIONS_ALL = ["stream", "story", "reels", "explore", "explore_home", "profile_feed", "ig_search"]
POSITION_KEYS = ("facebook_positions", "instagram_positions", "audience_network_positions",
                 "messenger_positions", "threads_positions")
FIELDS = "id,name,status,effective_status,campaign{name},targeting"


def token():
    if not CRED.exists():
        sys.exit("Thiếu config/meta-credentials.json.")
    t = json.loads(CRED.read_text(encoding="utf-8")).get("access_token")
    if not t:
        sys.exit("config/meta-credentials.json thiếu access_token.")
    return t


def api_get(tok, path, **params):
    r = requests.get(f"{G}/{path}", params={"access_token": tok, **params})
    if r.status_code != 200:
        sys.exit(f"Meta từ chối đọc {path}: HTTP {r.status_code} {r.text[:500]}")
    return r.json()


def api_get_all(tok, path, **params):
    out, url, p = [], f"{G}/{path}", {"access_token": tok, "limit": 200, **params}
    while url:
        r = requests.get(url, params=p)
        if r.status_code != 200:
            sys.exit(f"Meta từ chối đọc {path}: HTTP {r.status_code} {r.text[:500]}")
        j = r.json()
        out += j.get("data", [])
        url, p = j.get("paging", {}).get("next"), None
    return out


def api_post(url, body):
    # Meta giới hạn ghi ad set: 1 lệnh / 30 giây (lỗi #613) → chờ rồi thử lại
    for i in range(4):
        r = requests.post(url, data=body)
        if r.status_code == 200 or '"code":613' not in r.text:
            return r
        print(f"  (Meta giới hạn tốc độ ghi, chờ 35 giây rồi thử lại, lần {i + 1})")
        time.sleep(35)
    return r


def select_adsets(tok, a):
    scope = ["ACTIVE", "PAUSED", "CAMPAIGN_PAUSED", "ADSET_PAUSED"] if a.include_paused else ["ACTIVE"]
    found = {}
    for aid in a.adset_id:
        found[aid] = api_get(tok, aid, fields=FIELDS)
    for cid in a.campaign_id:
        for x in api_get_all(tok, f"{cid}/adsets", fields=FIELDS, effective_status=json.dumps(scope)):
            found[x["id"]] = x
    if a.all_active:
        if not a.account:
            sys.exit("--all-active cần --account act_<ID>.")
        for x in api_get_all(tok, f"{a.account}/adsets", fields=FIELDS, effective_status=json.dumps(scope)):
            found[x["id"]] = x
    return list(found.values())


def describe(t):
    pp = t.get("publisher_platforms")
    if not pp:
        return "AUTO (Advantage+, Meta tự chọn tất cả nền tảng)"
    ig = t.get("instagram_positions")
    return f"{'+'.join(pp)}" + (f" | IG: {','.join(ig)}" if ig else "")


def build_targeting(cur, platforms, ig_positions):
    t = dict(cur)
    for k in POSITION_KEYS:
        t.pop(k, None)
    if platforms == ["auto"]:
        t.pop("publisher_platforms", None)
        return t
    t["publisher_platforms"] = platforms
    if "instagram" in platforms:
        t["instagram_positions"] = ig_positions
    return t


def already_ok(cur, platforms):
    pp = cur.get("publisher_platforms")
    if platforms == ["auto"]:
        return not pp
    return sorted(pp or []) == sorted(platforms)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--platforms", required=True, help="instagram | instagram,facebook | ... | auto")
    ap.add_argument("--ig-positions", help="Danh sách vị trí Instagram, mặc định đủ 7 vị trí")
    ap.add_argument("--adset-id", action="append", default=[], help="ID ad set (lặp được, hoặc phân tách bằng dấu phẩy)")
    ap.add_argument("--campaign-id", action="append", default=[], help="ID campaign: lấy các ad set ACTIVE của nó")
    ap.add_argument("--account", help="act_<ID>; dùng với --all-active")
    ap.add_argument("--all-active", action="store_true", help="Mọi ad set ACTIVE của --account")
    ap.add_argument("--include-paused", action="store_true", help="Gồm cả ad set đang tạm dừng")
    ap.add_argument("--apply", action="store_true", help="GHI THẬT. Không có cờ này = chỉ chạy thử (validate_only)")
    a = ap.parse_args()
    a.adset_id = [x for v in a.adset_id for x in v.split(",") if x]
    a.campaign_id = [x for v in a.campaign_id for x in v.split(",") if x]
    if not (a.adset_id or a.campaign_id or a.all_active):
        sys.exit("Chưa chọn ad set: dùng --adset-id / --campaign-id / --all-active.")
    platforms = [p.strip() for p in a.platforms.split(",") if p.strip()]
    if platforms != ["auto"]:
        bad = [p for p in platforms if p not in VALID_PLATFORMS]
        if bad or not platforms:
            sys.exit(f"Nền tảng không hợp lệ: {bad or a.platforms}. Hợp lệ: {', '.join(VALID_PLATFORMS)} hoặc auto.")
    ig_positions = [p.strip() for p in a.ig_positions.split(",")] if a.ig_positions else IG_POSITIONS_ALL

    tok = token()
    adsets = select_adsets(tok, a)
    if not adsets:
        sys.exit("Không có ad set nào khớp bộ chọn.")
    print(f"{'GHI THẬT' if a.apply else 'CHẠY THỬ'} — {len(adsets)} ad set, đích: {a.platforms}")

    changed = skipped = 0
    first_write = True
    for ad in adsets:
        print(f"\n== {ad['id']} {ad['name']} | {ad.get('campaign', {}).get('name')} | {ad.get('effective_status')}")
        cur = ad.get("targeting", {})
        print("  trước:", describe(cur))
        if already_ok(cur, platforms):
            print("  đã đúng ý muốn — bỏ qua (không ghi).")
            skipped += 1
            continue
        new_t = build_targeting(cur, platforms, ig_positions)
        print("  sau:  ", describe(new_t))
        body = {"access_token": tok, "targeting": json.dumps(new_t)}
        if not a.apply:
            body["execution_options"] = json.dumps(["validate_only"])
        if not first_write:
            time.sleep(31)  # giữ nhịp 1 lệnh / 30 giây của Meta
        first_write = False
        r = api_post(f"{G}/{ad['id']}", body)
        if r.status_code != 200:
            sys.exit(f"Meta từ chối: HTTP {r.status_code} {r.text[:700]}")
        if not a.apply:
            print("  CHẠY THỬ: Meta chấp nhận, CHƯA áp dụng.")
            changed += 1
            continue
        back = api_get(tok, ad["id"], fields="targeting,effective_status")
        if not already_ok(back.get("targeting", {}), platforms):
            sys.exit(f"ĐÃ GỬI nhưng đọc lại KHÔNG khớp ở ad set {ad['id']}: {describe(back.get('targeting', {}))}")
        print(f"  ĐÃ ĐỔI, đọc lại khớp: {describe(back['targeting'])} | trạng thái {back.get('effective_status')}")
        changed += 1

    print(f"\nXong: {changed} ad set {'đã đổi' if a.apply else 'sẽ đổi (chạy thử)'}, {skipped} đã đúng sẵn.")
    if not a.apply and changed:
        print("Thêm --apply để ghi thật.")


if __name__ == "__main__":
    main()
