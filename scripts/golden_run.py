#!/usr/bin/env python3
"""Bộ CHỨNG MINH KHÔNG ĐỔI SỐ — chạy các engine số liệu rồi băm kết quả để so trước/sau.

Vì sao có script này (kế hoạch đa sản phẩm, G2-0):
việc gỡ đường dẫn gõ cứng và dời 2.880 file dữ liệu có một lớp rủi ro không crash: script
tìm ở đường cũ, không thấy, trả rỗng — báo cáo thiếu thị trường mà trông vẫn hợp lệ. Lời
hứa "không đổi số" chỉ có nghĩa khi có mốc băm chụp TRƯỚC và so lại SAU từng lô.

Nguyên tắc đọc kết quả: mọi khác biệt phải quy được về một **nhiễu đã đặt tên** (ngày hôm
nay trong output). Khác biệt không giải thích được = DỪNG và lùi lô đó, không debug tiếp
trong trạng thái bẩn.

Chỉ dùng thư viện chuẩn (giữ zero-setup).

CLI:
    python scripts/golden_run.py --save before      # chụp mốc (ghi ra thư mục tạm ngoài git)
    python scripts/golden_run.py --compare before    # so hiện tại với mốc đã chụp
    python scripts/golden_run.py --list              # xem danh sách engine trong bộ
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from product import raw_dir  # noqa: E402
from registry import repo_root  # noqa: E402

# Dòng chứa NGÀY HÔM NAY là nhiễu đã biết — lọc trước khi băm, và ghi rõ lý do ở đây để
# không ai phải đoán vì sao một engine "khác mà vẫn đạt".
NOISE_PATTERNS = [
    re.compile(r"^> \*\*Cập nhật:\*\*"),          # bảng data-registry đóng dấu ngày sinh
    re.compile(r"\*\*Report Date:\*\*"),
    re.compile(r"Sinh lúc \d{2}/\d{2}/\d{4}"),
    re.compile(r"^\s*Ngày chạy:", re.IGNORECASE),
]

ENGINES = [
    {
        "id": "extract_bm_period",
        "why": "Engine phân rã doanh thu — đọc theo tên file có mã dự án; stdout không có dấu thời gian",
        "cmd": ["python", "scripts/extract_bm_period.py", "--all-markets", "--all-platforms", "--period", "2026-Q2"],
    },
    {
        "id": "extract_bm_period_month",
        "why": "Cùng engine, cắt theo tháng — bắt lỗi chọn file theo năm/quý",
        "cmd": ["python", "scripts/extract_bm_period.py", "--all-markets", "--all-platforms", "--period", "2026-05"],
    },
    {
        "id": "anomaly_scan_2025_organic",
        "why": "Đọc theo tên file literal; trả None khi không thấy file → chính lỗi fail-silent cần canh",
        "cmd": ["python", "scripts/anomaly_scan.py", "--year", "2025", "--metric", "User_Organic"],
    },
    {
        "id": "anomaly_scan_2026_ads",
        "why": "Nhánh năm khác + metric khác",
        "cmd": ["python", "scripts/anomaly_scan.py", "--year", "2026", "--metric", "User_Ads"],
    },
    {
        "id": "clean_paid_ads_check",
        "why": "Engine từng có sự cố ghi đè; --check in số dòng + khoảng ngày + chi phí từng kênh, KHÔNG ghi file",
        "cmd": ["python", "scripts/clean_paid_ads.py", "--check"],
    },
    {
        "id": "data_registry",
        "why": "Bảng độ phủ dữ liệu — bắt ngay việc quét sai thư mục (bảng rỗng/thiếu nhánh)",
        "cmd": ["python", "scripts/data_registry_scan.py", "--stdout"],
    },
]

# Engine GHI ra file: chạy rồi băm file sinh ra (không băm stdout).
FILE_ENGINES = [
    {
        "id": "filter_paid_ads_q2",
        "why": "Cổng đọc bắt buộc của mọi skill; 4 nhánh dataset đọc khác nhau",
        "cmd": ["python", "scripts/filter_data.py", "paid_ads", "2026-Q2"],
        "outputs": lambda: sorted((raw_dir() / "_filtered").glob("paid_ads_*")),
    },
    {
        "id": "filter_market_metrics",
        "why": "Nhánh UTF-16/tab — dễ sai âm thầm nhất",
        "cmd": ["python", "scripts/filter_data.py", "market_metrics", "2025-05", "--market", "JP"],
        "outputs": lambda: sorted((raw_dir() / "_filtered").glob("market_metrics_*")),
    },
]


# Chuẩn hoá những chuỗi ĐƯỢC PHÉP đổi vì chính việc di trú (tên file mang mã sản phẩm,
# gốc đường dẫn chuyển sang products/<MÃ>/). Chỉ thay ĐÚNG phần định danh, giữ nguyên mọi
# con số — nếu thay cả dòng thì mất luôn khả năng phát hiện số đổi.
NOISE_SUBS = [
    (re.compile(r"paid_ads_[A-Za-z0-9]{2,4}_(asa|fb|gg|tiktok|all)_cleaned\.csv"),
     r"paid_ads_<mã>_\1_cleaned.csv"),
    (re.compile(r"\bproducts[/\\][A-Za-z0-9]{2,4}[/\\]"), "<gốc-sản-phẩm>/"),
]


def _strip_noise(text: str) -> str:
    keep = [ln for ln in text.splitlines() if not any(rx.search(ln) for rx in NOISE_PATTERNS)]
    out = "\n".join(keep)
    for rx, repl in NOISE_SUBS:
        out = rx.sub(repl, out)
    return out


def _decode(raw) -> str:
    """Giải mã đầu ra của tiến trình con LUÔN theo utf-8.

    Không dùng `text=True`: bộ giải mặc định của Windows là cp1252, gặp tiếng Việt có dấu
    là trả rỗng/hỏng — mốc băm sẽ "khớp" một cách vô nghĩa vì cả hai lần đều rỗng.
    """
    if raw is None:
        return ""
    if isinstance(raw, str):
        return raw
    return raw.decode("utf-8", errors="replace")


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", errors="ignore")).hexdigest()


def _file_sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def snapshot_dir(label: str) -> Path:
    base = Path(os.environ.get("CLAUDE_SCRATCHPAD") or tempfile.gettempdir()) / "golden_run"
    d = base / label
    d.mkdir(parents=True, exist_ok=True)
    return d


def run_engines(verbose: bool = False) -> dict:
    root = repo_root()
    env = dict(os.environ)
    env.setdefault("PYTHONIOENCODING", "utf-8")
    result: dict = {"stdout": {}, "files": {}, "errors": {}, "exit_nonzero": {}}

    for eng in ENGINES:
        proc = subprocess.run(eng["cmd"], cwd=str(root), env=env, capture_output=True, timeout=900)
        out_text = _decode(proc.stdout)
        # Băm CẢ mã thoát: engine đổi từ "chạy được" sang "văng lỗi" (hoặc ngược lại) là một
        # thay đổi hành vi phải bị bắt, không phải chuyện im lặng bỏ qua.
        result["stdout"][eng["id"]] = _sha(f"rc={proc.returncode}\n" + _strip_noise(out_text))
        if proc.returncode != 0:
            result["exit_nonzero"][eng["id"]] = {
                "rc": proc.returncode,
                "stderr_head": _decode(proc.stderr).strip().splitlines()[:1],
            }
        if verbose:
            print(f"[golden] {eng['id']}: {len(out_text.splitlines())} dòng (rc={proc.returncode})")

    for eng in FILE_ENGINES:
        proc = subprocess.run(eng["cmd"], cwd=str(root), env=env, capture_output=True, timeout=900)
        if proc.returncode != 0:
            result["errors"][eng["id"]] = f"exit {proc.returncode}: {_decode(proc.stderr).strip()[:300]}"
            continue
        outs = {}
        for p in eng["outputs"]():
            outs[p.name] = _file_sha(p)
        if not outs:
            result["errors"][eng["id"]] = "engine chạy xong nhưng KHÔNG sinh file nào — nghi đọc sai thư mục"
            continue
        result["files"][eng["id"]] = outs
        if verbose:
            print(f"[golden] {eng['id']}: {len(outs)} file")

    return result


def compare(before: dict, after: dict) -> list:
    diffs: list = []
    for eid in sorted(set(before.get("stdout", {})) | set(after.get("stdout", {}))):
        a, b = before.get("stdout", {}).get(eid), after.get("stdout", {}).get(eid)
        if a != b:
            diffs.append(f"[stdout] {eid}: {'THIẾU ở mốc' if a is None else 'THIẾU ở bản mới' if b is None else 'BĂM KHÁC'}")
    for eid in sorted(set(before.get("files", {})) | set(after.get("files", {}))):
        fa, fb = before.get("files", {}).get(eid, {}), after.get("files", {}).get(eid, {})
        for name in sorted(set(fa) | set(fb)):
            if fa.get(name) != fb.get(name):
                if name not in fa:
                    diffs.append(f"[file] {eid}/{name}: FILE MỚI")
                elif name not in fb:
                    diffs.append(f"[file] {eid}/{name}: MẤT FILE")
                else:
                    diffs.append(f"[file] {eid}/{name}: NỘI DUNG KHÁC")
    for eid, msg in sorted((after.get("errors") or {}).items()):
        if eid not in (before.get("errors") or {}):
            diffs.append(f"[lỗi mới] {eid}: {msg}")
    a_nz, b_nz = set(before.get("exit_nonzero") or {}), set(after.get("exit_nonzero") or {})
    for eid in sorted(b_nz - a_nz):
        diffs.append(f"[mã thoát] {eid}: trước chạy được, nay văng lỗi")
    for eid in sorted(a_nz - b_nz):
        diffs.append(f"[mã thoát] {eid}: trước văng lỗi, nay chạy được (kiểm xem có phải do sửa đúng)")
    return diffs


def main() -> int:
    ap = argparse.ArgumentParser(description="Bộ chứng minh không đổi số cho engine số liệu")
    ap.add_argument("--save", metavar="NHÃN", help="chạy rồi lưu mốc dưới nhãn này")
    ap.add_argument("--compare", metavar="NHÃN", help="chạy rồi so với mốc đã lưu")
    ap.add_argument("--list", action="store_true", help="liệt kê engine trong bộ")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    if args.list:
        for eng in ENGINES + FILE_ENGINES:
            print(f"- {eng['id']}\n    {' '.join(eng['cmd'])}\n    vì sao: {eng['why']}")
        return 0

    if not args.save and not args.compare:
        ap.error("cần --save <nhãn> hoặc --compare <nhãn>")

    res = run_engines(verbose=args.verbose)
    n_ok = len(res["stdout"]) + len(res["files"])
    if res["errors"]:
        print(f"[golden] {len(res['errors'])} engine lỗi:", file=sys.stderr)
        for eid, msg in res["errors"].items():
            print(f"  - {eid}: {msg}", file=sys.stderr)

    if args.save:
        d = snapshot_dir(args.save)
        (d / "manifest.json").write_text(json.dumps(res, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
        print(f"[golden] Đã chụp mốc '{args.save}': {n_ok} engine đạt → {d / 'manifest.json'}")
        return 1 if res["errors"] else 0

    d = snapshot_dir(args.compare)
    mf = d / "manifest.json"
    if not mf.exists():
        print(f"[golden] Chưa có mốc '{args.compare}' ({mf}) — chạy --save trước.", file=sys.stderr)
        return 2
    before = json.loads(mf.read_text(encoding="utf-8"))
    diffs = compare(before, res)
    if diffs:
        print(f"[golden] LỆCH so với mốc '{args.compare}' ({len(diffs)} chỗ):", file=sys.stderr)
        for d_ in diffs:
            print(f"  - {d_}", file=sys.stderr)
        print("[golden] Mọi khác biệt phải quy về một nhiễu đã đặt tên. Không giải thích được "
              "→ LÙI lô vừa sửa, đừng debug trong trạng thái bẩn.", file=sys.stderr)
        return 1
    print(f"[golden] KHỚP mốc '{args.compare}' — {n_ok} engine, không chỗ nào lệch.")
    return 1 if res["errors"] else 0


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:
                pass
    raise SystemExit(main())
