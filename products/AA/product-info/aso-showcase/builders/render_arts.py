"""Tranh nghệ sĩ TÔ SẴN của Header / Search Result "a lovely mess": kéo SVG từ kho tranh Drive (chỉ đọc) về art_src/ rồi render PNG 2048 vào art/<mã>_artist.png.

  PYTHONIOENCODING=utf-8 python render_arts.py                  # kéo (nếu thiếu) + render cả 10 tranh Search Result
  PYTHONIOENCODING=utf-8 python render_arts.py 130034-01        # chỉ một tranh
  PYTHONIOENCODING=utf-8 python render_arts.py --fetch-only     # chỉ kéo SVG (gồm cả tranh Header 1315040001-02 → build_assets.py prep tự render)

Mỗi tranh là SVG 2048x2048 có màu do nghệ sĩ tô (file `<mã>-0N.svg`; nhóm lớp `Mang` màu + `Net_11_` nét). Drive file id lấy từ bản đồ kho (duyệt SA chỉ-đọc, 23/10/2026).
Cần service account Drive của repo (scripts/drive_pull.py dùng chung khoá với MCP google-workspace). Quyền dùng tranh trong kho cho quảng bá store: CHƯA xác nhận (manifest pending_confirmations)."""
import io
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "art_src"
RES = 2048
# stem → (Drive file id, thư mục trong kho)
ARTS = {
    "9870010001-01": ("1IYbojm8YEQawYESFz3dD0tMl0n3EvbcO", "/13_5/Output/9870010001"),
    "8180080001-01": ("124GOmQ8rYGWZjonSDJYIrZSRTXIaS86_", "/18_8/Output/8180080001"),
    "1260830001-03": ("1DnKrPDFfFqPa1a2MqtUseRCdeXltxQEW", "/11_9/Output/1260830001"),
    "1315010001": ("1doDWZttQWTg8fuEbC7mlUQJsTHC3oCR6", "/30_7/Output/1315010001"),
    "1231220001-01": ("1tvSQt8V2p1BJfGMzPAxfw0X06ksuN7V8", "/16_9/cuteeee animal/output/1231220001"),
    "3031220001-03": ("1RgmmNiYLg5m3y6PjuuJdehx7tMvrj1Ww", "/16_9/Cute bean/Output/3031220001"),
    "1315030001-02": ("1RjBt1fZKqG44hZWoEWAqU2ao4Z_6-WUt", "/30_7/Output/1315030001"),
    "130033-02": ("1yvp7cqdAQYMyMUF1LkKoFpfL0LZ2uQaZ", "/5_4/SKETCH/Output/130033"),
    "130034-01": ("1Le5_VpxCY-uoZSZlfieUTu-Ni2PHfBu-", "/5_4/SKETCH/Output/130034"),
    "1305030001-03": ("1Nit4_4zEFIFLhpfRho63-g0kwM5_SlVX", "/30_7/Output/1305030001"),
}
HEADER_ART = ("1315040001-02", "11YB8FBfzqHLDyFsDCeMoXj3W2xrV2g-G", "/30_7/Output/1315040001")   # Header (+ hero của Search Result) — build_assets.py prep


def fetch(stem, file_id):
    out = SRC / f"{stem}.svg"
    if out.exists():
        return out
    repo = HERE.parents[3]
    sys.path.insert(0, str(repo / "scripts"))
    import drive_pull as dp  # noqa: E402
    from googleapiclient.http import MediaIoBaseDownload  # noqa: E402
    svc = dp.drive_service()
    buf = io.BytesIO()
    dl = MediaIoBaseDownload(buf, svc.files().get_media(fileId=file_id))
    done = False
    while not done:
        _, done = dl.next_chunk()
    SRC.mkdir(exist_ok=True)
    out.write_bytes(buf.getvalue())
    print("  kéo từ Drive:", out.name)
    return out


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    stems = args or list(ARTS)
    if "--fetch-only" in sys.argv:
        for s in stems:
            fetch(s, ARTS[s][0])
        fetch(HEADER_ART[0], HEADER_ART[1])
        sys.exit(0)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for s in stems:
            svg = fetch(s, ARTS[s][0])
            vb = re.search(r'viewBox="([^"]+)"', svg.read_text(encoding="utf-8", errors="replace"))
            assert vb and vb.group(1).split()[2:] == ["2048", "2048"], (s, vb and vb.group(1))
            page = HERE / "_render_art.htm"
            page.write_text(f'<html><body style="margin:0;background:#fff"><img src="{svg.as_uri()}" style="width:{RES}px;height:{RES}px;display:block"></body></html>', encoding="utf-8")
            pg = b.new_page(viewport={"width": RES, "height": RES})
            pg.goto(page.as_uri())
            pg.wait_for_timeout(1200)
            out = HERE / "art" / f"{s.split('-')[0]}_artist.png"
            pg.screenshot(path=str(out))
            pg.close()
            page.unlink()
            print(s, "->", out.name)
        b.close()
