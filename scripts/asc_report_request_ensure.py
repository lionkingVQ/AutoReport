#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bảo đảm mỗi sản phẩm có YÊU CẦU BÁO CÁO PHÂN TÍCH dạng ONGOING trên App Store Connect.

VÌ SAO CÓ FILE NÀY
------------------
`asc_pull.py` chỉ ĐỌC. App nào chưa có yêu cầu báo cáo dạng ONGOING thì nó dừng với
"Khong co ONGOING analytics report request." — và vì Apple **chỉ bắt đầu sinh dữ liệu từ lúc
yêu cầu được tạo**, mỗi ngày chậm tạo là một ngày mất vĩnh viễn, không kéo bù được. Đo
23/08/2026: trong 12 sản phẩm đang hoạt động có app thiếu hẳn yêu cầu này ⇒ phễu cửa hàng iOS
của chúng không tồn tại trên đĩa, và người đọc báo cáo dễ hiểu thành "bằng 0" thay vì
"chưa bao giờ được bật".

LƯU Ý QUAN TRỌNG — CHỈ ĐÚNG VỚI accessType=ONGOING (thứ file này tạo): yêu cầu ONGOING
**KHÔNG truy hồi** quá khứ, chỉ mở đường cho những ngày SAU thời điểm tạo.

MUỐN LẤY LỊCH SỬ thì dùng accessType=**ONE_TIME_SNAPSHOT** — Apple mô tả nguyên văn là
"a comprehensive collection of all available historical data", lùi tới 01/01/2024 với hầu hết
báo cáo lõi (riêng Subscription Event/State chỉ từ 01/01/2025). Đo 25/08/2026: tạo ảnh-chụp
cho Mazii kéo về đủ 440 ngày. Ràng buộc: **mỗi app chỉ xin ảnh-chụp 1 lần/tháng** (xin sớm hơn
trả 409 STATE_ERROR), và **mọi bản dữ liệu chỉ sống 35 NGÀY** rồi Apple tự xoá.
Nguồn: developer.apple.com/help/app-store-connect-analytics/overview/analytics-reports-api
       developer.apple.com/documentation/analytics-reports

Đa nhà Apple: chìa lấy theo `asc_account` của từng sản phẩm (xem `asc_pull.load_asc_cfg`).
Dùng chung một chìa cho mọi sản phẩm sẽ trả 403 với app thuộc nhà khác.

Lệnh:
  python scripts/asc_report_request_ensure.py --products active --dry-run   # chỉ soi, không tạo
  python scripts/asc_report_request_ensure.py --products active             # tạo cho app còn thiếu
  python scripts/asc_report_request_ensure.py --products MH,MTK
  python scripts/asc_report_request_ensure.py --products PA --with-snapshot # + xin LỊCH SỬ

VAI TRÒ CỦA CHÌA (đo 03/09/2026): tạo yêu cầu báo cáo đòi khoá có vai trò **Admin**. Khoá cá nhân
thừa hưởng vai trò của người sinh ra nó, nên khoá do người không-Admin sinh sẽ ĐỌC được analytics
của app đã có yêu cầu từ trước mà **không TẠO được** yêu cầu mới — trả 403 FORBIDDEN cho mọi app
của nhà đó. Phân biệt bằng một app đã có ONGOING sẵn: đủ quyền thì POST trả 409 STATE_ERROR, thiếu
quyền thì trả 403. Hiện `apple-1` đủ quyền; `apple-2` và `apple-3` thì không — xem
`config/credentials-registry.md`.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

CHILD = """
import json, sys, urllib.error, urllib.request
sys.path.insert(0, r"{scripts}")
import asc_pull as asc
from registry import project_field

app_id = project_field("asc_app_id")
key_id, p8, issuer_id = asc.load_asc_cfg()
token = asc.make_token(key_id, p8, issuer_id)
cl = asc.Client(token)
out = {{"app_id": app_id}}
try:
    reqs = cl.get_all_data(f"{{asc.BASE}}/apps/{{app_id}}/analyticsReportRequests?limit=50")
except SystemExit as exc:
    print(json.dumps({{"error": str(exc)}}, ensure_ascii=False)); raise SystemExit(0)
kinds = [
    {{"id": r.get("id"),
      "accessType": (r.get("attributes") or {{}}).get("accessType"),
      "stopped": bool((r.get("attributes") or {{}}).get("stoppedDueToInactivity"))}}
    for r in reqs
]
out["requests"] = kinds
has_ongoing = any(k["accessType"] == "ONGOING" and not k["stopped"] for k in kinds)
has_snapshot = any(k["accessType"] == "ONE_TIME_SNAPSHOT" for k in kinds)
out["has_ongoing"] = has_ongoing
out["has_snapshot"] = has_snapshot
want_snapshot = {snap}

def create(access_type):
    # Tra (id, loi). Tach ra vi hai loai yeu cau dung chung y het mot the POST.
    body = json.dumps({{
        "data": {{
            "type": "analyticsReportRequests",
            "attributes": {{"accessType": access_type}},
            "relationships": {{"app": {{"data": {{"type": "apps", "id": app_id}}}}}},
        }}
    }}).encode("utf-8")
    r = urllib.request.Request(
        f"{{asc.BASE}}/analyticsReportRequests", data=body, method="POST",
        headers={{"Authorization": f"Bearer {{token}}", "Content-Type": "application/json"}})
    try:
        with urllib.request.urlopen(r, timeout=60) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        return (payload.get("data") or {{}}).get("id"), None
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", "replace")
        try:
            e0 = (json.loads(raw).get("errors") or [{{}}])[0]
            detail = f"{{e0.get('code', '')}} {{e0.get('detail') or e0.get('title') or ''}}".strip()
        except Exception:
            detail = " ".join(raw.split())
        return None, f"HTTP {{exc.code}} {{detail}}"[:300]
    except Exception as exc:
        return None, " ".join(str(exc).split())[:300]

if {dry}:
    print(json.dumps(out, ensure_ascii=False)); raise SystemExit(0)

if not has_ongoing:
    out["created"], err = create("ONGOING")
    if err:
        out["create_error"] = err

# ANH-CHUP LICH SU chay DOC LAP voi ONGOING: hai duong khac nhau. ONGOING chi mo duong cho
# nhung ngay SAU luc tao; muon so cua qua khu thi bat buoc phai co ONE_TIME_SNAPSHOT. Chay
# ngay ca khi ONGOING da co san tu truoc — app co ONGOING tu thang 8 van thieu toan bo
# lich su truoc do, va do dung la thu ma bao cao "so voi cung ky" can.
if want_snapshot and not has_snapshot:
    out["snapshot_created"], err = create("ONE_TIME_SNAPSHOT")
    if err:
        # 409 STATE_ERROR = Apple chi cho xin anh-chup 1 lan/thang. Day KHONG phai loi
        # cua ta, va cung khong phai thieu quyen — phai tach ra keo bao dong gia.
        out["snapshot_throttled" if "409" in err else "snapshot_error"] = err
print(json.dumps(out, ensure_ascii=False))
"""


def resolve_products(spec: str) -> list[str]:
    projects = json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8"))["projects"]
    if spec == "all":
        codes = [c for c, v in projects.items() if isinstance(v, dict)]
    elif spec == "active":
        codes = [c for c, v in projects.items() if isinstance(v, dict) and v.get("active")]
    else:
        codes = [c.strip().upper() for c in spec.split(",") if c.strip()]
        unknown = [c for c in codes if c not in projects]
        if unknown:
            raise SystemExit(f"Mã sản phẩm không có trong config/projects.json: {unknown}")
    return [c for c in codes if (projects[c] or {}).get("asc_app_id")]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--products", default="active",
                    help="'active' | 'all' | danh sách mã cách nhau bằng dấu phẩy")
    ap.add_argument("--dry-run", action="store_true",
                    help="chỉ soi app nào thiếu yêu cầu ONGOING, KHÔNG tạo")
    ap.add_argument("--with-snapshot", action="store_true",
                    help="xin THÊM ONE_TIME_SNAPSHOT để kéo LỊCH SỬ (lùi tới 01/01/2024). "
                         "ONGOING không truy hồi, nên app mới bật mà bỏ cờ này là mất sạch quá khứ. "
                         "Apple chỉ cho xin ảnh-chụp 1 lần/tháng/app (xin sớm hơn trả 409) và mọi bản "
                         "dữ liệu chỉ sống 35 ngày — kéo về sớm sau khi xin.")
    args = ap.parse_args()

    codes = resolve_products(args.products)
    if not codes:
        print("Không sản phẩm nào khai mã app App Store — không có gì để làm.")
        return 0

    missing, created, failed, snapshots = [], [], [], []
    for code in codes:
        env = dict(os.environ)
        env["PROJECT_CODE"] = code
        env["PYTHONIOENCODING"] = "utf-8"
        src = CHILD.format(scripts=str(ROOT / "scripts"),
                           dry="True" if args.dry_run else "False",
                           snap="True" if args.with_snapshot else "False")
        proc = subprocess.run([sys.executable, "-c", src], cwd=str(ROOT), env=env,
                              capture_output=True, text=True, encoding="utf-8", errors="replace")
        line = ""
        for candidate in reversed((proc.stdout or "").strip().splitlines()):
            if candidate.strip().startswith("{"):
                line = candidate.strip()
                break
        if not line:
            failed.append((code, (proc.stderr or proc.stdout or "").strip()[-200:]))
            print(f"{code:5s} LỖI — không đọc được kết quả")
            continue
        info = json.loads(line)
        if info.get("error"):
            failed.append((code, info["error"]))
            print(f"{code:5s} LỖI — {info['error'][:120]}")
            continue
        kinds = ", ".join(
            f"{k['accessType']}{'/DỪNG-VÌ-KHÔNG-DÙNG' if k['stopped'] else ''}"
            for k in info.get("requests", [])) or "(chưa có yêu cầu nào)"
        # Vế ẢNH-CHỤP in cho MỌI app, kể cả app đã có ONGOING: một app có ONGOING từ
        # tháng trước vẫn thiếu sạch lịch sử trước đó, và đó đúng là thứ báo cáo "so
        # cùng kỳ" cần. Gộp vào nhánh 'đã có ONGOING' rồi `continue` là giấu mất nó.
        snap_note = ""
        if info.get("snapshot_created"):
            snapshots.append((code, info["snapshot_created"]))
            snap_note = f"  · ẢNH-CHỤP đã xin id={info['snapshot_created']}"
        elif info.get("snapshot_throttled"):
            snap_note = "  · ẢNH-CHỤP bị hoãn (Apple cho 1 lần/tháng/app) — thử lại tháng sau"
        elif info.get("snapshot_error"):
            failed.append((code, info["snapshot_error"]))
            snap_note = f"  · ẢNH-CHỤP THẤT BẠI — {info['snapshot_error'][:120]}"
        elif info.get("has_snapshot"):
            snap_note = "  · ẢNH-CHỤP đã có sẵn"

        if info.get("has_ongoing"):
            print(f"{code:5s} app {info['app_id']:11s} ĐÃ CÓ ONGOING  [{kinds}]{snap_note}")
            continue
        missing.append(code)
        if info.get("created"):
            created.append((code, info["created"]))
            print(f"{code:5s} app {info['app_id']:11s} ĐÃ TẠO ONGOING id={info['created']}  [trước đó: {kinds}]{snap_note}")
        elif info.get("create_error"):
            failed.append((code, info["create_error"]))
            print(f"{code:5s} app {info['app_id']:11s} TẠO THẤT BẠI — {info['create_error'][:160]}{snap_note}")
        else:
            print(f"{code:5s} app {info['app_id']:11s} THIẾU ONGOING  [{kinds}]{snap_note}")

    print()
    print(f"Tổng: {len(codes)} sản phẩm · thiếu ONGOING {len(missing)}"
          + (f" ({', '.join(missing)})" if missing else "")
          + f" · vừa tạo {len(created)}"
          + (f" · ảnh-chụp vừa xin {len(snapshots)}" if args.with_snapshot else "")
          + f" · lỗi {len(failed)}")
    if args.dry_run and missing:
        print("Chạy lại không có --dry-run để tạo yêu cầu cho các app trên.")
    if created and not args.with_snapshot:
        print("LƯU Ý: yêu cầu ONGOING KHÔNG truy hồi quá khứ — chạy lại kèm --with-snapshot để xin lịch sử,")
        print("và Apple cần vài ngày để sinh bản báo cáo đầu tiên.")
    if snapshots:
        print("LƯU Ý: bản ảnh-chụp chỉ sống 35 NGÀY rồi Apple tự xoá — kéo về đĩa sớm,")
        print("bằng Skill(extractor) hoặc `python scripts/refresh_data.py`.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
