#!/usr/bin/env python3
"""Meta Ads — ĐỔI TRẠNG THÁI (PAUSED / ACTIVE) của campaign / ad set / ad đang có.

Dùng để thực thi đề xuất bật/tắt trong report UA hằng ngày sau khi người dùng duyệt (MCP `meta-ads` chỉ-đọc).
Không tạo/xoá, không đổi ngân sách. Chìa: `config/meta-credentials.json` (System User, scope ads_management).

An toàn: mặc định CHẠY THỬ (chỉ in trước → sau). `--apply` mới ghi; ghi xong đọc lại và so, lệch thì exit 1.

Ví dụ:
  python scripts/meta_ads_set_status.py --status PAUSED --id 120249925818280372 --id 120249925808390372
  python scripts/meta_ads_set_status.py --status PAUSED --id <ID> --apply
"""
import argparse
import sys
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
from meta_ads_create_campaign import get, post, token  # noqa: E402  (dùng chung chìa + cách gọi Graph API)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--status", required=True, choices=("PAUSED", "ACTIVE"))
    ap.add_argument("--id", action="append", required=True, help="ID campaign / ad set / ad (lặp được)")
    ap.add_argument("--apply", action="store_true", help="Ghi thật (mặc định chỉ in trước → sau)")
    a = ap.parse_args()
    tok, bad = token(), 0
    for eid in a.id:
        cur = get(tok, eid, fields="name,status,effective_status")
        print(f"{eid} · {cur['name']}: {cur['status']} → {a.status}" + ("" if a.apply else "  [chạy thử, chưa ghi]"))
        if not a.apply:
            continue
        if cur["status"] != a.status:
            post(tok, eid, {"status": a.status})
        after = get(tok, eid, fields="status,effective_status")
        ok = after["status"] == a.status
        bad += not ok
        print(f"   đọc lại: {after['status']} (effective {after['effective_status']}) {'OK' if ok else 'LỆCH'}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
