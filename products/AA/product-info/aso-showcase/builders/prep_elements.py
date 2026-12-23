"""Chuẩn bị thành phần lẻ từ Figma cho callout:
 - ui_el/cut/*.png : bản TÁCH NỀN (nền giấy #F2EFF3 của khung xuất bị loại, giữ phần nối với mép bằng flood-fill) để thả nổi trên nền tím
 - ui_el/covers/*.png : bìa bộ sưu tập + ảnh artist ở ĐỘ PHÂN GIẢI GỐC (ảnh nguồn Figma), đặt tên theo artist
 - ui_el/assets.json : danh mục + kích thước + ghi chú
"""
import json
import shutil
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
EL = HERE / "ui_el"
CUT = EL / "cut"
COV = EL / "covers"
CUT.mkdir(exist_ok=True)
COV.mkdir(exist_ok=True)
BG = np.array([242, 239, 243])


def key_out(name, tol=6, soft=True):
    im = Image.open(EL / f"{name}.png").convert("RGB")
    a = np.asarray(im).astype(int)
    d = np.abs(a - BG).max(axis=2)
    cand = d <= tol
    lab, n = ndi.label(cand)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border))
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    if soft:  # viền mềm 1px: điểm sát nền nhưng chưa bị loại → alpha theo khoảng cách màu
        near = ndi.binary_dilation(bg, iterations=2) & ~bg
        ramp = np.clip((d - 2) / 14.0, 0, 1)
        alpha = np.where(near, (ramp * 255).astype(np.uint8), alpha)
    out = Image.fromarray(np.dstack([a.astype(np.uint8), alpha]), "RGBA")
    out.save(CUT / f"{name}.png")
    return out.size


assets = {}
for n in ["wheel_tablet", "wheel_mobile", "palette_wheel_named", "bucket_selected", "brush_soft_selected", "brush_grain_selected",
          "brush_brush_selected", "brush_autograph_selected", "brush_texture_selected"]:
    assets[f"cut/{n}.png"] = {"size": key_out(n), "note": "thành phần UI thật xuất @4 từ Figma, đã tách nền; thả nổi hoặc đặt lên thẻ giấy #F2EFF3"}

covers = {
    "raw_list/raw_10.png": ("sweet_kiki", "Sweet KiKi — bìa gốc 2134x952"),
    "raw_list/raw_8.png": ("kuro", "Kuro — Real Artist, Real Story — bìa gốc 2048x914"),
    "raw_list/raw_14.png": ("garden_dream", "Garden Dream — bìa gốc 2048x914"),
    "raw_list/raw_3.png": ("love_piece_by_piece", "Love / Piece by Piece — bìa gốc 901x402"),
    "raw_list/raw_6.png": ("joocee", "Joocee — Real Artist, Real Story — 1024x457"),
    "raw_list/raw_11.png": ("made_by_you", "Made By You — 1024x457"),
    "raw_list/raw_12.png": ("she_in_bloom", "She in Bloom — 1024x457"),
    "raw_list/raw_19.png": ("naomi", "Naomi — Real Artist, Real Story — 1024x457"),
    "raw_list/raw_5.png": ("polalas_day", "Polala's Day — 655x292 (thấp, đừng phóng quá ~1.3x)"),
    "raw_list/raw_15.jpg": ("bear_binoculars", "Bìa gấu cầm ống nhòm (không chữ artist) 2752x1536"),
    "raw_popup/raw_4.png": ("nan_boomie_cat", "Nan — Boomie Cat — 1025x458"),
    "raw_popup/raw_11.png": ("nan_three_lands", "Nan — Three Lands, One Spirit — 1025x458"),
    "raw_popup/raw_9.png": ("bearly_in_love", "BEARLY in Love — 1249x558"),
    "raw_popup/raw_1.png": ("nan_signature", "Chữ ký tay của Nan (màu nâu đỏ, nền trong suốt) 2000x2000"),
}
for src, (name, note) in covers.items():
    p = EL / src
    ext = p.suffix
    dst = COV / f"{name}{ext}"
    shutil.copy(p, dst)
    with Image.open(dst) as im:
        assets[f"covers/{name}{ext}"] = {"size": im.size, "note": note}

# chân dung Nan: ảnh gốc có nền trắng quanh vòng tròn → cắt thành hình tròn trong suốt
av = Image.open(EL / "raw_popup/raw_7.png").convert("RGBA")
w, h = av.size
s = min(w, h)
cx, cy = w // 2, h // 2
r = int(s * 0.5)
mask = Image.new("L", (w, h), 0)
from PIL import ImageDraw
ImageDraw.Draw(mask).ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
av.putalpha(mask)
av = av.crop((cx - r, cy - r, cx + r, cy + r))
av.save(COV / "nan_avatar_circle.png")
assets["covers/nan_avatar_circle.png"] = {"size": av.size, "note": "Chân dung artist Nan, cắt tròn (CẦN xác nhận quyền dùng ảnh người thật)"}

(EL / "assets.json").write_text(json.dumps(assets, ensure_ascii=False, indent=1, default=lambda o: list(o)), encoding="utf-8")
print(len(assets), "asset")
for k, v in assets.items():
    print(k, v["size"])
