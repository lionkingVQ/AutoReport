"""Tai 3 reel Facebook cua Page Didi Plums Coloring trong cua so (14/10, 21/10, 31/10), tach khung hinh moi 2 giay bang ffmpeg,
ghep bang khung hinh co moc giay de XEM (Read). Chay: python -X utf8 -I fb_didi_reels_frames.py
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

YT = W.REPO / "tools" / "bin" / "yt-dlp.exe"
FF = W.REPO / "tools" / "bin" / "ffmpeg.exe"
D = W.RAW / "fb"
D.mkdir(parents=True, exist_ok=True)
REELS = {"didi_20261014": "1756362522084210", "didi_20261021": "2634175240387375", "didi_20261031": "1454396256243395"}
for key, rid in REELS.items():
    mp4 = D / f"fb_reel_{key}.mp4"
    if not mp4.exists():
        p = subprocess.run([str(YT), "--no-warnings", "--no-playlist", "-o", str(D / f"fb_reel_{key}.%(ext)s"),
                            "--merge-output-format", "mp4", f"https://www.facebook.com/reel/{rid}/"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=240)
        print(key, "download rc", p.returncode, p.stderr[-200:].replace("\n", " "))
    fr = D / f"frames_{key}"
    fr.mkdir(exist_ok=True)
    for f in fr.glob("*.jpg"):
        f.unlink()
    subprocess.run([str(FF), "-v", "error", "-y", "-i", str(mp4), "-vf", "fps=0.5,scale=270:-1", str(fr / "f_%03d.jpg")], check=False)
    # khung dau (0.3s) va khung cuoi
    subprocess.run([str(FF), "-v", "error", "-y", "-ss", "0.3", "-i", str(mp4), "-frames:v", "1", "-vf", "scale=540:-1", str(fr / "first_0p3s.png")], check=False)
    subprocess.run([str(FF), "-v", "error", "-y", "-sseof", "-0.3", "-i", str(mp4), "-frames:v", "1", "-vf", "scale=540:-1", str(fr / "last.png")], check=False)
    frames = sorted(fr.glob("f_*.jpg"))
    if not frames:
        print(key, "no frames")
        continue
    ims = [Image.open(f).convert("RGB") for f in frames]
    w, h = ims[0].size
    cols = 8
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w, rows * (h + 16)), (255, 255, 255))
    dr = ImageDraw.Draw(sheet)
    for i, im in enumerate(ims):
        x, y = (i % cols) * w, (i // cols) * (h + 16)
        sheet.paste(im, (x, y + 16))
        dr.text((x + 3, y + 2), f"t={i * 2}s", fill=(0, 0, 0))
    out = fr / "contact_sheet.png"
    sheet.save(out)
    print(key, "frames", len(frames), "sheet", sheet.size, out)
