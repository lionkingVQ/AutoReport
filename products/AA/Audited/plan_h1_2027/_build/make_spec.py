#!/usr/bin/env python3
"""Dựng sheet_spec.json (3 tab của sheet "AA 2027") từ nguyên liệu đã chốt ở các phase trước.

Chạy:  python -I -X utf8 make_spec.py            (ghi _build/sheet_spec.json)
Không gọi mạng, không đụng Google Sheets; chỉ đọc CSV/JSON/markdown trong products/AA/Audited/plan_h1_2027/.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from spec_lib import Registry  # noqa: E402
from src_loader import Data  # noqa: E402
from content_tab1 import build_tab1  # noqa: E402
from content_tab2 import build_tab2  # noqa: E402
from content_tab3 import build_tab3  # noqa: E402

SPREADSHEET_ID = "1Kgjn9X4o0eMh9jytdrPOZXBcWmCEoxTSvNK43B9Iv_w"


def main():
    D = Data()
    reg = Registry()
    t1 = build_tab1(reg, D)
    t2 = build_tab2(reg, D)
    t3 = build_tab3(reg, D)
    spec = dict(
        spreadsheet_id=SPREADSHEET_ID,
        protected_tabs=["Trang tính1"],
        tabs=[t1.to_spec(), t2.to_spec(), t3.to_spec()],
        registry={k: {"tab": v[0], "row": v[1]} for k, v in reg.rows.items()},
    )
    out = os.path.join(HERE, "sheet_spec.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(spec, f, ensure_ascii=False, indent=1)
    n_cells = sum(len(r["cells"]) for t in spec["tabs"] for r in t["rows"])
    print(json.dumps({
        "spec": out,
        "tabs": [(t["name"], len(t["rows"])) for t in spec["tabs"]],
        "cells": n_cells,
        "size_kb": round(os.path.getsize(out) / 1024),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
