#!/usr/bin/env python3
"""Trích xuất facts từ video quảng cáo Meta để phân tích creative về sau."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse


REPO = Path(__file__).resolve().parent.parent
TESSDATA = REPO / "tools" / "tesseract-langs" / "tessdata"
os.environ["TESSDATA_PREFIX"] = str(TESSDATA)

MARKET_CONFIG = {
    "VN": ("vie+eng", "vi"),
    "JP": ("jpn+eng", "ja"),
    "TW": ("chi_tra+eng", "zh"),
    "ID": ("eng", "id"),
    "US": ("eng", "en"),
    "AUTO": ("jpn+chi_tra+vie+eng", None),
}


def configure_console() -> None:
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def fail(message: str, code: int = 1) -> "NoReturn":
    print(f"Lỗi: {message}", file=sys.stderr)
    raise SystemExit(code)


def resolve_tool(name: str, candidates: list[Path], fallbacks: list[str]) -> Path:
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    for fallback in fallbacks:
        found = shutil.which(fallback)
        if found:
            return Path(found)
        explicit = Path(fallback)
        if explicit.is_file():
            return explicit
    fail(f"thiếu {name}; chạy python setup.py", 2)


def resolve_tools() -> dict[str, Path]:
    suffix = ".exe" if sys.platform == "win32" else ""
    yt_dlp = resolve_tool(
        "yt-dlp",
        [REPO / "tools" / "bin" / f"yt-dlp{suffix}"],
        ["yt-dlp"],
    )
    ffmpeg = resolve_tool(
        "ffmpeg",
        [REPO / "tools" / "bin" / f"ffmpeg{suffix}"],
        ["ffmpeg"],
    )
    ffprobe = resolve_tool(
        "ffprobe",
        [REPO / "tools" / "bin" / f"ffprobe{suffix}"],
        ["ffprobe"],
    )
    tesseract_candidates = (
        [REPO / "tools" / "bin" / "tesseract" / "tesseract.exe"]
        if sys.platform == "win32"
        else [REPO / "tools" / "bin" / "tesseract"]
    )
    tesseract = resolve_tool(
        "tesseract",
        tesseract_candidates,
        ["tesseract", "/usr/bin/tesseract"],
    )
    return {
        "yt_dlp": yt_dlp,
        "ffmpeg": ffmpeg,
        "ffprobe": ffprobe,
        "tesseract": tesseract,
    }


def run_command(command: list[str], label: str) -> subprocess.CompletedProcess[str]:
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except OSError as exc:
        fail(f"không chạy được {label}: {exc}")
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "không có chi tiết").strip()
        fail(f"{label} thất bại (rc={result.returncode}): {detail[-1000:]}")
    return result


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Tạo creative content profile từ một video quảng cáo Meta."
    )
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--permalink", help="Public permalink của video")
    source.add_argument("--video", type=Path, help="File video local")
    parser.add_argument("--ad-id", help="Meta ad ID gắn vào manifest")
    parser.add_argument(
        "--market", choices=MARKET_CONFIG, default="AUTO", help="Market của creative"
    )
    parser.add_argument("--fps", type=float, default=1.0, help="Số frame mỗi giây")
    parser.add_argument("--model", default="small", help="Tên faster-whisper model")
    parser.add_argument("--out", type=Path, help="Thư mục output")
    parser.add_argument(
        "--keep-audio",
        action="store_true",
        default=True,
        help="Giữ audio.wav trong output (mặc định: bật)",
    )
    args = parser.parse_args()
    if args.fps <= 0:
        parser.error("--fps phải lớn hơn 0")
    if args.video and not args.video.is_file():
        parser.error(f"không tìm thấy video: {args.video}")
    return args


def default_output_name(args: argparse.Namespace) -> str:
    if args.ad_id:
        return args.ad_id
    if args.video:
        return args.video.stem
    # Meta Ads Library thường đặt ad ID trong query string.
    query_id = parse_qs(urlparse(args.permalink).query).get("id", [])
    return query_id[0] if query_id else "creative"


def prepare_video(
    args: argparse.Namespace, out_dir: Path, yt_dlp: Path
) -> tuple[Path, str | None]:
    if args.video:
        source = args.video.resolve()
        destination = out_dir / source.name
        if source != destination.resolve():
            shutil.copy2(source, destination)
        return destination, None

    run_command(
        [
            str(yt_dlp),
            "--no-warnings",
            "-f",
            "mp4/best",
            "-o",
            str(out_dir / "%(id)s.%(ext)s"),
            args.permalink,
        ],
        "yt-dlp",
    )
    videos = [path for path in out_dir.glob("*.mp4") if path.is_file()]
    if not videos:
        fail("yt-dlp hoàn tất nhưng không tạo file MP4")
    video = max(videos, key=lambda path: path.stat().st_mtime_ns)
    return video, video.stem


def load_dependencies():
    try:
        from PIL import Image
        import pytesseract
        from faster_whisper import WhisperModel
    except ImportError as exc:
        fail(f"thiếu thư viện {exc.name}; chạy python setup.py", 2)
    return Image, pytesseract, WhisperModel


def load_wav_mono16k(path: Path):
    """Đọc WAV PCM 16-bit mono 16 kHz (ffmpeg đã chuẩn hoá) thành mảng float32 cho faster-whisper.

    Không đưa đường dẫn file cho faster-whisper: nó tự giải mã bằng PyAV với tham số
    `metadata_errors` mà PyAV bản mới đã bỏ (faster-whisper 1.2.1 + av 19.0.1 → TypeError,
    đo 24/10/2026: 78/78 video hỏng ở bước nhận dạng giọng nói).
    """
    import wave

    import numpy as np

    with wave.open(str(path), "rb") as wav:
        pcm = wav.readframes(wav.getnframes())
    return np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768.0


def main() -> None:
    configure_console()
    args = parse_args()
    tools = resolve_tools()
    Image, pytesseract, WhisperModel = load_dependencies()
    pytesseract.pytesseract.tesseract_cmd = str(tools["tesseract"])

    out_dir = (args.out or REPO / "tmp" / "creative-extract" / default_output_name(args)).resolve()
    frames_dir = out_dir / "frames"
    out_dir.mkdir(parents=True, exist_ok=True)
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    frames_dir.mkdir(parents=True)

    print("[1/5] Chuẩn bị video...", file=sys.stderr)
    video, downloaded_id = prepare_video(args, out_dir, tools["yt_dlp"])

    print("[2/5] Đọc thời lượng...", file=sys.stderr)
    duration_result = run_command(
        [
            str(tools["ffprobe"]),
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "csv=p=0",
            str(video),
        ],
        "ffprobe",
    )
    try:
        duration = float(duration_result.stdout.strip())
    except ValueError:
        fail(f"ffprobe trả duration không hợp lệ: {duration_result.stdout.strip()!r}")

    print("[3/5] Trích xuất frames...", file=sys.stderr)
    run_command(
        [
            str(tools["ffmpeg"]),
            "-y",
            "-i",
            str(video),
            "-vf",
            f"fps={args.fps}",
            "-q:v",
            "3",
            str(frames_dir / "f_%03d.jpg"),
        ],
        "ffmpeg trích xuất frames",
    )
    frame_files = sorted(frames_dir.glob("f_*.jpg"))

    print("[4/5] Trích xuất audio và nhận dạng giọng nói...", file=sys.stderr)
    audio = out_dir / "audio.wav"
    run_command(
        [
            str(tools["ffmpeg"]),
            "-y",
            "-i",
            str(video),
            "-vn",
            "-ac",
            "1",
            "-ar",
            "16000",
            "-c:a",
            "pcm_s16le",
            str(audio),
        ],
        "ffmpeg trích xuất audio",
    )
    ocr_langs, whisper_hint = MARKET_CONFIG[args.market]
    model = WhisperModel(
        args.model,
        device="cpu",
        compute_type="int8",
        download_root=str(REPO / "tools" / "whisper-models"),
    )
    segment_iter, info = model.transcribe(
        load_wav_mono16k(audio), beam_size=1, language=whisper_hint
    )
    segments = [
        {
            "start": float(segment.start),
            "end": float(segment.end),
            "text": segment.text.strip(),
        }
        for segment in segment_iter
    ]

    print("[5/5] OCR frames và ghi manifest...", file=sys.stderr)
    frames = []
    for idx, frame in enumerate(frame_files, start=1):
        with Image.open(frame) as image:
            text = pytesseract.image_to_string(image, lang=ocr_langs)
        frames.append(
            {
                "idx": idx,
                "t_sec": (idx - 1) / args.fps,
                "file": frame.relative_to(out_dir).as_posix(),
                "ocr_text": " ".join(text.split()),
            }
        )

    manifest = {
        "ad_id": args.ad_id or downloaded_id,
        "source_permalink": args.permalink,
        "video_file": video.relative_to(out_dir).as_posix(),
        "market": args.market,
        "duration_sec": duration,
        "fps": args.fps,
        "n_frames": len(frames),
        "extracted_at": None,
        "transcript": {
            "language": info.language,
            "language_probability": float(info.language_probability),
            "segments": segments,
        },
        "frames": frames,
        "tools": {
            "yt_dlp": str(tools["yt_dlp"]),
            "ffmpeg": str(tools["ffmpeg"]),
            "tesseract": str(tools["tesseract"]),
            "whisper_model": args.model,
        },
    }
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(manifest_path)


if __name__ == "__main__":
    main()
