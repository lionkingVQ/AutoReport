#!/usr/bin/env python3
"""Ghép template + data + diễn giải thành 1 trang artifact tự chứa.

Đầu vào:
  scratchpad/competitor_artifact.json    ← scripts/competitor_analysis.py
  scratchpad/competitor_narrative.json   ← phần diễn giải (người/agent viết)
  scripts/templates/competitor_report.html + competitor_charts.js + competitor_render.js

Chạy:
    python scripts/competitor_report_build.py
    python scripts/competitor_report_build.py --out Reports/Visual/global/2026/07/ten-file.html
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import focus, reports_dir  # noqa: E402

PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

REPO = Path(__file__).resolve().parents[1]
TPL = REPO / "scripts" / "templates"
DEFAULT_OUT = (reports_dir("Visual", "global", "2026", "07", code=PROJECT)
               / "global_visual_competitors_20260731_change-impact-5markets.html")


def safe_json(obj) -> str:
    """JSON nhúng được vào <script type=application/json> (không tạo chuỗi </script>)."""
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--data", default="scratchpad/competitor_artifact.json")
    ap.add_argument("--narrative", default="scratchpad/competitor_narrative.json")
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    a = ap.parse_args()

    html = (TPL / "competitor_report.html").read_text(encoding="utf-8")
    charts = (TPL / "competitor_charts.js").read_text(encoding="utf-8")
    render = (TPL / "competitor_render.js").read_text(encoding="utf-8")

    data = json.loads((REPO / a.data).read_text(encoding="utf-8"))

    # --narrative nhận nhiều file, phẩy: global trước, per-market sau (merge nông theo market)
    nar = {"global": {}, "markets": {}}
    for part in a.narrative.split(","):
        part = part.strip()
        if not part:
            continue
        pth = REPO / part
        if not pth.exists():
            print(f"[!] bỏ qua {part} (không có file)")
            continue
        chunk = json.loads(pth.read_text(encoding="utf-8"))
        nar["global"].update(chunk.get("global") or {})
        for mk, v in (chunk.get("markets") or {}).items():
            nar["markets"].setdefault(mk, {}).update(v)
        # file dạng {"JP": {...}} cũng nhận
        for mk in ("JP", "VN", "TW", "ID", "US"):
            if mk in chunk and isinstance(chunk[mk], dict):
                nar["markets"].setdefault(mk, {}).update(chunk[mk])
    print(f"[diễn giải] global {len(nar['global'])} khối · market: {', '.join(sorted(nar['markets'])) or 'chưa có'}")

    out_html = (html
                .replace("/*__DATA__*/", safe_json(data))
                .replace("/*__NARRATIVE__*/", safe_json(nar))
                .replace("/*__CHARTS__*/", charts)
                .replace("/*__RENDER__*/", render))

    out = Path(a.out)
    if not out.is_absolute():
        out = REPO / out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(out_html, encoding="utf-8")
    print(f"[xuất] {out.relative_to(REPO)} ({out.stat().st_size / 1024 / 1024:.2f} MB)")

    # kiểm tra thô: không còn placeholder, JSON parse được
    left = [p for p in ("/*__DATA__*/", "/*__NARRATIVE__*/", "/*__CHARTS__*/", "/*__RENDER__*/") if p in out_html]
    if left:
        print("[!] còn placeholder chưa thay:", left)
        return 1
    print(f"[ok] {len(data.get('events', []))} sự kiện, "
          f"{sum(len(v) for v in data.get('spikes', {}).values())} app có đột biến, "
          f"{len(data.get('per_market', {}))} thị trường")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
