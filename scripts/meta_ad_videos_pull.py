#!/usr/bin/env python3
"""Tải video gốc + chữ quảng cáo của creative Meta về đĩa, để soi NỘI DUNG creative.

Vì sao cần script riêng — ba đường hiển nhiên đều tắc, đừng thử lại:
  1. `yt-dlp <permalink Instagram>` → "login required / rate-limit reached". Permalink của
     creative là bài Instagram công khai nhưng Instagram chặn khách ẩn danh.
  2. `GET /{creative.video_id}?fields=source` → `(#10) Application does not have permission`.
     Đây là id video ở TẦNG THƯ VIỆN, token quảng cáo không mở được.
  3. `GET /act_<id>/advideos` có trả `source` thật, nhưng edge đó KHÔNG chứa id ở (2)
     (đo AA 14/09/2026: 0/74 khớp trên 4.597 video của ba tài khoản).

Đường đi được là **id video nằm trong bài đăng của creative**:
`creative.object_story_spec.video_data.video_id` — id KHÁC `creative.video_id`, và `?fields=source`
trên id đó trả thẳng link MP4. Cùng lượt gọi lấy luôn `asset_feed_spec` (các biến thể tiêu đề +
nội dung mà Meta xoay vòng) và `object_story_spec` (nút hành động, link cửa hàng) — phần chữ này
không có trong bản chụp hiệu suất mà lại là một nửa câu chuyện "vì sao creative này thắng".

Chỉ dùng stdlib + client Graph đã có trong scripts/meta_ads_pull.py. Không in access token.
Link MP4 có chữ ký hết hạn nên KHÔNG ghi link vào CSV — chỉ ghi đường dẫn file trên đĩa.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[0]))

from meta_ads_pull import (  # noqa: E402
    DEFAULT_API_VERSION,
    DEFAULT_CONFIG,
    MetaApiError,
    MetaClient,
    load_credentials,
)
from product import raw_dir  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CREATIVE_FIELDS = (
    "creative{id,name,video_id,title,body,call_to_action_type,"
    "object_story_spec,asset_feed_spec,effective_object_story_id}"
)


def log(msg: str) -> None:
    print(msg, flush=True)


def playable_video_ids(creative: dict) -> list[str]:
    """Trả các id video ứng viên, id dễ mở nhất đứng trước.

    `object_story_spec.video_data.video_id` đứng trước `creative.video_id` vì đúng thứ tự đó
    mới mở được `?fields=source` bằng token quảng cáo (xem docstring đầu file).
    """
    out: list[str] = []
    oss = creative.get("object_story_spec") or {}
    vid = ((oss.get("video_data") or {}).get("video_id") or "")
    if vid:
        out.append(str(vid))
    for asset in (creative.get("asset_feed_spec") or {}).get("videos") or []:
        v = str(asset.get("video_id") or "")
        if v and v not in out:
            out.append(v)
    top = str(creative.get("video_id") or "")
    if top and top not in out:
        out.append(top)
    return out


def texts(creative: dict) -> tuple[str, str]:
    """Gom mọi biến thể tiêu đề / nội dung Meta được phép xoay vòng, phân tách bằng ' | '."""
    afs = creative.get("asset_feed_spec") or {}
    oss = creative.get("object_story_spec") or {}
    vdata = oss.get("video_data") or {}
    titles = [t.get("text", "") for t in (afs.get("titles") or []) if t.get("text")]
    bodies = [b.get("text", "") for b in (afs.get("bodies") or []) if b.get("text")]
    for extra, bucket in ((creative.get("title"), titles), (creative.get("body"), bodies)):
        if extra and extra not in bucket:
            bucket.append(extra)
    for extra, bucket in ((vdata.get("title"), titles), (vdata.get("message"), bodies)):
        if extra and extra not in bucket:
            bucket.append(extra)
    return " | ".join(titles), " | ".join(bodies)


def download(url: str, dest: Path, timeout: int = 240) -> tuple[bool, str]:
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp, dest.open("wb") as fh:
            while True:
                chunk = resp.read(262144)
                if not chunk:
                    break
                fh.write(chunk)
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError) as exc:
        return False, str(exc)
    size = dest.stat().st_size if dest.exists() else 0
    if size < 1024:
        dest.unlink(missing_ok=True)
        return False, f"file quá nhỏ ({size} bytes)"
    return True, f"{size // 1024} KB"


def main() -> int:
    ap = argparse.ArgumentParser(description="Tải video + chữ của creative Meta về đĩa.")
    ap.add_argument("--product", help="mã sản phẩm (hoặc biến môi trường PROJECT_CODE)")
    ap.add_argument("--snapshot", help="CSV bản chụp creative (mặc định: file mới nhất của sản phẩm)")
    ap.add_argument("--out-dir", help="Thư mục video (mặc định: Raw Data/UA/Paid Ads/Meta/creative_videos)")
    ap.add_argument("--config", default=str(DEFAULT_CONFIG))
    ap.add_argument("--api-version", default=DEFAULT_API_VERSION)
    ap.add_argument("--limit", type=int, default=0, help="Chỉ xử lý N creative đầu (0 = tất cả)")
    ap.add_argument("--no-download", action="store_true", help="Chỉ lấy chữ + id, không tải video")
    args = ap.parse_args()

    project = (args.product or "").upper()
    if not project:
        from product import focus

        project = focus().upper()
    base = raw_dir("UA", "Paid Ads", code=project)
    out_dir = Path(args.out_dir) if args.out_dir else base / "Meta" / "creative_videos"
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.snapshot:
        snap = Path(args.snapshot)
    else:
        cands = sorted(base.glob(f"meta_creative_snapshot_{project}_*.csv"))
        if not cands:
            log(f"Không tìm thấy bản chụp creative cho {project} trong {base}")
            return 2
        snap = cands[-1]
    rows = [r for r in csv.DictReader(snap.open(encoding="utf-8-sig")) if r.get("ad_id")]
    log(f"Snapshot: {snap.name} creatives={len(rows)}")

    creds = load_credentials(Path(args.config))
    client = MetaClient(creds["access_token"], api_version=args.api_version)

    todo = rows[: args.limit] if args.limit else rows
    results = []
    for i, row in enumerate(todo, 1):
        ad_id = row["ad_id"]
        try:
            payload = client.request_json(
                "GET", ad_id, step=f"ad_creative_{i}", params={"fields": CREATIVE_FIELDS}
            )
        except MetaApiError as exc:
            log(f"[{i}/{len(todo)}] {row.get('ad_name','')[:28]:28s} CREATIVE_FAILED {exc}")
            results.append({**_blank(row), "status": "creative_failed", "note": str(exc)[:160]})
            continue
        creative = payload.get("creative") or {}
        title_text, body_text = texts(creative)
        oss = creative.get("object_story_spec") or {}
        cta = ((oss.get("video_data") or {}).get("call_to_action") or {}).get("type", "")

        dest = out_dir / f"{ad_id}.mp4"
        status, note, used_vid = "skipped", "--no-download", ""
        if not args.no_download:
            if dest.exists() and dest.stat().st_size > 1024:
                status, note = "cached", f"{dest.stat().st_size // 1024} KB"
            else:
                status, note = "no_source", "không id video nào mở được fields=source"
                for vid in playable_video_ids(creative):
                    try:
                        meta = client.request_json(
                            "GET", vid, step=f"video_{i}", params={"fields": "source,length"}
                        )
                    except MetaApiError as exc:
                        note = str(exc)[:120]
                        continue
                    src = meta.get("source")
                    if not src:
                        continue
                    ok, note = download(src, dest)
                    status, used_vid = ("ok" if ok else "failed"), vid
                    if ok:
                        break
        results.append(
            {
                "ad_id": ad_id,
                "ad_name": row.get("ad_name", ""),
                "campaign_name": row.get("campaign_name", ""),
                "market": row.get("market", ""),
                "spend": row.get("spend", ""),
                "installs": row.get("installs", ""),
                "cpi": row.get("cpi", ""),
                "flags": row.get("flags", ""),
                "video_id_used": used_vid,
                "cta": cta,
                "titles": title_text,
                "bodies": body_text,
                "file": str(dest.relative_to(ROOT)) if dest.exists() else "",
                "status": status,
                "note": note,
            }
        )
        log(f"[{i}/{len(todo)}] {row.get('ad_name','')[:28]:28s} -> {status} ({note})")
        time.sleep(0.05)

    manifest = out_dir / f"_manifest_{project}.csv"
    with manifest.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(results[0].keys()))
        w.writeheader()
        w.writerows(results)
    ok = sum(1 for r in results if r["status"] in ("ok", "cached"))
    log(f"Video pull: product={project} creatives={len(todo)} có_video={ok} manifest={manifest.relative_to(ROOT)}")
    return 0 if ok or args.no_download else 1


def _blank(row: dict) -> dict:
    return {
        "ad_id": row.get("ad_id", ""),
        "ad_name": row.get("ad_name", ""),
        "campaign_name": row.get("campaign_name", ""),
        "market": row.get("market", ""),
        "spend": row.get("spend", ""),
        "installs": row.get("installs", ""),
        "cpi": row.get("cpi", ""),
        "flags": row.get("flags", ""),
        "video_id_used": "",
        "cta": "",
        "titles": "",
        "bodies": "",
        "file": "",
    }


if __name__ == "__main__":
    raise SystemExit(main())
