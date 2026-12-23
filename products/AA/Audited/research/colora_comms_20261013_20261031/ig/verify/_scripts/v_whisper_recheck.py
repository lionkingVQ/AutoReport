#!/usr/bin/env python3
"""Kiểm chứng độc lập (agent verify, kênh ig): nghe lại (whisper) âm thanh 4 reel trong cửa sổ bằng tham số KHÁC agent thu thập
(beam_size=5, vad_filter=True, condition_on_previous_text=False, ngôn ngữ en) + đo mức âm lượng theo từng giây (RMS dBFS) để phân biệt
nhạc nền / lời nói / im lặng. Mục đích: xác nhận/bác bỏ "không có lời thoại" và "Thank you." (nghi nhiễu) của agent thu thập.

Dùng:  python -X utf8 -I v_whisper_recheck.py
Ghi:   <ig>/verify/whisper_recheck_<UTC>.json
"""
from __future__ import annotations

import json
import math
import sys
import wave
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def find_repo(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "CLAUDE.md").exists() and (p / "config").is_dir():
            return p
    raise SystemExit("Không tìm thấy gốc repo.")


REPO = find_repo(HERE)
OUT = HERE.parent
MEDIA = REPO / "products/AA/scratchpad/colora-comms-20261103/media/ig"
TARGETS = {
    "ig-02 colora_app 21/10 Dew0NRcK7Ug": MEDIA / "colora_app/20261021_Dew0NRcK7Ug/audio.wav",
    "ig-01 didiplums 14/10 DefUMnNCkR3": MEDIA / "didiplums/20261014_DefUMnNCkR3/audio.wav",
    "ig-03 didiplums 21/10 DexSQiLOIVH": MEDIA / "didiplums/20261021_DexSQiLOIVH/audio.wav",
    "ig-04 didiplums 31/10 DfK0wrtuCTv": MEDIA / "didiplums/20261031_DfK0wrtuCTv/audio.wav",
}


def load_wav(path: Path):
    with wave.open(str(path), "rb") as w:
        sr, ch, sw, n = w.getframerate(), w.getnchannels(), w.getsampwidth(), w.getnframes()
        raw = w.readframes(n)
    if sw != 2:
        raise SystemExit(f"WAV không phải PCM 16-bit: {path}")
    arr = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        arr = arr.reshape(-1, ch).mean(axis=1)
    return arr, sr


def rms_per_second(arr, sr):
    out = []
    for i in range(0, len(arr), sr):
        seg = arr[i:i + sr]
        if len(seg) == 0:
            continue
        r = float(np.sqrt(np.mean(seg ** 2)))
        out.append(round(20 * math.log10(r), 1) if r > 1e-9 else -99.0)
    return out


ANCHORS = {
    "ig-07 colora_app 16/09 DdWdiLCqkQJ": MEDIA / "colora_app/20260916_DdWdiLCqkQJ/audio.wav",
    "ig-05 colora_app 29/09 Dd4R6nMKhhi": MEDIA / "colora_app/20260929_Dd4R6nMKhhi/audio.wav",
    "ig-06 colora_app 24/09 DdsHUK-K9Ba": MEDIA / "colora_app/20260924_DdsHUK-K9Ba/audio.wav",
}


def main() -> None:
    global TARGETS
    if "--anchors" in sys.argv:
        TARGETS = ANCHORS
    from faster_whisper import WhisperModel
    model = WhisperModel("small", device="cpu", compute_type="int8", download_root=str(REPO / "tools" / "whisper-models"))
    res = {"read_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "params": {"model": "small", "beam_size": 5, "vad_filter": True, "condition_on_previous_text": False, "language": "en"}, "items": []}
    for label, path in TARGETS.items():
        rec = {"label": label, "audio": str(path.relative_to(REPO)).replace("\\", "/")}
        if not path.exists():
            rec["error"] = "không có file"
            res["items"].append(rec)
            continue
        arr, sr = load_wav(path)
        rec["sample_rate"] = sr
        rec["duration_sec"] = round(len(arr) / sr, 1)
        rec["rms_dbfs_per_second"] = rms_per_second(arr, sr)
        segs, info = model.transcribe(arr, beam_size=5, language="en", vad_filter=True, condition_on_previous_text=False)
        rec["segments_vad"] = [{"start": round(s.start, 1), "end": round(s.end, 1), "text": s.text.strip(), "no_speech_prob": round(float(s.no_speech_prob), 2), "avg_logprob": round(float(s.avg_logprob), 2)} for s in segs]
        # lượt thứ hai không VAD để so sánh với agent thu thập (beam_size=1)
        segs2, _ = model.transcribe(arr, beam_size=1, language="en", vad_filter=False, condition_on_previous_text=False)
        rec["segments_novad_beam1"] = [{"start": round(s.start, 1), "end": round(s.end, 1), "text": s.text.strip(), "no_speech_prob": round(float(s.no_speech_prob), 2), "avg_logprob": round(float(s.avg_logprob), 2)} for s in segs2]
        res["items"].append(rec)
        print(label, "| dur", rec["duration_sec"], "| vad segs", len(rec["segments_vad"]), rec["segments_vad"][:3], "| novad segs", len(rec["segments_novad_beam1"]), [(x["text"], x["no_speech_prob"]) for x in rec["segments_novad_beam1"][:3]])
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    path = OUT / (f"whisper_recheck_anchors_{stamp}.json" if "--anchors" in sys.argv else f"whisper_recheck_{stamp}.json")
    path.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print("saved", path)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
