"""Tải bản sao video app preview từ luồng HLS của Apple cho hồ sơ backup của asc_creative_assets.py --backup-previews.
ffmpeg (Windows) không mở được https của apptrailers.itunes.apple.com (lỗi -10054) → tự tải playlist + mảnh bằng urllib rồi ghép bằng ffmpeg từ file cục bộ (video bitrate cao nhất + âm thanh mặc định, -c copy).
  python scripts/asc_preview_hls_download.py <thư mục backup>/manifest.json   # điền khoá `copy` cho từng mục (không phải file .mov gốc)
"""
import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urljoin

FF = next((c for c in (Path(__file__).resolve().parents[1] / "tools" / "bin" / "ffmpeg.exe", Path(__file__).resolve().parents[1] / "tools" / "bin" / "ffmpeg") if c.exists()), Path("ffmpeg"))


def get(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=120) as r:
        return r.read()


def attrs(line: str) -> dict:
    return {k: v.strip('"') for k, v in re.findall(r'([A-Z0-9-]+)=("[^"]*"|[^,]*)', line)}


def media_playlist(url: str, out: Path) -> Path:
    txt = get(url).decode()
    lines = txt.splitlines()
    parts = []
    m = re.search(r'#EXT-X-MAP:URI="([^"]+)"', txt)
    if m:
        parts.append(urljoin(url, m.group(1)))
    for ln in lines:
        if ln and not ln.startswith("#"):
            parts.append(urljoin(url, ln))
    with out.open("wb") as f:
        for u in parts:
            f.write(get(u))
    print("  ", out.name, len(parts), "phần,", out.stat().st_size, "byte")
    return out


def main(manifest: Path) -> None:
    mf = json.loads(manifest.read_text(encoding="utf-8"))
    for it in mf["items"]:
        master = it["videoAsset"]
        txt = get(master).decode()
        lines = txt.splitlines()
        variants = []
        for i, ln in enumerate(lines):
            if ln.startswith("#EXT-X-STREAM-INF"):
                a = attrs(ln)
                variants.append((int(a.get("BANDWIDTH", "0")), a, urljoin(master, lines[i + 1])))
        best = max(variants, key=lambda v: v[0])
        aud = None
        for ln in lines:
            if ln.startswith("#EXT-X-MEDIA") and "TYPE=AUDIO" in ln:
                a = attrs(ln)
                if "URI" in a and (aud is None or a.get("DEFAULT") == "YES"):
                    aud = urljoin(master, a["URI"])
        d = manifest.parent / it["locale"] / it["placementGroup"]
        d.mkdir(parents=True, exist_ok=True)
        stem = Path(it["fileName"]).stem
        v = media_playlist(best[2], d / f"{stem}_video.mp4")
        cmd = [str(FF), "-y", "-loglevel", "error", "-i", str(v)]
        if aud:
            a_ = media_playlist(aud, d / f"{stem}_audio.mp4")
            cmd += ["-i", str(a_)]
        dest = d / f"{stem}_copy.mp4"
        cmd += ["-c", "copy", str(dest)]
        r = subprocess.run(cmd, capture_output=True, text=True)
        print("ffmpeg:", r.returncode, (r.stderr or "")[-300:])
        if r.returncode == 0 and dest.exists():
            import hashlib
            it["copy"] = {"path": str(dest.relative_to(manifest.parent)), "bytes": dest.stat().st_size, "sha256": hashlib.sha256(dest.read_bytes()).hexdigest(),
                          "note": "ghép từ luồng HLS của Apple (video bitrate cao nhất + âm thanh mặc định, -c copy) — không phải file .mov gốc"}
            for t in (v, Path(str(v).replace("_video", "_audio"))):
                t.unlink(missing_ok=True)
    manifest.write_text(json.dumps(mf, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
