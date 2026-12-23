#!/usr/bin/env python3
"""Chạy TRỌN bộ ảnh cửa hàng bằng MỘT lệnh — và kiểm bản vừa dựng.

    python scripts/aso_listing/run.py --job 2026-08-en --product MA
    python scripts/aso_listing/run.py --job 2026-08-en --check      # chỉ kiểm, không dựng lại
    python scripts/aso_listing/brief.py --new 2026-09-th --product MA --locale th

Năm chặng, chạy tuần tự (chặng sau đọc kết quả chặng trước):
    1. brand    giải bộ nhận diện của sản phẩm            -> brand.json
    2. plan     suy toàn bộ kế hoạch từ khai báo          -> plan.json  (+ vân tay)
    3. build    dựng ảnh + ĐO số dòng chữ thật            -> out/*.png, build.json, measure.json
    4. gate     mười hai tầng kiểm                             -> gate.json (niêm phong) | GATE-FAILED.md
    5. gallery  một trang duyệt gom tất cả                -> review.html

NGƯỜI CHỈ DUYỆT Ở CHẶNG 5. Bốn chặng trước không hỏi gì cả: mọi lựa chọn — gian hàng nào,
kích thước nào, ảnh giao diện nào, bộ nền nào — đều suy ra từ khai báo, nên hai lượt cùng
một sổ nội dung ra đúng cùng một bộ ảnh. Vân tay ở chặng 2 là bằng chứng cho điều đó.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

from common import (ASO_SCRIPTS, ROOT, ContractError, contract, job_dir, read_json,
                    rel_to_root, say, write_json)
import build as build_mod
import gate as gate_mod
import plan as plan_mod
import product  # noqa: E402


def resolve_brand(code: str, jdir: Path) -> Path:
    out = jdir / "brand.json"
    env = dict(os.environ)
    env["PROJECT_CODE"] = code
    env["PYTHONIOENCODING"] = "utf-8"
    res = subprocess.run(
        [sys.executable, str(ASO_SCRIPTS / "resolve_brand_pack.py"), "--out", str(out)],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8",
        errors="replace", env=env)
    if res.returncode != 0 or not out.is_file():
        raise ContractError(
            f"Không giải được bộ nhận diện cho sản phẩm {code} (mã {res.returncode}).\n"
            f"  {(res.stderr or res.stdout or '').strip()[:400]}")
    warn = read_json(out).get("warnings") or []
    if warn:
        say(f"bộ nhận diện có {len(warn)} cảnh báo: {'; '.join(warn[:3])}")
    return out


def gallery(job: str, code: str, jdir: Path) -> Path | None:
    """Trang duyệt — hiện vật DUY NHẤT người cần xem."""
    plan = read_json(jdir / contract()["output"]["plan_name"])
    groups = []
    for store in plan["stores"]:
        for dev in store["devices"]:
            groups.append({"manifest": str(jdir / "scratch" / f"manifest_{store['store']}_{dev['device']}.json"),
                           "out_dir": str(jdir / "out")})
    review_set = {
        # Tên trang, KHÔNG kèm phần giải thích sau dấu gạch: đây là cái hiện trong thư viện
        # artifact và trên tab trình duyệt, phải phân biệt được giữa nhiều lượt. Phần giải
        # thích đi vào subtitle.
        "title": f"Bộ ảnh cửa hàng {job}",
        "subtitle": f"{plan['locale']} · {len(plan['stores'])} gian hàng · "
                    f"{plan['expected_images']} ảnh · nền {plan['background_set']}",
        "lede": "Đây là bản để duyệt. Chọn DUYỆT hoặc nói rõ khung nào cần sửa.",
        "locale": plan["locale"],
        "date": "",
        "requested_by": plan.get("requested_by") or "",
        "variants": [{"label": f"Bản {plan['variant']}",
                      "blurb": f"chế độ {plan['mode']} · vân tay {plan['fingerprint']}",
                      "swatches": [], "groups": groups}],
    }
    set_path = write_json(jdir / "review-set.json", review_set)
    out = jdir / contract()["output"]["gallery_name"]
    env = dict(os.environ)
    env["PROJECT_CODE"] = code
    env["PYTHONIOENCODING"] = "utf-8"
    res = subprocess.run(
        [sys.executable, str(ASO_SCRIPTS / "build_review_gallery.py"),
         "--set", str(set_path), "--brand-json", str(jdir / "brand.json"), "--out", str(out)],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8",
        errors="replace", env=env)
    if res.returncode != 0 or not out.is_file():
        say(f"KHÔNG dựng được trang duyệt (mã {res.returncode}): "
            f"{(res.stderr or res.stdout or '').strip()[:300]}")
        return None
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Chạy trọn bộ ảnh cửa hàng bằng một lệnh")
    ap.add_argument("--job", required=True)
    ap.add_argument("--product")
    ap.add_argument("--check", action="store_true", help="chỉ kiểm bản đã dựng, không dựng lại")
    ap.add_argument("--no-gallery", action="store_true")
    args = ap.parse_args()

    code = args.product or product.focus()
    jdir = job_dir(args.job, code=code, ensure=True)
    say(f"lượt {args.job} · sản phẩm {code} · {rel_to_root(jdir)}")

    if args.check:
        seal = gate_mod.check(args.job, code)
        for f in seal["checks"]:
            print(f"  {'PASS' if f['level'] == 'xanh' else 'FAIL'}  {f['gate']:<6} {f['msg']}")
        return 0 if seal["passed"] else 1

    say("1/5 bộ nhận diện")
    resolve_brand(code, jdir)

    say("2/5 kế hoạch")
    plan = plan_mod.build_plan(args.job, code, jdir / "brand.json")
    write_json(jdir / contract()["output"]["plan_name"], plan)
    plan_mod.refresh_contact_sheet(args.job, code, plan)
    say(f"    vân tay {plan['fingerprint']} · nền {plan['background_set']} · "
        f"{plan['expected_images']} ảnh qua {len(plan['stores'])} gian hàng")
    for d in plan["stores_dropped"]:
        say(f"    (bỏ) {d.get('store') or d.get('platform')}: {d.get('why')}")

    say("3/5 dựng ảnh")
    res = build_mod.build(args.job, code)
    say(f"    {res['image_count']}/{res['expected_images']} ảnh")

    say("4/5 cổng kiểm")
    seal = gate_mod.check(args.job, code)
    for f in seal["checks"]:
        if f["level"] == "đỏ":
            print(f"  FAIL  {f['gate']:<6} {f['msg']}" + (f"\n            {f['detail']}" if f["detail"] else ""))
    reds = sum(1 for f in seal["checks"] if f["level"] == "đỏ")

    link = None
    if not args.no_gallery:
        say("5/5 trang duyệt")
        link = gallery(args.job, code, jdir)

    print()
    if seal["passed"]:
        say(f"ĐẠT — {res['image_count']} ảnh, đã niêm phong (vân tay {plan['fingerprint']}).")
    else:
        say(f"CỔNG ĐỎ — {reds} chỗ chưa đạt, xem {rel_to_root(jdir / contract()['output']['fail_name'])}")
    if link:
        # Bước cuối KHÔNG phải "in đường dẫn ra rồi thôi". Script không gọi được công cụ
        # publish (đó là công cụ phía Claude), nên chỗ duy nhất giữ được bước này là một
        # câu lệnh không thể bỏ sót. Ngày 23/08/2026 bước này bị bỏ hai lượt liền: một
        # cổng chặn nhầm bản tự sinh, và người chạy đi vòng bằng cách đưa đường dẫn file —
        # đúng thứ SKILL.md bước 5.5 cấm ("KHÔNG bắt user mò folder tạm").
        print()
        say("VIỆC CUỐI — BẮT BUỘC, chưa làm là lượt này chưa xong:")
        say(f"  publish file dưới đây qua công cụ Artifact rồi ĐƯA LINK cho người duyệt")
        say(f"  {link}")
        say("  (trang đã tự chứa: không thẻ bọc tài liệu, không host ngoài, ảnh nhúng sẵn)")
    return 0 if seal["passed"] else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ContractError as exc:
        print(f"[aso-listing] DỪNG — {exc}", file=sys.stderr)
        raise SystemExit(2)
