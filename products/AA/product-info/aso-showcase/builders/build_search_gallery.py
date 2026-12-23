"""Search Result — BẢN GỌN (Leader 23/10: "bỏ palette + các loại brush, thêm tranh vào để trông gọn gàng hơn"). Tiêu đề 'Make a lovely mess' cùng style khung 1, 3840x2560.
KHÔNG bánh xe màu, KHÔNG cọ/công cụ, KHÔNG giọt sơn: chỉ tranh (thẻ trắng + washi) trên nền violet có dải cọ + vài sao.

  PYTHONIOENCODING=utf-8 python build_search_gallery.py [E F G] [--deck en-US]     ->  set4/search/S_<tên>.png
  E = Bộ ba phẳng: 3 thẻ cùng đường cơ sở, tranh chính (nửa nét–nửa màu) ở giữa lớn hơn.
  F = Mosaic: tranh chính lớn bên trái + lưới 2x2 bốn tranh nhỏ bên phải.
  G = Xoè: 3 thẻ chồng nhẹ, nghiêng đối xứng như quạt bài, tranh chính ở trước.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_assets as ba  # noqa: E402
import kit  # noqa: E402

W, H = kit.DEV["search"]["W"], kit.DEV["search"]["H"]
FILT = "saturate(1.22) contrast(1.05) brightness(1.02)"
# tranh nhỏ — bản màu đã chọn cho hợp nền violet (ấm/ngọc xen kẽ với tranh chính lạnh)
ARTS = {
    "bear": "art/3190010001__vivid.png",        # gấu ôm bí ngô — cam ấm
    "lake": "art/1810340001__mint.png",         # làng ven hồ — ngọc/hồng
    "capy": "art/1940440001__vivid.png",        # capybara suối nước nóng — nâu/xanh
    "castle": "art/1810310001__peach.png",      # lâu đài — hồng/tím
    "fairy": "art/1260100001__vivid.png",       # tiên hái quả — hồng/xanh lá
    "mug": "art/1710140001__vivid.png",         # cốc thu — tím/cam, có khung màu
    "balloon": "art/2820160001__peach.png",     # khinh khí cầu hoa — hồng/ngọc
}


TINT = {}   # khoá tranh nền trắng → màu nền pastel (nhân màu: trắng thành màu nền, nét/màu tranh giữ nguyên) để thẻ không thành ô trắng trống


SAT = {}    # khoá tranh → hệ số bão hoà riêng (mặc định 1.22) — hạ cho tranh quá chói


def plain_card(key, x, y, S, rot, z, tape, tape_rot=-3, tape_on=True, thin=False, soft=False, view=None, tape_which=(True, True)):
    """Thẻ tranh ĐÃ TÔ ĐỦ (cùng khung trắng/bo góc/bóng/washi với art_card)."""
    pad = round(S * (0.014 if thin else 0.04))
    r_in, r_out = (S * .042, S * .055) if thin else (S * .06, S * .1)
    shadow = (f"0 {S * .05:.0f}px {S * .09:.0f}px -{S * .02:.0f}px rgba(30,5,70,.55),0 8px 22px rgba(30,5,70,.3)" if soft else
              f"0 {S * .11:.0f}px {S * .18:.0f}px -{S * .04:.0f}px rgba(30,5,70,.6),0 16px 38px rgba(30,5,70,.28),0 0 110px 20px rgba(30,5,70,.34)")
    tint = TINT.get(key)
    vb = "0 0 2048 2048" if view is None else f"{view[0]:.0f} {view[1]:.0f} {view[2]:.0f} {view[2]:.0f}"   # view = (x, y, cạnh) cắt sát vùng tranh để bớt lề trắng trong file gốc
    filt = f"saturate({SAT.get(key, 1.22)}) contrast(1.05) brightness(1.02)"
    svg = (f'<svg viewBox="{vb}" style="width:100%;height:100%;display:block;border-radius:{r_in:.0f}px;background:{tint or "#fff"};{"isolation:isolate" if tint else ""}">'
           f'<image href="{ARTS[key]}" x="0" y="0" width="2048" height="2048" style="filter:{filt}{";mix-blend-mode:multiply" if tint else ""}"/></svg>')
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{S}px;height:{S}px;transform:rotate({rot}deg);z-index:{z}">'
            f'<div style="position:absolute;inset:0;padding:{pad}px;background:#fff;border-radius:{r_out:.0f}px;'
            f'box-shadow:{shadow}">{svg}</div>'
            f'{ba.corner_tapes(S, tape, tape_which) if tape_on else ""}</div>')


def hero(x, y, S, rot, z, tape="#F6A596", uid="h", reveal_x=170, thin=False, soft=False):
    return ba.art_card("half", x, y, S, rot, z, tape, -4, uid=uid, reveal_x=reveal_x, thin=thin, soft=soft)


def page(name, body, glows, deck="en-US"):
    """Tiêu đề theo bộ chữ `deck` (1 dòng, cỡ tự co theo độ dài như build_assets.search). en-US giữ tên gốc; ngôn ngữ khác thêm hậu tố."""
    title, fs, plain = ba.search_title(deck)
    extra = f"<style>h1{{font-size:{fs}px}}</style>" if fs != kit.DEV["search"]["h1"] else ""
    print("search", name, deck, repr(plain), "font", fs)
    return kit.page(name if deck == "en-US" else f"{name}__{deck}", "search", ba.BG_SEARCH, glows, body + extra, title, "", title_zone=True)


GLOW = kit.glow(300, 500, 3000, 2200, "rgba(240,132,164,.55)", .40)


def opt_E(deck="en-US"):
    S_h, S_s = 1200, 880
    cy = 1500
    gap = 56
    total = S_s + gap + S_h + gap + S_s
    x0 = (W - total) // 2
    body = ba.ribbons(W, H, [(-120, 700, 1500, 640, 40, 190, "#3FC6C0", .6), (2400, 2380, 3980, 2310, -40, 170, "#C0B2E3", .58),
                             (-120, 2300, 1400, 2250, 30, 150, "#F59E83", .58), (2600, 760, 3980, 700, -30, 150, "#F06AA8", .55)])
    body += plain_card("mug", x0, cy - S_s // 2 + 40, S_s, -3.2, 40, "#A9DDC4", 3)
    body += hero(x0 + S_s + gap, cy - S_h // 2, S_h, 0.8, 42, "#F6A596", "eh", reveal_x=150)
    body += plain_card("bear", x0 + S_s + gap + S_h + gap, cy - S_s // 2 + 20, S_s, 2.8, 40, "#F7D58B", -3)
    body += (kit.sparkle(420, 880, 100, "#fff", 8) + kit.sparkle(3340, 800, 92, "#fff", -8) + kit.sparkle(1920, 770, 96, "#FFE5E4", 6, .95)
             + kit.sparkle(3380, 2180, 76, "#FFE5E4", 12, .9) + kit.dot(520, 2150, 22, "#F084A4") + kit.dot(3320, 770, 20, "#9EC582"))
    return page("S_E_triptych", body, GLOW, deck)


def opt_F(deck="en-US"):
    S_h, S_s, g = 1500, 700, 70
    x0 = (W - (S_h + 100 + 2 * S_s + g)) // 2
    y0 = 760
    body = ba.ribbons(W, H, [(-120, 640, 1300, 600, 40, 190, "#3FC6C0", .6), (2500, 2420, 3980, 2360, -40, 160, "#C0B2E3", .58),
                             (-120, 2440, 1700, 2380, 30, 140, "#F59E83", .58), (2700, 700, 3980, 640, -30, 140, "#F06AA8", .5)])
    body += hero(x0, y0, S_h, -1.6, 42, "#F6A596", "fh", reveal_x=170)
    gx = x0 + S_h + 100
    cells = [("balloon", gx, y0 - 10, 2.4, "#C9B8F0"), ("capy", gx + S_s + g, y0 + 12, -2.0, "#F7D58B"),
             ("mug", gx, y0 + S_s + g - 14, -2.4, "#F6A596"), ("bear", gx + S_s + g, y0 + S_s + g + 6, 2.0, "#A9DDC4")]
    for i, (k, x, y, r, t) in enumerate(cells):
        body += plain_card(k, x, y, S_s, r, 40 + i, t, 3 if i % 2 else -3)
    body += (kit.sparkle(380, 2340, 84, "#FFE5E4", -10, .95) + kit.sparkle(3470, 640, 96, "#fff", 8) + kit.sparkle(2300, 640, 80, "#fff", 0, .9)
             + kit.dot(3460, 2330, 22, "#F084A4") + kit.dot(2060, 2370, 18, "#9EC582"))
    return page("S_F_mosaic", body, GLOW, deck)


def opt_G(deck="en-US"):
    S_h, S_s, ov = 1400, 1050, 230
    total = S_s + S_h + S_s - 2 * ov
    x0 = (W - total) // 2
    cy = 1500
    body = ba.ribbons(W, H, [(-120, 760, 1500, 700, 40, 190, "#3FC6C0", .6), (2300, 2400, 3980, 2330, -40, 170, "#C0B2E3", .58),
                             (-120, 2330, 1500, 2280, 30, 150, "#F59E83", .58), (2500, 1000, 3980, 940, -30, 150, "#F06AA8", .5)])
    body += plain_card("mug", x0, cy - S_s // 2 + 70, S_s, -8, 40, "#A9DDC4", 3)
    body += plain_card("bear", x0 + S_s + S_h - 2 * ov, cy - S_s // 2 + 70, S_s, 8, 40, "#F7D58B", -3)
    body += hero(x0 + S_s - ov, cy - S_h // 2, S_h, 0, 44, "#F6A596", "gh", reveal_x=170)
    body += (kit.sparkle(420, 900, 96, "#fff", 8) + kit.sparkle(3320, 800, 92, "#fff", -8) + kit.sparkle(1920, 760, 92, "#FFE5E4", 6, .95)
             + kit.sparkle(3300, 2250, 76, "#FFE5E4", 12, .9) + kit.dot(480, 2150, 22, "#F084A4") + kit.dot(3250, 800, 20, "#9EC582"))
    return page("S_G_spread", body, GLOW, deck)


if __name__ == "__main__":
    args = sys.argv[1:]
    keys = [a for a in args if a in ("E", "F", "G")] or ["E", "F", "G"]
    decks = ["en-US"]
    if "--decks" in args:
        v = args[args.index("--decks") + 1]
        decks = ["en-US", "en-GB", "de-DE", "es-ES", "fr-CA", "fr-FR"] if v == "all" else v.split(",")
    for k in keys:
        for d in decks:
            ba.finish({"E": opt_E, "F": opt_F, "G": opt_G}[k](d))
