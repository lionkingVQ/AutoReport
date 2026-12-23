#!/usr/bin/env python3
"""Đo SỐ DÒNG chữ THẬT SỰ hiện trên ảnh — bằng trình duyệt, không bằng ước lượng.

VÌ SAO PHẢI ĐO THẬT. Engine có sẵn một bộ ước lượng bề rộng chữ (`estimate_caption_overflow`)
và bộ đó báo **mọi caption đều 1 dòng**, trong khi ảnh xuất ra có khung 2 dòng rõ ràng. Ước
lượng nhân số ký tự với một hệ số, không mô phỏng chỗ ngắt dòng thật của trình duyệt — nên nó
sai cả hai chiều: bỏ sót chỗ tràn thật, và gắn cờ tràn ở chỗ không tràn.

Số dòng lệch nhau giữa các khung là lỗi thấy bằng mắt ngay: chế độ "cơ bản" bán chính cái
đồng đều, mà tiêu đề khung này 1 dòng khung kia 2 dòng thì cả dải chữ nhấp nhô.

Cách đo: mở đúng file HTML mà engine vừa dựng, đọc `chiều cao / chiều cao một dòng` của phần
tử chữ sau khi trình duyệt đã dàn xong. Đây là con số người xem thật sự nhìn thấy.

Cần Playwright. Không có thì trả rỗng và nói rõ là CHƯA ĐO ĐƯỢC — không đoán, không im lặng
cho qua (cổng sẽ đọc trạng thái đó và tự quyết).

    python scripts/aso_listing/measure.py --job 2026-08-en --product MA
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from common import ContractError, contract, job_dir, read_json, say, write_json
import product  # noqa: E402

# Ưu tiên lớp ngữ nghĩa của khuôn; lùi dần về thẻ tiêu đề nếu khuôn đổi tên lớp.
PROBE_JS = """() => {
  const pick = (sels) => { for (const s of sels) { const e = document.querySelector(s);
      if (e && e.textContent.trim()) return e; } return null; };
  const read = (e) => {
    if (!e) return null;
    const cs = getComputedStyle(e);
    const lh = parseFloat(cs.lineHeight);
    const h = e.getBoundingClientRect().height;
    if (!lh || !h) return null;
    return { text: e.textContent.trim(), lines: Math.max(1, Math.round(h / lh)),
             height: Math.round(h), line_height: Math.round(lh),
             font_size: Math.round(parseFloat(cs.fontSize)) };
  };
  return {
    headline: read(pick(['.headline', '.caption-headline', 'h1'])),
    subcaption: read(pick(['.subcaption', '.caption-sub', 'h2'])),
  };
}"""


def measure(job: str, code: str) -> dict:
    jdir = job_dir(job, code=code)
    scratch = jdir / "scratch"
    htmls = sorted(scratch.glob("*.html"))
    if not htmls:
        raise ContractError(f"Không thấy file HTML nào trong {scratch} — chạy build trước.")

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return {"measured": False,
                "why": "chưa có Playwright — cài bằng: pip install playwright "
                       "&& python -m playwright install chromium",
                "frames": []}

    plan = read_json(jdir / contract()["output"]["plan_name"])
    size_of = {}
    for st in plan["stores"]:
        for dev in st["devices"]:
            size_of[f"{st['store']}_{dev['device']}"] = (dev["width"], dev["height"])

    rows = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for path in htmls:
            slot = next((k for k in size_of if f"_{k}_" in path.name), None)
            w, h = size_of.get(slot, (1290, 2796))
            page = browser.new_page(viewport={"width": w, "height": h})
            page.goto(path.resolve().as_uri(), wait_until="load")
            page.wait_for_function("!document.fonts || document.fonts.status === 'loaded'",
                                   timeout=15000)
            page.wait_for_timeout(220)
            got = page.evaluate(PROBE_JS)
            page.close()
            m = re.search(r"_(\d{2})-", path.name)
            rows.append({
                "file": path.name,
                "slot": slot or "?",
                "order": int(m.group(1)) if m else None,
                "headline": got.get("headline"),
                "subcaption": got.get("subcaption"),
            })
        browser.close()
    return {"measured": True, "frames": rows}


def main() -> int:
    ap = argparse.ArgumentParser(description="Đo số dòng chữ thật trên bản dựng")
    ap.add_argument("--job", required=True)
    ap.add_argument("--product")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    code = args.product or product.focus()
    res = measure(args.job, code)
    write_json(job_dir(args.job, code=code) / "measure.json", res)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
        return 0
    if not res["measured"]:
        say(f"CHƯA ĐO ĐƯỢC — {res['why']}")
        return 0
    by_slot: dict[str, list] = {}
    for r in res["frames"]:
        by_slot.setdefault(r["slot"], []).append(r)
    for slot, rows in sorted(by_slot.items()):
        say(slot)
        for r in sorted(rows, key=lambda x: x["order"] or 0):
            hl = (r["headline"] or {}).get("lines")
            sl = (r["subcaption"] or {}).get("lines")
            say(f"  {r['order']:02d}  tiêu đề {hl} dòng · phụ đề {sl} dòng   "
                f"{(r['headline'] or {}).get('text','')!r}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ContractError as exc:
        print(f"[aso-listing] DỪNG — {exc}", file=sys.stderr)
        raise SystemExit(2)
