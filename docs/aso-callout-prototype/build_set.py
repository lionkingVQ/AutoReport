"""Standalone VI iOS 8-frame ASO set — bo-cuc preview with REAL app shots + callouts + wordmark.

Degraded-mode build (Codex quota exhausted). App images = frames captured from a
screen recording (placeholder, content not matched to text on purpose). Demonstrates:
device-frame cover-fit, callout chips + breakout cards, and wordmark. Renders each
frame via scripts/render_html.py, then a 4x2 contact sheet. Scratchpad only, not committed.
"""
from __future__ import annotations

import html
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

Image.MAX_IMAGE_PIXELS = None

W, H = 1320, 2868
ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
BG = ROOT / "references/product-info/aso-backgrounds/01"
SHOTS = HERE / "app-shots"
MASCOT = ROOT / "references/product-info/aso-design-layers/Mascot"
FONTS = ROOT / "references/product-info/brand-assets/fonts"
NEULIS = FONTS / "neulis-cursive/NeulisCursive-ExtraBold.otf"
MONT = FONTS / "montserrat/Montserrat[wght].ttf"


def chip(text, x, y, rot=0):
    return {"kind": "chip", "text": text, "x": x, "y": y, "rot": rot}


def card(header, body, x, y, w, rot=0):
    return {"kind": "card", "header": header, "body": body, "x": x, "y": y, "w": w, "rot": rot}


# tone: blue = dark bg (white text) | pastel = light bg (blue text)
FRAMES = [
    dict(n=1, tone="blue", wordmark="mazii", sub="Siêu ứng dụng học tiếng Nhật",
         shot="shot_01.png", bg="1_1.png", mascot=None,
         callouts=[chip("Tra cứu tức thì", 70, 1300, -4)]),
    dict(n=2, tone="pastel", head="Ghi nhớ kanji", sub="Bằng hình ảnh minh họa",
         shot="shot_02.png", bg="2_1.png", mascot=None,
         callouts=[chip("Mẹo ghi nhớ", 720, 1120, 5),
                   card("Ví dụ", "Dưới lá cờ, người bảo vệ gia đình của họ", 60, 2050, 620, -3)]),
    dict(n=3, tone="blue", head="Tra cứu kanji", sub="Qua viết tay",
         shot="shot_01.png", bg="3_1.png", mascot="m1.png",
         callouts=[chip("Viết tay tra nhanh", 66, 1240, -5)]),
    dict(n=4, tone="pastel", head="Mẫu câu đa dạng", sub="Dễ dàng ứng dụng",
         shot="shot_04.png", bg="4_1.png", mascot=None,
         callouts=[chip("1.5tr+ mẫu câu", 710, 1360, 4)]),
    dict(n=5, tone="blue", head="Học từ vựng", sub="Qua sổ tay cá nhân",
         shot="shot_05.png", bg="5_1.png", mascot="m1_1.png",
         callouts=[chip("Sổ tay cá nhân", 70, 1180, -4)]),
    dict(n=6, tone="pastel", head="Ôn tập từ vựng", sub="Nhanh chóng dễ hiểu",
         shot="shot_02.png", bg="6_1.png", mascot=None,
         callouts=[chip("Nhắc lại thông minh", 690, 1200, 5)]),
    dict(n=7, tone="blue", head="Luyện thi JLPT", sub="Kèm mẹo ghi nhớ",
         shot="shot_04.png", bg="7_1.png", mascot="m1_2.png",
         callouts=[chip("Cam kết đậu JLPT", 70, 1150, -5)]),
    dict(n=8, tone="pastel", head="Cộng đồng học tập", sub="Kết nối & chia sẻ kinh nghiệm",
         shot="shot_05.png", bg="8_1.png", mascot=None,
         callouts=[card("Cộng đồng", "Kết nối & chia sẻ kinh nghiệm học tiếng Nhật", 60, 2040, 640, -3)]),
]


def uri(p: Path) -> str:
    return p.resolve().as_uri()


def font_face(family, path, fmt, weight):
    return (f'@font-face{{font-family:"{family}";src:url("{uri(path)}") format("{fmt}");'
            f"font-weight:{weight};font-style:normal;font-display:block;}}")


def text_html(f):
    color = "#ffffff" if f["tone"] == "blue" else "#1371e2"
    shadow = "0 6px 22px rgba(10,45,110,.28)" if f["tone"] == "blue" else "none"
    if f.get("wordmark"):
        return (f'<div class="cap" style="top:150px;color:{color};text-shadow:{shadow}">'
                f'<div class="wordmark">{html.escape(f["wordmark"])}</div>'
                f'<div class="sub" style="margin-top:14px;font-size:66px">{html.escape(f["sub"])}</div></div>')
    return (f'<div class="cap" style="top:168px;color:{color};text-shadow:{shadow}">'
            f'<div class="headline">{html.escape(f["head"])}</div>'
            f'<div class="sub" style="margin-top:20px">{html.escape(f["sub"])}</div></div>')


def callouts_html(f):
    out = []
    for c in f.get("callouts", []):
        if c["kind"] == "chip":
            out.append(f'<div class="chip" style="left:{c["x"]}px;top:{c["y"]}px;transform:rotate({c["rot"]}deg)">{html.escape(c["text"])}</div>')
        else:
            out.append(
                f'<div class="card" style="left:{c["x"]}px;top:{c["y"]}px;width:{c["w"]}px;transform:rotate({c["rot"]}deg)">'
                f'<div class="ch">{html.escape(c["header"])}</div>'
                f'<div class="ct">{html.escape(c["body"])}</div></div>')
    return "\n".join(out)


def build_html(f):
    mascot_html = f'<img class="mascot" src="{uri(MASCOT / f["mascot"])}" alt="">' if f.get("mascot") else ""
    faces = "\n".join([font_face("Neulis", NEULIS, "opentype", "800"),
                       font_face("Mont", MONT, "truetype", "100 900")])
    return f"""<!doctype html><html><head><meta charset="utf-8">
<style>
{faces}
*{{margin:0;padding:0;box-sizing:border-box}}
.frame{{position:relative;width:{W}px;height:{H}px;overflow:hidden;font-family:"Mont"}}
.bg{{position:absolute;inset:0;width:{W}px;height:{H}px;object-fit:cover}}
.cap{{position:absolute;left:60px;width:1200px;text-align:center;z-index:8}}
.wordmark{{font-family:"Neulis";font-weight:800;font-size:212px;line-height:.95}}
.headline{{font-family:"Neulis";font-weight:800;font-size:104px;line-height:1.02;white-space:nowrap}}
.sub{{font-family:"Mont";font-weight:800;font-size:62px;line-height:1.06}}
.device{{position:absolute;top:770px;left:50%;transform:translateX(-50%);width:852px;height:1808px;background:#f4f6fb;border-radius:106px;box-shadow:0 46px 98px rgba(9,42,104,.30);padding:20px;z-index:3}}
.screen{{position:relative;width:100%;height:100%;border-radius:86px;overflow:hidden;background:#dfe7f5}}
.app{{width:100%;height:100%;object-fit:cover;object-position:top center}}
.island{{position:absolute;top:22px;left:50%;transform:translateX(-50%);width:118px;height:34px;background:#0b1020;border-radius:20px;z-index:2}}
.chip{{position:absolute;background:#fff;color:#1371e2;border:3px solid #cfe0fb;border-radius:999px;padding:20px 36px;font-family:"Neulis";font-weight:800;font-size:42px;box-shadow:0 16px 42px rgba(9,42,104,.20);z-index:7;white-space:nowrap}}
.card{{position:absolute;background:#fff;border-radius:36px;box-shadow:0 22px 54px rgba(9,42,104,.22);padding:28px 32px;z-index:7}}
.card .ch{{display:inline-block;background:#1371e2;color:#fff;border-radius:999px;padding:10px 26px;font-family:"Neulis";font-weight:800;font-size:36px;margin-bottom:16px}}
.card .ct{{font-family:"Mont";font-weight:600;font-size:38px;color:#1b2430;line-height:1.3}}
.mascot{{position:absolute;right:44px;bottom:70px;height:474px;z-index:9}}
</style></head><body>
<div class="frame">
  <img class="bg" src="{uri(BG / f['bg'])}" alt="">
  {text_html(f)}
  <div class="device"><div class="screen"><img class="app" src="{uri(SHOTS / f['shot'])}" alt=""><div class="island"></div></div></div>
  {callouts_html(f)}
  {mascot_html}
</div></body></html>"""


def render(f):
    html_dir = OUT / "html"
    html_dir.mkdir(parents=True, exist_ok=True)
    html_path = html_dir / f"vi_iphone69_{f['n']:02d}.html"
    html_path.write_text(build_html(f), encoding="utf-8")
    png = OUT / f"vi_iphone69_{f['n']:02d}.png"
    OUT.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, str(ROOT / "scripts/render_html.py"),
                    "--html", str(html_path), "--out", str(png),
                    "--width", str(W), "--height", str(H)], check=True, cwd=ROOT)
    return png


def contact_sheet(pngs):
    tw, th, lab, gap, mg, cols, rows = 300, 652, 34, 20, 30, 4, 2
    sw = mg * 2 + cols * tw + (cols - 1) * gap
    sh = mg * 2 + rows * (th + lab) + (rows - 1) * gap + 30
    canvas = Image.new("RGB", (sw, sh), "#eef1f5")
    d = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype(str(MONT), 22); small = ImageFont.truetype(str(MONT), 17)
    except OSError:
        font = small = ImageFont.load_default()
    d.text((mg, 8), "Mazii ASO — bộ VI 8 frame (ảnh app từ video quay màn hình) + callout + wordmark", fill="#1b2430", font=font)
    for i, p in enumerate(pngs):
        col, row = i % cols, i // cols
        x = mg + col * (tw + gap); y = mg + 30 + row * (th + lab + gap)
        d.text((x, y), f"Frame {i + 1}", fill="#24364b", font=small)
        with Image.open(p) as im:
            canvas.paste(im.convert("RGB").resize((tw, th), Image.Resampling.LANCZOS), (x, y + lab))
    out = OUT / "contact_sheet_vi_set_v1.png"
    canvas.save(out, optimize=True)
    return out


def main():
    pngs = [render(f) for f in FRAMES]
    sheet = contact_sheet(pngs)
    print("OK", sheet)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
