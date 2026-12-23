"""OCR (Tesseract portable của repo) phần tiêu đề của 8 ảnh chụp màn hình Play + feature graphic để đối chiếu chữ khi đọc bằng mắt.
Ghi: <play>/play_screenshots_ocr_20261103.csv (chữ OCR nửa trên mỗi ảnh; ảnh gốc ở media/play/shots/).
Không OCR tên người dùng trong khung điện thoại (chỉ cắt vùng tiêu đề phía trên).
usage: python -I -X utf8 ocr_play_screenshots.py
"""
import csv
import pathlib
import re
import subprocess

from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PLAY_DIR = HERE.parent
REPO = HERE.parents[6]  # gốc repo (play/_scripts -> play -> colora_comms.. -> research -> Audited -> AA -> products -> gốc)
AA_ROOT = HERE.parents[4]
SHOTS = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "shots"
TESS = REPO / "tools" / "bin" / "tesseract" / "tesseract.exe"
TESSDATA = REPO / "tools" / "bin" / "tesseract" / "tessdata"
if not TESS.exists():
    raise SystemExit(f"Không thấy {TESS}")

rows = []
for i in range(1, 9):
    src = SHOTS / f"screenshot_{i:02d}.png"
    im = Image.open(src).convert("RGB")
    w, h = im.size
    head = im.crop((0, 0, w, int(h * 0.30)))  # vùng tiêu đề phía trên khung điện thoại
    # tăng tương phản cho nền tối: đảo màu nếu nền tối
    mean = sum(head.convert("L").resize((1, 1)).getdata()) / 1
    if mean < 110:
        from PIL import ImageOps
        head = ImageOps.invert(head)
    tmp = SHOTS / f"_ocr_head_{i:02d}.png"
    head.resize((w // 2, int(h * 0.30) // 2)).save(tmp)
    res = subprocess.run([str(TESS), str(tmp), "stdout", "-l", "eng", "--psm", "6", "--tessdata-dir", str(TESSDATA)],
                         capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    text = re.sub(r"\s+", " ", res.stdout).strip()
    rows.append([f"screenshot_{i:02d}", text, res.returncode, res.stderr.strip()[:120]])
    print(f"screenshot_{i:02d}:", text)
    tmp.unlink(missing_ok=True)

fg = SHOTS / "feature_graphic.png"
im = Image.open(fg).convert("RGB")
tmp = SHOTS / "_ocr_feature.png"
im.save(tmp)
res = subprocess.run([str(TESS), str(tmp), "stdout", "-l", "eng", "--psm", "6", "--tessdata-dir", str(TESSDATA)],
                     capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
rows.append(["feature_graphic", re.sub(r"\s+", " ", res.stdout).strip(), res.returncode, res.stderr.strip()[:120]])
print("feature_graphic:", rows[-1][1])
tmp.unlink(missing_ok=True)

with open(PLAY_DIR / "play_screenshots_ocr_20261103.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh)
    w.writerow(["image", "ocr_text_header_region", "tesseract_returncode", "stderr_head"])
    w.writerows(rows)
