"""python render_color.py <mã tranh> → ../art_build2/<mã>.png (RGBA 2048, nền ngoài trong suốt) + <mã>_line.png + <mã>_prev.png (xem trước)."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import colorize_art2 as ca
ca.OUT.mkdir(exist_ok=True)
for a in sys.argv[1:]:
    ca.build(a)
    print("→", ca.OUT / f"{a}.png", "| xem trước:", ca.OUT / f"{a}_prev.png")
