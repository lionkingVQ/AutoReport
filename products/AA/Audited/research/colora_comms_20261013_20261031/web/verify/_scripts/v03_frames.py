"""v03: khung hinh 1 fps + khung dau (0.3s) + khung cuoi + OCR (tesseract) + bang khung co moc giay cho 1 video.
Dung: python v03_frames.py <ten_video_khong_duoi> [fps]
Video o media/web/verify/fb/<ten>.mp4 ; ket qua o media/web/verify/fb/frames_<ten>/ ; tom tat verify/v03_<ten>.json"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

name = sys.argv[1]
fps = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
FB = vlib.RAW / "fb"
mp4 = FB / f"{name}.mp4"
FR = FB / f"frames_{name}"
FR.mkdir(parents=True, exist_ok=True)
FFMPEG = vlib.REPO / "tools" / "bin" / "ffmpeg.exe"
FFPROBE = vlib.REPO / "tools" / "bin" / "ffprobe.exe"
TESS = vlib.REPO / "tools" / "bin" / "tesseract" / "tesseract.exe"
os.environ["TESSDATA_PREFIX"] = str(vlib.REPO / "tools" / "tesseract-langs" / "tessdata")

pr = subprocess.run([str(FFPROBE), "-v", "error", "-show_entries", "format=duration:stream=width,height,codec_type",
                     "-of", "json", str(mp4)], capture_output=True, text=True)
info = json.loads(pr.stdout)
dur = float(info["format"]["duration"])
streams = info.get("streams", [])
vs = [s for s in streams if s.get("codec_type") == "video"][0]
has_audio = any(s.get("codec_type") == "audio" for s in streams)
W, H = vs["width"], vs["height"]

for f in FR.glob("f_*.jpg"):
    f.unlink()
subprocess.run([str(FFMPEG), "-y", "-v", "error", "-i", str(mp4), "-vf", f"fps={fps},scale=540:-2", "-q:v", "3",
                str(FR / "f_%03d.jpg")], check=True)
subprocess.run([str(FFMPEG), "-y", "-v", "error", "-ss", "0.3", "-i", str(mp4), "-frames:v", "1", str(FR / "first_0p3s.png")],
               check=True)
subprocess.run([str(FFMPEG), "-y", "-v", "error", "-sseof", "-0.2", "-i", str(mp4), "-frames:v", "1", "-update", "1",
                str(FR / "last.png")], check=True)

frames = sorted(FR.glob("f_*.jpg"))
ocr = {}
for i, fpath in enumerate(frames):
    t = i / fps
    r = subprocess.run([str(TESS), str(fpath), "stdout", "-l", "eng", "--psm", "11"], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    txt = re.sub(r"\s+", " ", r.stdout).strip()
    ocr[f"{t:.1f}"] = txt
for extra in ("first_0p3s.png", "last.png"):
    r = subprocess.run([str(TESS), str(FR / extra), "stdout", "-l", "eng", "--psm", "11"], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    ocr[extra] = re.sub(r"\s+", " ", r.stdout).strip()

# bang khung hinh co moc giay (12 khung/bang: 4 cot x 3 hang)
try:
    font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 22)
except Exception:
    font = ImageFont.load_default()
tw = 300
ratio = H / W
th = int(tw * ratio)
cols, rows = 4, 3
per = cols * rows
sheets = []
for s0 in range(0, len(frames), per):
    chunk = frames[s0:s0 + per]
    sheet = Image.new("RGB", (cols * tw, rows * (th + 26)), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    for k, fp in enumerate(chunk):
        im = Image.open(fp).convert("RGB").resize((tw, th))
        x, y = (k % cols) * tw, (k // cols) * (th + 26)
        sheet.paste(im, (x, y + 26))
        d.text((x + 6, y + 2), f"t={(s0 + k) / fps:.0f}s", fill=(255, 255, 0), font=font)
    sp = FR / f"sheet_{s0 // per + 1:02d}.jpg"
    sheet.save(sp, quality=85)
    sheets.append(str(sp.relative_to(vlib.REPO)).replace("\\", "/"))

hits = {k: v for k, v in ocr.items() if re.search(r"colora|app|download|link in bio|store|ios|android", v, re.I)}
res = {"video": str(mp4.relative_to(vlib.REPO)).replace("\\", "/"), "duration": dur, "size": [W, H], "has_audio": has_audio,
       "n_frames": len(frames), "fps": fps, "ocr": ocr, "ocr_keyword_hits": hits, "sheets": sheets}
(vlib.VERIFY / f"v03_{name}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(name, "dur", dur, "frames", len(frames), "audio", has_audio, "sheets", len(sheets))
print("OCR hits:", json.dumps(hits, ensure_ascii=False)[:1500])
