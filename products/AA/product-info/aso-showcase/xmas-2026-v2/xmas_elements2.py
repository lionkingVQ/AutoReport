#!/usr/bin/env python3
"""Đợt element Giáng sinh thứ 2 (bản v2): người tuyết, cây thông, tất Noel, vòng nguyệt quế, găng tay, bánh gừng, cốc cacao, chuông, hoa trạng nguyên,
quả thông, nến, kẹo mút, bánh quy sao, chim cánh cụt, hộp quà thêm màu, đèn bóng... → xel/<tên>.png. Dùng lại khung WOBBLE/outline của xmas_elements.py."""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from xmas_elements import wrap, outline, RED, DRED, GOLD, DGOLD, PINE, DPINE, LPINE, CREAM, PINK, PEACH, gift  # noqa: E402

OUT = HERE / "xel"
ICE = "#BCD7F2"
INK = "#3E3B47"
LAV = "#CFC3EC"


def snowman():
    inner = ""
    # thân (viền lavender nhạt để tách nền trắng)
    for cx, cy, r in ((200, 300, 100), (200, 190, 72), (200, 100, 52)):
        inner += f'<circle cx="{cx}" cy="{cy}" r="{r + 9}" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#F4F0FF" stroke="{LAV}" stroke-width="6"/>'
    inner += '<path d="M130 330 C150 372 250 372 270 330" fill="none" stroke="#DCD2F5" stroke-width="10" stroke-linecap="round" opacity=".7"/>'
    # mũ + khăn
    inner += (f'<rect x="150" y="30" width="100" height="46" rx="8" fill="#fff" stroke="#fff" stroke-width="12"/><rect x="150" y="30" width="100" height="46" rx="8" fill="{INK}"/>'
              f'<rect x="150" y="62" width="100" height="14" fill="{RED}"/><rect x="128" y="72" width="144" height="16" rx="8" fill="#fff" stroke="#fff" stroke-width="10"/><rect x="128" y="72" width="144" height="16" rx="8" fill="{INK}"/>')
    inner += ('<path d="M150 146 C185 166 215 166 250 146 L256 176 C215 198 185 198 144 176Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/>'
              f'<path d="M150 146 C185 166 215 166 250 146 L256 176 C215 198 185 198 144 176Z" fill="{RED}"/>'
              '<path d="M236 168 L262 262 L226 262 L214 176Z" fill="#fff" stroke="#fff" stroke-width="10" stroke-linejoin="round"/>'
              f'<path d="M236 168 L262 262 L226 262 L214 176Z" fill="{RED}"/><path d="M231 200 L250 205 M236 226 L255 231" stroke="#fff" stroke-width="7" stroke-linecap="round"/>')
    # mặt
    inner += (f'<circle cx="182" cy="96" r="7" fill="{INK}"/><circle cx="218" cy="96" r="7" fill="{INK}"/>'
              f'<path d="M200 106 L252 118 L200 124Z" fill="#F59F4A" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
              f'<path d="M176 118 Q200 138 224 118" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 11"/>')
    for y in (252, 300, 348):
        inner += f'<circle cx="200" cy="{y}" r="9" fill="{INK}"/>'
    inner += (f'<path d="M122 236 L50 196 M80 214 L58 230 M78 212 L84 186" stroke="#fff" stroke-width="22" stroke-linecap="round"/><path d="M122 236 L50 196 M80 214 L58 230 M78 212 L84 186" stroke="#7A5539" stroke-width="9" stroke-linecap="round"/>'
              f'<path d="M278 236 L350 196 M320 214 L342 230 M322 212 L316 186" stroke="#fff" stroke-width="22" stroke-linecap="round"/><path d="M278 236 L350 196 M320 214 L342 230 M322 212 L316 186" stroke="#7A5539" stroke-width="9" stroke-linecap="round"/>')
    return wrap(inner, vb="0 0 400 420")


def tree():
    tiers = ["M200 40 L100 150 Q200 175 300 150Z", "M200 100 L70 240 Q200 270 330 240Z", "M200 170 L40 340 Q200 380 360 340Z"]
    inner = '<rect x="176" y="340" width="48" height="52" rx="6" fill="#fff" stroke="#fff" stroke-width="12"/><rect x="176" y="340" width="48" height="52" rx="6" fill="#8B5A3C"/>'
    for i, d in enumerate(tiers):
        inner += outline(d, [LPINE, PINE, DPINE][i], 16, 'stroke-linejoin="round"')
    # tuyết đọng + dây đèn + bóng
    inner += '<path d="M120 138 Q150 150 180 134 M96 226 Q140 244 190 224 M70 322 Q130 346 196 320" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".9"/>'
    for x, y, c in ((160, 120, RED), (236, 112, GOLD), (110, 220, GOLD), (210, 205, RED), (276, 222, "#8FB8FF"), (80, 318, RED), (170, 300, "#8FB8FF"), (254, 300, GOLD), (320, 320, RED)):
        inner += f'<circle cx="{x}" cy="{y}" r="15" fill="#fff"/><circle cx="{x}" cy="{y}" r="11" fill="{c}"/><circle cx="{x - 4}" cy="{y - 4}" r="3.5" fill="#fff" opacity=".8"/>'
    star = " ".join(f"{200 + (r) * math.cos(math.radians(-90 + i * 36)):.0f},{40 + 8 + (r) * math.sin(math.radians(-90 + i * 36)):.0f}" for i, r in enumerate([40, 17] * 5))
    inner += f'<polygon points="{star}" fill="#fff" stroke="#fff" stroke-width="14" stroke-linejoin="round"/><polygon points="{star}" fill="{GOLD}" stroke="{GOLD}" stroke-width="6" stroke-linejoin="round"/>'
    return wrap(inner, vb="0 -10 400 420")


def stocking():
    d = "M150 70 L150 220 C150 300 110 300 80 340 C60 366 100 392 150 372 C230 340 290 290 290 220 L290 70Z"
    inner = outline(d, RED, 16, 'stroke-linejoin="round"')
    inner += (f'<path d="M80 340 C60 366 100 392 150 372 C170 364 186 354 202 342 C170 340 120 330 80 340Z" fill="{GOLD}"/>'
              f'<path d="M150 220 C150 246 160 262 176 272 L290 220Z" fill="#000" opacity=".08"/>'
              f'<rect x="126" y="46" width="188" height="64" rx="22" fill="#fff" stroke="#fff" stroke-width="12"/><rect x="126" y="46" width="188" height="64" rx="22" fill="{CREAM}"/>'
              f'<path d="M180 150 L180 200 M155 175 L205 175 M162 158 L198 192 M198 158 L162 192" stroke="#fff" stroke-width="9" stroke-linecap="round"/>'
              f'<path d="M230 140 L230 180 M210 160 L250 160" stroke="{GOLD}" stroke-width="9" stroke-linecap="round"/>')
    return wrap(inner)


def wreath():
    parts = []
    n = 26
    for i in range(n):
        a = i * 360 / n
        col = [PINE, DPINE, LPINE][i % 3]
        parts.append(f'<g transform="rotate({a} 200 200) translate(200 78) rotate({18 if i % 2 else -18})"><ellipse cx="0" cy="0" rx="26" ry="58" fill="#fff" stroke="#fff" stroke-width="12"/><ellipse cx="0" cy="0" rx="26" ry="58" fill="{col}"/><path d="M0 -44 L0 44" stroke="#fff" stroke-opacity=".4" stroke-width="4"/></g>')
    for k, (x, y) in enumerate(((120, 120), (290, 104), (322, 220), (260, 322), (100, 290), (78, 190))):
        parts.append(f'<circle cx="{x}" cy="{y}" r="19" fill="#fff"/><circle cx="{x}" cy="{y}" r="14" fill="{RED}"/><circle cx="{x - 5}" cy="{y - 5}" r="4" fill="#fff" opacity=".8"/>')
    parts.append(f'<path d="M200 352 C150 330 110 360 130 392 C150 410 196 380 200 352 C204 380 250 410 270 392 C290 360 250 330 200 352Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/>'
                 f'<path d="M200 352 C150 330 110 360 130 392 C150 410 196 380 200 352 C204 380 250 410 270 392 C290 360 250 330 200 352Z" fill="{RED}"/><circle cx="200" cy="354" r="17" fill="{DRED}"/>')
    return wrap("".join(parts), vb="0 20 400 420")


def mitten():
    d = "M120 360 L120 190 C70 190 60 130 90 108 C108 96 126 112 134 128 C130 90 126 40 168 40 C214 40 222 100 224 150 C250 170 276 220 260 290 L250 360Z"
    inner = outline(d, RED, 16, 'stroke-linejoin="round"')
    inner += (f'<rect x="104" y="318" width="168" height="62" rx="18" fill="#fff" stroke="#fff" stroke-width="12"/><rect x="104" y="318" width="168" height="62" rx="18" fill="{CREAM}"/>'
              '<path d="M186 205 L186 270 M158 238 L214 238 M166 214 L206 262 M206 214 L166 262" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
              '<path d="M150 70 Q148 110 160 140" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="9" stroke-linecap="round"/>')
    return wrap(inner)


def gingerbread():
    d = ("M200 40 C250 40 262 96 232 122 L318 112 C350 112 354 160 318 168 L254 184 L292 292 C304 330 268 350 244 320 L200 262 "
         "L156 320 C132 350 96 330 108 292 L146 184 L82 168 C46 160 50 112 82 112 L168 122 C138 96 150 40 200 40Z")
    inner = outline(d, "#C98F5E", 16, 'stroke-linejoin="round"')
    inner += (f'<circle cx="178" cy="78" r="9" fill="{INK}"/><circle cx="222" cy="78" r="9" fill="{INK}"/><path d="M176 102 Q200 122 224 102" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
              f'<circle cx="200" cy="156" r="11" fill="{RED}"/><circle cx="200" cy="198" r="11" fill="{PINE}"/><circle cx="200" cy="240" r="11" fill="{RED}"/>'
              '<path d="M82 126 L110 120 M290 120 L318 126 M246 320 L270 334 M130 320 L112 336" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-dasharray="1 14"/>'
              '<path d="M72 150 L106 156 M294 156 L328 150" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-dasharray="14 12"/>')
    return wrap(inner)


def cocoa_mug():
    inner = ('<path d="M120 110 C120 80 150 70 140 40 M170 110 C170 74 202 62 190 30 M220 110 C220 80 250 70 240 44" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".85"/>')
    inner += outline("M76 130 L324 130 L312 330 C310 372 280 388 250 388 L150 388 C120 388 90 372 88 330Z", RED, 16, 'stroke-linejoin="round"')
    inner += (f'<path d="M322 170 C390 170 394 290 312 290" fill="none" stroke="#fff" stroke-width="40" stroke-linecap="round"/><path d="M322 170 C390 170 394 290 312 290" fill="none" stroke="{RED}" stroke-width="24" stroke-linecap="round"/>'
              f'<ellipse cx="200" cy="132" rx="124" ry="26" fill="#fff"/><ellipse cx="200" cy="132" rx="114" ry="20" fill="#6B4030"/>'
              f'<rect x="124" y="108" width="62" height="40" rx="12" fill="#fff" stroke="#fff" stroke-width="6"/><rect x="214" y="112" width="62" height="40" rx="12" fill="#fff"/>'
              '<path d="M100 215 L300 215" stroke="#fff" stroke-width="14" stroke-linecap="round" stroke-dasharray="16 20"/>'
              '<g stroke="#fff" stroke-width="9" stroke-linecap="round"><path d="M200 262 L200 338 M168 281 L232 319 M232 281 L168 319"/></g>')
    return wrap(inner)


def bell():
    d = "M200 60 C140 60 112 120 112 190 C112 250 92 270 72 296 L328 296 C308 270 288 250 288 190 C288 120 260 60 200 60Z"
    defs = f'<linearGradient id="bl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFE9A0"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="{DGOLD}"/></linearGradient>'
    inner = outline(d, "url(#bl)", 16, 'stroke-linejoin="round"')
    inner += (f'<circle cx="200" cy="332" r="30" fill="#fff"/><circle cx="200" cy="332" r="24" fill="{DGOLD}"/><path d="M104 296 L296 296" stroke="{DGOLD}" stroke-width="10" stroke-linecap="round"/>'
              '<path d="M150 110 C132 150 134 210 140 250" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="12" stroke-linecap="round"/>'
              f'<path d="M200 64 C150 20 90 30 110 78 C124 100 180 84 200 64 C220 84 276 100 290 78 C310 30 250 20 200 64Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/>'
              f'<path d="M200 64 C150 20 90 30 110 78 C124 100 180 84 200 64 C220 84 276 100 290 78 C310 30 250 20 200 64Z" fill="{RED}"/><circle cx="200" cy="66" r="14" fill="{DRED}"/>')
    return wrap(inner, extra_defs=defs)


def poinsettia():
    inner = ""
    for k in range(8):
        a = k * 45
        col = RED if k % 2 == 0 else DRED
        inner += f'<g transform="rotate({a} 200 200)"><path d="M200 200 C150 150 160 70 200 30 C240 70 250 150 200 200Z" fill="#fff" stroke="#fff" stroke-width="14" stroke-linejoin="round"/><path d="M200 200 C150 150 160 70 200 30 C240 70 250 150 200 200Z" fill="{col}"/><path d="M200 190 L200 60" stroke="#fff" stroke-opacity=".35" stroke-width="5" stroke-linecap="round"/></g>'
    for k in range(6):
        inner += f'<g transform="rotate({k * 60 + 20} 200 200)"><path d="M200 200 C176 170 182 120 200 100 C218 120 224 170 200 200Z" fill="{PINE}" opacity=".0"/></g>'
    for dx, dy in ((0, 0), (-16, -10), (16, -10), (-12, 14), (14, 14), (0, -24)):
        inner += f'<circle cx="{200 + dx}" cy="{200 + dy}" r="11" fill="{GOLD}" stroke="#fff" stroke-width="4"/>'
    return wrap(inner)


def pinecone():
    inner = ""
    for r_i, (y, n) in enumerate(((330, 3), (290, 4), (250, 4), (210, 5), (170, 4), (130, 3), (95, 2))):
        w = 70 - r_i * 3
        for k in range(n):
            x = 200 + (k - (n - 1) / 2) * (w * .92)
            inner += (f'<path d="M{x - w / 2:.0f} {y} Q{x:.0f} {y + 46} {x + w / 2:.0f} {y} Q{x:.0f} {y - 40} {x - w / 2:.0f} {y}Z" fill="#fff" stroke="#fff" stroke-width="10" stroke-linejoin="round"/>'
                      f'<path d="M{x - w / 2:.0f} {y} Q{x:.0f} {y + 46} {x + w / 2:.0f} {y} Q{x:.0f} {y - 40} {x - w / 2:.0f} {y}Z" fill="{["#8B5A3C", "#A06A47", "#6F442C"][(r_i + k) % 3]}"/>'
                      f'<path d="M{x - w / 3:.0f} {y - 12} Q{x:.0f} {y - 26} {x + w / 3:.0f} {y - 12}" stroke="#fff" stroke-width="7" stroke-linecap="round" fill="none"/>')
    return wrap(inner)


def candle():
    inner = ('<path d="M200 22 C170 62 176 96 200 108 C224 96 230 62 200 22Z" fill="#fff" stroke="#fff" stroke-width="12"/>'
             f'<path d="M200 22 C170 62 176 96 200 108 C224 96 230 62 200 22Z" fill="{GOLD}"/><path d="M200 60 C188 80 192 96 200 100 C208 96 212 80 200 60Z" fill="#FFF3C4"/>')
    inner += outline("M150 120 L250 120 L250 340 L150 340Z", RED, 16, 'stroke-linejoin="round"')
    inner += ('<path d="M150 150 C165 176 185 142 200 170 C215 142 235 176 250 150 L250 120 L150 120Z" fill="#fff"/>'
              '<path d="M172 200 L172 320" stroke="#fff" stroke-opacity=".4" stroke-width="9" stroke-linecap="round"/>')
    inner += (f'<path d="M80 350 C70 310 130 300 200 340 C270 300 330 310 320 350 C300 386 230 372 200 350 C170 372 100 386 80 350Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/>'
              f'<path d="M80 350 C70 310 130 300 200 340 C270 300 330 310 320 350 C300 386 230 372 200 350 C170 372 100 386 80 350Z" fill="{PINE}"/>'
              f'<circle cx="190" cy="346" r="14" fill="{RED}" stroke="#fff" stroke-width="4"/><circle cx="214" cy="350" r="12" fill="{RED}" stroke="#fff" stroke-width="4"/>')
    return wrap(inner)


def lollipop():
    inner = '<path d="M200 220 L200 376" stroke="#fff" stroke-width="30" stroke-linecap="round"/><path d="M200 220 L200 376" stroke="#EADFCB" stroke-width="14" stroke-linecap="round"/>'
    inner += '<circle cx="200" cy="140" r="112" fill="#fff"/><circle cx="200" cy="140" r="100" fill="#FFF6EA"/>'
    for k in range(8):
        a = k * 45
        inner += f'<path d="M200 140 L200 40 A100 100 0 0 1 270 70Z" transform="rotate({a} 200 140)" fill="{RED if k % 2 == 0 else "#F084A4"}" opacity=".95"/>'
    inner += '<circle cx="200" cy="140" r="100" fill="none" stroke="#fff" stroke-width="5" opacity=".5"/><ellipse cx="152" cy="92" rx="18" ry="30" transform="rotate(35 152 92)" fill="#fff" opacity=".55"/>'
    return wrap(inner)


def star_cookie():
    pts = " ".join(f"{200 + (150 if i % 2 == 0 else 78) * math.cos(math.radians(-90 + i * 36)):.1f},{205 + (150 if i % 2 == 0 else 78) * math.sin(math.radians(-90 + i * 36)):.1f}" for i in range(10))
    inner = (f'<polygon points="{pts}" fill="#fff" stroke="#fff" stroke-width="26" stroke-linejoin="round"/><polygon points="{pts}" fill="#D9A066" stroke="#D9A066" stroke-width="14" stroke-linejoin="round"/>'
             f'<polygon points="{pts}" fill="none" stroke="#fff" stroke-width="9" stroke-linejoin="round" stroke-dasharray="1 17" stroke-linecap="round" transform="translate(200 205) scale(.78) translate(-200 -205)"/>'
             f'<circle cx="200" cy="205" r="24" fill="{RED}" stroke="#fff" stroke-width="6"/>')
    return wrap(inner)


def penguin():
    inner = ('<ellipse cx="200" cy="240" rx="108" ry="130" fill="#fff" stroke="#fff" stroke-width="14"/>'
             f'<ellipse cx="200" cy="240" rx="108" ry="130" fill="{INK}"/><ellipse cx="200" cy="268" rx="70" ry="92" fill="#fff"/>'
             f'<ellipse cx="96" cy="250" rx="26" ry="62" transform="rotate(14 96 250)" fill="{INK}" stroke="#fff" stroke-width="8"/><ellipse cx="304" cy="250" rx="26" ry="62" transform="rotate(-14 304 250)" fill="{INK}" stroke="#fff" stroke-width="8"/>'
             '<circle cx="168" cy="186" r="15" fill="#fff"/><circle cx="232" cy="186" r="15" fill="#fff"/><circle cx="171" cy="188" r="7" fill="#000"/><circle cx="229" cy="188" r="7" fill="#000"/>'
             '<path d="M176 208 L224 208 L200 240Z" fill="#F59F4A" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>'
             '<path d="M130 365 L170 365 L180 388 L120 388Z M230 365 L270 365 L280 388 L220 388Z" fill="#F59F4A" stroke="#fff" stroke-width="8" stroke-linejoin="round"/>')
    inner += (f'<path d="M98 142 C110 60 220 30 300 120 L306 150 C250 120 160 130 98 160Z" fill="#fff" stroke="#fff" stroke-width="14" stroke-linejoin="round"/><path d="M98 142 C110 60 220 30 300 120 L306 150 C250 120 160 130 98 160Z" fill="{RED}"/>'
              f'<rect x="84" y="140" width="232" height="34" rx="17" fill="{CREAM}" stroke="#fff" stroke-width="8"/><circle cx="302" cy="108" r="24" fill="{CREAM}" stroke="#fff" stroke-width="8"/>')
    return wrap(inner)


def gift_blue():
    return gift("#8FB8FF", "#fff")


def gift_gold():
    return gift(GOLD, RED)


def light_bulb(color, gid):
    defs = f'<radialGradient id="{gid}" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="{color}"/><stop offset="1" stop-color="{color}"/></radialGradient>'
    inner = (f'<circle cx="200" cy="260" r="140" fill="{color}" opacity=".22"/><rect x="168" y="40" width="64" height="52" rx="10" fill="#fff" stroke="#fff" stroke-width="10"/><rect x="168" y="40" width="64" height="52" rx="10" fill="#4A3E66"/>'
             f'<path d="M158 92 C120 150 120 250 170 310 C186 328 214 328 230 310 C280 250 280 150 242 92Z" fill="#fff" stroke="#fff" stroke-width="14" stroke-linejoin="round"/>'
             f'<path d="M158 92 C120 150 120 250 170 310 C186 328 214 328 230 310 C280 250 280 150 242 92Z" fill="url(#{gid})"/><ellipse cx="166" cy="170" rx="14" ry="38" transform="rotate(12 166 170)" fill="#fff" opacity=".75"/>')
    return wrap(inner, extra_defs=defs)


def snow_hill_front():
    defs = '<linearGradient id="hf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#F3ECFF"/><stop offset="1" stop-color="#DCCBF7"/></linearGradient>'
    inner = '<path d="M0 90 C300 10 560 120 900 70 C1250 20 1560 120 2000 60 L2000 400 L0 400Z" fill="url(#hf)"/><path d="M0 90 C300 10 560 120 900 70 C1250 20 1560 120 2000 60" fill="none" stroke="#fff" stroke-width="8"/>'
    for x, y, r in ((300, 190, 5), (620, 160, 6), (980, 210, 5), (1340, 170, 7), (1700, 200, 5), (140, 260, 6), (820, 280, 5), (1500, 290, 6)):
        inner += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#CBB8F0" opacity=".7"/>'
    return wrap(inner, vb="0 0 2000 400", w=2400, extra_defs=defs)


def snowflake_pattern():
    """ô lặp bông tuyết nhỏ (cho texture/nét 'snowflake') — 240×240, nền trong suốt."""
    def flake(cx, cy, r):
        g = ""
        for k in range(6):
            g += f'<g transform="rotate({k * 60} {cx} {cy})"><path d="M{cx} {cy} L{cx} {cy - r}" stroke="#fff" stroke-width="{r * .13:.1f}" stroke-linecap="round"/><path d="M{cx} {cy - r * .55} L{cx - r * .3} {cy - r * .8} M{cx} {cy - r * .55} L{cx + r * .3} {cy - r * .8}" stroke="#fff" stroke-width="{r * .1:.1f}" stroke-linecap="round"/></g>'
        return g
    inner = flake(60, 60, 44) + flake(180, 150, 36) + flake(70, 190, 22) + flake(190, 40, 20)
    inner += "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff"/>' for x, y in ((120, 110), (20, 130), (140, 14), (220, 220), (110, 220)))
    return wrap(inner, vb="0 0 240 240", w=480)


ELEMENTS2 = {
    "snowman": snowman(), "xmas_tree": tree(), "stocking": stocking(), "wreath": wreath(), "mitten": mitten(), "gingerbread_man": gingerbread(),
    "cocoa_mug": cocoa_mug(), "bell": bell(), "poinsettia": poinsettia(), "pinecone": pinecone(), "candle": candle(), "lollipop": lollipop(),
    "star_cookie": star_cookie(), "penguin": penguin(), "gift_blue": gift_blue(), "gift_gold": gift_gold(),
    "bulb_red": light_bulb(RED, "lr"), "bulb_gold": light_bulb(GOLD, "lg"), "bulb_blue": light_bulb("#8FB8FF", "lb"), "bulb_green": light_bulb("#8FE0A8", "lgr"),
    "snow_hill_front": snow_hill_front(), "snowflake_pattern": snowflake_pattern(),
}


def main():
    import re
    from playwright.sync_api import sync_playwright
    only = set(sys.argv[1:])
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, svg in ELEMENTS2.items():
            if only and name not in only:
                continue
            m = re.search(r'width="(\d+)" height="(\d+)"', svg)
            w, h = int(m.group(1)), int(m.group(2))
            pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            pg.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
            pg.wait_for_timeout(120)
            pg.screenshot(path=str(OUT / f"{name}.png"), omit_background=True)
            pg.close()
            print("✓", name)
        b.close()
    from PIL import Image
    ims = [(n, Image.open(OUT / f"{n}.png").convert("RGBA")) for n in ELEMENTS2 if (OUT / f"{n}.png").exists() and n not in ("snow_hill_front", "snowflake_pattern")]
    cols, S = 6, 300
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * S, rows * S), (74, 40, 150))
    for i, (n, im) in enumerate(ims):
        t = im.copy()
        t.thumbnail((S - 16, S - 16))
        sheet.paste(t, ((i % cols) * S + 8, (i // cols) * S + 8), t)
    sheet.save(HERE / "contact_xel2.png")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
