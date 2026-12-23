#!/usr/bin/env python3
"""Nhận dạng giọng nói TỰ NHẬN NGÔN NGỮ (faster-whisper 'small', CPU) cho các file audio.wav đã trích sẵn.

Lý do: meta_ads_creative_extract.py với --market US ép language=en, nên giọng không phải tiếng Anh bị "dịch/đoán" sang
tiếng Anh. Script này chạy language=None (tự nhận) và ghi cả ngôn ngữ nhận được + xác suất.

Dùng: python -I -X utf8 whisper_auto.py --out <file.json> <audio1.wav> [<audio2.wav> ...]
Đọc WAV 16 kHz mono PCM16 do ffmpeg chuẩn hoá (cùng cách load_wav_mono16k của scripts/meta_ads_creative_extract.py).
"""
from __future__ import annotations

import argparse
import json
import sys
import wave
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel

REPO = Path(__file__).resolve().parents[7]


def load_wav(path: Path):
    with wave.open(str(path), "rb") as w:
        pcm = w.readframes(w.getnframes())
    return np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768.0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("audios", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--model", default="small")
    ap.add_argument("--language", default=None, help="để trống = tự nhận")
    a = ap.parse_args()
    model = WhisperModel(
        a.model, device="cpu", compute_type="int8", download_root=str(REPO / "tools" / "whisper-models")
    )
    res = {}
    for p in a.audios:
        seg_iter, info = model.transcribe(load_wav(p), beam_size=1, language=a.language)
        segs = [
            {"start": round(float(s.start), 2), "end": round(float(s.end), 2), "text": s.text.strip()}
            for s in seg_iter
        ]
        res[str(p)] = {
            "language": info.language,
            "language_probability": round(float(info.language_probability), 3),
            "segments": segs,
        }
        print(p, info.language, round(float(info.language_probability), 3), len(segs), flush=True)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
