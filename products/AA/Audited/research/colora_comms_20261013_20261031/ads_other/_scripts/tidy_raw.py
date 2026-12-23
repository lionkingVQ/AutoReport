#!/usr/bin/env python3
"""Dọn thư mục ../_raw sau khi kéo xong:
  1) Tóm tắt các phản hồi thô TikTok Commercial Content Library (có username của tài khoản quảng cáo, có thể là cá nhân) thành
     ../ttccl_query_summary.csv (chỉ đếm, không giữ tên), rồi xoá JSON thô đó — luật: không lưu username người dùng thường.
  2) Chuyển ảnh chụp màn hình (*.png, nặng) khỏi cây Audited sang thư mục media ngoài git, giữ nguyên cấu trúc thư mục con.

Chạy:  python tidy_raw.py
"""
import csv
import json
import re
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ADS = HERE.parent
RAW = ADS / "_raw"
ROOT = HERE.parents[6]
MEDIA = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_other" / "raw_png"
BRAND = re.compile(r"colora(?!d)|ume\s?labs|\baf10\b|didi\s?plums|getcolora", re.I)


def summarize_full():
    rows = []
    for d in ("ttccl_full", "ttccl_runs", "ttccl_other"):
        folder = RAW / d
        if not folder.exists():
            continue
        for f in sorted(folder.glob("*.json")):
            j = json.loads(f.read_text(encoding="utf-8"))
            if "recs" in j:  # ttccl_full / ttccl_other
                recs = j["recs"]
                total, n = j.get("total"), j.get("n", len(recs))
                hits = sum(1 for r in recs if BRAND.search((r.get("name") or "") + " " + (r.get("title") or "")
                                                               + " " + ((r.get("creator") or {}).get("username") or "")))
                rows.append({"source": d, "file": f.name, "query": j.get("query"), "window": j.get("window"), "total_reported": total,
                             "records_retrieved": n, "records_with_brand_text": hits, "errors": json.dumps(j.get("errs") or [], ensure_ascii=False)})
            else:  # ttccl_runs (một trang đầu qua giao diện)
                resp = j.get("response") or {}
                data = resp.get("data") or []
                hits = sum(1 for r in data if BRAND.search((r.get("name") or "") + " " + (r.get("title") or "")))
                rows.append({"source": d, "file": f.name, "query": j.get("name"), "window": f"{j.get('start_ms')}..{j.get('end_ms')} status={j.get('ad_status')}",
                             "total_reported": resp.get("total"), "records_retrieved": len(data), "records_with_brand_text": hits,
                             "errors": json.dumps(j.get("http") if not j.get("ok") else [], ensure_ascii=False)})
    out = ADS / "ttccl_query_summary.csv"
    with open(out, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=["source", "file", "query", "window", "total_reported", "records_retrieved", "records_with_brand_text", "errors"])
        w.writeheader()
        w.writerows(rows)
    print("tóm tắt:", out, len(rows), "dòng")
    for d in ("ttccl_full", "ttccl_runs"):
        shutil.rmtree(RAW / d, ignore_errors=True)
    print("đã xoá JSON thô có username:", "ttccl_full, ttccl_runs")


def move_pngs():
    MEDIA.mkdir(parents=True, exist_ok=True)
    n = 0
    for p in list(RAW.rglob("*.png")):
        dest = MEDIA / p.relative_to(RAW)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(p), str(dest))
        n += 1
    print("đã chuyển", n, "ảnh sang", MEDIA)


if __name__ == "__main__":
    summarize_full()
    move_pngs()
