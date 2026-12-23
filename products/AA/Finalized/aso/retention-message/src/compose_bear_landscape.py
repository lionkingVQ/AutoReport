# Gấu ngủ bên đèn bàn: tô màu (color_bear.py) -> mở rộng khổ ngang 16:9 -> thêm đồ dùng góc trái -> chiếu sáng CHỈ bằng đèn bàn.
# Chạy: python compose_bear_landscape.py <thư mục tạm có 1940700001.svg + lab.npy>   (RELIGHT=1: chỉ chạy lại bước ánh sáng)
import os, re, sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
import color_bear

HERE = os.path.dirname(os.path.abspath(__file__))
D = sys.argv[1]
OUT = os.path.abspath(os.path.join(HERE, '..'))
W, H = 5244, 2950
CROP = (160, 145, 1900, 1895)   # x0,y0,x1,y1 trong hệ 2048 (sát trong khung viền; viền xoá bằng mặt nạ)
f = H / (CROP[3] - CROP[1])
R = round(2048 * f)
S = W / 3840.0                  # đơn vị bản vẽ trang trí = hệ 3840x2160
INK = '#4A2A1E'
LIGHT_STRING = ((40, 70), (850, 640), (1650, 120), 9)

def render_lines():
    from playwright.sync_api import sync_playwright
    svg = open(os.path.join(D, '1940700001.svg'), encoding='utf-8').read()
    svg = re.sub(r'width="2048.000000pt" height="2048.000000pt"', f'width="{R}" height="{R}"', svg)
    html = '<html><body style="margin:0">' + svg[svg.index('<svg'):] + '</body></html>'
    p = os.path.join(D, 'lines_big.png')
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': R, 'height': R}); pg.set_content(html); pg.screenshot(path=p); b.close()
    return p

def leaf(rot, sc, fill):
    return (f'<g transform="rotate({rot}) scale({sc})"><path d="M0 0 C -60 -60, -70 -170, 0 -230 C 70 -170, 60 -60, 0 0 Z" fill="{fill}" stroke="{INK}" stroke-width="{8/sc:.1f}" stroke-linejoin="round"/>'
            f'<path d="M0 -20 L0 -170" stroke="{INK}" stroke-width="{5/sc:.1f}" stroke-linecap="round" fill="none"/></g>')

def plant(cx, by, sc, pot='#F79FB0'):
    leaves = ''.join(leaf(a, sc * k, fc) for a, k, fc in ((-62, .85, '#74B586'), (-34, 1.05, '#8CCB9B'), (0, 1.18, '#8CCB9B'), (32, 1.05, '#74B586'), (62, .85, '#8CCB9B')))
    rim_y = by - 120 * sc
    return (f'<g transform="translate({cx} {rim_y})">{leaves}</g>'
            f'<path d="M{cx-62*sc} {rim_y} L{cx+62*sc} {rim_y} L{cx+48*sc} {by} L{cx-48*sc} {by} Z" fill="{pot}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<rect x="{cx-72*sc}" y="{rim_y-22*sc}" width="{144*sc}" height="{34*sc}" rx="{10*sc}" fill="#FBB9C6" stroke="{INK}" stroke-width="8"/>')

def bez(t, P0, C, P2):
    return tuple((1 - t) ** 2 * a + 2 * (1 - t) * t * b + t * t * c for a, b, c in zip(P0, C, P2))

def lights(P0, C, P2, n):
    path = f'<path d="M{P0[0]} {P0[1]} Q{C[0]} {C[1]} {P2[0]} {P2[1]}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    nails = ''.join(f'<circle cx="{p[0]}" cy="{p[1]}" r="12" fill="#C8854E" stroke="{INK}" stroke-width="6"/>' for p in (P0, P2))
    bulbs = ''; pts = []
    for i in range(1, n + 1):
        x, y = bez(i / (n + 1), P0, C, P2); pts.append((x, y + 58))
        bulbs += (f'<rect x="{x-10}" y="{y-2}" width="20" height="24" rx="5" fill="#8A6A4A" stroke="{INK}" stroke-width="5"/>'
                  f'<circle cx="{x}" cy="{y+58}" r="34" fill="#FFE9B8" stroke="{INK}" stroke-width="7"/>'
                  f'<circle cx="{x-10}" cy="{y+47}" r="9" fill="#FFFBEA"/>')
    return path + nails + bulbs, pts

def decor_svg(d, lp):
    lt, pts = lights(*lp)
    wood = '#C8854E'
    shelf = (f'<g><path d="M250 862 L250 930 L330 862 Z M870 862 L870 930 L790 862 Z" fill="#B3733F" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
             f'<rect x="170" y="820" width="780" height="44" rx="10" fill="{wood}" stroke="{INK}" stroke-width="8"/>'
             + plant(300, 820, .62)
             + f'<rect x="500" y="740" width="250" height="40" rx="8" fill="#B8A5EC" stroke="{INK}" stroke-width="8"/>'
             + f'<rect x="520" y="700" width="210" height="40" rx="8" fill="#8CCB9B" stroke="{INK}" stroke-width="8"/>'
             + f'<rect x="540" y="660" width="170" height="40" rx="8" fill="#F58FA8" stroke="{INK}" stroke-width="8"/>'
             + f'<rect x="800" y="738" width="100" height="82" rx="14" fill="#FFE8EC" stroke="{INK}" stroke-width="8"/>'
             + f'<path d="M850 736 C 832 712, 842 692, 850 680 C 858 692, 870 712, 850 736 Z" fill="#FFC857" stroke="{INK}" stroke-width="6"/></g>')
    frames = (f'<g><rect x="1000" y="520" width="340" height="430" rx="14" fill="{wood}" stroke="{INK}" stroke-width="8"/>'
              f'<rect x="1030" y="550" width="280" height="370" rx="6" fill="#3A3A9A" stroke="{INK}" stroke-width="6"/>'
              f'<path d="M1030 860 C 1100 790, 1200 800, 1310 850 L1310 920 L1030 920 Z" fill="#F58FA8" stroke="{INK}" stroke-width="6"/>'
              f'<path d="M1210 620 a46 46 0 1 0 38 74 a36 36 0 1 1 -38 -74 Z" fill="#FFD35E" stroke="{INK}" stroke-width="5"/>'
              f'<circle cx="1100" cy="650" r="6" fill="#FFD35E"/><circle cx="1130" cy="720" r="5" fill="#FFD35E"/><circle cx="1260" cy="760" r="5" fill="#FFD35E"/>'
              f'<rect x="1440" y="900" width="210" height="210" rx="12" fill="{wood}" stroke="{INK}" stroke-width="8"/>'
              f'<rect x="1466" y="926" width="158" height="158" rx="6" fill="#FFF6E2" stroke="{INK}" stroke-width="6"/>'
              f'<path d="M1545 1040 C 1480 1000, 1490 950, 1520 950 C 1535 950, 1545 960, 1545 970 C 1545 960, 1555 950, 1570 950 C 1600 950, 1610 1000, 1545 1040 Z" fill="#F084A4" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
              # giấy nhớ trên tường
              f'<g transform="rotate(6 1430 590)"><rect x="1375" y="535" width="115" height="115" fill="#FFE07A" stroke="{INK}" stroke-width="6"/><path d="M1397 575 H1470 M1397 600 H1455 M1397 625 H1440" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g>'
              f'<g transform="rotate(-6 1560 700)"><rect x="1505" y="645" width="115" height="115" fill="#FBA3C2" stroke="{INK}" stroke-width="6"/><path d="M1527 685 H1600 M1527 710 H1585" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g></g>')
    # --- đồ dùng trên bàn góc trái: iPad, sổ, sách, bút ---
    ipad = (f'<g><linearGradient id="scr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D9C3FA"/><stop offset="1" stop-color="#FBC9DE"/></linearGradient>'
            f'<path d="M660 {d+126} L1100 {d+126} L1130 {d+176} L630 {d+176} Z" fill="#B8A5EC" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<rect x="640" y="{d-150}" width="480" height="300" rx="30" fill="#3E3B47" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="664" y="{d-126}" width="432" height="252" rx="14" fill="#E3C8F7" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="652" cy="{d}" r="5" fill="#8E8C99"/>'
            f'<rect x="700" y="{d-100}" width="190" height="160" rx="10" fill="#FFF6E2" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="840" cy="{d-62}" r="16" fill="#FFD35E" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M700 {d+36} C 760 {d+6}, 820 {d+10}, 890 {d+30} L890 {d+60} L700 {d+60} Z" fill="#8CCB9B" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="736" y="{d-22}" width="70" height="52" fill="#F58FA8" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M726 {d-22} L771 {d-60} L816 {d-22} Z" fill="#9B5CE0" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<rect x="760" y="{d+4}" width="22" height="26" rx="4" fill="#FFD35E" stroke="{INK}" stroke-width="3"/>'
            + ''.join(f'<circle cx="{x}" cy="{d-50+i*34}" r="12" fill="{c}" stroke="{INK}" stroke-width="3"/>' for i, (x, c) in enumerate(((930, '#F084A4'), (930, '#FFD35E'), (930, '#8CCB9B'), (930, '#B8A5EC'))))
            + f'<rect x="1000" y="{d-100}" width="70" height="160" rx="8" fill="#FFFFFF" opacity=".55"/></g>')
    notebook = (f'<g><path d="M520 {d+262} L826 {d+236} L826 {d+392} L504 {d+410} Z" fill="#FFF6E2" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
                f'<path d="M826 {d+236} L1116 {d+260} L1134 {d+410} L826 {d+392} Z" fill="#FFF6E2" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
                f'<path d="M504 {d+410} L1134 {d+410} L1134 {d+440} L504 {d+440} Z" fill="#9B5CE0" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
                f'<path d="M560 {d+300} L780 {d+284} M560 {d+330} L780 {d+316} M560 {d+360} L760 {d+348}" stroke="#B8A5EC" stroke-width="6" stroke-linecap="round"/>'
                f'<path d="M880 {d+290} C 930 {d+270}, 980 {d+310}, 1040 {d+290} M880 {d+330} C 940 {d+310}, 990 {d+350}, 1050 {d+330}" stroke="#F084A4" stroke-width="7" stroke-linecap="round" fill="none"/>'
                f'<rect x="470" y="{d+250}" width="110" height="36" fill="#FFD35E" stroke="{INK}" stroke-width="6" transform="rotate(-18 525 {d+268})"/></g>')
    pencil = (f'<g transform="rotate(-9 1330 {d+300})"><rect x="1150" y="{d+288}" width="330" height="26" rx="13" fill="#FFFFFF" stroke="{INK}" stroke-width="7"/>'
              f'<path d="M1150 {d+288} L1110 {d+301} L1150 {d+314} Z" fill="#E8E2F5" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
              f'<rect x="1420" y="{d+288}" width="60" height="26" rx="13" fill="#B8A5EC" stroke="{INK}" stroke-width="6"/></g>')
    stack = (f'<g><rect x="1230" y="{d+190}" width="330" height="62" rx="8" fill="#F58FA8" stroke="{INK}" stroke-width="8"/><rect x="1530" y="{d+198}" width="26" height="46" fill="#FFF6E2"/>'
             f'<rect x="1255" y="{d+128}" width="290" height="62" rx="8" fill="#B8A5EC" stroke="{INK}" stroke-width="8"/><rect x="1517" y="{d+136}" width="24" height="46" fill="#FFF6E2"/>'
             f'<rect x="1275" y="{d+66}" width="250" height="62" rx="8" fill="#8CCB9B" stroke="{INK}" stroke-width="8"/><rect x="1490" y="{d+74}" width="22" height="46" fill="#FFF6E2"/>'
             f'<path d="M1330 {d+66} V{d+252}" stroke="{INK}" stroke-width="6" opacity=".6"/>'
             f'<rect x="1340" y="{d+20}" width="110" height="46" rx="6" fill="#FFE07A" stroke="{INK}" stroke-width="7"/></g>')
    cup = (f'<rect x="372" y="{d+120}" width="124" height="130" rx="14" fill="#F79FB0" stroke="{INK}" stroke-width="8"/>'
           + ''.join(f'<g transform="rotate({a} {x} {d+120})"><rect x="{x-10}" y="{d-50}" width="20" height="172" fill="{c}" stroke="{INK}" stroke-width="6"/>'
                     f'<path d="M{x-10} {d-50} L{x} {d-86} L{x+10} {d-50} Z" fill="#FFEBD2" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g>'
                     for a, x, c in ((-14, 402, '#F084A4'), (2, 434, '#FFD35E'), (16, 466, '#8CCB9B'))))
    # vân gỗ mặt bàn + nét "bóng" kiểu tay vẽ như tranh gốc
    grain = ''.join(f'<path d="M{x1} {y1} Q{(x1+x2)//2} {y1+dy} {x2} {y2}" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
                    for x1, y1, x2, y2, dy in ((40, 1520, 230, 1556, 12), (60, 1800, 250, 1846, 10), (1190, 1920, 1430, 1972, 14), (330, 2030, 560, 2086, 12),
                                               (1250, 2070, 1500, 2112, 10), (700, 2010, 930, 2046, 12), (120, 1640, 190, 1652, 4), (1180, 1620, 1230, 1630, 3)))
    shine = (f'<path d="M388 {d+150} V{d+206}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
             f'<path d="M170 {d+180} V{d+214}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
             f'<path d="M1270 {d+210} H1330 M1290 {d+148} H1340 M1305 {d+86} H1352" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
             f'<path d="M660 {d-110} C 700 {d-128}, 760 {d-130}, 800 {d-124}" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round" fill="none" opacity=".7"/>')
    desk = plant(200, d + 240, 1.0) + cup + ipad + notebook + pencil + stack + grain + shine
    return lt + shelf + frames + desk, pts

def roughen(body):
    """Cho nét vẽ giống tay vẽ của tranh gốc: nét dày hơn, góc bo tròn hơn, đường hơi rung."""
    body = re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m.group(1)) * 1.45:.1f}"', body)
    body = re.sub(r'rx="([\d.]+)"', lambda m: f'rx="{min(float(m.group(1)) * 1.8, 60):.1f}"', body)
    return ('<defs><filter id="rough" filterUnits="userSpaceOnUse" x="0" y="0" width="3840" height="2160">'
            '<feTurbulence type="fractalNoise" baseFrequency=".018 .022" numOctaves="2" seed="7" result="n"/>'
            '<feDisplacementMap in="SourceGraphic" in2="n" scale="9" xChannelSelector="R" yChannelSelector="G"/></filter></defs>'
            f'<g filter="url(#rough)">{body}</g>')

def glow_svg(pts, candle):
    g = ''.join(f'<circle cx="{x}" cy="{y}" r="100" fill="#FFC870" opacity=".22"/>' for x, y in pts)
    g += f'<circle cx="{candle[0]}" cy="{candle[1]}" r="110" fill="#FFB347" opacity=".22"/>'
    return g.replace('<circle', '<circle filter="url(#b)"')

def svg_png(body, path):
    from playwright.sync_api import sync_playwright
    html = (f'<html><body style="margin:0;background:transparent"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 3840 2160">'
            f'<defs><filter id="b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter></defs>{body}</svg></body></html>')
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': W, 'height': H}); pg.set_content(html); pg.screenshot(path=path, omit_background=True); b.close()

def relight(img, LX, pts):
    """Chiếu sáng CHỈ bằng đèn bàn: vùng ngoài nón sáng = bản 'đêm' (xanh–tím sẫm), trong nón = bản 'đèn ấm' (màu thật, ấm, sáng).
    Cửa sổ đêm + bóng đèn bàn tự phát sáng; đèn dây và nến chỉ leo lắt rất nhẹ."""
    a0 = np.asarray(img).astype(float)
    def near(c, r): return (np.sqrt(((a0 - np.array(c)) ** 2).sum(2)) < r)
    win = ndi.gaussian_filter(near((58, 58, 154), 45).astype(float), 3)
    emis = ndi.gaussian_filter((near((255, 246, 196), 30) | near((255, 214, 92), 30) | near((255, 180, 58), 28) | near((240, 154, 46), 26)).astype(float), 2)
    a = a0 / 255
    night = np.clip(a * np.array([.55, .52, .84]) + np.array([.05, .045, .15]), 0, 1)
    day = np.clip(a * np.array([1.12, 1.00, .80]) + np.array([.04, .015, 0]), 0, 1)
    yy, xx = np.mgrid[:H, :W].astype(float)
    bx, by = LX + 640, 1173                       # bóng đèn bàn
    tx, ty = LX + 1500, 2350                      # đèn chiếu xuống quyển sách/gấu
    d = np.array([tx - bx, ty - by], float); d /= np.hypot(*d)
    vx, vy = xx - bx, yy - by
    along = vx * d[0] + vy * d[1]; perp = np.sqrt(np.maximum(vx ** 2 + vy ** 2 - along ** 2, 0))
    cone = np.exp(-(perp / (290 + .42 * np.maximum(along, 0))) ** 2) * np.exp(-np.maximum(along, 0) / 2800) * np.clip(along / 220, 0, 1)
    omni = np.exp(-((vx ** 2 + vy ** 2) / 820 ** 2))
    Lm = 1.25 * cone + .80 * omni
    for (px, py) in pts: Lm += .10 * np.exp(-(((xx - px * S) ** 2 + (yy - py * S) ** 2) / 170 ** 2))   # đèn dây: nhẹ
    Lm += .08 * np.exp(-(((xx - 875 * S) ** 2 + (yy - 780 * S) ** 2) / 160 ** 2))                       # nến: nhẹ
    Lm = np.clip(ndi.gaussian_filter(Lm, 6), 0, 1)
    Lm = Lm * Lm * (3 - 2 * Lm)                    # smoothstep -> ranh giới sáng/tối rõ hơn
    o = night + (day - night) * Lm[..., None]
    o = o * (1 - win[..., None]) + np.clip(a * np.array([.95, 1.0, 1.25]), 0, 1) * win[..., None]
    o = o * (1 - emis[..., None]) + np.clip(a * np.array([1.15, 1.05, .85]) + .04, 0, 1) * emis[..., None]
    # quầng sáng quanh bóng đèn bàn
    bl = np.exp(-(((xx - bx) ** 2 + (yy - by) ** 2) / 260 ** 2))[..., None] * np.array([1, .84, .45]) * .45
    o = 1 - (1 - np.clip(o, 0, 1)) * (1 - bl)
    dd = np.sqrt(((xx - W * .52) / (W * .62)) ** 2 + ((yy - H * .5) / (H * .66)) ** 2)
    o = o * np.clip(1 - .30 * np.clip(dd - .55, 0, 1) ** 1.3, .66, 1)[..., None]
    out = Image.fromarray((np.clip(o, 0, 1) * 255).astype('uint8')).convert('RGBA')
    pg = os.path.join(D, 'glow.png'); svg_png(glow_svg(pts, (875, 780)), pg)
    return Image.alpha_composite(out, Image.open(pg)).convert('RGB')

def save_all(out):
    out.save(os.path.join(OUT, 'retention_bear-lamp_16x9_5244x2950.png'))
    out.resize((3840, 2160), Image.LANCZOS).save(os.path.join(OUT, 'retention_bear-lamp_16x9_3840x2160.png'))
    out.resize((1600, 900), Image.LANCZOS).save(os.path.join(D, 'final_prev.png'))

if __name__ == '__main__':
    if os.environ.get('RELIGHT'):
        save_all(relight(Image.open(os.path.join(D, 'pre_light.png')).convert('RGB'), W - 2933, lights(*LIGHT_STRING)[1])); sys.exit(0)
    lp = render_lines()
    ref = np.load(os.path.join(D, 'lab.npy'))
    col = color_bear.color_lines(lp, ref)
    # xoá khung viền: vùng ngoài khung (nhãn 1) nở ~24px -> thay bằng màu pixel gần nhất bên trong
    m1 = Image.fromarray(((ref == 1) * 255).astype('uint8')).resize((R, R), Image.NEAREST)
    mk = ndi.binary_dilation(np.asarray(m1) > 127, iterations=round(24 * f))
    idx = ndi.distance_transform_edt(mk, return_distances=False, return_indices=True)
    col = col[idx[0], idx[1]]
    sc = np.asarray(Image.fromarray(col).crop(tuple(round(v * f) for v in CROP)).resize((round((CROP[2] - CROP[0]) * f), H), Image.LANCZOS)).astype(float)
    SW = sc.shape[1]; LX = W - SW
    base = np.zeros((H, W, 3)); base[:, LX:] = sc
    base[:, :LX] = sc[:, 3:4, :]                 # kéo dài tường + mặt bàn sang trái
    # đường kẻ phần mở rộng rung nhẹ như nét tay (biên độ tăng dần từ mép tranh gốc ra ngoài)
    rng = np.random.default_rng(5)
    dy = ndi.gaussian_filter(rng.standard_normal((H, LX + 400)), 55) * 34
    dx = ndi.gaussian_filter(rng.standard_normal((H, LX + 400)), 55) * 34
    ramp = np.clip((LX - np.arange(LX + 400)) / 300.0, 0, 1)[None, :]
    gy, gx = np.mgrid[:H, :LX + 400].astype(float)
    for c in range(3):
        base[:, :LX + 400, c] = ndi.map_coordinates(base[:, :LX + 400, c].copy(), [np.clip(gy + dy * ramp, 0, H - 1), np.clip(gx + dx * ramp, 0, W - 1)], order=1)
    desk_y = round(1934 / S)                     # mép sau mặt bàn (đo ở cột trái của tranh), hệ 3840
    body, pts = decor_svg(desk_y, LIGHT_STRING)
    pdec = os.path.join(D, 'decor.png'); svg_png(roughen(body), pdec)
    img = Image.alpha_composite(Image.fromarray(np.clip(base, 0, 255).astype('uint8')).convert('RGBA'), Image.open(pdec)).convert('RGB')
    img.save(os.path.join(D, 'pre_light.png'))
    save_all(relight(img, LX, pts))
    print('ok', LX, SW)
