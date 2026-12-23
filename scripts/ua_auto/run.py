#!/usr/bin/env python3
"""Điều phối báo cáo UA tự động — MỘT lệnh: khung → (pull) → build lát → render Artifact 2 tầng.

Luồng:
  1. Tính KHUNG (scripts/ua_auto/window.py): CN→ngày-đủ-số · liền kỳ cùng-thứ-tuần-trước · YoY.
  2. (tuỳ chọn --pull) Kéo data mới cho các sản phẩm (scripts/refresh_data.py).
  3. Build ba file lát bằng ĐÚNG builder của scripts/ua_weekly (KHÔNG tính lại cách đo), truyền
     khung dạng `aln:CN:ngày-đủ-số` → cur/pop/yoy khớp luật Leader.
  4. Render Artifact 2 tầng (scripts/ua_auto/render_artifact.py). Phân tích/nhận định do lớp skill
     (Claude) điền qua --analysis; script này để trống nếu không có.

Script này KHÔNG tự publish Artifact (đó là việc của công cụ Artifact phía Claude) và KHÔNG tự
viết phân tích (đó là bước AI của skill ua-weekly-auto). Nó dừng ở chỗ ra file HTML + in đường dẫn.

CLI:
  python scripts/ua_auto/run.py --mode weekly --focus MA                 # build lát + render (không pull)
  python scripts/ua_auto/run.py --mode weekly --focus MA --pull          # kéo data trước
  python scripts/ua_auto/run.py --mode weekly --focus MA --today 2026-09-18
  python scripts/ua_auto/run.py --mode weekly --reuse 2026-08-23_2026-08-29  # render lại từ lát có sẵn
  python scripts/ua_auto/run.py --mode monthly-aso --focus MA
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "ua_auto"))

import window as W  # noqa: E402
import render_artifact as R  # noqa: E402
from registry import project_codes  # noqa: E402

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

PY = sys.executable
# Thứ tự BẮT BUỘC: build_ov đọc kết quả build_aso + build_paid (ghép hai nửa).
BUILD_STAGES = ["build_aso", "build_paid", "build_ov"]


def _active() -> list[str]:
    return [c for c in project_codes() if W._is_active(c)]


def _report_dir(label: str) -> Path:
    d = ROOT / "Portfolio" / "Reports" / "UA" / "weekly" / label
    d.mkdir(parents=True, exist_ok=True)
    return d


def pull(codes: list[str], mode: str, end: date) -> None:
    groups = "aso_ios,aso_android" if mode == "monthly-aso" else "paid_ads,aso_ios,aso_android,fx"
    for code in codes:
        print(f"  ↓ kéo data {code} ({groups}) …")
        subprocess.run(
            [PY, str(ROOT / "scripts" / "refresh_data.py"), "--product", code,
             "--include", groups, "--end", end.isoformat()],
            cwd=str(ROOT),
        )  # một sản phẩm fail không dừng cả mẻ


def _fx_avg(a: date, b: date) -> float | None:
    """Tỷ giá USD/VND bình quân trong [a,b] từ cache Raw Data/FX/usdvnd_daily.csv (không gọi mạng)."""
    import csv
    from product import raw_dir  # FX là dữ liệu toàn cầu — bộ giải phạm vi trả về gốc repo
    f = raw_dir("FX") / "usdvnd_daily.csv"
    if not f.exists():
        return None
    vals = []
    with f.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            try:
                d = date.fromisoformat(row["date"])
            except (ValueError, KeyError):
                continue
            if a <= d <= b:
                try:
                    vals.append(float(row["rate"]))
                except (ValueError, KeyError):
                    pass
    return round(sum(vals) / len(vals), 4) if vals else None


def ensure_notes(win: W.Window, out_dir: Path, today: date) -> None:
    """Tự điền week-notes.json phần SUY-RA-ĐƯỢC (build stages đòi sổ này hợp lệ). Phần narrative +
    thao tác có bản ghi để trống cho AI/người bổ sau — KHÔNG bịa."""
    import json
    nf = out_dir / "week-notes.json"
    note = {}
    if nf.exists():
        try:
            note = json.loads(nf.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            note = {}
    through = win.cur[1].isoformat()
    note.setdefault("_doc", "Tự sinh bởi ua_auto — trường suy-ra-được điền tự động; narrative để AI bổ.")
    note["week"] = out_dir.name
    note["report_date"] = today.isoformat()
    note["requested_by"] = note.get("requested_by") or "Auto UA weekly (scheduled)"
    src = f"Bản pull tự động; số đến {through} (khung cắt tại ngày đủ số)."
    note["sources"] = {"aso": [src], "paid": [src], "overview": [src]}
    note["seasonal"] = {"label": "", "date": "", "prev_year_date": "", "note": "",
                        "none_reason": note.get("seasonal", {}).get("none_reason")
                        or "Kỳ tự động — không khai mốc mùa vụ; nếu có sự kiện, người bổ sau."}
    note["fx_usd_vnd"] = {
        "cur": _fx_avg(*win.cur), "pop": _fx_avg(*win.pop), "yoy": _fx_avg(*win.yoy), "weeks": {}}
    for k in ("slice_states", "excluded_campaigns", "aso_ops", "aso_obs", "paid_ops", "paid_obs", "data_gaps"):
        note.setdefault(k, [] if k not in ("slice_states",) else {})
    nf.write_text(json.dumps(note, ensure_ascii=False, indent=1), encoding="utf-8")


def build_slices(win: W.Window, focus: str, out_dir: Path) -> None:
    """Chạy ba chặng build của ua_weekly với khung ALIGNED. PROJECT_CODE = focus (builder vẫn
    đọc mọi sản phẩm; focus chỉ là sản phẩm trọng tâm cho phần narrative của bộ tuần)."""
    spec = f"aln:{win.cur[0].isoformat()}:{win.cur[1].isoformat()}"
    # Builder ua_weekly import `product`/`registry` (nằm ở scripts/) — subprocess phải có scripts/
    # trên PYTHONPATH, giống cách ua_weekly/run.py chạy chúng cùng tiến trình.
    pp = os.pathsep.join([str(ROOT / "scripts"), str(ROOT / "scripts" / "ua_weekly"),
                          os.environ.get("PYTHONPATH", "")]).rstrip(os.pathsep)
    env = {**os.environ, "PROJECT_CODE": focus, "PYTHONPATH": pp}
    for stage in BUILD_STAGES:
        print(f"  · {stage} (khung {spec}) …")
        rc = subprocess.run(
            [PY, str(ROOT / "scripts" / "ua_weekly" / f"{stage}.py"),
             "--week", spec, "--out", str(out_dir)],
            cwd=str(ROOT), env=env,
        ).returncode
        if rc:
            print(f"  ⚠️ {stage} trả mã {rc} — xem log trên; tiếp tục các chặng sau.")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Báo cáo UA tự động — build lát + render Artifact")
    ap.add_argument("--mode", choices=["weekly", "monthly-aso"], default="weekly")
    ap.add_argument(
        "--focus", default=None,
        help="mã sản phẩm TRỌNG TÂM của phần nhận định (phạm vi dữ liệu luôn là cả danh "
             "mục). Bỏ trống = sản phẩm active đầu tiên, và script in rõ đã chọn ai.")
    ap.add_argument("--today", default=None, help="YYYY-MM-DD (ghi đè hôm nay, để kiểm)")
    ap.add_argument("--pull", action="store_true", help="kéo data mới trước khi build")
    ap.add_argument("--reuse", default=None, help="bỏ build, render lại từ thư mục lát có sẵn (nhãn kỳ)")
    ap.add_argument("--window", default=None,
                    help="ép khung cur CN:ngày-đủ-số (YYYY-MM-DD:YYYY-MM-DD), bỏ qua bước dò độ phủ")
    ap.add_argument("--analysis", default=None, help="đường dẫn JSON nhận định/action do AI điền")
    a = ap.parse_args(argv)

    today = date.fromisoformat(a.today) if a.today else date.today()
    codes = _active()
    if not codes:
        print("✗ Không có sản phẩm active nào trong config/projects.json — dừng.", file=sys.stderr)
        return 1
    if a.focus:
        focus = a.focus.strip().upper()
    else:
        # `strict_product_scope` cấm TỰ CHỌN một sản phẩm trong im lặng. Ở đây phạm vi
        # DỮ LIỆU vẫn là cả danh mục (builder đọc mọi sản phẩm) nên không phải lỗi phạm
        # vi, nhưng trọng tâm phần NHẬN ĐỊNH thì đang được chọn hộ — người đọc báo cáo
        # phải biết nó nói về ai. Nói thẳng ra thay vì chọn lặng lẽ.
        focus = codes[0]
        print(
            "! Không có --focus: lấy sản phẩm active đầu tiên làm TRỌNG TÂM NHẬN ĐỊNH = "
            + focus
            + " (danh mục active: " + ", ".join(codes) + "). Muốn khác thì truyền --focus <MÃ>.",
            file=sys.stderr,
        )

    if a.reuse:
        out_dir = _report_dir(a.reuse)
        label = a.reuse
        win_meta = {"label": label}
    else:
        if a.window:
            ce = a.window.split(":")[-1]
            win = W.Window.from_cur_end(date.fromisoformat(ce))
            binding = None
        else:
            win, meta = W.resolve(a.mode, codes, today)
            if win is None:
                print("✗ Không sản phẩm nào đủ số — dừng.", file=sys.stderr)
                return 1
            binding = meta["binding"]
        label = win.label()
        out_dir = _report_dir(label)
        win_meta = {"label": label, "cur": [win.cur[0].isoformat(), win.cur[1].isoformat()],
                    "pop": [win.pop[0].isoformat(), win.pop[1].isoformat()],
                    "yoy": [win.yoy[0].isoformat(), win.yoy[1].isoformat()],
                    "binding": binding.isoformat() if binding else None}
        print(f"KHUNG {label}: cur {win.cur[0]}→{win.cur[1]} · pop {win.pop[0]}→{win.pop[1]} · yoy {win.yoy[0]}→{win.yoy[1]}")
        if a.pull:
            print("Kéo data …")
            pull(codes, a.mode, win.cur[1])
        print("Tự điền week-notes (trường suy-ra-được) …")
        ensure_notes(win, out_dir, today)
        print("Build lát (dùng builder ua_weekly, khung aligned) …")
        build_slices(win, focus, out_dir)

    analysis = None
    if a.analysis:
        import json
        analysis = json.loads(Path(a.analysis).read_text(encoding="utf-8"))

    out_html = out_dir / "ua-auto-report.html"
    R.render(out_dir, out_html, window_meta=win_meta, analysis=analysis)
    print(f"\n✓ Artifact: {out_html}")
    print("  (Publish lên claude.ai + điền phân tích: do skill ua-weekly-auto thực hiện.)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
