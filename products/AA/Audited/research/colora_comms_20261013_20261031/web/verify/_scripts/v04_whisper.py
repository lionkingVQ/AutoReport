"""v04: whisper (faster-whisper small, CPU) cho cac video FB da tai o media/web/verify/fb/ + do am luong (ffmpeg volumedetect).
Dung: python v04_whisper.py <ten1> <ten2> ...   -> verify/v04_whisper.json"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

FFMPEG = vlib.REPO / "tools" / "bin" / "ffmpeg.exe"
FB = vlib.RAW / "fb"
out_path = vlib.VERIFY / "v04_whisper.json"
res = json.loads(out_path.read_text(encoding="utf-8")) if out_path.exists() else {}

from faster_whisper import WhisperModel  # noqa: E402

model = WhisperModel("small", device="cpu", compute_type="int8", download_root=str(vlib.REPO / "tools" / "whisper-models"))

for name in sys.argv[1:]:
    mp4 = FB / f"{name}.mp4"
    wav = FB / f"{name}.wav"
    subprocess.run([str(FFMPEG), "-y", "-v", "error", "-i", str(mp4), "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le",
                    str(wav)], check=True)
    vd = subprocess.run([str(FFMPEG), "-i", str(mp4), "-vn", "-af", "volumedetect", "-f", "null", "-"], capture_output=True,
                        text=True, encoding="utf-8", errors="replace")
    mean = re.search(r"mean_volume:\s*(-?[\d.]+) dB", vd.stderr)
    mx = re.search(r"max_volume:\s*(-?[\d.]+) dB", vd.stderr)
    import wave
    with wave.open(str(wav), "rb") as w:
        n = w.getnframes()
        audio = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
    seg_iter, info = model.transcribe(audio, beam_size=1, vad_filter=True)
    segs = [{"start": round(float(s.start), 1), "end": round(float(s.end), 1), "text": s.text.strip()} for s in seg_iter]
    res[name] = {"mean_volume_db": float(mean.group(1)) if mean else None, "max_volume_db": float(mx.group(1)) if mx else None,
                 "language_detected": info.language, "language_prob": round(float(info.language_probability), 3),
                 "segments_vad": segs}
    # chay them khong VAD de xem co loi hat/giong nao khong
    seg_iter2, info2 = model.transcribe(audio, beam_size=1, vad_filter=False, language="en")
    segs2 = [{"start": round(float(s.start), 1), "end": round(float(s.end), 1), "text": s.text.strip()} for s in seg_iter2]
    res[name]["segments_no_vad_en"] = segs2
    print(name, "mean", res[name]["mean_volume_db"], "lang", info.language, "segs_vad", len(segs), "segs_noVAD", len(segs2))
    for s in segs2[:8]:
        print("   ", s)
    wav.unlink(missing_ok=True)

out_path.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
