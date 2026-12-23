#!/bin/bash
# Chạy lô trích xuất creative (khung hình 1 fps + OCR + lời thoại) cho các video TikTok đã tải; rồi nhận giọng tự động nhận ngôn ngữ.
# Dùng: bash run_extract_batch.sh <thư_mục_video> <thư_mục_đầu_ra> <id1> <id2> ...   (chạy từ gốc repo)
set -u
export PYTHONIOENCODING=utf-8 PROJECT_CODE=AA
VID_DIR="$1"; OUT_DIR="$2"; shift 2
HERE="$(cd "$(dirname "$0")" && pwd)"
for id in "$@"; do
  f="$VID_DIR/tt_${id}.mp4"
  [ -f "$f" ] || { echo "thiếu $f" >> "$OUT_DIR/batch.log"; continue; }
  echo "[$(date -u +%FT%TZ)] extract $id" >> "$OUT_DIR/batch.log"
  python scripts/meta_ads_creative_extract.py --video "$f" --market US --out "$OUT_DIR/tt_${id}" >> "$OUT_DIR/batch.log" 2>&1
  python -I -X utf8 "$HERE/whisper_auto.py" --out "$OUT_DIR/whisper_auto_tt_${id}.json" "$OUT_DIR/tt_${id}/audio.wav" >> "$OUT_DIR/batch.log" 2>&1
  echo "[$(date -u +%FT%TZ)] done $id" >> "$OUT_DIR/batch.log"
done
echo "BATCH DONE" >> "$OUT_DIR/batch.log"
