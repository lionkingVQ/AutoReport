#!/usr/bin/env python3
"""Cut the music and the background sounds of the Artasy app out of two screen recordings and encode them for the website.

Input : the two recordings named in data/audio_cuts.json (not kept in the repo), and that file (which piece to cut, from which second to which).
Output: audio/<id>.mp3  (5 music pieces and 4 background sounds, each short enough to loop)

Every piece is cut, centred, brought to a common loudness (music -19 dBFS, background sounds -25 dBFS, RMS), given a few
milliseconds of fade at both ends, and encoded as MP3 (a piece that is the same in left and right becomes mono).
The website loops each piece by cross-fading its end over its own start (see Sound in app.js).

Usage:  python tools/build_audio.py --music "<recording 1>.MP4" --ambient "<recording 2>.MP4" [--only music-cozy,amb-rain]
Needs numpy and ffmpeg (tools/bin/ffmpeg in this repo, or ffmpeg on the PATH).
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

import numpy as np

def _repo_root(start):
    """Gốc repo = thư mục cha gần nhất có cả scripts/ và config/ (trang nằm ở products/<MÃ>/web/)."""
    p = os.path.abspath(start)
    while True:
        if os.path.isdir(os.path.join(p, 'scripts')) and os.path.isdir(os.path.join(p, 'config')):
            return p
        parent = os.path.dirname(p)
        if parent == p:
            raise SystemExit('Không tìm thấy gốc repo (thư mục có scripts/ và config/) phía trên ' + start)
        p = parent


WEB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = _repo_root(WEB)
SR = 44100


def ffmpeg():
    local = os.path.join(ROOT, 'tools', 'bin', 'ffmpeg.exe' if os.name == 'nt' else 'ffmpeg')
    return local if os.path.exists(local) else (shutil.which('ffmpeg') or sys.exit('ffmpeg not found (tools/bin/ffmpeg or PATH)'))


def decode(exe, path, a, b):
    cmd = [exe, '-v', 'error', '-ss', '%.3f' % a, '-t', '%.3f' % (b - a), '-i', path, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, dtype='<f4').reshape(-1, 2).copy()


def process(x, target_db):
    x = x - x.mean(0)                                             # no DC offset
    mono = float(np.corrcoef(x[:, 0], x[:, 1])[0, 1]) > .995
    if mono:
        x = x.mean(1, keepdims=True)
    rms = float(np.sqrt((x ** 2).mean()))
    x = x * (10 ** (target_db / 20) / max(rms, 1e-9))             # common loudness
    peak = float(np.abs(x).max())
    if peak > .92:
        x = x * (.92 / peak)                                      # never near clipping
    n = int(.008 * SR)                                            # 8 ms fades: no click when a pass starts or ends
    ramp = np.linspace(0, 1, n, dtype=np.float32)[:, None]
    x[:n] *= ramp
    x[-n:] *= ramp[::-1]
    return x.astype('<f4'), mono


def encode(exe, x, out, q):
    cmd = [exe, '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', str(x.shape[1]), '-i', '-', '-c:a', 'libmp3lame', '-q:a', str(q), out]
    subprocess.run(cmd, input=x.tobytes(), check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--music', help='screen recording with the five moods')
    ap.add_argument('--ambient', help='screen recording with the four background sounds')
    ap.add_argument('--only', help='comma-separated ids to rebuild')
    args = ap.parse_args()
    cuts = json.load(open(os.path.join(WEB, 'data', 'audio_cuts.json'), encoding='utf-8'))
    exe = ffmpeg()
    src = {'music': args.music, 'ambient': args.ambient}
    only = set(args.only.split(',')) if args.only else None
    os.makedirs(os.path.join(WEB, 'audio'), exist_ok=True)
    total = 0
    for a in cuts['assets']:
        if (only and a['id'] not in only) or not src[a['src']]:
            continue
        x, mono = process(decode(exe, src[a['src']], a['start'], a['end']), a['target_db'])
        out = os.path.join(WEB, 'audio', a['id'] + '.mp3')
        encode(exe, x, out, a['q'])
        total += os.path.getsize(out)
        print('%-13s %5.1f s  %s  %4d KB  %s' % (a['id'], len(x) / SR, 'mono  ' if mono else 'stereo', os.path.getsize(out) // 1024, a['what']))
    print('total %.1f MB' % (total / 1e6))


if __name__ == '__main__':
    main()
