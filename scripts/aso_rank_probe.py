#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo thứ hạng app trên kết quả tìm kiếm App Store, theo lưới từ khoá × cửa hàng.

Vì sao có script này: báo cáo ASO khẳng định "app không xuất hiện trên từ khoá X ở thị
trường Y". Trước đây phép đo đó chạy một lần rồi biến mất cùng phiên làm việc, nên không ai
kiểm lại được và cũng không nghiệm thu được sau khi sửa hồ sơ. Script này biến phép đo
thành thứ chạy lại được: cùng một file khai lưới, cùng một tham số truy vấn, kết quả đổ ra
CSV theo ngày trong `products/<MÃ>/Raw Data/UA/ASO/Keyword Rank/`.

Nguồn: iTunes Search API công khai (`entity=software`, `limit=200`). Hệ quả của limit=200:
"không có mặt" nghĩa là NGOÀI TOP 200, không phải không tồn tại — cột `rank_*` để trống
đúng nghĩa đó. API này không trả lượng tìm kiếm, nên thứ hạng KHÔNG có trọng số theo
lượng người gõ; đừng cộng gộp các ô rồi đọc như một chỉ số duy nhất.

Chạy chậm có chủ đích (giãn nhịp + lùi thời gian khi bị chặn) — Apple trả 403/429 nếu dồn.

Dùng:
    python scripts/aso_rank_probe.py --product AA --grid config/aso_keyword_grid_art.json
    python scripts/aso_rank_probe.py --product AA --grid <file> --out-tag 2026-10-12
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import raw_dir  # noqa: E402

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
API = "https://itunes.apple.com/search"


def search(term: str, country: str, limit: int = 200) -> dict:
    url = f"{API}?term={urllib.parse.quote(term)}&country={country}&entity=software&limit={limit}"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=45).read().decode("utf-8", "replace"))


def load_grid(path: Path) -> tuple[dict, list]:
    """File lưới: {"apps": {"<trackId>": "<tên>"}, "blocks": [{"markets": [...], "keywords": [[kw, vai_trò], ...]}]}"""
    cfg = json.loads(path.read_text(encoding="utf-8"))
    cells = []
    for blk in cfg["blocks"]:
        for cc in blk["markets"]:
            for kw in blk["keywords"]:
                term, role = (kw if isinstance(kw, list) else [kw, ""])
                cells.append((cc, term, role))
    return cfg["apps"], cells


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="Mã sản phẩm (bắt buộc khi có nhiều sản phẩm hoạt động)")
    ap.add_argument("--grid", required=True, help="File JSON khai lưới từ khoá × thị trường")
    ap.add_argument("--out-tag", default=date.today().isoformat(), help="Hậu tố ngày cho tên file")
    ap.add_argument("--sleep", type=float, default=2.2, help="Giây nghỉ giữa hai truy vấn")
    args = ap.parse_args()

    apps, cells = load_grid(Path(args.grid))
    print(f"lưới: {len(cells)} ô · {len(apps)} app", flush=True)

    rows, wait = [], args.sleep
    for n, (cc, term, role) in enumerate(cells, 1):
        rec = {"measure_date": args.out_tag, "country": cc, "keyword": term,
               "keyword_role": role, "measured": 0, "n_results": None, "err": ""}
        for attempt in range(4):
            try:
                res = (search(term, cc) or {}).get("results") or []
                rec["measured"] = 1
                rec["n_results"] = len(res)
                for tid, name in apps.items():
                    rec["rank_" + name] = next(
                        (i + 1 for i, x in enumerate(res) if str(x.get("trackId")) == str(tid)), None)
                rec["top10"] = " | ".join((x.get("trackName") or "")[:60] for x in res[:10])
                wait = max(args.sleep, wait * 0.8)
                break
            except Exception as e:  # noqa: BLE001
                rec["err"] = f"{type(e).__name__}: {e}"[:150]
                wait = min(45.0, wait * 2.1)
                time.sleep(wait)
        rows.append(rec)
        if n % 20 == 0:
            print(f"  {n}/{len(cells)} · đo được {sum(r['measured'] for r in rows)} · nghỉ {wait:.1f}s", flush=True)
        time.sleep(wait)

    out = raw_dir("UA", "ASO", "Keyword Rank", code=args.product, ensure=True)
    names = list(apps.values())
    cols = (["measure_date", "country", "keyword", "keyword_role", "measured", "n_results"]
            + ["rank_" + n for n in names] + ["top10", "err"])
    path = out / f"KeywordRank_iOS_{Path(args.grid).stem}_{args.out_tag}.csv"
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    ok = sum(r["measured"] for r in rows)
    print(f"xong: {len(rows)} ô, đo được {ok}, không đo được {len(rows) - ok} → {path}")
    return 0 if ok == len(rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
