#!/usr/bin/env python3
"""Dựng lại bảng thay đổi listing (CSV) từ các file JSON update-history đã tải.

Dùng khi: đã có `update_history/*.json` nhưng chưa có `st_update_changes_*.csv`
(vd lần kéo bị ngắt giữa đường), hoặc muốn cắt lại theo kỳ khác mà không kéo lại.

Chạy:
    python scripts/sensortower_updates_flatten.py --start 2023-01-01 --end 2026-07-31
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

REPO = Path(__file__).resolve().parents[1]
ROOT = raw_dir("Market Metrics", code=PROJECT)

COLS = ["date", "app_id", "app_name", "publisher", "os", "country", "change_type",
        "before", "after", "summary"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--start", default="2023-01-01")
    ap.add_argument("--end", default="2026-12-31")
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    files = sorted(f for d in ROOT.glob("*/SensorTower/update_history") for f in d.glob("*.json"))
    if not files:
        print("Không thấy file update_history nào.")
        return 1

    rows: list[dict] = []
    per_file = []
    for f in files:
        # tên file: st_update_history_{os}_{appid}_{country}.json
        parts = f.stem.replace("st_update_history_", "").split("_")
        country = parts[-1]
        plat = parts[0]
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            print(f"  [!] bỏ {f.name}: {str(exc)[:80]}")
            continue
        info = data.get("app_info") or {}
        app_id = info.get("app_id") or "_".join(parts[1:-1])
        n = 0
        for entry in data.get("update_data") or []:
            if not isinstance(entry, list) or len(entry) != 2:
                continue
            day = (entry[0] or "")[:10]
            if not (a.start <= day <= a.end):
                continue
            for field, val in (entry[1] or {}).items():
                if val is None:
                    continue
                rows.append({
                    "date": day, "app_id": app_id, "app_name": info.get("name", ""),
                    "publisher": info.get("publisher_name", ""), "os": plat, "country": country,
                    "change_type": field,
                    "before": json.dumps(val.get("before"), ensure_ascii=False)[:1200] if isinstance(val, dict) else "",
                    "after": (json.dumps(val.get("after"), ensure_ascii=False)[:1200] if isinstance(val, dict)
                              else json.dumps(val, ensure_ascii=False)[:1200]),
                    "summary": (val.get("version_summary") or "")[:800] if isinstance(val, dict) else "",
                })
                n += 1
        per_file.append((f.name, n))

    year = a.start[:4]
    out = Path(a.out) if a.out else (ROOT / year / "SensorTower"
                                     / f"st_update_changes_{a.start.replace('-', '')}_{a.end.replace('-', '')}.csv")
    if not out.is_absolute():
        out = REPO / out
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print(f"[đọc] {len(files)} file JSON")
    print(f"[xuất] {out.relative_to(REPO)} ({len(rows)} dòng thay đổi trong kỳ {a.start} → {a.end})")
    apps = sorted({r["app_name"] for r in rows if r["app_name"]})
    print(f"[app] {len(apps)}: " + ", ".join(a2[:28] for a2 in apps))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
