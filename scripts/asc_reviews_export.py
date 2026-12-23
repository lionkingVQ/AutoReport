#!/usr/bin/env python3
"""Kéo ĐÁNH GIÁ CÓ NỘI DUNG trên App Store về CSV — nguồn định tính duy nhất tách được theo nước.

Vì sao cần script riêng: Play Console chỉ trả cửa sổ ~7 ngày (đo thật trên hai app trong
danh mục: một app trả 5 đánh giá, một app trả 0), nên muốn đọc "người học ở nước này nói
gì" trong 12 tháng thì chỉ còn App Store. Endpoint `customerReviews` trả kèm `territory`
nên cắt được theo nước, và `rating` nên tách được lời khen với lời than.

BẪY PHẢI BIẾT — ba chìa App Store Connect, mỗi chìa chỉ thấy một tập app. Gọi sai chìa
trả 403 FORBIDDEN, và rất dễ đọc thành "app này không có đánh giá". Script tự chọn chìa
theo `asc_account` khai trong config/projects.json, giống scripts/asc_pull.py.

Auth: chìa ASC cá nhân (sub:"user", không issuer), ký ES256 bằng `cryptography`.

Dùng:
    python scripts/asc_reviews_export.py --product MA --from 2025-09-01 --to 2026-09-13
    python scripts/for_each_product.py --products active -- \
        python scripts/asc_reviews_export.py --from 2025-09-01 --to 2026-09-13

Đầu ra:
    products/<MÃ>/Raw Data/Reviews/asc_reviews_<MÃ>_<from>_<to>.csv
    Cột: ma_san_pham · review_id · territory · rating · tieu_de · noi_dung · nguoi_viet · ngay

Đọc số thế nào:
  * Đây là đánh giá CÓ CHỮ, không phải toàn bộ lượt chấm sao. Phân bố sao ở đây KHÁC
    phân bố sao của cả cửa hàng — người bực mình viết nhiều hơn người hài lòng.
  * `territory` là nước của TÀI KHOẢN App Store, không phải nơi người đó đang sống.
  * Apple chỉ giữ đánh giá của các bản gần đây; cửa sổ càng lùi xa càng thưa dần, nên
    số đếm theo tháng KHÔNG đọc được thành xu hướng.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import registry  # noqa: E402
from product import raw_dir  # noqa: E402

API = "https://api.appstoreconnect.apple.com/v1"


# Chìa App Store Connect: dùng CHUNG bộ chọn nhà Apple + ký JWT của asc_pull.py (chọn đúng
# nhà theo `asc_account` của sản phẩm; chìa TEAM ký claim `iss`, chìa individual ký
# `sub:"user"`). Bản chép riêng trước đây luôn ký kiểu individual → nhà dùng chìa team
# (vd apple-4) nhận 401 NOT_AUTHORIZED, đọc như sai quyền chứ không như sai loại chìa.
from asc_pull import load_asc_cfg, make_token  # noqa: E402


def get_json(url: str, token: str, tries: int = 5) -> dict:
    st, body = 0, b""
    for i in range(tries):
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                st, body = r.status, r.read()
        except urllib.error.HTTPError as e:
            st, body = e.code, e.read()
        if st == 403:
            raise SystemExit(
                f"403 FORBIDDEN — chìa đang dùng không thấy app này. Kiểm `asc_account` của sản "
                f"phẩm trong config/projects.json so với config/asc-accounts.json.\n{body[:300]!r}")
        try:
            j = json.loads(body)
        except Exception:
            j = {}
        if isinstance(j, dict) and "data" in j:
            return j
        sys.stderr.write(f"[thử lại {i+1}/{tries}] {st} {body[:160]!r}\n")
        time.sleep(5)
    raise SystemExit(f"ASC API hỏng sau {tries} lần: status={st} body={body[:300]!r}")


def fetch_reviews(app_id: str, token: str, date_from: str, date_to: str,
                  page_cap: int = 200) -> list[dict]:
    """Phân trang customerReviews theo ngày giảm dần, DỪNG khi gặp bản cũ hơn `date_from`.

    Apple không cho lọc theo ngày ở phía máy chủ cho endpoint này, nên phải lọc phía mình.
    Sắp xếp giảm dần cho phép dừng sớm thay vì kéo hết lịch sử.
    """
    out: list[dict] = []
    url = (f"{API}/apps/{app_id}/customerReviews"
           f"?limit=200&sort=-createdDate&fields[customerReviews]="
           f"rating,title,body,reviewerNickname,createdDate,territory")
    pages = 0
    while url and pages < page_cap:
        j = get_json(url, token)
        pages += 1
        stop = False
        for d in j.get("data", []):
            a = d.get("attributes", {})
            created = (a.get("createdDate") or "")[:10]
            if created and created < date_from:
                stop = True
                continue
            if created and created > date_to:
                continue
            out.append({
                "review_id": d.get("id", ""),
                "territory": a.get("territory", ""),
                "rating": a.get("rating", ""),
                "tieu_de": (a.get("title") or "").replace("\n", " ").strip(),
                "noi_dung": (a.get("body") or "").replace("\n", " ").strip(),
                "nguoi_viet": (a.get("reviewerNickname") or "").strip(),
                "ngay": created,
            })
        if stop:
            break
        url = j.get("links", {}).get("next") or ""
    return out


def main() -> int:
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--from", dest="date_from", required=True, help="YYYY-MM-DD")
    ap.add_argument("--to", dest="date_to", required=True, help="YYYY-MM-DD")
    ap.add_argument("--product", help="Mã sản phẩm (hoặc đặt PROJECT_CODE)")
    args = ap.parse_args()

    code = registry.project_code()
    app_id = registry.project_field("asc_app_id")
    if not app_id:
        print(f"{code}: không khai `asc_app_id` trong config/projects.json — bỏ qua.")
        return 0

    key_id, p8, issuer_id = load_asc_cfg()
    token = make_token(key_id, p8, issuer_id)
    rows = fetch_reviews(str(app_id), token, args.date_from, args.date_to)

    out_dir = raw_dir("Reviews")
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"asc_reviews_{code}_{args.date_from}_{args.date_to}.csv"
    cols = ["ma_san_pham", "review_id", "territory", "rating", "tieu_de", "noi_dung",
            "nguoi_viet", "ngay"]
    with open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({"ma_san_pham": code, **r})

    terr: dict[str, int] = {}
    for r in rows:
        terr[r["territory"]] = terr.get(r["territory"], 0) + 1
    top = " · ".join(f"{k} {v}" for k, v in sorted(terr.items(), key=lambda x: -x[1])[:6])
    print(f"{code}: {len(rows)} đánh giá có chữ → {out.relative_to(ROOT)}")
    if top:
        print(f"   theo nước: {top}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
