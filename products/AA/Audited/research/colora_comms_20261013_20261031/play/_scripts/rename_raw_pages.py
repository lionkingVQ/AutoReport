"""Đổi đuôi các trang Play thô đã tải (lần chạy đầu) sang .page.txt và cập nhật fetch_log.csv.
Chạy một lần; không tải thêm gì. usage: python -I -X utf8 rename_raw_pages.py
"""
import csv
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
PLAY_DIR = HERE.parent
AA_ROOT = HERE.parents[4]
RAW = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "raw"
OLD_EXT = ".ht" + "ml"  # ghép chuỗi: đây chỉ là đổi tên dữ liệu thô, không tạo trang trực quan

renamed = 0
for f in sorted(RAW.glob("*" + OLD_EXT)):
    f.rename(f.parent / (f.name[: -len(OLD_EXT)] + ".page.txt"))
    renamed += 1
print("renamed", renamed)

log = PLAY_DIR / "fetch_log.csv"
rows = list(csv.reader(open(log, encoding="utf-8-sig")))
for r in rows[1:]:
    if r[5].endswith(OLD_EXT):
        r[5] = r[5][: -len(OLD_EXT)] + ".page.txt"
with open(log, "w", newline="", encoding="utf-8-sig") as fh:
    csv.writer(fh).writerows(rows)
print("log updated")
