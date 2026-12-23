#!/usr/bin/env python3
"""Rút phần diễn giải theo thị trường từ journal của workflow competitor-market-analysis.

Workflow trả về bản diễn giải đã qua phản biện cho mỗi thị trường. Script này đọc journal,
lấy bản `fixed` (sau phản biện) nếu có, không thì lấy bản gốc, rồi ghi ra file narrative
mà scripts/competitor_report_build.py nạp được.

Chạy:
    python scripts/competitor_narrative_from_workflow.py --run wf_1c62b6ec-2b7
    python scripts/competitor_narrative_from_workflow.py --journal <đường dẫn journal.jsonl>
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import market_codes, asc_name_map  # noqa: E402

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

REPO = Path(__file__).resolve().parents[1]
WF_ROOT = Path.home() / ".claude" / "projects" / "d--mazii-strategy"
MARKETS = market_codes()


def norm_market(v: str) -> str | None:
    v = (v or "").strip().upper()
    for mk in MARKETS:
        if v.startswith(mk) or f"({mk})" in v:
            return mk
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default="", help="Run ID (wf_...) — tự tìm journal trong ~/.claude")
    ap.add_argument("--journal", default="", help="Đường dẫn journal.jsonl cụ thể")
    ap.add_argument("--out", default="scratchpad/competitor_narrative_markets.json")
    ap.add_argument("--cross-out", default="scratchpad/competitor_cross_market.md")
    a = ap.parse_args()

    journals: list[Path] = []
    if a.journal:
        journals = [Path(a.journal)]
    else:
        pattern = f"**/workflows/{a.run}/journal.jsonl" if a.run else "**/workflows/*/journal.jsonl"
        journals = sorted(WF_ROOT.glob(pattern), key=lambda p: p.stat().st_mtime, reverse=True)
    if not journals:
        print("Không tìm thấy journal.jsonl nào.")
        return 1
    jp = journals[0]
    print(f"[đọc] {jp}")

    raw: dict[str, dict] = {}
    fixed: dict[str, dict] = {}
    cross = ""
    for line in jp.read_text(encoding="utf-8").splitlines():
        try:
            d = json.loads(line)
        except Exception:  # noqa: BLE001
            continue
        r = d.get("result")
        if isinstance(r, str) and len(r) > 400:
            cross = r
            continue
        if not isinstance(r, dict):
            continue
        if "fixed" in r:                                   # kết quả bước phản biện
            mk = norm_market(r.get("market") or (r.get("fixed") or {}).get("market", ""))
            if mk:
                fixed[mk] = r["fixed"]
                n_issue = len(r.get("issues") or [])
                print(f"  {mk}: bản đã sửa sau phản biện ({n_issue} lỗi được nêu)")
        elif "verdict" in r:                               # kết quả bước đọc thị trường
            mk = norm_market(r.get("market", ""))
            if mk:
                raw[mk] = r
    out: dict[str, dict] = {}
    for mk in MARKETS:
        nar = fixed.get(mk) or raw.get(mk)
        if not nar:
            continue
        nar = {k: v for k, v in nar.items() if k not in ("market", "key_numbers")}
        out[mk] = nar
    if not out:
        print("Không rút được bản diễn giải nào.")
        return 1
    p = REPO / a.out
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"markets": out}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[xuất] {p.relative_to(REPO)} — {', '.join(sorted(out))}")
    if cross:
        pc = REPO / a.cross_out
        pc.write_text(cross, encoding="utf-8")
        print(f"[xuất] {pc.relative_to(REPO)} ({len(cross)} ký tự tổng hợp cross-market)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
