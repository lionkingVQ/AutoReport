# -*- coding: utf-8 -*-
"""Harness nghiệm thu DETECT callout — 18 case thật (4 màn hình app-ui vi/en/ja).

Chạy callout_detect trên từng (ảnh × anchor) → cắt vùng được chọn → dựng contact sheet
HTML tự-chứa (crop + ngữ cảnh + confidence + flags) để soi độ chuẩn OCR + crop.
Dùng làm THƯỚC ĐO hồi quy mỗi khi sửa callout_detect.py: kỳ vọng 18/18 OK.
Output: tmp/aso-callout-acceptance/v3-crops/ (gitignored, tự tạo).

Chạy: python scripts/aso-screenshot/callout_detect_harness.py
"""
import base64
import io
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "tmp" / "aso-callout-acceptance" / "v3-crops"
OUT.mkdir(parents=True, exist_ok=True)

from PIL import Image, ImageDraw  # noqa: E402

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402

UI = product_info_dir("app-ui")

CASES = [
    # (id, image, locale, anchor_json, region_hint|None, ghi chú)
    ("vi-01-kethoptu",   UI/"vi/tra-tu-vung.jpg",          "vi", {"vi": "Kết hợp từ"},           None, "chip tính năng"),
    ("vi-02-anhminhhoa", UI/"vi/tra-tu-vung.jpg",          "vi", {"vi": "Ảnh minh họa"},         None, "chip tính năng"),
    ("vi-03-baocao",     UI/"vi/tra-tu-vung.jpg",          "vi", {"vi": "Báo cáo"},              None, "nút nhỏ góc phải"),
    ("vi-04-chedoai",    UI/"vi/tra-tu-vung.jpg",          "vi", {"vi": "Chế độ AI"},            None, "tab đầu trang"),
    ("vi-05-themnghia",  UI/"vi/tra-tu-vung.jpg",          "vi", {"vi": "Thêm nghĩa hoặc ví dụ"}, None, "ô nhập liệu"),
    ("ja-06-nichigo",    UI/"vi/tra-tu-vung.jpg",          "ja", {"ja": "日語"},                  None, "CJK — tiêu đề từ"),
    ("vi-07-bangxephang", UI/"vi/thi-thu-jlpt.jpg",        "vi", {"vi": "Bảng xếp hạng tuần này"}, None, "row card dài"),
    ("vi-08-batdau-nohint", UI/"vi/thi-thu-jlpt.jpg",      "vi", {"vi": "Bắt đầu"},              None, "nút XUẤT HIỆN 2 LẦN — không hint (test ambiguous)"),
    ("vi-09-batdau-hint", UI/"vi/thi-thu-jlpt.jpg",        "vi", {"vi": "Bắt đầu"},              "0.4,0.75,0.4,0.15", "nút 2 lần — CÓ hint chọn cái DƯỚI (JLCT)"),
    ("vi-10-yeucau",     UI/"vi/thi-thu-jlpt.jpg",         "vi", {"vi": "Yêu cầu thêm bài thi"}, None, "link gạch chân"),
    ("vi-11-congdong",   UI/"vi/thi-thu-jlpt.jpg",         "vi", {"vi": "Cộng đồng"},            None, "tab bar dưới cùng"),
    ("vi-12-timkiem",    UI/"vi/tra-han-tu-viet-tay.jpg",  "vi", {"vi": "Tìm kiếm"},             None, "nút xanh (có 'Lịch sử tìm kiếm' gây nhiễu)"),
    ("vi-13-hoantac",    UI/"vi/tra-han-tu-viet-tay.jpg",  "vi", {"vi": "Hoàn tác"},             None, "nút xám"),
    ("vi-14-xoa",        UI/"vi/tra-han-tu-viet-tay.jpg",  "vi", {"vi": "Xoá"},                  None, "nút đỏ ngắn"),
    ("en-15-collocations", UI/"en/01-hook-dictionary.png", "en", {"en": "Collocations"},         None, "chip tính năng"),
    ("en-16-illustration", UI/"en/01-hook-dictionary.png", "en", {"en": "Illustration"},         None, "chip tính năng"),
    ("en-17-jlptn5",     UI/"en/01-hook-dictionary.png",   "en", {"en": "JLPT N5"},              None, "badge xanh lá"),
    ("en-18-seemore",    UI/"en/01-hook-dictionary.png",   "en", {"en": "See more"},             None, "link chữ nhỏ"),
]

def b64_img(im, fmt="PNG", max_w=None):
    if max_w and im.width > max_w:
        im = im.resize((max_w, int(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, fmt)
    return "data:image/%s;base64,%s" % (fmt.lower(), base64.b64encode(buf.getvalue()).decode())

results = []
for cid, img, locale, anchor, hint, note in CASES:
    reg_path = OUT / f"{cid}.region.json"
    dbg_path = OUT / f"{cid}.debug.png"
    cmd = [sys.executable, str(REPO / "scripts/aso-screenshot/callout_detect.py"),
           "--app-image", str(img),
           "--anchor-text", json.dumps(anchor, ensure_ascii=False),
           "--locale", locale,
           "--out-region", str(reg_path),
           "--debug-png", str(dbg_path)]
    if hint:
        cmd += ["--region-hint", hint]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", cwd=str(REPO))
    row = {"id": cid, "image": img.name, "locale": locale,
           "anchor": list(anchor.values())[0], "note": note, "hint": hint or "—"}
    if p.returncode != 0 or not reg_path.exists():
        row.update(status="FAIL", detail=(p.stderr or p.stdout).strip()[:300])
        results.append(row)
        print(f"[FAIL] {cid}: {row['detail'][:120]}")
        continue
    data = json.loads(reg_path.read_text(encoding="utf-8"))
    x, y, w, h = data["region"]
    im = Image.open(img).convert("RGB")
    W, H = im.size
    px = (round(x*W), round(y*H), round((x+w)*W), round((y+h)*H))
    crop = im.crop(px)
    # context: nới box ra 2.2 lần để thấy xung quanh + vẽ khung
    cw, ch = px[2]-px[0], px[3]-px[1]
    pad_x, pad_y = int(cw*0.8)+30, int(ch*0.8)+30
    ctx_box = (max(0, px[0]-pad_x), max(0, px[1]-pad_y), min(W, px[2]+pad_x), min(H, px[3]+pad_y))
    ctx = im.crop(ctx_box)
    d = ImageDraw.Draw(ctx)
    d.rectangle([px[0]-ctx_box[0], px[1]-ctx_box[1], px[2]-ctx_box[0], px[3]-ctx_box[1]],
                outline=(255, 79, 184), width=4)
    row.update(status="OK", confidence=data.get("confidence"), method=data.get("method"),
               flags=data.get("flags", []), matched=data.get("anchor_matched", ""),
               crop_b64=b64_img(crop, max_w=520), ctx_b64=b64_img(ctx, max_w=420),
               px=f"{cw}×{ch}px")
    results.append(row)
    print(f"[OK] {cid}: conf={data.get('confidence')} method={data.get('method')} flags={data.get('flags', [])}")

# ── HTML contact sheet ────────────────────────────────────────────────────────
groups = {}
for r in results:
    groups.setdefault(r["image"], []).append(r)

cards = []
for img_name, rows in groups.items():
    cards.append(f'<h2>{img_name}</h2><div class="grid">')
    for r in rows:
        if r["status"] == "FAIL":
            cards.append(
                f'<div class="card fail"><div class="hd"><b>{r["anchor"]}</b>'
                f'<span class="badge red">FAIL</span></div>'
                f'<p class="note">{r["note"]}</p><pre>{r["detail"]}</pre></div>')
            continue
        conf = r["confidence"]
        conf_cls = "green" if conf and conf >= 0.8 else ("amber" if conf and conf >= 0.6 else "red")
        flags = ", ".join(r["flags"]) or "—"
        cards.append(
            f'<div class="card"><div class="hd"><b>{r["anchor"]}</b>'
            f'<span class="badge {conf_cls}">conf {conf}</span></div>'
            f'<p class="note">{r["note"]} · <code>{r["method"]}</code> · {r["px"]} · hint: <code>{r["hint"]}</code><br>flags: <code>{flags}</code></p>'
            f'<div class="imgs"><figure><img src="{r["ctx_b64"]}"><figcaption>Ngữ cảnh + khung chọn</figcaption></figure>'
            f'<figure><img src="{r["crop_b64"]}"><figcaption>CROP thật (nguyên liệu card zoom)</figcaption></figure></div></div>')
    cards.append("</div>")

html = """<!doctype html><html lang="vi"><head><meta charset="utf-8">
<title>Crop options — DETECT callout (29/07/2026)</title><style>
body{font-family:'Segoe UI',system-ui,sans-serif;margin:24px;background:#f4f7fb;color:#15243b}
h1{font-size:22px} h2{font-size:16px;margin:28px 0 10px;border-bottom:2px solid #d7e3f4;padding-bottom:6px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(430px,1fr));gap:14px}
.card{background:#fff;border:1px solid #dde7f3;border-radius:12px;padding:12px;box-shadow:0 10px 24px -18px rgba(21,54,110,.35)}
.card.fail{border-color:#f3c1bb;background:#fff7f6}
.hd{display:flex;justify-content:space-between;align-items:center;gap:8px}
.badge{border-radius:999px;padding:2px 10px;font-size:12px;font-weight:700;color:#fff}
.badge.green{background:#12805c}.badge.amber{background:#b7791f}.badge.red{background:#b42318}
.note{font-size:12px;color:#4a5b74;margin:6px 0 10px}
.imgs{display:flex;gap:10px;align-items:flex-start}
figure{margin:0;flex:1;min-width:0}
img{max-width:100%;height:auto;border:1px solid #e3ebf6;border-radius:8px;background:#fafcff}
figcaption{font-size:11px;color:#6b7c94;margin-top:4px;text-align:center}
pre{font-size:11px;white-space:pre-wrap;color:#8a2318}
code{background:#eef4fc;border-radius:4px;padding:0 4px;font-size:11px}
</style></head><body>
<h1>Cắt thử phần tử được chọn — kiểm OCR nhận diện + crop (18 case, 4 màn hình, vi/en/ja)</h1>
<p>Mỗi case: <b>khung hồng</b> = vùng máy chọn trên ảnh ngữ cảnh; bên phải = <b>crop thật</b> sẽ dùng làm card zoom. Badge = confidence (xanh ≥0.8, vàng ≥0.6, đỏ &lt;0.6/fail).</p>
""" + "\n".join(cards) + "</body></html>"

out_html = OUT / "crop_options.html"
out_html.write_text(html, encoding="utf-8")
print(f"\nwrote {out_html} ({out_html.stat().st_size//1024} KB)")
ok = sum(1 for r in results if r["status"] == "OK")
print(f"summary: {ok}/{len(results)} OK")
