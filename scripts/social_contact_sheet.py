#!/usr/bin/env python3
"""Ghép ảnh bài social thành "tờ" để đọc bằng mắt theo từng kênh × quý.

Hai chế độ:
  * `--mode read` (mặc định) — 4 ảnh/tờ, mỗi ô lớn gần bằng ảnh gốc nên ĐỌC ĐƯỢC
    chữ nằm trên ảnh. Đây là lớp đọc chính: phủ toàn bộ bài, không lấy mẫu.
  * `--mode gestalt` — 24 ảnh/tờ, ô nhỏ, dùng để nhìn tổng thể diện mạo một quý
    (bảng màu, bố cục, mức độ lặp mô-típ) chứ không để đọc chữ.

Mỗi ô ghi `#<số bài>.<số ảnh trong bài>` + ngày đăng, tra ngược qua sheet_index.csv.
Số thứ tự bài trong một ô = vị trí sau khi sắp theo (ngày đăng, post_id) — trùng
với thứ tự trong gói dữ liệu của `social_cell_packets.py`.

Ví dụ:
    python scripts/social_contact_sheet.py --mode read
    python scripts/social_contact_sheet.py --mode gestalt
    python scripts/social_contact_sheet.py --mode read --channel "FB <tên kênh>"
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

REPO = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = raw_dir("Social Data", "Graph Harvest", "media_manifest.csv", code=PROJECT)
SHEET_ROOT = raw_dir("Social Data", "_media_cache", "_sheets", code=PROJECT)

MODES = {
    # mode: (cols, rows, tile_px, max_images_per_post)
    "read": (2, 2, 760, 3),
    "gestalt": (6, 4, 320, 1),
}

BG = (248, 248, 248)
TILE_BG = (255, 255, 255)
LABEL_BG = (28, 28, 28)
LABEL_FG = (255, 255, 255)


def configure_console() -> None:
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def load_font(size: int):
    from PIL import ImageFont
    for candidate in (
        "C:/Windows/Fonts/arial.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        try:
            return ImageFont.truetype(candidate, size)
        except Exception:
            continue
    return ImageFont.load_default()


def slug(text: str) -> str:
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE).strip().lower()
    return re.sub(r"[\s_]+", "-", text)[:50] or "x"


def main() -> int:
    configure_console()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--manifest", default=str(DEFAULT_MANIFEST))
    ap.add_argument("--mode", choices=sorted(MODES), default="read")
    ap.add_argument("--out", default="")
    ap.add_argument("--channel", default="", help="lọc theo tên kênh (khớp một phần)")
    ap.add_argument("--cols", type=int, default=0)
    ap.add_argument("--rows", type=int, default=0)
    ap.add_argument("--tile", type=int, default=0)
    ap.add_argument("--max-per-post", type=int, default=0)
    args = ap.parse_args()

    from PIL import Image, ImageDraw

    cols, rows, tile, max_per_post = MODES[args.mode]
    cols = args.cols or cols
    rows = args.rows or rows
    tile = args.tile or tile
    max_per_post = args.max_per_post or max_per_post

    manifest_path = Path(args.manifest)
    if not manifest_path.is_absolute():
        manifest_path = REPO / manifest_path
    records = list(csv.DictReader(manifest_path.open(encoding="utf-8-sig")))
    if args.channel:
        records = [r for r in records if args.channel.lower() in r["channel"].lower()]

    images_by_post: dict[str, list[str]] = defaultdict(list)
    meta_by_post: dict[str, dict] = {}
    for r in records:
        if r["kind"] != "image":
            continue
        images_by_post[r["post_id"]].append(r["path"])
        meta_by_post.setdefault(r["post_id"], r)

    cells: dict[tuple[str, str], list[str]] = defaultdict(list)
    for pid, meta in meta_by_post.items():
        cells[(meta["channel"], meta["quarter"])].append(pid)
    for key in cells:
        cells[key].sort(key=lambda pid: (meta_by_post[pid]["created_time"], pid))

    out_root = Path(args.out) if args.out else SHEET_ROOT / args.mode
    out_root.mkdir(parents=True, exist_ok=True)
    font = load_font(20 if tile >= 600 else 15)
    header_font = load_font(22 if tile >= 600 else 16)
    per_sheet = cols * rows
    label_h = 30 if tile >= 600 else 22
    header_h = 38 if tile >= 600 else 30

    index_rows: list[dict] = []
    sheets = 0

    for (channel, quarter), post_ids in sorted(cells.items()):
        tiles: list[dict] = []
        for seq, pid in enumerate(post_ids, start=1):
            meta = meta_by_post[pid]
            for j, path in enumerate(images_by_post[pid][:max_per_post], start=1):
                tiles.append({
                    "post_id": pid, "post_seq": seq, "img_idx": j,
                    "date": (meta["created_time"] or "")[:10], "path": path,
                })

        for start in range(0, len(tiles), per_sheet):
            chunk = tiles[start:start + per_sheet]
            page = start // per_sheet + 1
            n_rows = (len(chunk) + cols - 1) // cols
            width = cols * tile
            height = n_rows * (tile + label_h) + header_h
            sheet = Image.new("RGB", (width, height), BG)
            draw = ImageDraw.Draw(sheet)
            draw.rectangle([0, 0, width, header_h], fill=LABEL_BG)
            draw.text((10, header_h // 2 - 11), f"{channel} — {quarter} — tờ {page}",
                      fill=LABEL_FG, font=header_font)

            for i, item in enumerate(chunk):
                col, row = i % cols, i // cols
                x, y = col * tile, header_h + row * (tile + label_h)
                draw.rectangle([x, y, x + tile, y + tile], fill=TILE_BG, outline=(225, 225, 225))
                src = REPO / item["path"] if not Path(item["path"]).is_absolute() else Path(item["path"])
                try:
                    with Image.open(src) as img:
                        img = img.convert("RGB")
                        img.thumbnail((tile - 8, tile - 8), Image.LANCZOS)
                        sheet.paste(img, (x + (tile - img.width) // 2, y + (tile - img.height) // 2))
                except Exception:
                    draw.text((x + 12, y + tile // 2), "[không mở được ảnh]",
                              fill=(200, 60, 60), font=font)
                label = f"#{item['post_seq']}.{item['img_idx']}   {item['date']}"
                draw.rectangle([x, y + tile, x + tile, y + tile + label_h], fill=LABEL_BG)
                draw.text((x + 8, y + tile + (label_h - 20) // 2), label, fill=LABEL_FG, font=font)
                index_rows.append({
                    "channel": channel, "quarter": quarter, "mode": args.mode,
                    "sheet_page": page, "post_seq": item["post_seq"],
                    "img_idx": item["img_idx"], "post_id": item["post_id"],
                    "created_time": item["date"], "asset_path": item["path"],
                })

            dest = out_root / f"{slug(channel)}_{quarter}_p{page:03d}.jpg"
            sheet.save(dest, quality=90)
            sheets += 1

    index_csv = out_root / "sheet_index.csv"
    with index_csv.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=[
            "channel", "quarter", "mode", "sheet_page", "post_seq", "img_idx",
            "post_id", "created_time", "asset_path"])
        writer.writeheader()
        writer.writerows(index_rows)

    sys.stderr.write(f"[{args.mode}] {sheets} tờ / {len(cells)} ô (kênh × quý) -> {out_root}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
