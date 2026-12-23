#!/usr/bin/env python3
"""Tách THAO TÁC GIAN HÀNG vs SỰ KIỆN NGOÀI cho tab ASO — cùng luật bằng chứng như tab Paid.

ops = có BẢN GHI thao tác:
    - ghi chú phát hành nằm sẵn trong bản xuất Play (Started/Increased/Halted rollout)
    - bản ghi cài đặt gian hàng (thử nghiệm trang sản phẩm, sự kiện in-app)
    - so hai lần chụp gian hàng (tiêu đề, mô tả, ảnh, icon đổi giữa hai mốc chụp)
    -> ba nguồn sau khai ở Portfolio/Reports/UA/weekly/<tuần>/week-notes.json -> aso_ops

obs = sự kiện ngoài / mốc chưa chốt ngày:
    kỳ thi, nghỉ lễ, mùa vụ, thứ mình không kiểm soát, hoặc thao tác mà bằng chứng
    chỉ chặn được "trước ngày X" -> KHÔNG được gắn mốc "đã triển khai" vào một tuần.

Khoá lát: "MÃDỰÁN|Store|ThịTrường", dùng * cho "mọi".

Chạy:
    python scripts/ua_weekly/ops_aso.py --week 2026-W28
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

from common import REPORT_DIR, utf8_stdout
from notes import load as load_notes
from period import Period
from period import iso_week as iso

utf8_stdout()

SRC_RELEASE = "ghi chú phát hành trong dữ liệu Play"


def weeks_of(spec: str) -> list:
    """Một ngày, hoặc một khoảng "a..b" -> danh sách tuần ISO mà nó phủ."""
    if ".." not in spec:
        return [iso(date.fromisoformat(spec))]
    a, b = (x.strip() for x in spec.split("..", 1))
    d0, d1 = date.fromisoformat(a), date.fromisoformat(b)
    out, cur = [], d0
    while cur <= d1 and len(out) <= 60:
        w = iso(cur)
        if w not in out:
            out.append(w)
        cur += timedelta(days=1)
    return out


def dlabel(spec: str) -> str:
    """Nhãn ngày ngắn để in lên bảng: bỏ phần năm."""
    if ".." not in spec:
        return spec[5:]
    a, b = (x.strip() for x in spec.split("..", 1))
    return f"{a[5:]}..{b[5:]}"


def build(P: Period, nt: dict, slices_path: Path) -> dict:
    ops = defaultdict(list)
    obs = defaultdict(list)

    def add(bucket, key, spec, label, detail, src):
        bucket[key].append({"date": dlabel(spec), "weeks": weeks_of(spec), "short": label,
                            "detail": detail, "src": src})

    # 1. ghi chú phát hành do chính bản xuất của store mang theo
    if slices_path.exists():
        sl = json.loads(slices_path.read_text(encoding="utf-8"))
        for r in sl.get("releases", []):
            add(ops, f"{r.get('product', '*')}|{r.get('platform', 'Android')}|*",
                r["date"], r["label"], r.get("raw", ""), SRC_RELEASE)

    # 2. thao tác + sự kiện khai trong sổ ghi chú của tuần
    for it in nt.get("aso_ops") or []:
        for m in it.get("markets") or ["*"]:
            add(ops, f"{it.get('product', '*')}|{it.get('platform', '*')}|{m}",
                it["date"], it["label"], it.get("detail", ""), it.get("src", ""))
    for it in nt.get("aso_obs") or []:
        for m in it.get("markets") or ["*"]:
            add(obs, f"{it.get('product', '*')}|{it.get('platform', '*')}|{m}",
                it["date"], it["label"], it.get("detail", ""), it.get("src", ""))

    for k in list(ops):
        ops[k] = sorted(ops[k], key=lambda z: z["date"], reverse=True)
    for k in list(obs):
        obs[k] = sorted(obs[k], key=lambda z: z["date"], reverse=True)
    return {"ops": dict(ops), "obs": {k: v for k, v in obs.items() if v}}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Thao tác vs sự kiện ngoài của tab ASO")
    ap.add_argument("--week", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    P = Period.from_iso_week(a.week) if a.week else Period.latest_complete()
    nt = load_notes(P.label)
    OUT = Path(a.out) if a.out else (REPORT_DIR / P.label)
    OUT.mkdir(parents=True, exist_ok=True)
    res = build(P, nt, OUT / "aso_slices.json")
    p = OUT / "aso_ops.json"
    p.write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
    no = sum(len(v) for v in res["ops"].values())
    nb = sum(len(v) for v in res["obs"].values())
    print(f"Ghi {p} | {no} thao tác | {nb} sự kiện/quan sát")
    for k in sorted(res["ops"]):
        print(f"  {k:20s} {len(res['ops'][k])} mục · gần nhất: {res['ops'][k][0]['short'][:50]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
