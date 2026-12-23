#!/usr/bin/env python3
"""Render nền Giáng sinh 3D (three.js, sương mù + DOF + bloom) -> out3d/xmas_bg3d_<tone>_<port|land>.png.  python run3d.py [night|classic] [port|land]"""
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "out3d"
OUT.mkdir(exist_ok=True)


def main():
    from playwright.sync_api import sync_playwright
    tones = [a for a in sys.argv[1:] if a in ("night", "classic")] or ["night", "classic"]
    modes = [a for a in sys.argv[1:] if a in ("port", "land")] or ["port", "land"]
    srv = subprocess.Popen([sys.executable, "-m", "http.server", "8765", "--bind", "127.0.0.1"], cwd=HERE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    try:
        with sync_playwright() as pw:
            b = pw.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
            for t in tones:
                for m in modes:
                    W, H = (1080, 1920) if m == "port" else (1920, 1080)
                    pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
                    logs = []
                    pg.on("console", lambda msg: logs.append(msg.text))
                    pg.on("pageerror", lambda e: logs.append("ERR " + str(e)))
                    pg.goto(f"http://127.0.0.1:8765/scene.html?tone={t}&mode={m}")
                    try:
                        pg.wait_for_function("window.__done === true", timeout=240000)
                    except Exception:
                        print("TIMEOUT", t, m, logs[-5:])
                        pg.close()
                        continue
                    pg.wait_for_timeout(500)
                    f = OUT / f"xmas_bg3d_{t}_{m}.png"
                    pg.screenshot(path=str(f))
                    print(f.name, W, H, [l for l in logs if "ERR" in l or "rror" in l][:3])
                    pg.close()
            b.close()
    finally:
        srv.terminate()


if __name__ == "__main__":
    main()
