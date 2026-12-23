#!/usr/bin/env python3
"""Dựng ảnh từ kế hoạch — cơ học, không có chỗ nào cần phán đoán.

Mỗi (gian hàng × thiết bị) thành một manifest, đưa qua `render_batch.py` (bộ dựng theo lô
đã có sẵn: dựng HTML → render PNG → xoá kênh trong suốt cho Google Play → kiểm chuẩn cửa
hàng). Ở đây KHÔNG có bước nào chọn ảnh, chọn nền hay chọn chữ — mọi thứ đó đã chốt xong
ở `plan.py`. Nhờ vậy chạy lại cùng một kế hoạch thì ra cùng một bộ ảnh.

    python scripts/aso_listing/build.py --job 2026-08-en --product MA
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

from common import (ASO_SCRIPTS, ROOT, SKILL_TEMPLATES, ContractError, contract, job_dir,
                    read_json, rel_to_root, say, write_json)
import plan as plan_mod
import product  # noqa: E402


def run_batch(manifest_path: Path, brand_json: Path, out_dir: Path, scratch: Path,
              code: str) -> dict:
    cmd = [
        sys.executable, str(ASO_SCRIPTS / "render_batch.py"),
        "--manifest", str(manifest_path),
        "--brand-json", str(brand_json),
        "--template-dir", str(SKILL_TEMPLATES),
        "--out-dir", str(out_dir),
        "--scratch", str(scratch),
        "--validate",
    ]
    env = dict(os.environ)
    env["PROJECT_CODE"] = code
    env["PYTHONIOENCODING"] = "utf-8"
    res = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True,
                         encoding="utf-8", errors="replace", env=env)
    payload = None
    if res.stdout:
        try:
            payload = json.loads(res.stdout)
        except json.JSONDecodeError:
            for line in reversed(res.stdout.splitlines()):
                line = line.strip()
                if line.startswith("{"):
                    try:
                        payload = json.loads(line)
                        break
                    except json.JSONDecodeError:
                        continue
    return {
        "cmd": " ".join(rel_to_root(Path(c)) if os.path.sep in str(c) else str(c) for c in cmd),
        "exit": res.returncode,
        "report": payload,
        "stderr": (res.stderr or "").strip()[:1200],
    }


def build(job: str, code: str) -> dict:
    con = contract()
    jdir = job_dir(job, code=code, ensure=True)
    plan_path = jdir / con["output"]["plan_name"]
    if not plan_path.is_file():
        raise ContractError(f"Chưa có kế hoạch: {plan_path} — chạy plan.py trước.")
    plan = read_json(plan_path)

    brand_json = jdir / "brand.json"
    out_dir = jdir / "out"
    scratch = jdir / "scratch"
    out_dir.mkdir(parents=True, exist_ok=True)
    scratch.mkdir(parents=True, exist_ok=True)

    # DỌN ảnh lượt trước. Không dọn thì `out/` là kho tích tụ: rút bớt khung trong cùng một
    # lượt để lại ảnh mồ côi (cổng G1 đếm thừa, đỏ vĩnh viễn với lý do sai), và tệ hơn —
    # lượt dựng HỎNG hoàn toàn vẫn còn nguyên ảnh cũ trên đĩa nên cổng đếm đủ và niêm phong
    # một bộ mà lượt này chưa hề dựng được.
    stale = sorted(out_dir.glob("*.png"))
    for f in stale:
        f.unlink()
    if stale:
        say(f"dọn {len(stale)} ảnh của lượt dựng trước")

    runs = []
    for manifest in plan_mod.manifests_from(plan):
        tag = f"{manifest['store']}_{manifest['device']}"
        mpath = write_json(scratch / f"manifest_{tag}.json", manifest)
        say(f"dựng {tag} — {len(manifest['frames'])} khung")
        runs.append({
            "store": manifest["store"], "device": manifest["device"],
            "manifest": rel_to_root(mpath),
            **run_batch(mpath, brand_json, out_dir, scratch, code),
        })

    # Đo số dòng chữ THẬT ngay sau khi dựng, lúc file HTML còn nguyên trong scratch.
    # Đây là con số người xem nhìn thấy; bộ ước lượng của engine không thay được nó.
    try:
        import measure as measure_mod
        lines = measure_mod.measure(job, code)
    except Exception as exc:  # đo hỏng không được làm chết lượt dựng — cổng sẽ đọc trạng thái
        lines = {"measured": False, "why": f"{type(exc).__name__}: {exc}", "frames": []}
    write_json(jdir / "measure.json", lines)

    images = sorted(p.name for p in out_dir.glob("*.png"))
    result = {
        "job": job, "product": code,
        "plan_fingerprint": plan.get("fingerprint"),
        "out_dir": rel_to_root(out_dir),
        "images": images,
        "image_count": len(images),
        "expected_images": plan.get("expected_images"),
        "runs": runs,
        "caption_lines_measured": bool(lines.get("measured")),
    }
    write_json(jdir / con["output"]["build_name"], result)
    return result


def main() -> int:
    ap = argparse.ArgumentParser(description="Dựng ảnh từ kế hoạch đã chốt")
    ap.add_argument("--job", required=True)
    ap.add_argument("--product")
    args = ap.parse_args()
    code = args.product or product.focus()
    res = build(args.job, code)
    say(f"Xong: {res['image_count']}/{res['expected_images']} ảnh trong {res['out_dir']}")
    bad = [r for r in res["runs"] if r["exit"] != 0]
    for r in bad:
        say(f"  LỖI {r['store']}/{r['device']} (mã {r['exit']}): {r['stderr'][:200]}")
    return 1 if bad or res["image_count"] != res["expected_images"] else 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ContractError as exc:
        print(f"[aso-listing] DỪNG — {exc}", file=sys.stderr)
        raise SystemExit(2)
