#!/usr/bin/env python3
"""
Nạp CSV banner/sale có sẵn (export từ Adsinhouse) → file campaign JSON.

Dùng khi dự án ĐÃ có kho banner trong hệ thống, tải CSV ra rồi nạp vào tool
để chỉnh + xuất lại — KHÔNG phải gõ tay từng banner.

Cơ chế: passthrough (giữ nguyên). Mỗi ô banner trong CSV được parse thành
danh sách entry có cấu trúc (name/package/link/button/image/action/...),
các cột khác giữ nguyên chuỗi. File JSON sinh ra có cờ "_ingested": true để
generate.py xuất lại CSV y như bản gốc (sau khi chị sửa).

Cách dùng:
    python3 scripts/banner/ingest.py <file.csv>
    python3 scripts/banner/ingest.py <file.csv> <output.json>

Output mặc định: scripts/banner/data/campaigns/<tên-file-csv>.json
"""

import json
import csv
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CAMPAIGNS_DIR = os.path.join(SCRIPT_DIR, "data", "campaigns")

# Các cột chứa banner (giá trị là khối "name: ...") — sẽ được parse thành list entry.
# Mọi cột khác giữ nguyên chuỗi.
BANNER_COL_HINT = ("top1", "top2", "top3", "top4", "top5", "top6", "top7", "popup")


def is_banner_col(col):
    return col.startswith(BANNER_COL_HINT)


def parse_entry(block):
    """1 khối 'key: value' (mỗi dòng) → dict, giữ thứ tự field."""
    entry = {}
    for line in block.split("\n"):
        if not line.strip():
            continue
        key, sep, val = line.partition(":")
        if not sep:
            continue
        entry[key.strip()] = val.strip()
    return entry


def parse_cell(cell):
    """1 ô banner → list[dict]. Ô trống → [].

    Mỗi banner bắt đầu bằng dòng 'name:'. Tách entry theo ranh giới 'name:'
    thay vì chỉ dựa vào dấu '#' — xử lý được cả trường hợp data gốc thiếu '#'
    ngăn cách (2 banner dính nhau).
    """
    if not cell or not cell.strip():
        return []
    entries = []
    current = []
    for line in cell.split("\n"):
        stripped = line.strip()
        if stripped == "#":
            continue
        if stripped.lower().startswith("name:"):
            if current:
                entries.append(parse_entry("\n".join(current)))
            current = [line]
        else:
            if current:
                current.append(line)
    if current:
        entries.append(parse_entry("\n".join(current)))
    return [e for e in entries if e]


def ingest(csv_path):
    with open(csv_path, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        columns = list(reader.fieldnames or [])
        rows = []
        for raw in reader:
            row = {}
            for col in columns:
                val = raw.get(col, "") or ""
                if is_banner_col(col):
                    row[col] = parse_cell(val)
                else:
                    row[col] = val
            rows.append(row)

    campaign_name = ""
    for r in rows:
        if r.get("ten_chien_dich"):
            campaign_name = r["ten_chien_dich"]
            break
    if not campaign_name:
        campaign_name = os.path.splitext(os.path.basename(csv_path))[0]

    n_banners = sum(
        len(v) for r in rows for k, v in r.items()
        if is_banner_col(k) and isinstance(v, list)
    )

    return {
        "_ingested": True,
        "_note": "Nap tu CSV co san (passthrough). Sua truc tiep cac field roi chay generate.py de xuat lai CSV.",
        "campaign_name": campaign_name,
        "source_csv": os.path.basename(csv_path),
        "columns": columns,
        "rows": rows,
    }, n_banners


def main():
    if len(sys.argv) < 2:
        print("Cách dùng: python3 scripts/banner/ingest.py <file.csv> [output.json]")
        sys.exit(1)

    csv_path = sys.argv[1]
    if not os.path.exists(csv_path):
        print(f"Không tìm thấy file: {csv_path}")
        sys.exit(1)

    data, n_banners = ingest(csv_path)

    if len(sys.argv) > 2:
        out_path = sys.argv[2]
    else:
        name = os.path.splitext(os.path.basename(csv_path))[0].replace(" ", "_")
        os.makedirs(CAMPAIGNS_DIR, exist_ok=True)
        out_path = os.path.join(CAMPAIGNS_DIR, f"{name}.json")

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Đã nạp: {csv_path}")
    print(f"  - {len(data['rows'])} dòng (thị trường)")
    print(f"  - {len(data['columns'])} cột")
    print(f"  - {n_banners} banner entries đã parse")
    print(f"  → {out_path}")
    print("  Sửa file JSON này rồi chạy: python3 scripts/banner/generate.py <file.json>")


if __name__ == "__main__":
    main()
