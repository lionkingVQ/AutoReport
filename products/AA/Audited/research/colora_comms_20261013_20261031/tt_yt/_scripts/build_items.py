#!/usr/bin/env python3
"""Dựng items.csv (UTF-8 có BOM) và result.json của nhóm tt_yt từ MỘT nguồn dữ liệu duy nhất (danh sách ITEMS bên dưới),
để CSV và JSON luôn khớp nhau. Không gọi mạng. Cửa sổ: 2026-10-13T00:00:00Z .. 2026-10-31T23:59:59Z.

Chạy: python -I -X utf8 build_items.py   (đọc result_meta.json cùng thư mục để lấy phần headline/absences/blocked/... nếu có)
"""
from __future__ import annotations

import csv
import datetime as dt
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
REPO = HERE.parents[6]
M = "products/AA/scratchpad/colora-comms-20261103/media/tt_yt"
A = "products/AA/Audited/research/colora_comms_20261013_20261031/tt_yt"
W0 = dt.datetime(2026, 10, 13, 0, 0, 0, tzinfo=dt.timezone.utc)
W1 = dt.datetime(2026, 10, 31, 23, 59, 59, tzinfo=dt.timezone.utc)


def parse(d: str) -> dt.datetime:
    return dt.datetime.strptime(d, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)


def tt_paths(vid: str, extra: list[str] | None = None) -> list[str]:
    p = [
        f"{M}/sheets/sheet_tt_{vid}_1.jpg",
        f"{M}/extract/tt_{vid}/manifest.json",
        f"{M}/extract/whisper_auto_tt_{vid}.json",
        f"{M}/videos/tt_{vid}.mp4",
        f"{M}/videos/tt_{vid}.info.json",
    ]
    return p + (extra or [])


import runpy

ITEMS: list[dict] = runpy.run_path(str(HERE / "items_data.py"))["ITEMS"]


def finalize(it: dict) -> dict:
    d = parse(it["date_utc"])
    inw = W0 <= d <= W1
    it["in_window"] = inw
    nearest = min(abs((d - W0).total_seconds()), abs((d - W1).total_seconds())) / 3600
    it["boundary_flag"] = nearest <= 12
    it["date_basis"] = it.get("date_basis") or "ngày đăng (UTC)"
    return it


def main() -> int:
    items = [finalize(dict(i)) for i in ITEMS]
    # CSV: đúng thứ tự cột yêu cầu
    cols = ["id", "date_utc", "in_window", "kind", "url", "summary", "text_seen", "metrics", "mentions_colora",
            "cta_offer", "tier", "evidence_paths", "note"]
    with (OUT / "items.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for i in items:
            note = i.get("note", "")
            if i["boundary_flag"]:
                note = (note + " " if note else "") + "[boundary_flag=true: cách biên cửa sổ ≤ 12 giờ]"
            w.writerow([
                i["id"], i["date_utc"], "true" if i["in_window"] else "false", i["kind"], i["url"], i["summary"],
                i.get("text_seen", ""), i.get("metrics", ""), i.get("mentions_colora", "unknown"), i.get("cta_offer", ""),
                i["tier"], " | ".join(i.get("evidence_paths", [])), note,
            ])
    print("items.csv", len(items))
    meta_path = HERE / "result_meta.json"
    if meta_path.exists():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        def jtrim(i: dict) -> dict:
            d = {k: i[k] for k in ("id", "date_utc", "in_window", "kind", "url", "summary", "tier") if k in i}
            d |= {k: i[k] for k in ("text_seen", "metrics", "mentions_colora", "cta_offer", "evidence_paths", "note",
                                    "boundary_flag", "date_basis") if k in i}
            ts = d.get("text_seen", "")
            if len(ts) > 650:  # bản đầy đủ nằm trong items.csv; JSON giữ phần đầu để gọn
                d["text_seen"] = ts[:650].rstrip() + " … (đủ chữ trong items.csv)"
            d["evidence_paths"] = d.get("evidence_paths", [])[:5]
            return d

        meta["items"] = [jtrim(i) for i in items]
        meta["coverage"]["items_in_window"] = sum(1 for i in items if i["in_window"])
        (OUT / "result.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
        print("result.json written; in_window =", meta["coverage"]["items_in_window"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
