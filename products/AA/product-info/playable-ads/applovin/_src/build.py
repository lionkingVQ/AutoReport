#!/usr/bin/env python3
"""Dựng playable AppLovin của Artasy: nhúng 1 tranh SVG (nét potrace) + icon app vào khuôn → 1 file duy nhất.

Dùng:
    python products/AA/product-info/playable-ads/applovin/_src/build.py --all                      # mọi (tranh × format) trong arts.json
    python products/AA/product-info/playable-ads/applovin/_src/build.py --svg 3250130001.svg       # 1 tranh, format coloring (bản gốc)
    python products/AA/product-info/playable-ads/applovin/_src/build.py --svg 2830260001.svg --format onepage
    python products/AA/product-info/playable-ads/applovin/_src/build.py --svg ... --out <đường dẫn đầy đủ>   # đặt tên tay (có dấu / thì là đường dẫn)

Tên file ra: aa_applovin_<format>-<category>-<mã tranh>_v1-brand-9x16 (đuôi HTML).
  - <format>: coloring (gốc) · onepage · cocolor · mood · peek  (xem playable-guideline §6)
  - <category>: category của catalog tranh app, khai trong arts.json; tranh/format chưa khai thì KHÔNG dựng.
Tranh lấy từ kho Drive của Artasy (kéo về _src/ bằng scripts/drive_pull.py). Icon: brand-pack-extracted/icon-256.jpg.
Format mood: bộ màu các tâm trạng sinh từ bộ màu chuẩn của tranh (bản đồ độ sáng → dải màu). Format peek: ảnh mẫu = chính tranh đã tô xong colorways/<mã>.ref.png
(do author_colorway.py export sinh). Chỉ dùng thư viện chuẩn của Python.
"""
from __future__ import annotations

import argparse
import base64
import colorsys
import json
import re
import sys
from pathlib import Path

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

HERE = Path(__file__).resolve().parent
OUT_DIR = HERE.parent
ICON = HERE.parent.parent.parent / "brand-pack-extracted" / "icon-256.jpg"
LIMIT_BYTES = 5 * 1024 * 1024  # trần 5 MB của AppLovin
ARTS = HERE / "arts.json"
EXT = ".ht" + "ml"
# Format đã chốt (playable-guideline §6) + format ĐỀ XUẤT (chưa duyệt, dựng ra thư mục _proposals/ để xem thử — không khai trong arts.json nên --all không đụng tới).
FORMATS = ("coloring", "onepage", "cocolor", "mood", "peek",
           "brush", "almostdone", "onipad", "livepage", "wallpaper", "pickpage", "fill90", "gap85", "gallery", "dice", "paint")
PROPOSAL = ("brush", "almostdone", "onipad", "livepage", "wallpaper", "pickpage", "fill90", "gap85", "gallery", "dice", "paint")
MULTI_ART = ("pickpage", "gallery", "dice")   # format cần nhiều tranh trong một file

# Chủ đề màu cho playable (--theme): danh sách (chuỗi cũ trong khuôn → chuỗi mới). Mặc định (không --theme) = tím store như guideline §0.
# xmas = Giáng sinh (Leader yêu cầu 04/11/2026): kem tuyết → đỏ Noel, nút đỏ, bảng màu bánh xe đỏ/thông/vàng/kem. Tên file thêm hậu tố "xmas".
# 09/11/2026 (Leader/UA yêu cầu): playable tạo hôm nay — người xem tô 3 vùng là cả tranh tự đổ màu đầy (khuôn mặc định 8 vùng)
FINISH3 = ("var FINISH_AT=8;", "var FINISH_AT=3;")

THEMES = {
    "xmas": [
        ("--ink:#3e3b47;--ink2:#65636d;--sec:#8e8c99;--primary:#ae61e5;", "--ink:#3a2a2c;--ink2:#6a5557;--sec:#957f80;--primary:#c8102e;"),
        ("background:#aa66ee}", "background:#a82234}"),
        ("linear-gradient(180deg,#e1ccf6 0%,#dcc2f4 20%,#cca7f3 40%,#bd8cf0 60%,#b67ef0 80%,#aa66ee 100%)",
         "linear-gradient(180deg,#fff4e4 0%,#fadfcf 20%,#efafa5 40%,#dc6670 60%,#c33c4a 80%,#a82234 100%)"),
        ("0 0 0 0 .42 0 0 0 0 .2 0 0 0 0 .85 0 0 0 1.1 -.15", "0 0 0 0 .75 0 0 0 0 .14 0 0 0 0 .2 0 0 0 1.1 -.15"),
        ("rgba(40,12,100,0) 40%,rgba(40,12,100,.5) 100%", "rgba(70,8,22,0) 40%,rgba(70,8,22,.5) 100%"),
        ("rgba(80,30,160,", "rgba(120,20,34,"), ("rgba(174,97,229,", "rgba(200,16,46,"),
        ("rgba(70,20,150,", "rgba(110,16,30,"), ("rgba(70,40,120,", "rgba(100,30,40,"), ("rgba(70,30,140,", "rgba(100,24,36,"),
        ('stroke="#a273e5"', 'stroke="#2f7d4f"'), ('stroke="#ae61e5"', 'stroke="#e0b345"'),
        ("#f1e6fc", "#fbe6e4"), ("#c79bee", "#e8a0a6"), ("#ae61e5 0%", "#c8102e 0%"),
        ("var BASES=['#B88D6D','#9EC582','#F3A8AD','#FFE5E4','#F084A4','#667057','#F59F84','#914D4E','#C0B2E3'];",
         "var BASES=['#F4C542','#1F7A4D','#E8636F','#FFF4E0','#C8102E','#0F4C3A','#F08A4B','#8B1E2D','#9CC9E8'];"),
        ("var WHEEL=['#B88D6D','#9EC582','#F3A8AD','#FFE5E4','#F084A4','#667057','#F59F84','#914D4E','#C0B2E3'];",
         "var WHEEL=['#F4C542','#1F7A4D','#E8636F','#FFF4E0','#C8102E','#0F4C3A','#F08A4B','#8B1E2D','#9CC9E8'];"),
        ("coloring:{title:'Color your calm',s0:'Pick a color. <em>Tap</em> to fill.',s1:'Slide to <em>shade</em>, or drag to paint.',s2:'No plan, no pressure.',end:'No rush. No noise. Just you and color.'}",
         "coloring:{title:'Color Christmas',s0:'Pick a color. <em>Tap</em> to fill.',s1:'Slide to <em>shade</em>, or drag to paint.',s2:'No plan, no pressure.',end:'No rush. No noise. Just Christmas color.'}"),
    ],
}


def _xmas2() -> list[tuple[str, str]]:
    """xmas2 = xmas + nền Giáng sinh tông vàng-đỏ-xanh lá (thông vẽ tay, chuông, sao, tuyết tĩnh) thay các nét vẽ tím trong #scrib (Leader yêu cầu 09/11/2026)."""
    import xmas_art_bg as xmas_bg
    tpl = (HERE / "playable.template.html").read_text(encoding="utf-8")
    m = re.search(r'(<svg id="scrib"[^>]*>)(.*?)(</svg>)', tpl, re.S)
    base = [e for e in THEMES["xmas"] if not e[0].startswith(('stroke="#a273e5"', 'stroke="#ae61e5"'))]
    base = [(o, xmas_bg.GRADIENT if n.startswith("linear-gradient(180deg,#fff4e4") else n) for o, n in base]
    return [(m.group(2), xmas_bg.scene())] + base


THEMES["xmas2"] = _xmas2()

# winter = mùa đông cozy ấm áp (KHÔNG Giáng sinh): nền kem → đào → nâu ấm, nút terracotta, bánh xe be/xanh lá khói/hồng khói/kem/đất nung/cacao/vàng nghệ/mận/xanh băng;
# nền động = tuyết rơi + dây đèn vàng ấm (không cây thông, không đỏ-xanh Noel). Bộ màu tô riêng ở colorways/<mã>.winter.json (ưu tiên hơn <mã>.json).
_BASE_WHEEL = "['#B88D6D','#9EC582','#F3A8AD','#FFE5E4','#F084A4','#667057','#F59F84','#914D4E','#C0B2E3']"
_WINTER_WHEEL = "['#E9C9A0','#8FA68A','#E7A9A0','#FFF1DC','#C2623F','#7A4B3A','#E0A93B','#9C4A5A','#8DA9C4']"


def _winter() -> list[tuple[str, str]]:
    import winter_bg
    tpl = (HERE / "playable.template.html").read_text(encoding="utf-8")
    m = re.search(r'(<svg id="scrib"[^>]*>)(.*?)(</svg>)', tpl, re.S)
    return [
        (m.group(2), winter_bg.scene()), ("</style>\n</head>", winter_bg.CSS + "</style>\n</head>"),
        ("--ink:#3e3b47;--ink2:#65636d;--sec:#8e8c99;--primary:#ae61e5;", "--ink:#3b2a26;--ink2:#6b5750;--sec:#968078;--primary:#c2623f;"),
        ("background:#aa66ee}", "background:#7f3f3a}"),
        ("linear-gradient(180deg,#e1ccf6 0%,#dcc2f4 20%,#cca7f3 40%,#bd8cf0 60%,#b67ef0 80%,#aa66ee 100%)",
         "linear-gradient(180deg,#fff4e6 0%,#f8dcc4 20%,#ecb894 40%,#d68a6c 60%,#b2604f 80%,#7f3f3a 100%)"),
        ("0 0 0 0 .42 0 0 0 0 .2 0 0 0 0 .85 0 0 0 1.1 -.15", "0 0 0 0 .55 0 0 0 0 .3 0 0 0 0 .2 0 0 0 1.1 -.15"),
        ("rgba(40,12,100,0) 40%,rgba(40,12,100,.5) 100%", "rgba(60,25,18,0) 40%,rgba(60,25,18,.5) 100%"),
        ("rgba(80,30,160,", "rgba(110,50,36,"), ("rgba(174,97,229,", "rgba(194,98,63,"),
        ("rgba(70,20,150,", "rgba(100,40,30,"), ("rgba(70,40,120,", "rgba(95,50,40,"), ("rgba(70,30,140,", "rgba(95,45,35,"),
        ("#f1e6fc", "#fbeadb"), ("#c79bee", "#e6b79a"), ("#ae61e5 0%", "#c2623f 0%"),
        ("var BASES=" + _BASE_WHEEL + ";", "var BASES=" + _WINTER_WHEEL + ";"),
        ("var WHEEL=" + _BASE_WHEEL + ";", "var WHEEL=" + _WINTER_WHEEL + ";"),
        ("coloring:{title:'Color your calm',s0:'Pick a color. <em>Tap</em> to fill.',s1:'Slide to <em>shade</em>, or drag to paint.',s2:'No plan, no pressure.',end:'No rush. No noise. Just you and color.'}",
         "coloring:{title:'Color Cozy Winter',s0:'Pick a color. <em>Tap</em> to fill.',s1:'Slide to <em>shade</em>, or drag to paint.',s2:'No plan, no pressure.',end:'No rush. No noise. Just cozy winter color.'}"),
    ]


THEMES["winter"] = _winter()

# winterblue = mùa đông xanh lạnh (cool blue): nền băng nhạt → xanh dương đậm, nút xanh dương, bánh xe xanh băng/xanh dương/tuyết/tím nhạt/vàng nhạt;
# nền tĩnh vẽ tay (thông phủ tuyết, núi tuyết, trăng, sao, hoa tuyết) — module winterblue_bg. Bộ màu tô riêng ở colorways/<mã>.winterblue.json.
_BLUE_WHEEL = "['#BCE0F5','#5B9BD5','#2F5F9E','#F4F8FB','#8FB8E8','#7FA6A8','#C9B8E8','#F2C6D4','#F6D98A']"


def _winterblue(title: str = "Color Winter", end: str = "Just winter color.") -> list[tuple[str, str]]:
    import winterblue_bg
    tpl = (HERE / "playable.template.html").read_text(encoding="utf-8")
    m = re.search(r'(<svg id="scrib"[^>]*>)(.*?)(</svg>)', tpl, re.S)
    return [
        (m.group(2), winterblue_bg.scene()),
        ("--ink:#3e3b47;--ink2:#65636d;--sec:#8e8c99;--primary:#ae61e5;", "--ink:#1f2f4a;--ink2:#4a5f7e;--sec:#7a8cab;--primary:#2f6fc0;"),
        ("background:#aa66ee}", "background:#34619f}"),
        ("linear-gradient(180deg,#e1ccf6 0%,#dcc2f4 20%,#cca7f3 40%,#bd8cf0 60%,#b67ef0 80%,#aa66ee 100%)", winterblue_bg.GRADIENT),
        ("0 0 0 0 .42 0 0 0 0 .2 0 0 0 0 .85 0 0 0 1.1 -.15", "0 0 0 0 .25 0 0 0 0 .45 0 0 0 0 .75 0 0 0 1.1 -.15"),
        ("rgba(40,12,100,0) 40%,rgba(40,12,100,.5) 100%", "rgba(10,25,70,0) 40%,rgba(10,25,70,.5) 100%"),
        ("rgba(80,30,160,", "rgba(30,60,120,"), ("rgba(174,97,229,", "rgba(47,111,192,"),
        ("rgba(70,20,150,", "rgba(25,50,110,"), ("rgba(70,40,120,", "rgba(30,55,100,"), ("rgba(70,30,140,", "rgba(28,52,105,"),
        ("#f1e6fc", "#e6f1fc"), ("#c79bee", "#9fc4ec"), ("#ae61e5 0%", "#2f6fc0 0%"),
        ("var BASES=" + _BASE_WHEEL + ";", "var BASES=" + _BLUE_WHEEL + ";"),
        ("var WHEEL=" + _BASE_WHEEL + ";", "var WHEEL=" + _BLUE_WHEEL + ";"),
        ("coloring:{title:'Color your calm',s0:'Pick a color. <em>Tap</em> to fill.',s1:'Slide to <em>shade</em>, or drag to paint.',s2:'No plan, no pressure.',end:'No rush. No noise. Just you and color.'}",
         f"coloring:{{title:'{title}',s0:'Pick a color. <em>Tap</em> to fill.',s1:'Slide to <em>shade</em>, or drag to paint.',s2:'No plan, no pressure.',end:'No rush. No noise. {end}'}}"),
    ]


THEMES["winterblue"] = _winterblue()

# ---- BẢN MỚI 09/11/2026 (không ghi đè bản cũ): logic "tô 3 vùng → đổ màu cả tranh" + phối màu nóng rực rỡ ----
# xmas2-t3 = đúng bản xmas2, chỉ đổi FINISH_AT 8 → 3. winterblue-noel = nền winterblue + palette Noel; cùng logic 3 vùng.
_TITLE_FIX = ("font:700 118px/1 var(--head);color:var(--ink)}", "font:700 84px/1 var(--head);color:var(--ink);white-space:nowrap}")   # "Cozy winter coloring" dài → 1 dòng, không đè dòng phụ
THEMES["xmas2-t3"] = _xmas2() + [FINISH3]
# winterblue-noel = nền winterblue (xanh) + bộ màu tô palette Noel (đỏ/xanh lá/vàng/kem — cùng bánh xe với xmas), cừu trắng (yêu cầu 09/11/2026); bỏ bản nền kem
_NOEL_WHEEL = "['#F4C542','#1F7A4D','#E8636F','#FFF4E0','#C8102E','#0F4C3A','#F08A4B','#8B1E2D','#9CC9E8']"
THEMES["winterblue-noel"] = [(o, n.replace(_BLUE_WHEEL, _NOEL_WHEEL)) if n.startswith("var ") else (o, n) for o, n in _winterblue("Cozy winter coloring", "Just cozy winter coloring.")] + [FINISH3, _TITLE_FIX]


G_RE = re.compile(r'<g\s+transform="([^"]*)"\s+fill="([^"]*)"\s+stroke="none"\s*>(.*?)</g>', re.S)
PATH_RE = re.compile(r'<path\s+d="([^"]*)"\s*/>', re.S)

# Tâm trạng (format mood): xoay tông của bộ màu chuẩn về một màu trung tâm h0 (độ), nén độ lệch tông còn kappa lần,
# giữ nguyên độ sáng (nên các vùng vẫn phân biệt được) → cả tranh đổi một "tông không khí" mà không ngả xám.
# (tên, h0, kappa, s_mul, s_add, l_mul, l_add, s_cap, màu mảnh bánh xe) — None = bộ màu gốc. s_cap chặn độ bão hoà để không ra màu neon.
MOODS = [
    ("Storybook", None, 0, 0, 0, 0, 0, 0, "#F59F84"),
    ("Blush", 345, .40, .95, .04, 1.0, .01, .70, "#F084A4"),
    ("Mint", 165, .30, .80, .04, 1.0, .0, .50, "#7CC6AC"),
    ("Honey", 36, .34, 1.0, .10, .97, .0, .72, "#EDB75A"),
    ("Lilac", 268, .38, .95, .05, 1.0, .0, .62, "#A98BE0"),
    ("Night", 240, .22, .50, .02, .50, .07, .38, "#6C67BD"),
]


def _rgb(h: str) -> tuple[float, float, float]:
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))  # type: ignore[return-value]


def _hex(c) -> str:
    return "#" + "".join(f"{max(0, min(255, round(v))):02X}" for v in c)


def mood_color(h: str, params) -> str:
    if params is None:
        return h.upper()
    h0, kappa, s_mul, s_add, l_mul, l_add, s_cap = params
    r, g, b = (v / 255 for v in _rgb(h))
    hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
    diff = ((hh * 360 - h0 + 180) % 360) - 180
    hn = ((h0 + diff * kappa) % 360) / 360
    sn = max(0.0, min(s_cap, ss * s_mul + s_add * (1 if ss > .02 else .4)))
    ln = max(0.0, min(1.0, ll * l_mul + l_add))
    r, g, b = colorsys.hls_to_rgb(hn, ln, sn)
    return _hex((r * 255, g * 255, b * 255))


def make_moods(cw: dict) -> list[dict]:
    out = []
    outside = cw.get("outside")
    for name, h0, kappa, s_mul, s_add, l_mul, l_add, s_cap, accent in MOODS:
        prm = None if h0 is None else (h0, kappa, s_mul, s_add, l_mul, l_add, s_cap)
        m = {"n": name, "a": accent, "c": [mood_color(s[2], prm) for s in cw["seeds"]]}
        if outside:
            m["o"] = mood_color(outside, prm)
        out.append(m)
    return out


def inline_art(svg_text: str) -> str:
    """Lấy phần nét của SVG (bỏ nền trắng, metadata, DOCTYPE) → thẻ <svg> nội tuyến."""
    m = G_RE.search(svg_text)
    if not m:
        raise SystemExit("SVG không đúng dạng potrace (<g transform fill stroke=none>) — cần chỉnh build.py")
    transform, fill, inner = m.groups()
    paths = [re.sub(r"\s+", " ", d).strip() for d in PATH_RE.findall(inner)]
    if not paths:
        raise SystemExit("SVG không có <path d=...>")
    body = "".join(f'<path d="{d}"/>' for d in paths)
    return (
        '<svg id="lines" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048" '
        'preserveAspectRatio="xMidYMid meet" role="img" aria-label="Artasy coloring page">'
        f'<g transform="{transform}" fill="{fill}" stroke="none">{body}</g></svg>'
    )


def load_arts() -> dict:
    return {a["id"]: a for a in json.loads(ARTS.read_text(encoding="utf-8"))["arts"]}


def art_block(art_id: str) -> dict:
    """Một tranh đóng gói sẵn cho format nhiều tranh: nét SVG nội tuyến + bộ màu chuẩn + tiêu đề."""
    arts = load_arts()
    if art_id not in arts:
        raise SystemExit(f"tranh {art_id} chưa có trong arts.json")
    cw = HERE / "colorways" / f"{art_id}.json"
    if not cw.is_file() and not arts[art_id].get("no_autofill"):
        raise SystemExit(f"tranh {art_id} chưa có bộ màu chuẩn colorways/{art_id}.json")
    return {
        "id": art_id,
        "title": arts[art_id].get("title", ""),
        "svg": inline_art((HERE / f"{art_id}.svg").read_text(encoding="utf-8")),
        "cw": json.loads(cw.read_text(encoding="utf-8")) if cw.is_file() else None,   # no_autofill: chỉ dùng ở format không tự hoàn thiện tranh (gallery — người xem tự tô)
    }


def out_name(art_id: str, fmt: str = "coloring", theme: str | None = None) -> str:
    """Tên file chuẩn theo format + category tranh (arts.json) — không đặt tay."""
    arts = load_arts()
    if art_id not in arts:
        raise SystemExit(f"tranh {art_id} chưa có trong arts.json — thêm id + category (theo catalog) trước, rồi mới dựng")
    if fmt not in FORMATS:
        raise SystemExit(f"format {fmt} không hợp lệ — chọn một trong {FORMATS}")
    ver = f"v1-{theme}" if theme else "v1-brand"
    return f"aa_applovin_{fmt}-{arts[art_id]['category']}-{art_id}_{ver}-9x16{EXT}"


def build_one(svg_name: str, template: str, out_arg: str | None, fmt: str = "coloring", arts_extra: str | None = None, theme: str | None = None) -> int:
    art_id = Path(svg_name).stem
    out_arg = out_arg or out_name(art_id, fmt, theme)
    tpl = (HERE / template).read_text(encoding="utf-8")
    for old, new in THEMES.get(theme or "", []):
        if old not in tpl:
            raise SystemExit(f"chủ đề {theme}: không thấy đoạn cần đổi trong khuôn → {old[:60]}")
        tpl = tpl.replace(old, new)
    svg = (HERE / svg_name).read_text(encoding="utf-8")
    page = tpl.replace("__ART_SVG__", inline_art(svg)).replace("__ART_NAME__", svg_name).replace("__FORMAT__", json.dumps(fmt))
    cw = HERE / "colorways" / f"{art_id}.json"          # bộ màu tô chuẩn của tranh (bắt buộc để giao — xem playable-guideline §3)
    if theme and (HERE / "colorways" / f"{art_id}.{theme}.json").is_file():   # bộ màu riêng của chủ đề (vd winter) thắng bộ màu gốc
        cw = HERE / "colorways" / f"{art_id}.{theme}.json"
    if not cw.is_file():
        print(f"⚠️ {art_id}: CHƯA có bộ màu chuẩn colorways/{art_id}.json — auto-tô không đạt chuẩn đẹp, KHÔNG giao bản này")
        cw_text = "null"
    else:
        cw_obj = json.loads(cw.read_text(encoding="utf-8"))
        if fmt == "mood":
            cw_obj["moods"] = make_moods(cw_obj)
        cw_text = json.dumps(cw_obj, ensure_ascii=False, separators=(",", ":"))
    page = page.replace("__COLORWAY__", cw_text)
    # format nhiều tranh (pickpage): nhúng thêm nét + bộ màu của các tranh còn lại để chọn ngay trong một file
    if fmt in MULTI_ART:
        ids = [art_id] + [i.strip() for i in (arts_extra or "").split(",") if i.strip() and i.strip() != art_id]
        if len(ids) < 2:
            raise SystemExit(f"format {fmt} cần nhiều tranh — thêm --arts <mã>,<mã> (ngoài --svg)")
        blocks = json.dumps([art_block(i) for i in ids], ensure_ascii=False, separators=(",", ":"))
    else:
        blocks = "null"
    page = page.replace("__ARTS_JSON__", blocks)
    ref = HERE / "colorways" / f"{art_id}.ref.png"
    if fmt == "peek":
        if not ref.is_file():
            raise SystemExit(f"thiếu ảnh mẫu {ref} — chạy author_colorway.py export {art_id}")
        page = page.replace("__REF_B64__", base64.b64encode(ref.read_bytes()).decode("ascii"))
    else:
        page = page.replace("__REF_B64__", "")
    for ph, fname in (("__FONT_MANROPE_B64__", "manrope-500-700.woff"), ("__FONT_PETRONA_B64__", "petrona-700.woff")):
        if ph in page:
            f = HERE / "fonts" / fname
            if not f.is_file():
                raise SystemExit(f"thiếu phông {f} — chạy _src/make_fonts.py trước")
            page = page.replace(ph, base64.b64encode(f.read_bytes()).decode("ascii"))
    if "__ICON_B64__" in page:
        if not ICON.is_file():
            raise SystemExit(f"thiếu icon {ICON} — chạy brand-pack-extracted/extract_from_store.py trước")
        page = page.replace("__ICON_B64__", base64.b64encode(ICON.read_bytes()).decode("ascii"))
    out = (Path(out_arg) if re.search(r"[\\/]", out_arg) else OUT_DIR / out_arg).resolve()  # có dấu / → đường dẫn đầy đủ
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8", newline="\n")

    size = out.stat().st_size
    ext = re.findall(r'(?:src|href)\s*=\s*["\']?(?:https?:)?//|url\(\s*["\']?https?:|@import|fetch\(|XMLHttpRequest', page)
    left = re.findall(r"__[A-Z_0-9]+__", page)
    print(f"đã dựng: {out.name} · {size:,} B ({size / LIMIT_BYTES:.2%} của trần 5 MB) · tài nguyên ngoài: "
          f"{'KHÔNG' if not ext else f'CÓ → {ext}'} · chỗ giữ chỗ chưa thay: {'KHÔNG' if not left else f'CÒN → {left}'}")
    return 1 if size > LIMIT_BYTES or ext or left or not cw.is_file() else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--all", action="store_true", help="dựng mọi (tranh × format) trong arts.json")
    ap.add_argument("--svg", default="3250130001.svg", help="tên file SVG trong _src/")
    ap.add_argument("--format", default="coloring", choices=FORMATS, help="format playable (mặc định coloring = bản gốc)")
    ap.add_argument("--template", default="playable.template" + EXT, help="khuôn trong _src/")
    ap.add_argument("--out", default=None, help="đặt tên tay (mặc định: tên chuẩn theo format + category từ arts.json)")
    ap.add_argument("--theme", default=None, choices=tuple(THEMES), help="chủ đề màu (mặc định: tím store)")
    ap.add_argument("--arts", default=None, help="mã các tranh phụ, phân tách bằng dấu phẩy (chỉ format nhiều tranh: pickpage)")
    args = ap.parse_args()
    if args.all:
        rc = 0
        for a in load_arts().values():
            for fmt in a.get("formats", ["coloring"]):
                rc = max(rc, build_one(f"{a['id']}.svg", args.template, None, fmt))
        return rc
    return build_one(args.svg, args.template, args.out, args.format, args.arts, args.theme)


if __name__ == "__main__":
    raise SystemExit(main())
