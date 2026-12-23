"""Artasy (AA) — 2 creative asset MỚI của App Store (Apple 05/10/2026): HEADER trang sản phẩm (21:9) + ảnh SEARCH RESULT (3:2).
KHÔNG chữ (Leader 23/10/2026: header chỉ một tranh đã tô đủ, cùng style bộ screenshot). Cần iOS/iPadOS 27+; thiếu asset thì Apple dùng screenshot/preview như cũ.

Tranh: 1315040001 bản màu -02 (nghệ sĩ tô sẵn, Drive /30_7/Output/1315040001) — tách 2 lớp của file Illustrator: "Mang" (mảng màu) và "Net_11_" (nét).
  → art/1315040001_02_color.png (đủ màu)  +  art/1315040001_02_line.png (chỉ nét trên nền trắng, dùng cho nửa chưa tô).

  PYTHONIOENCODING=utf-8 python build_assets.py [prep|header|search]   ->  set4/header/A1_header.png · set4/search/A2_search.png
Cỡ: header 3840x1646 (21:9, jpg/png không alpha) · search 3840x2560 (3:2, trong khoảng 1920x1280–3840x2560).
Vùng an toàn CHƯA có số từ Apple (nằm trong template) → giữ vật chính trong ô giữa, cách mép ≥ 10% ngang / 8% dọc; phần tràn mép chỉ là trang trí.
"""
import math
import re
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_s4_1r as b1  # noqa: E402  (die_cut, wheel_asset, build_swipe, tool, droplet)
import build_s4_6 as b6  # noqa: E402  (paint, tape)
import kit  # noqa: E402

ART_ID = "1315040001"
SVG = HERE / "art_src" / f"{ART_ID}-02.svg"
COLOR, LINE = f"art/{ART_ID}_02_color.png", f"art/{ART_ID}_02_line.png"
RES = 2560


def prep():
    """Tách lớp nét khỏi mảng màu rồi render cả hai ở 2560 px (vector → nét sắc ở mọi cỡ thẻ)."""
    from playwright.sync_api import sync_playwright
    s = SVG.read_text(encoding="utf-8")
    i_m, i_n = s.index('<g id="Mang">'), s.index('<g id="Net_11_">')
    assert i_m < i_n, "thứ tự lớp lạ"
    head, tail = s[:i_m], s[i_n:]
    line_svg = head + tail                      # bỏ lớp Mang → còn style + lớp Net + </svg>
    (HERE / "art_src" / f"{ART_ID}-02_line.svg").write_text(line_svg, encoding="utf-8")
    (HERE / "art").mkdir(exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for src, out, bg in ((SVG, COLOR, "transparent"), (HERE / "art_src" / f"{ART_ID}-02_line.svg", LINE, "#fff")):
            html = HERE / "_prep_art.html"
            html.write_text(f'<html><body style="margin:0;background:{bg}"><img src="{src.as_uri()}" style="width:{RES}px;height:{RES}px;display:block;background:#fff"></body></html>', encoding="utf-8")
            pg = b.new_page(viewport={"width": RES, "height": RES})
            pg.goto(html.as_uri())
            pg.wait_for_timeout(900)
            pg.screenshot(path=str(HERE / out))
            pg.close()
            html.unlink()
        b.close()
    for out in (COLOR, LINE):
        im = Image.open(HERE / out).convert("RGB")
        im.save(HERE / out)
        print(out, im.size)


def corner_tapes(S, color, which=(True, True)):
    """Hai mảnh washi nhỏ chéo ở hai góc trên thẻ (như dán polaroid) — không che phần giữa mép trên của tranh."""
    one = lambda left, rot, w, h: (f'<div style="position:absolute;left:{left}px;top:{-h / 2 + S * .035:.0f}px;width:{w:.0f}px;height:{h:.0f}px;background:{color};opacity:.92;transform:rotate({rot}deg);z-index:3;'
                             f'clip-path:polygon(0 8%,3% 0,7% 12%,11% 0,15% 10%,100% 0,97% 20%,100% 38%,96% 55%,100% 74%,97% 100%,85% 88%,70% 100%,0 92%,3% 70%,0 50%,4% 30%);'
                             f'box-shadow:0 6px 14px rgba(20,5,60,.2)"></div>')
    return (one(-S * .07, -34, S * .27, S * .075) if which[0] else "") + (one(S * 1.07 - S * .235, 41, S * .235, S * .066) if which[1] else "")


def ribbons(W, H, specs, z=4):
    """Dải sơn cọ bản rộng CÓ LÔNG CỌ (bgart.bristle). Rách mép/đầu dải bằng MẶT NẠ alpha bị displacement (kéo dài theo hướng dải → sợi xơ),
    KHÔNG áp bộ lọc lên lớp màu — vòng 3 art-director: lọc cả thân dải sinh vân sóng nước, mất lông cọ. Mọi đầu nét: cắt phẳng (không bo tròn vector)."""
    import random
    import bgart
    out = ""
    for i, (x0, y0, x1, y1, bend, width, color, body) in enumerate(specs):
        rnd = random.Random(f"assets-{i}-{color}")
        out += bgart.bristle(rnd, x0, y0, x1, y1, bend, width, color, 84, W / 2064.0, body=body).replace('stroke-linecap="round"', 'stroke-linecap="butt"')
    solid = re.sub(r'stroke-opacity="[0-9.]+"', 'stroke-opacity="1"', out)          # bản đặc để làm mặt nạ (alpha = 1 nơi có nét)
    sc = round(78 * W / 3840)
    defs = (f'<defs><filter id="rf" filterUnits="userSpaceOnUse" x="-300" y="-300" width="{W + 600}" height="{H + 600}">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.004 0.09" numOctaves="3" seed="11" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="{sc}" xChannelSelector="R" yChannelSelector="G"/></filter>'
            f'<mask id="rm" maskUnits="userSpaceOnUse" x="-300" y="-300" width="{W + 600}" height="{H + 600}" style="mask-type:alpha"><g filter="url(#rf)">{solid}</g></mask></defs>')
    return (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:{z};pointer-events:none" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{defs}<g mask="url(#rm)">{out}</g></svg>')


def art_card(kind, x, y, S, rot, z, tape_color, tape_rot=-3, uid="a", seed=4, reveal_x=0, thin=False, soft=False, tape_which=(True, True)):
    """Thẻ trang tranh khung trắng như bộ screenshot (S = cạnh ngoài; (x,y) = góc trái-trên trước khi xoay). kind: 'done' | 'half' (nửa nét · nửa màu, mép cọ)."""
    defs = mask_attr = ""
    if kind == "half":
        d = reveal_x
        defs = (f'<defs><filter id="e{uid}" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.011" numOctaves="2" seed="{seed}" result="n1"/>'
                f'<feDisplacementMap in="SourceGraphic" in2="n1" scale="150" xChannelSelector="R" yChannelSelector="G" result="d1"/>'
                f'<feTurbulence type="fractalNoise" baseFrequency="0.09 0.012" numOctaves="2" seed="9" result="n2"/>'
                f'<feDisplacementMap in="d1" in2="n2" scale="30" xChannelSelector="R" yChannelSelector="G"/></filter>'
                f'<mask id="m{uid}" maskUnits="userSpaceOnUse" x="-400" y="-400" width="2900" height="2900"><g filter="url(#e{uid})" fill="#fff">'
                f'<path d="M{760 + d},-200 C{930 + d},180 {610 + d},430 {790 + d},760 S{1010 + d},1140 {820 + d},1500 S{690 + d},1880 {900 + d},2300 L2500,2300 L2500,-200 Z"/></g></mask></defs>')
        mask_attr = f' mask="url(#m{uid})"'
    img_line = f'<image href="{LINE}" x="0" y="0" width="2048" height="2048"/>'
    img_col = f'<image href="{COLOR}" x="0" y="0" width="2048" height="2048" style="filter:saturate(1.32) contrast(1.06) brightness(1.03)"{mask_attr}/>'
    layers = (img_line + img_col) if kind == "half" else (img_line if kind == "line" else img_col)
    pad = round(S * (0.014 if thin else 0.04))
    r_in, r_out = (S * .042, S * .055) if thin else (S * .06, S * .1)
    shadow = (f"0 {S * .05:.0f}px {S * .09:.0f}px -{S * .02:.0f}px rgba(30,5,70,.55),0 8px 22px rgba(30,5,70,.3)" if soft else
              f"0 {S * .11:.0f}px {S * .18:.0f}px -{S * .04:.0f}px rgba(30,5,70,.6),0 16px 38px rgba(30,5,70,.28),0 0 130px 24px rgba(30,5,70,.38)")
    svg = (f'<svg viewBox="0 0 2048 2048" style="width:100%;height:100%;display:block;border-radius:{r_in:.0f}px;background:#fff">{defs}{layers}</svg>')
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{S}px;height:{S}px;transform:rotate({rot}deg);z-index:{z}">'
            f'<div style="position:absolute;inset:0;padding:{pad}px;background:#fff;border-radius:{r_out:.0f}px;'
            f'box-shadow:{shadow}">{svg}</div>'
            f'{corner_tapes(S, tape_color, tape_which) if any(tape_which) else ""}</div>')


# nền violet-họ đủ sâu để thẻ tranh sáng bật ra (cùng họ bộ screenshot); gradient ngang cho khung rộng
BG_WIDE = "linear-gradient(98deg,#3F2DAA 0%,#5B2BB8 46%,#7E2FBB 100%)"
BG_SEARCH = "linear-gradient(104deg,#4A36B8 0%,#5F2EBB 48%,#8332BC 100%)"


def header_card():
    W, H = kit.DEV["header"]["W"], kit.DEV["header"]["H"]
    # dải cọ lông cọ, lấy màu từ tranh; lệch nhau hai bên thẻ (không đối xứng) + hai vệt mờ ở góc trên để góc không trống
    rib = ribbons(W, H, [
        (-120, 610, 1330, 560, 40, 210, "#3FC6C0", .62), (2480, 720, 3980, 630, -50, 200, "#3FC6C0", .62),
        (-120, 1240, 1320, 1180, 50, 230, "#F06AA8", .62), (2400, 1020, 3980, 1100, -60, 220, "#F06AA8", .62),
        (2300, 1580, 3980, 1430, 40, 150, "#C0B2E3", .6), (-120, 1500, 1080, 1470, 30, 120, "#FFB347", .6),
        (-120, 130, 1000, 90, 20, 110, "#F3A8AD", .38), (2900, 110, 3980, 170, -20, 110, "#F3A8AD", .38)])
    S = 1190
    x, y = (W - S) // 2, (H - S) // 2
    card = art_card("done", x, y, S, -2.2, 40, "#F6A596", uid="hd")
    deco = (kit.sparkle(700, 295, 112, "#fff", 8) + kit.sparkle(3300, 270, 96, "#FFE5E4", -10, .95)
            + kit.sparkle(1060, 950, 84, "#fff", 0, .95) + kit.sparkle(2750, 1290, 92, "#fff", 12)
            + kit.dot(1235, 1000, 22, "#F59F84") + kit.dot(2690, 825, 24, "#F084A4")
            + kit.dot(1000, 700, 16, "#9EC582") + kit.dot(2900, 1040, 18, "#C0B2E3"))
    glow = kit.glow(W // 2 - 1700, -300, 3400, H + 600, "rgba(240,132,164,.55)", .40)
    return kit.page("A1_header", "header", BG_WIDE, glow, rib + card + deco, "", "", title_zone=False)


def header():
    """HEADER KÍN KHUNG (Leader 23/10): tranh được MỞ RỘNG (outpaint bằng GPT Image qua Codex, tham chiếu = bản màu của tranh) thành panorama 21:9, phóng 2x vào 3840x1646.
    Nguồn: art_src/header_panorama_ai.png (1916x821) + lời nhắc ở art_src/header_panorama_PROMPT.txt (đầu ra AI không tái lập chính xác — giữ file nguồn)."""
    from PIL import ImageEnhance, ImageFilter
    src = HERE / "art_src" / "header_panorama_ai.png"
    im = Image.open(src).convert("RGB")
    assert abs(im.width / im.height - 3840 / 1646) < 0.01, im.size
    up = im.resize((3840, 1646), Image.LANCZOS)
    up = up.filter(ImageFilter.UnsharpMask(radius=1.8, percent=50, threshold=2))
    up = ImageEnhance.Contrast(up).enhance(1.04)
    out = kit.OUT_ROOT / "header" / "A1_header.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    up.save(out)
    return out


_SEARCH_CACHE = {}


def search_body():
    """Thân ảnh Search Result (không chữ). Dựng tài sản 1 lần rồi dùng lại cho mọi ngôn ngữ."""
    if "body" in _SEARCH_CACHE:
        return _SEARCH_CACHE["body"]
    W, H = kit.DEV["search"]["W"], kit.DEV["search"]["H"]
    PW, PH = W, H
    assets = {
        "pen": b1.die_cut("ui_el/cut/brush_autograph_selected.png", "sA_pen", outline=3),
        "grain": b1.die_cut("ui_el/cut/brush_grain_selected.png", "sA_grain", outline=3),
        "soft": b1.die_cut("ui_el/cut/brush_soft_selected.png", "sA_soft", outline=3),
        "roller": b1.die_cut("ui_el/cut/brush_texture_selected.png", "sA_roller", outline=3),
    }
    wheel_path, aw, ah, (pcx, pcy) = b1.wheel_asset("sA_wheel")
    px, py = 2930, 2660                       # tâm bánh xe: dưới đáy khung → chỉ lộ nửa vành trên (như khung 1)
    wheel_w, wrot = 1560, -10
    SW = wheel_w / 1280
    wl, wt = px - pcx * SW, py - pcy * SW
    wheel = (f'<img src="{wheel_path}" style="position:absolute;left:{wl:.1f}px;top:{wt:.1f}px;width:{aw * SW:.1f}px;height:{ah * SW:.1f}px;'
             f'transform-origin:{pcx * SW:.1f}px {pcy * SW:.1f}px;transform:rotate({wrot}deg);z-index:52;'
             f'filter:drop-shadow(0 46px 56px rgba(30,5,70,.55)) drop-shadow(0 12px 22px rgba(30,5,70,.35)) drop-shadow(0 -2px 12px rgba(30,5,70,.42))">')
    k = wheel_w / 1300
    tools = ""
    for nm, a, R, sc, z in (("pen", 3, 1040 * k, 1.12 * k, 46), ("grain", 14, 1170 * k, 1.12 * k, 47), ("soft", 25, 1110 * k, 1.12 * k, 48), ("roller", 36, 975 * k, 1.12 * k, 49)):
        t = math.radians(a)
        tools += b1.tool(assets[nm], px + R * math.sin(t), py - R * math.cos(t), a, z, scale=sc)
    body = ribbons(PW, PH, [(-120, 1930, 1700, 1860, 60, 230, "#F06AA8", .62), (-120, 860, 1300, 820, 40, 190, "#3FC6C0", .62),
                            (-120, 2460, 1500, 2390, 30, 140, "#F59E83", .6)])
    swipe_path = b1.build_swipe("sA_swipe", PW, PH, [[3080, 2520], [3440, 1900], [2800, 1460], [1950, 1060]], 300, 120, tone_split=0.92)
    body += f'<img src="{swipe_path}" style="position:absolute;left:0;top:0;width:{PW}px;height:{PH}px;z-index:6;opacity:.93">'
    S = 1600
    body += art_card("half", 430, 700, S, -2.6, 40, "#F6A596", -4, uid="sr", reveal_x=170)
    drops = "".join(b1.droplet(a, b, r, col, -131 + da) for (a, b, r, col, da) in (
        (3380, 1150, 33, "#F59F84", 16), (3150, 940, 38, "#9EC582", -12), (2900, 760, 25, "#F3A8AD", 2), (3620, 1420, 30, "#FFE5E4", -18), (3470, 720, 36, "#F084A4", 9)))
    deco = (kit.sparkle(2640, 650, 124, "#fff", 8) + kit.sparkle(3640, 900, 84, "#fff", 0, .9) + kit.sparkle(330, 2330, 80, "#FFE5E4", -10, .95)
            + kit.dot(300, 960, 26, "#F084A4"))
    glows = kit.glow(300, 500, 3000, 2200, "rgba(240,132,164,.60)", .42)
    _SEARCH_CACHE["body"] = (body + tools + wheel + drops + deco, glows)
    return _SEARCH_CACHE["body"]


def search_title(deck_key):
    """Tiêu đề khung 1 của bộ chữ `deck_key`, MỘT dòng (khung screenshot ngắt 2 dòng; ở 3:2 ngang một dòng để chừa chỗ cho tranh) + cỡ chữ tự co theo độ dài (>= 74%)."""
    import json
    deck = json.load(open(HERE / "copy_deck_i18n.json", encoding="utf-8"))["decks"][deck_key]
    title = next(x for x in deck if x["n"] == 1)["title"].replace("<br>", " ")
    plain = re.sub(r"<[^>]+>", "", title)
    base = kit.DEV["search"]["h1"]
    fs = min(base, round(base * 18 / len(plain)))
    return title, max(fs, round(base * 0.74)), plain


def search(deck_key="en-US"):
    body, glows = search_body()
    title, fs, plain = search_title(deck_key)
    extra = f"<style>h1{{font-size:{fs}px}}</style>" if fs != kit.DEV["search"]["h1"] else ""
    print("search", deck_key, repr(plain), "font", fs)
    return kit.page(f"A2_search_{deck_key}", "search", BG_SEARCH, glows, body + extra, title, "", title_zone=True)


def finish(out):
    im = Image.open(out)
    if im.mode != "RGB":
        im.convert("RGB").save(out)
    print("size", Image.open(out).size, Image.open(out).mode, Path(out).stat().st_size // 1024, "KB")


if __name__ == "__main__":
    what = sys.argv[1:] or ["prep", "header", "search"]
    if "prep" in what:
        prep()
    if "header" in what:
        finish(header())
    if "search" in what:
        for deck in ("en-US", "en-GB", "de-DE", "fr-FR", "fr-CA", "es-ES"):
            finish(search(deck))
