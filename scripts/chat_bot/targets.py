"""Mục tiêu tuần (file 'Kế hoạch Marketing', xlsx trên Drive) và số Social (sheet báo cáo tháng).

Cả hai đọc bằng service account của workspace (config/sa-workspace.json) — không cần thao tác tay. Lỗi đọc KHÔNG làm hỏng báo cáo:
trả về {"error": "..."} để phần render ghi rõ "chưa đọc được", không điền 0.
Nhận diện cột/hàng theo CHỮ (tiêu đề "Tuần N (d-d/m)", nhãn chỉ số), không theo số hàng cố định — Leader MKT sửa bảng thường xuyên.
"""

from __future__ import annotations

import re
import subprocess
import sys
import urllib.parse
import warnings
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SA_PATH = ROOT / "config" / "sa-workspace.json"
CACHE = ROOT / "tmp" / "chat_bot"
WEEK_RE = re.compile(r"Tuần\s*(\d+)\s*\((\d{1,2})\s*[-–]\s*(\d{1,2})\s*/\s*(\d{1,2})\)")


def _tab_name(pattern: str, d: date) -> str:
    return pattern.replace("{MM}", f"{d.month:02d}").replace("{YYYY}", str(d.year))


def _block_of(header: str, a: date, b: date):
    """Header 'Tuần N (d1-d2/m)' → (số ngày của block, nhãn, số ngày TRÙNG với tuần báo cáo), hoặc None nếu trùng < 4 ngày.
    Block của file là khung cố định (1–7, 8–14, 15–21, 22–30); tuần Chủ Nhật–Thứ Bảy khớp trọn các block giữa tháng,
    lệch ở đầu/cuối tháng — nhận block trùng nhiều ngày nhất và ghi số ngày trùng để người đọc biết."""
    m = WEEK_RE.search(header or "")
    if not m:
        return None
    d1, d2, mo = int(m.group(2)), int(m.group(3)), int(m.group(4))
    y = b.year if mo <= b.month else b.year - 1
    try:
        s, e = date(y, mo, d1), date(y, mo, d2)
    except ValueError:
        return None
    ov = (min(e, b) - max(s, a)).days + 1
    return ((e - s).days + 1, header.strip(), ov) if ov >= 4 else None


def _norm(s) -> str:
    return re.sub(r"\s+", " ", str(s or "")).strip().lower()


# ── KPI: xlsx Office trên Drive ──────────────────────────────────
def download_kpi(file_id: str) -> Path:
    out = CACHE / "kpi"
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.xlsx"):
        old.unlink()
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "drive_pull.py"), "--file", file_id,
                        "--out", str(out.relative_to(ROOT)), "--include-mime", "application/"],
                       capture_output=True, text=True, timeout=180)
    files = sorted(out.glob("*.xlsx"))
    if r.returncode != 0 or not files:
        raise RuntimeError(f"không tải được file KPI từ Drive: {(r.stderr or r.stdout).strip()[-200:]}")
    return files[0]


def kpi_targets(cfg: dict, a: date, b: date) -> dict:
    """{'bang1': {nhãn: (mục tiêu, số ngày)}, 'ads': {(kênh, chỉ số): ..}, 'aso': {(store, chỉ số): ..}, 'tab', 'block'} hoặc {'error'}."""
    try:
        import openpyxl  # noqa: PLC0415

        path = download_kpi(cfg["kpi_file_id"])
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            wb = openpyxl.load_workbook(path, data_only=True)
        tab = _tab_name(cfg["kpi_tab"], b)
        if tab not in wb.sheetnames:
            return {"error": f"file KPI chưa có tab '{tab}'"}
        ws = wb[tab]
        grid = [[c.value for c in row] for row in ws.iter_rows(min_row=1, max_row=min(ws.max_row, 140))]
    except Exception as e:  # noqa: BLE001
        return {"error": str(e)[:200]}

    def cell(r, c):
        return grid[r][c] if r < len(grid) and c < len(grid[r]) else None

    res: dict = {"tab": tab, "bang1": {}, "ads": {}, "aso": {}, "block": None}

    # Bảng 1: tiêu đề "Tuần N (..)" nằm ở một hàng trong 5 hàng đầu; cột mục tiêu = đúng cột tiêu đề
    col, best = None, -1
    for r in range(0, 6):
        for c, v in enumerate(grid[r] if r < len(grid) else []):
            blk = _block_of(v, a, b) if isinstance(v, str) else None
            if blk and blk[2] > best:
                col, best = c, blk[2]
                res["block"], res["block_days"], res["overlap"] = blk[1], blk[0], blk[2]
    if col is not None:
        for r in range(3, 40):
            if "weekly review" in _norm(cell(r, 0)):
                break
            label = cell(r, 1) or cell(r, 0)
            v = cell(r, col)
            if label and isinstance(v, (int, float)):
                res["bang1"][_norm(label)] = float(v)

    # Bảng 2.2 (Ads) và 2.3 (ASO): hàng tiêu đề riêng, cột tuần = ô tiêu đề khớp tuần
    def section(start_key: str, stop_key: str | None, sink: dict):
        r0 = next((r for r in range(len(grid)) if _norm(cell(r, 0)).startswith(start_key)), None)
        if r0 is None:
            return
        hdr = next((r for r in range(r0, min(r0 + 4, len(grid))) if any(isinstance(v, str) and WEEK_RE.search(v) for v in grid[r])), None)
        if hdr is None:
            return
        cands = [(_block_of(v, a, b)[2], c) for c, v in enumerate(grid[hdr]) if isinstance(v, str) and _block_of(v, a, b)]
        tcol = max(cands)[1] if cands else None
        cur = ""
        for r in range(hdr + 1, min(hdr + 30, len(grid))):
            head = _norm(cell(r, 0))
            if stop_key and head.startswith(stop_key):
                break
            if head:
                cur = head
            v = cell(r, tcol) if tcol is not None else None
            if cell(r, 1) and isinstance(v, (int, float)):
                sink[(cur, _norm(cell(r, 1)))] = float(v)

    section("2.2", "2.3", res["ads"])
    section("2.3", "bảng 3", res["aso"])
    return res


def pick(table: dict, *needles: str):
    """Tra mục tiêu theo nhãn: nhãn chứa MỌI từ khoá (đã chuẩn hoá thường)."""
    for k, v in table.items():
        key = " ".join(k) if isinstance(k, tuple) else k
        if all(n in key for n in needles):
            return v
    return None


# ── Social: sheet báo cáo tháng ──────────────────────────────────
def social(cfg: dict, a: date, b: date) -> dict:
    """Mọi dòng chỉ số của tab tháng ở khối tuần chứa tuần báo cáo: [(kênh, chỉ số, mục tiêu, thực đạt, hoàn thành)] (chuỗi gốc)."""
    try:
        from google.auth.transport.requests import AuthorizedSession  # noqa: PLC0415
        from google.oauth2 import service_account  # noqa: PLC0415

        creds = service_account.Credentials.from_service_account_file(
            str(SA_PATH), scopes=["https://www.googleapis.com/auth/spreadsheets.readonly"])
        tab = _tab_name(cfg["social_tab"], b)
        rng = urllib.parse.quote(f"'{tab}'!A1:Y60", safe="")
        r = AuthorizedSession(creds).get(
            f"https://sheets.googleapis.com/v4/spreadsheets/{cfg['social_sheet_id']}/values/{rng}",
            params={"valueRenderOption": "FORMATTED_VALUE"}, timeout=60)
        if r.status_code == 400 and "parse range" in r.text:
            return {"error": f"sheet chưa có tab '{tab}'", "tab": tab}
        if r.status_code != 200:
            return {"error": f"HTTP {r.status_code}: {r.text[:160]}"}
        rows = r.json().get("values", [])
    except Exception as e:  # noqa: BLE001
        return {"error": str(e)[:200]}

    def at(row, c):
        return row[c].strip() if c < len(row) and isinstance(row[c], str) else ""

    cands = [(_block_of(x, a, b)[2], i, c) for i, row in enumerate(rows[:6]) for c, x in enumerate(row)
             if isinstance(x, str) and _block_of(x, a, b)]
    if not cands:
        return {"error": f"tab '{tab}' chưa có khối tuần trùng {a:%d/%m}–{b:%d/%m}", "tab": tab}
    ov, hdr, c0 = max(cands)
    label = rows[hdr][c0].strip()
    items, channel = [], ""
    for row in rows[hdr + 2:]:
        if not any(isinstance(x, str) and x.strip() for x in row):
            if items:
                break  # hết bảng chỉ số (hàng trống đầu tiên sau khi đã có dữ liệu)
            continue
        if at(row, 0):
            channel = at(row, 0)
        metric = at(row, 1)
        if metric:
            items.append((channel, metric, at(row, c0), at(row, c0 + 1), at(row, c0 + 2)))
    return {"tab": tab, "block": label, "overlap": ov, "items": items}


def vn_num(s):
    """Chuỗi số kiểu Việt trong sheet ('1.700.000', '1.500,0', '97,1%', '#DIV/0!', '') → (giá trị, là %) hoặc None khi không phải số."""
    s = (s or "").strip()
    if not s or s.startswith("#") or s in ("-", "—"):
        return None
    pct = s.endswith("%")
    s = s.rstrip("%").strip().replace(" ", "")
    try:
        v = float(s.replace(".", "").replace(",", ".")) if "," in s else float(s.replace(".", ""))
    except ValueError:
        return None
    return (v / 100 if pct else v), pct


def social_compare(cfg: dict, windows: dict) -> dict:
    """Số Social của MỌI cửa sổ trong `windows` ({tên: (a, b)}) — mỗi cửa sổ đọc tab tháng + khối tuần của nó (thiếu tab/khối → {'error'})."""
    return {k: social(cfg, a, b) for k, (a, b) in windows.items()}
