#!/usr/bin/env python3
"""Đóng gói dữ liệu đọc-được cho từng ô KÊNH × QUÝ để phân tích trục nội dung.

Mỗi ô nhận một gói gồm: danh sách bài trong quý (chữ caption + chữ máy đọc được
trên ảnh) và danh sách "tờ ảnh" để nhìn tận mắt từng bài. Số thứ tự bài trong gói
trùng với số ghi trên từng ô ảnh (`#seq.img`), nên đọc tờ ảnh xong tra ngược ra
bài được ngay.

Gói KHÔNG chứa chỉ số hiệu suất (reach, tương tác) — mục tiêu là đọc THÔNG ĐIỆP
kênh phát ra ở từng giai đoạn, không phải xếp hạng bài nào chạy tốt.

Ví dụ:
    python scripts/social_cell_packets.py
    python scripts/social_cell_packets.py --min-posts 1
"""

from __future__ import annotations

import argparse
import csv
import json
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
HARVEST = raw_dir("Social Data", "Graph Harvest", code=PROJECT)
SHEET_ROOT = raw_dir("Social Data", "_media_cache", "_sheets", code=PROJECT)
DEFAULT_OUT = raw_dir("Social Data", "_media_cache", "_packets", code=PROJECT)


def configure_console() -> None:
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def slug(text: str) -> str:
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE).strip().lower()
    return re.sub(r"[\s_]+", "-", text)[:50] or "x"


def read_csv(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    return list(csv.DictReader(path.open(encoding="utf-8-sig")))


def rel(path: Path) -> str:
    return str(path.relative_to(REPO)).replace("\\", "/")


def main() -> int:
    configure_console()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--harvest", default=str(HARVEST))
    ap.add_argument("--sheets", default=str(SHEET_ROOT))
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    ap.add_argument("--min-posts", type=int, default=1)
    args = ap.parse_args()

    harvest = Path(args.harvest)
    sheet_root = Path(args.sheets)
    out_root = Path(args.out)
    out_root.mkdir(parents=True, exist_ok=True)

    ocr_by_post = {r["post_id"]: r["ocr_text"] for r in read_csv(harvest / "ocr_per_post.csv")}
    manifest = read_csv(harvest / "media_manifest.csv")
    images_by_post: dict[str, list[str]] = defaultdict(list)
    videos_by_post: dict[str, int] = defaultdict(int)
    for r in manifest:
        if r["kind"] == "image":
            images_by_post[r["post_id"]].append(r["path"])
        else:
            videos_by_post[r["post_id"]] += 1

    posts: list[dict] = []
    for csv_path in sorted(harvest.glob("posts_*.csv")):
        for r in read_csv(csv_path):
            posts.append({
                "channel": r["channel"],
                "channel_id": r["channel_id"],
                "platform": r["platform"],
                "post_id": r["post_id"],
                "created_time": r.get("created_time", ""),
                "date": (r.get("created_time") or "")[:10],
                "quarter": r.get("quarter", ""),
                "post_type": r.get("post_type", ""),
                "media_product_type": r.get("media_product_type", ""),
                "permalink": r.get("permalink", ""),
                "text": (r.get("message") or r.get("caption") or "").strip(),
            })

    cells: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for p in posts:
        if p["quarter"]:
            cells[(p["channel"], p["quarter"])].append(p)

    sheets_by_cell: dict[tuple[str, str], dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    for mode in ("read", "gestalt"):
        for r in read_csv(sheet_root / mode / "sheet_index.csv"):
            key = (r["channel"], r["quarter"])
            name = f"{slug(r['channel'])}_{r['quarter']}_p{int(r['sheet_page']):03d}.jpg"
            path = rel(sheet_root / mode / name)
            if path not in sheets_by_cell[key][mode]:
                sheets_by_cell[key][mode].append(path)

    catalog = []
    for (channel, quarter), items in sorted(cells.items()):
        if len(items) < args.min_posts:
            continue
        # thứ tự này PHẢI trùng social_contact_sheet.py để số #seq khớp nhau
        with_image = sorted(
            [p for p in items if images_by_post.get(p["post_id"])],
            key=lambda p: (p["created_time"], p["post_id"]))
        seq_by_post = {p["post_id"]: i for i, p in enumerate(with_image, start=1)}
        items.sort(key=lambda p: (p["created_time"], p["post_id"]))

        mix: dict[str, int] = {}
        for p in items:
            mix[p["post_type"] or "?"] = mix.get(p["post_type"] or "?", 0) + 1

        packet = {
            "channel": channel,
            "quarter": quarter,
            "platform": items[0]["platform"],
            "n_posts": len(items),
            "n_posts_with_image": len(with_image),
            "n_posts_text_only": len(items) - len(with_image),
            "post_type_mix": dict(sorted(mix.items(), key=lambda kv: -kv[1])),
            "read_sheets": sheets_by_cell[(channel, quarter)]["read"],
            "gestalt_sheets": sheets_by_cell[(channel, quarter)]["gestalt"],
            "how_to_read": (
                "Nguồn sự thật là TỜ ẢNH trong read_sheets — mở bằng Read. Caption chỉ là chỗ dựa thứ hai. "
                "Chữ máy đọc trên ảnh nằm riêng ở Graph Harvest/ocr_per_post.csv (sai nhiều, chỉ để tra cứu)."),
            "posts": [
                {
                    "seq": seq_by_post.get(p["post_id"]),
                    "post_id": p["post_id"],
                    "date": p["date"],
                    "type": p["post_type"],
                    "reel": p["media_product_type"],
                    "permalink": p["permalink"],
                    "text": p["text"],
                    "n_images": len(images_by_post.get(p["post_id"], [])),
                    "n_videos": videos_by_post.get(p["post_id"], 0),
                }
                for p in items
            ],
        }

        name = f"{slug(channel)}_{quarter}.json"
        (out_root / name).write_text(json.dumps(packet, ensure_ascii=False, indent=1), encoding="utf-8")
        catalog.append({
            "channel": channel, "quarter": quarter, "platform": packet["platform"],
            "n_posts": packet["n_posts"], "n_read_sheets": len(packet["read_sheets"]),
            "packet": rel(out_root / name),
        })

    (out_root / "catalog.json").write_text(
        json.dumps(catalog, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.stderr.write(f"{len(catalog)} gói (kênh × quý) -> {out_root}\n")
    for c in catalog:
        sys.stderr.write(f"  {c['channel']:<26} {c['quarter']}  {c['n_posts']:>4} bài  "
                         f"{c['n_read_sheets']:>3} tờ đọc\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
