#!/usr/bin/env python3
"""Pull MỌI In-App Event của app khai trong config/projects.json từ App Store Connect (chỉ ĐỌC).

Với mỗi event: trạng thái, huy hiệu, lịch theo thị trường, deep link, nội dung từng ngôn ngữ
(tên / mô tả ngắn / mô tả dài) và ảnh Event Card + Event Details Page (+ video clip nếu có).

Ghi ra products/<MÃ>/product-info/asc-inapp-events/:
  events.json   — dữ liệu đầy đủ từng event
  events.csv    — 1 dòng / event / ngôn ngữ
  images/<eventId>/<locale>/<loại>_<n>.<đuôi>  — ảnh tải về
  manifest.json — đếm + lỗi

CLI:
  PROJECT_CODE=AA python scripts/asc_inapp_events_pull.py
  PROJECT_CODE=AA python scripts/asc_inapp_events_pull.py --dry-run
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from asc_pull import APP_ID, BASE, Client, load_asc_cfg, make_token

sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import product_info_dir  # noqa: E402

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = product_info_dir("asc-inapp-events")


def _rel(path: Path) -> str:
    return str(path.relative_to(ROOT)).replace("\\", "/")


def _safe(value: str, fallback: str) -> str:
    text = re.sub(r"[<>:\"/\\|?*\x00-\x1f]+", "_", str(value or "").strip() or fallback)
    return re.sub(r"\s+", " ", text).strip(" .")[:120] or fallback


def _all_pages(cl: Client, url: str) -> list[dict]:
    return cl.get_all_data(url)


def _image_url(image: dict) -> tuple[str, str]:
    """templateUrl của ASC có {w}x{h}bb.{f}; lấy đúng kích thước gốc."""
    template = str(image.get("templateUrl") or "")
    if not template:
        return "", "png"
    width, height = image.get("width"), image.get("height")
    fmt = "png"
    url = template.replace("{c}", "bb").replace("{f}", fmt)
    if width and height:
        url = url.replace("{w}", str(width)).replace("{h}", str(height))
    return url, fmt


def _download(url: str, out_path: Path, tries: int = 3) -> str:
    if out_path.exists() and out_path.stat().st_size > 0:
        return "exists"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    last = ""
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "asc-inapp-events-puller/1.0"})
            with urllib.request.urlopen(req, timeout=120) as resp:
                out_path.write_bytes(resp.read())
            return "downloaded"
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last = f"HTTP {exc.code}" if isinstance(exc, urllib.error.HTTPError) else str(exc)
            time.sleep(2 + attempt * 2)
    return f"failed: {last}"


def _latest_end(attrs: dict) -> str:
    """Mốc kết thúc muộn nhất của event (lịch đang chạy + lịch đã lưu trữ), ISO để so chuỗi."""
    sched = (attrs.get("territorySchedules") or []) + (attrs.get("archivedTerritorySchedules") or [])
    ends = [str(s.get("eventEnd") or s.get("eventStart") or "") for s in sched]
    return max(ends) if ends else ""


def pull(dry_run: bool = False, since: str = "") -> dict:
    key_id, p8, issuer_id = load_asc_cfg()
    cl = Client(make_token(key_id, p8, issuer_id))
    events = _all_pages(cl, f"{BASE}/apps/{APP_ID}/appEvents?limit=200")
    total = len(events)
    if since:
        # Giữ event chưa có lịch (bản nháp) + event còn chạm tới cửa sổ [since, nay]
        events = [e for e in events if not _latest_end(e.get("attributes") or {}) or _latest_end(e.get("attributes") or {}) >= since]
    print(f"ASC appEvents: {total} event, lấy {len(events)} (since={since or 'toàn bộ'})", flush=True)

    manifest = {
        "generatedAt": dt.datetime.now(dt.timezone.utc).isoformat(),
        "appId": APP_ID,
        "since": since,
        "eventTotalOnAsc": total,
        "eventCount": len(events),
        "localizationCount": 0,
        "imageCount": 0,
        "imageDownloaded": 0,
        "videoClipCount": 0,
        "errors": [],
    }
    out_events: list[dict] = []
    csv_rows: list[dict] = []

    for ev in events:
        ev_id = str(ev.get("id") or "")
        attrs = ev.get("attributes") or {}
        record = {"id": ev_id, **attrs, "localizations": []}
        locs = _all_pages(cl, f"{BASE}/appEvents/{ev_id}/localizations?limit=200")
        for loc in locs:
            loc_id = str(loc.get("id") or "")
            la = loc.get("attributes") or {}
            locale = str(la.get("locale") or "unknown")
            manifest["localizationCount"] += 1
            loc_rec = {"id": loc_id, **la, "images": [], "videoClips": []}

            shots = _all_pages(cl, f"{BASE}/appEventLocalizations/{loc_id}/appEventScreenshots?limit=200")
            for n, shot in enumerate(shots, start=1):
                sa = shot.get("attributes") or {}
                url, fmt = _image_url(sa.get("imageAsset") or {})
                kind = str(sa.get("appEventAssetType") or "IMAGE")
                path = OUT_DIR / "images" / _safe(ev_id, "event") / _safe(locale, "locale") / f"{kind}_{n}.{fmt}"
                status = "dry-run"
                if not url:
                    status = "failed: thiếu imageAsset.templateUrl"
                elif not dry_run:
                    status = _download(url, path)
                manifest["imageCount"] += 1
                if status in {"downloaded", "exists"}:
                    manifest["imageDownloaded"] += 1
                elif not status.startswith("dry"):
                    manifest["errors"].append({"event": ev_id, "locale": locale, "image": kind, "error": status})
                loc_rec["images"].append({
                    "id": shot.get("id"), "type": kind, "fileName": sa.get("fileName"),
                    "width": (sa.get("imageAsset") or {}).get("width"),
                    "height": (sa.get("imageAsset") or {}).get("height"),
                    "deliveryState": (sa.get("assetDeliveryState") or {}).get("state"),
                    "path": _rel(path) if status in {"downloaded", "exists"} else "", "status": status,
                })

            clips = _all_pages(cl, f"{BASE}/appEventLocalizations/{loc_id}/appEventVideoClips?limit=200")
            for clip in clips:
                ca = clip.get("attributes") or {}
                manifest["videoClipCount"] += 1
                preview_url, _ = _image_url(ca.get("previewImage") or {})
                loc_rec["videoClips"].append({
                    "id": clip.get("id"), "type": ca.get("appEventAssetType"), "fileName": ca.get("fileName"),
                    "state": (ca.get("videoDeliveryState") or {}).get("state"),
                    "videoUrl": ca.get("videoUrl") or "", "previewUrl": preview_url,
                })
                if preview_url and not dry_run:
                    pv = OUT_DIR / "images" / _safe(ev_id, "event") / _safe(locale, "locale") / f"VIDEO_PREVIEW_{clip.get('id')}.png"
                    st = _download(preview_url, pv)
                    loc_rec["videoClips"][-1]["previewPath"] = _rel(pv) if st in {"downloaded", "exists"} else ""

            record["localizations"].append(loc_rec)
            sched = attrs.get("territorySchedules") or []
            first = sched[0] if sched else {}
            csv_rows.append({
                "event_id": ev_id, "reference_name": attrs.get("referenceName"), "badge": attrs.get("badge"),
                "state": attrs.get("eventState"), "locale": locale, "name": la.get("name"),
                "short_description": la.get("shortDescription"), "long_description": la.get("longDescription"),
                "publish_start": first.get("publishStart"), "event_start": first.get("eventStart"),
                "event_end": first.get("eventEnd"), "territories": ",".join(first.get("territories") or []),
                "deep_link": attrs.get("deepLink"), "priority": attrs.get("priority"),
                "purpose": attrs.get("purpose"), "purchase_requirement": attrs.get("purchaseRequirement"),
                "images": len(loc_rec["images"]),
            })
        out_events.append(record)
        print(f"  {attrs.get('referenceName')} [{attrs.get('eventState')}] · {len(locs)} locale", flush=True)

    if not dry_run:
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        (OUT_DIR / "events.json").write_text(json.dumps(out_events, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (OUT_DIR / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if csv_rows:
            with (OUT_DIR / "events.csv").open("w", newline="", encoding="utf-8-sig") as fh:
                writer = csv.DictWriter(fh, fieldnames=list(csv_rows[0].keys()))
                writer.writeheader()
                writer.writerows(csv_rows)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Pull mọi In-App Event của app từ App Store Connect (chỉ đọc).")
    parser.add_argument("--dry-run", action="store_true", help="Gọi ASC nhưng không ghi file.")
    parser.add_argument("--since", default="", help="YYYY-MM-DD: chỉ lấy event còn chạm tới cửa sổ từ ngày này đến nay.")
    args = parser.parse_args()
    m = pull(dry_run=args.dry_run, since=args.since)
    print(
        f"ASC in-app events: events={m['eventCount']} localizations={m['localizationCount']} "
        f"images={m['imageDownloaded']}/{m['imageCount']} videoClips={m['videoClipCount']} "
        f"errors={len(m['errors'])} out={_rel(OUT_DIR)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
