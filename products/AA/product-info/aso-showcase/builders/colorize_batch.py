"""Tô thêm tranh cho vòng 22/10 tối (mỗi tranh chỉ xuất hiện 1 lần trong cả bộ): ghi ra art_new/ rồi chép sang art/ (KHÔNG ghi đè file đang có).
 - lion, rabbit, mug, waffle, kasbah: bản bộ màu chấm tay gốc + bản nét (colorize_art.build)
 - girl: bản "fix" — sửa bộ màu cho hợp lý (chân kia là da, không phải quần xanh rêu; hai mảng tường cùng họ tím nhạt; bờ ghế cát-đào)
Chạy: PYTHONIOENCODING=utf-8 python colorize_batch.py [mã ...]
"""
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import colorize_art as ca  # noqa: E402

NEW = HERE / "art_new"
NEW.mkdir(exist_ok=True)
ca.OUT = NEW
SRC0 = ca.SRC

BASE = ["3210010001", "3190030001", "1710140001", "2830260001", "2880040001"]

GIRL_FIX = {
    "2": "#E6DCF6", "3": "#D8CBF0",                  # hai mảng tường: cùng họ tím nhạt (góc tường có bóng)
    "8": "#F3CDB5",                                   # chân còn lại = da (trước đây xanh rêu như quần dài)
    "7": "#E7C3A2", "17": "#D8A98C", "18": "#F0DCC2", "21": "#E8CBAA", "22": "#EBD8BC",   # bờ ghế: gam cát-đào thay cho xanh sage/nâu hồng/xanh dương
    "24": "#EBDDAE",                                  # túi hoodie bơ nhạt (thay xanh chanh)
}


def build_girl():
    import tempfile
    tmp = Path(tempfile.mkdtemp(prefix="girlfix_"))
    (tmp / "colorways").mkdir()
    shutil.copy(SRC0 / "3200360001.svg", tmp / "3200360001.svg")
    mp = json.loads((SRC0 / "colorways" / "3200360001.map.json").read_text(encoding="utf-8"))
    mp["regions"].update(GIRL_FIX)
    (tmp / "colorways" / "3200360001.map.json").write_text(json.dumps(mp, ensure_ascii=False), encoding="utf-8")
    ca.SRC = tmp
    try:
        ca.build("3200360001", {"fix": lambda c: ca.shift(c, 0, 1.18, 0.99)})
    finally:
        ca.SRC = SRC0


if __name__ == "__main__":
    todo = sys.argv[1:] or BASE + ["3200360001"]
    for a in todo:
        if a == "3200360001":
            build_girl()
        else:
            ca.build(a, {"": None})
    for p in NEW.glob("*.png"):
        if p.name.endswith("_prev.png"):
            continue
        dst = HERE / "art" / p.name
        if not dst.exists():
            shutil.copy2(p, dst)
            print("copied", dst.name)
