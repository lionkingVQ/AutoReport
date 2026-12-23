"""Render công cụ cọ từ SVG gốc Figma ở độ phân giải cao, nền trong suốt, đổi màu phần sơn (#A273E5) theo màu nét."""
import re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE / "tool_svg"
OUT = HERE / "tool_hi"
OUT.mkdir(exist_ok=True)

def clean(svg):
    # bỏ 2 rect nền (#1E1E1E, #F2EFF3) + viền nét đứt
    svg = re.sub(r'<rect width="\d+" height="\d+" fill="#1E1E1E"/>\n?', '', svg, count=1)
    svg = re.sub(r'<rect x="[-\d.]+" y="[-\d.]+" width="667" height="942" rx="4.5" fill="#F2EFF3"/>\n?', '', svg, count=1)
    svg = re.sub(r'<rect x="[-\d.]+" y="[-\d.]+" width="667" height="942" rx="4.5" stroke="#8A38F5" stroke-dasharray="10 5"/>\n?', '', svg, count=1)
    return svg

def render(name, color=None, scale=14):
    svg = clean((SRC / f"{name}.svg").read_text(encoding="utf-8"))
    if color:
        svg = svg.replace("#A273E5", color)
    w, h = [int(v) for v in re.search(r'<svg width="(\d+)" height="(\d+)"', svg).groups()]
    svg = re.sub(r'<svg width="\d+" height="\d+"', f'<svg width="{w * scale}" height="{h * scale}"', svg, count=1)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": w * scale, "height": h * scale})
        pg.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
        pg.wait_for_timeout(300)
        tag = f"{name}" + (f"_{color[1:]}" if color else "")
        pg.screenshot(path=str(OUT / f"{tag}.png"), omit_background=True)
        b.close()
    return tag

if __name__ == "__main__":
    for n in ("soft", "grain", "brush", "pen", "texture"):
        print(render(n))
    from PIL import Image
    sh = Image.new("RGB", (1500, 700), (74, 40, 150)); x = 10
    for n in ("soft", "grain", "brush", "pen", "texture"):
        e = Image.open(OUT / f"{n}.png").convert("RGBA"); e.thumbnail((280, 660)); sh.paste(e, (x, 10), e); x += e.width + 30
    sh.save(HERE / "contact_tools_hi.png")
