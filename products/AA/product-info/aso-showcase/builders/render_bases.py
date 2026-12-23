"""Dựng LỚP NỀN KHÔNG CHỮ cho cả 8 khung × 3 biến thể (ipad / iphone / android) qua các móc SHOWCASE_BASE/SHOWCASE_TAG/SHOWCASE_WIDEN của kit.py.

  python render_bases.py [--frames 1,2,...] [--tags ipad,iphone,android] [--jobs 4]

Ra: base/<tag>/<dev>/<tên-khung>.png (+ s4_<dev>_<tên>__<tag>.html để i18n_compose.py dán chữ).
 - ipad    : kit dev 'ipad'   (2064x2752)
 - iphone  : kit dev 'iphone' (1290x2796)
 - android : kit dev 'iphone' + SHOWCASE_WIDEN=ANDROID_WIDEN (trang rộng thêm mỗi bên; i18n_compose cắt/thu về 1080x1920)
Mỗi khung chạy tuần tự các tag (các tag cùng khung dùng chung tài sản trung gian), các khung chạy song song.
"""
import argparse
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ANDROID_WIDEN = 126          # 1290 + 2*126 = 1542 ; cắt đỉnh 53px rồi thu 0,70 -> 1080x1920
FRAMES = {
    1: ("build_s4_1r.py", "1_hello-artist_r"), 2: ("build_s4_2r.py", "2_palette_r"), 3: ("build_s4_3r.py", "3_color-pick_r"),
    4: ("build_s4_4.py", "4_brushes"), 5: ("build_s4_5.py", "5_artists"), 6: ("build_s4_6n.py", "6_five-minutes_n"),
    7: ("build_s4_7r2.py", "7_your-pace_r"), 8: ("build_s4_8r.py", "8_color-your-calm_r"),
}
TAGS = {"ipad": ("ipad", 0), "iphone": ("iphone", 0), "android": ("iphone", ANDROID_WIDEN)}


def run_frame(n, tags):
    script, _ = FRAMES[n]
    out = []
    for tag in tags:
        dev, widen = TAGS[tag]
        env = dict(os.environ, SHOWCASE_BASE="1", SHOWCASE_TAG=tag, SHOWCASE_WIDEN=str(widen), PYTHONIOENCODING="utf-8")
        r = subprocess.run([sys.executable, script, dev], cwd=HERE, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
        ok = r.returncode == 0
        out.append((n, tag, ok, (r.stdout.strip().splitlines() or [""])[-1][-110:] if ok else (r.stderr or r.stdout)[-400:]))
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", default="1,2,3,4,5,6,7,8")
    ap.add_argument("--tags", default="ipad,iphone,android")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    frames = [int(x) for x in a.frames.split(",")]
    tags = a.tags.split(",")
    with ThreadPoolExecutor(max_workers=a.jobs) as ex:
        for res in ex.map(lambda n: run_frame(n, tags), frames):
            for n, tag, ok, msg in res:
                print(f"frame {n} {tag}: {'OK' if ok else 'FAIL'} {msg}", flush=True)
