"""Artasy (AA) — khung 5 "artists" (ARTIST COLLECTION, KHÔNG máy): bong bóng chân dung Nan + thẻ tên + chữ ký + 5 bìa bộ sưu tập artist thật.
Chữ: kit.copy(5). Thành phần: ui_el/covers (bìa gốc, avatar, chữ ký). Chạy: python build_s4_5.py  ->  set4/ipad/5_artists.png + set4/iphone/5_artists.png
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit                                          # noqa: E402
from callout_lib import swipe, crop_asset           # noqa: E402

INK = "#3E3B47"
AV = "ui_el/covers/nan_avatar_circle.png"
SIG = crop_asset("ui_el/covers/nan_signature.png", (180, 124, 1820, 1784), "s45_sig")      # 1640x1660, chữ ký đỏ gốc
AV_CX, AV_CY, AV_PHOTO_R = 367.5, 391.0, 308.0                                              # hình học vòng chân dung gốc (782x782)

# bìa gốc: (đường dẫn, tỉ lệ rộng/cao, số trang như UI)
COVERS = {
    "kuro": ("ui_el/covers/kuro.png", 2048 / 914, 12),
    "joocee": ("ui_el/covers/joocee.png", 1024 / 457, 12),
    "sweet_kiki": ("ui_el/covers/sweet_kiki.png", 2134 / 952, 12),
    "garden_dream": ("ui_el/covers/garden_dream.png", 2048 / 914, 12),
    "boomie": ("ui_el/covers/nan_boomie_cat.png", 1025 / 458, 11),
}


def paint_disc(cx, cy, r, color, op=1.0, seed=3, scale=20, z=46):
    """Đĩa sơn lệch tâm sau bong bóng: chỉ thò ra một vành lưỡi liềm, mép loang như nét cọ."""
    fid = f"pd{seed}"
    return (f'<svg style="position:absolute;left:0;top:0;width:2064px;height:2796px;pointer-events:none;z-index:{z}" viewBox="0 0 2064 2796">'
            f'<defs><filter id="{fid}" x="-8%" y="-8%" width="116%" height="116%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.011 0.026" numOctaves="3" seed="{seed}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="{scale}" xChannelSelector="R" yChannelSelector="G"/></filter></defs>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" fill-opacity="{op}" filter="url(#{fid})"/></svg>')


def brush(d, width, color, opacity=.9, seed=3, z=6, scale=44, W=2064, H=2796):
    """Nét cọ sơn: stroke tròn đầu + nhiễu làm mép lem; vùng lọc phủ cả khung nên đầu nét không bị cắt phẳng."""
    fid = f"br{seed}{abs(hash(d)) % 9999}"
    return (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;pointer-events:none;z-index:{z}" viewBox="0 0 {W} {H}">'
            f'<defs><filter id="{fid}" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.012 0.045" numOctaves="3" seed="{seed}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="{scale}" xChannelSelector="R" yChannelSelector="G"/></filter></defs>'
            f'<path d="{d}" stroke="{color}" stroke-opacity="{opacity}" stroke-width="{width}" fill="none" stroke-linecap="round" filter="url(#{fid})"/></svg>')


def pagecount(n, k):
    """Nhãn số trang kiểu UI (icon ảnh + số) ở góc dưới-trái bìa. k = hệ số cỡ."""
    fs, h, w = int(46 * k), int(80 * k), int(142 * k)
    icon = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="4" fill="#3E3B47"/>'
            '<circle cx="9" cy="9" r="2" fill="#fff"/><path d="M4 18l5-5 4 4 3-3 4 4v1a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3z" fill="#fff"/></svg>').format(s=int(fs * .9))
    return (f'<div style="position:absolute;left:{int(22 * k)}px;bottom:{int(22 * k)}px;height:{h}px;min-width:{w}px;padding:0 {int(24 * k)}px;border-radius:999px;'
            f'background:rgba(255,255,255,.9);display:flex;align-items:center;gap:{int(12 * k)}px;font-weight:600;font-size:{fs}px;color:{INK}">{icon}<span>{n}</span></div>')


def tape(w, h, rot, color, left, top):
    return (f'<div style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);background:{color};z-index:3;opacity:.9;'
            f'clip-path:polygon(0 8%,3% 0,6% 10%,9% 0,12% 8%,15% 0,100% 0,100% 100%,94% 92%,91% 100%,88% 90%,85% 100%,0 100%)"></div>')


def cover_card(key, x, y, w, rot, z, k=1.0, tp=None, pill=True):
    """Thẻ bộ sưu tập: bìa gốc + nhãn số trang như UI, viền trắng bo góc, nghiêng, đổ bóng. k = hệ số cỡ chi tiết (pad/bo góc/nhãn)."""
    src, ar, cnt = COVERS[key]
    pad = int(20 * k)
    iw = w - 2 * pad
    ch = iw / ar
    t = ""
    if tp:
        t = tape(int(230 * k), int(74 * k), tp[1], tp[0], w / 2 - 115 * k + tp[2], -34 * k)
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z};background:#fff;border-radius:{int(62 * k)}px;'
            f'padding:{pad}px;box-shadow:0 60px 100px -24px rgba(30,5,70,.6),0 14px 34px rgba(30,5,70,.32)">'
            f'<div style="position:relative;width:100%;height:{ch:.0f}px;border-radius:{int(46 * k)}px;overflow:hidden;background:#fff">'
            f'<img src="{src}" style="width:100%;height:100%;display:block;object-fit:cover">{pagecount(cnt, k) if pill else ''}</div>{t}</div>')


def avatar_bubble(cx, cy, R, border, z=48):
    din = 2 * (R - border)
    s = din / (2 * AV_PHOTO_R)
    iw = 782 * s
    ix, iy = din / 2 - AV_CX * s, din / 2 - AV_CY * s
    return (f'<div style="position:absolute;left:{cx - R}px;top:{cy - R}px;width:{2 * R}px;height:{2 * R}px;border-radius:50%;z-index:{z};background:#fff;padding:{border}px;'
            f'box-shadow:0 36px 64px -12px rgba(30,5,70,.58),0 8px 22px rgba(30,5,70,.3)">'
            f'<div style="position:relative;width:100%;height:100%;border-radius:50%;overflow:hidden;background:#cfcfd1">'
            f'<img src="{AV}" style="position:absolute;left:{ix:.1f}px;top:{iy:.1f}px;width:{iw:.1f}px;height:{iw:.1f}px;max-width:none"></div></div>')


def name_card(x, y, rot, k, z=52, sig_w=300, sig_rot=-7):
    """Thẻ tên dựng lại đúng UI hồ sơ: 'Nan' (Petrona) + pill 'Artist Profile' + chữ ký tay Nan xoay."""
    arrow = (f'<svg width="{int(50 * k)}" height="{int(50 * k)}" viewBox="0 0 56 56"><circle cx="28" cy="28" r="28" fill="#5B5864"/>'
             '<path d="M19 37L37 19M24 19h13v13" fill="none" stroke="#fff" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;z-index:{z};transform:rotate({rot}deg);background:#fff;border-radius:{int(58 * k)}px;'
            f'padding:{int(24 * k)}px {int(36 * k)}px {int(30 * k)}px {int(54 * k)}px;display:flex;align-items:center;gap:{int(24 * k)}px;'
            f'box-shadow:0 36px 64px -14px rgba(30,5,70,.55),0 10px 24px rgba(30,5,70,.26)">'
            f'<div><div style="font-family:Petrona,serif;font-weight:700;font-size:{int(118 * k)}px;line-height:1.0;color:{INK};letter-spacing:-1px">Nan</div>'
            f'<div style="margin-top:{int(14 * k)}px;display:inline-flex;align-items:center;gap:{int(16 * k)}px;height:{int(84 * k)}px;padding:0 {int(20 * k)}px 0 {int(30 * k)}px;'
            f'border-radius:999px;background:#F5F3F7;box-shadow:0 8px 20px rgba(58,30,102,.16),inset 0 0 0 2px rgba(255,255,255,.9);font-weight:600;'
            f'font-size:{int(44 * k)}px;color:#55525F;white-space:nowrap">Artist Profile{arrow}</div></div>'
            f'<img src="{SIG}" style="width:{sig_w}px;height:{int(sig_w * 1660 / 1640)}px;margin:{-int(54 * k)}px {-int(6 * k)}px {-int(30 * k)}px 0;transform:rotate({sig_rot}deg);'
            f'filter:drop-shadow(0 6px 10px rgba(120,40,30,.28))"></div>')


def build(dev):
    c = kit.copy(5)
    if dev == "ipad":
        covers = (cover_card("joocee", 44, 850, 860, -5.5, 42, 1.0, tp=("#F59F84", -6, -60))
                  + cover_card("kuro", 1116, 810, 890, 5, 43, 1.0)
                  + cover_card("boomie", 40, 1450, 710, -4, 44, 1.0)
                  + cover_card("sweet_kiki", 1312, 1440, 710, 4, 45, 1.0, tp=("#C0B2E3", 5, 40), pill=False)
                  + cover_card("garden_dream", 640, 2250, 900, 2.5, 41, 1.0, tp=("#9EC582", -4, 20)))
        bc, R, bd = (1032, 1570), 328, 22
        halo = (paint_disc(bc[0] - 30, bc[1] + 22, R + 34, "#F59F84", .98, seed=7, z=46)
                + paint_disc(bc[0] + 22, bc[1] - 18, R + 22, "#FFE5E4", .98, seed=12, z=47))
        card = name_card(620, 1800, -3, 1.0, sig_w=215)
        sw = (brush("M1500,1010 C1700,1000 1900,1040 2130,1000", 200, "#F59F84", .92, seed=5, z=6)
              + brush("M-70,1290 C120,1250 300,1270 470,1230", 170, "#C0B2E3", .9, seed=9, z=7)
              + brush("M-80,2470 C250,2420 560,2450 980,2470", 190, "#F59F84", .92, seed=21, z=7)
              + brush("M2140,2390 C1900,2370 1650,2410 1250,2400", 180, "#F3A8AD", .9, seed=14, z=7)
              + brush("M-60,1860 C60,1900 180,1960 300,2010", 150, "#C0B2E3", .85, seed=31, z=7))
        deco = (kit.sparkle(1000, 1190, 90, "#fff", 8) + kit.sparkle(520, 1330, 66, "#FFE5E4", 0, .95) + kit.sparkle(70, 790, 80, "#FFE5E4", -8, .9)
                + kit.sparkle(1990, 2690, 80, "#fff", 12, .9) + kit.sparkle(1700, 1350, 70, "#fff", 10) + kit.sparkle(330, 2150, 64, "#FFE5E4", 0, .95)
                + kit.sparkle(1800, 2180, 60, "#fff", 0, .95) + kit.sparkle(110, 2640, 56, "#fff", 0, .9)
                + kit.dot(1990, 1340, 24, "#F59F84") + kit.dot(60, 1360, 20, "#F3A8AD") + kit.dot(1950, 2640, 24, "#C0B2E3") + kit.dot(450, 2680, 20, "#9EC582")
                + kit.dot(1700, 2110, 18, "#F59F84"))
        glows = kit.glow(-200, 1000, 2400, 1700, "rgba(255,120,190,.75)", .6)
    else:
        covers = (cover_card("kuro", 504, 685, 760, 4, 41, .82, pill=False)
                  + cover_card("joocee", 30, 962, 730, -5.5, 42, .82, tp=("#F59F84", -6, -50))
                  + cover_card("sweet_kiki", 690, 1360, 580, 4, 45, .82, tp=("#C0B2E3", 5, 40), pill=False)
                  + cover_card("boomie", 34, 2040, 740, -4, 44, .82)
                  + cover_card("garden_dream", 510, 2335, 750, 3.5, 46, .82, tp=("#9EC582", -4, 20)))
        bc, R, bd = (440, 1620), 300, 22
        halo = (paint_disc(bc[0] - 28, bc[1] + 22, R + 30, "#F59F84", .98, seed=7, z=47)
                + paint_disc(bc[0] + 20, bc[1] - 16, R + 20, "#FFE5E4", .98, seed=12, z=48))
        card = name_card(470, 1765, -3, .8, sig_w=196)
        sw = (brush("M1000,1080 C1100,1060 1200,1090 1340,1060", 140, "#F59F84", .92, seed=5, z=6)
              + brush("M-60,1400 C60,1370 150,1390 260,1350", 120, "#C0B2E3", .9, seed=9, z=7)
              + brush("M-50,2440 C150,2390 300,2410 520,2430", 130, "#F59F84", .92, seed=21, z=7)
              + brush("M1340,2280 C1200,2260 1100,2290 900,2280", 120, "#F3A8AD", .9, seed=14, z=7)
              + brush("M1340,1850 C1240,1870 1160,1910 1100,1960", 110, "#C0B2E3", .85, seed=31, z=7))
        deco = (kit.sparkle(1210, 680, 70, "#fff", 8) + kit.sparkle(60, 850, 56, "#FFE5E4", -8, .9) + kit.sparkle(1230, 1740, 60, "#fff", 10)
                + kit.sparkle(80, 1980, 50, "#FFE5E4", 0, .95) + kit.sparkle(1240, 2750, 56, "#fff", 12, .9) + kit.sparkle(300, 2760, 44, "#FFE5E4", 0, .9)
                + kit.sparkle(800, 1330, 50, "#fff", 0, .9)
                + kit.dot(1240, 1330, 18, "#F59F84") + kit.dot(40, 1800, 15, "#F3A8AD") + kit.dot(1240, 2210, 18, "#C0B2E3") + kit.dot(70, 2730, 15, "#9EC582"))
        glows = kit.glow(-200, 1000, 1700, 1500, "rgba(255,120,190,.75)", .6)
    shade = '<div style="position:absolute;left:0;top:0;width:100%;height:900px;z-index:2;background:linear-gradient(180deg,rgba(54,12,96,.30) 0%,rgba(54,12,96,.16) 55%,rgba(54,12,96,0) 100%)"></div>'
    body = shade + sw + covers + halo + avatar_bubble(bc[0], bc[1], R, bd) + card + deco
    return kit.page("5_artists", dev, c["bg"], glows, body, c["title"], c["sub"])


if __name__ == "__main__":
    which = sys.argv[1:] or ["ipad", "iphone"]
    for d in which:
        build(d)
