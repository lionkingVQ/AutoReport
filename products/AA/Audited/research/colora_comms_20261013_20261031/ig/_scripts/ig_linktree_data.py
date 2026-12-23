#!/usr/bin/env python3
"""Đọc dữ liệu link của linktr.ee/didiplums từ chính trang (script __NEXT_DATA__) bằng Playwright mặc định.
Ghi bản text gọn vào ig/linktree_didiplums_20261103.txt (ngày đọc + danh sách link theo thứ tự trang)."""
from __future__ import annotations

import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent


def find_repo(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "CLAUDE.md").exists() and (p / "config").is_dir():
            return p
    raise SystemExit("Không tìm thấy gốc repo.")


REPO = find_repo(HERE)
RAW = REPO / "products/AA/scratchpad/colora-comms-20261103/media/ig/_web"
RAW.mkdir(parents=True, exist_ok=True)
OUT_TXT = HERE.parent / "linktree_didiplums_20261103.txt"


def walk(o, path=""):
    """Duyệt JSON, in các dict có khoá 'url' hoặc 'title'."""
    if isinstance(o, dict):
        if ("url" in o and ("title" in o or "type" in o)) or ("title" in o and "position" in o):
            yield path, o
        for k, v in o.items():
            yield from walk(v, f"{path}/{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from walk(v, f"{path}[{i}]")


def main() -> None:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True)
        ctx = b.new_context(viewport={"width": 1280, "height": 1800}, locale="en-US")
        page = ctx.new_page()
        page.goto("https://linktr.ee/didiplums", wait_until="domcontentloaded", timeout=45000)
        try:
            page.wait_for_load_state("networkidle", timeout=15000)
        except Exception:
            pass
        time.sleep(1.5)
        html = page.content()
        nd = page.evaluate("() => { const e = document.getElementById('__NEXT_DATA__'); return e ? e.textContent : null; }")
        page.screenshot(path=str(RAW / "linktree_didiplums_full.png"), full_page=False)
        b.close()
    (RAW / "linktree_didiplums.html").write_text(html, encoding="utf-8")
    if not nd:
        print("Không có __NEXT_DATA__ trong trang.")
        return
    data = json.loads(nd)
    (RAW / "linktree_didiplums_next_data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lines = [f"# linktr.ee/didiplums — đọc {now} (Playwright Chromium mặc định, không đăng nhập)", ""]
    seen = set()
    for path, o in walk(data):
        key = (o.get("id"), o.get("url"), o.get("title"))
        if key in seen:
            continue
        seen.add(key)
        keep = {k: o.get(k) for k in ("id", "type", "title", "url", "position", "locked", "createdAt", "updatedAt", "modifiedAt", "badge", "context") if k in o}
        lines.append(json.dumps(keep, ensure_ascii=False))
    OUT_TXT.write_text("\n".join(lines), encoding="utf-8")
    print("Đã ghi", OUT_TXT, "—", len(lines) - 2, "mục")


if __name__ == "__main__":
    main()
