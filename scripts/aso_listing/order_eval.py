#!/usr/bin/env python3
"""Bộ thử THỨ TỰ MÀN HÌNH — sổ có cầm quyền quyết thứ tự không, hay tên file cầm quyền?

VÌ SAO CÓ FILE NÀY. Dây chuyền này khoá cứng cấu trúc để hai lượt chạy ra hai kết quả
giống nhau. Nhưng khoá cứng CẤU TRÚC không được phép biến thành khoá cứng NỘI DUNG: brief
nói "đưa màn hình cuối lên khung đầu, đẩy màn hình đầu xuống cuối, bộ này chỉ 5 khung" thì
dây chuyền phải làm đúng thế. Bộ thử hỏi đúng một câu, trên dữ liệu thật, cho từng ca:

    sổ khai dãy nào → kế hoạch có ra ĐÚNG dãy đó không, hay lặng lẽ ra dãy khác?

Ba loại ca:
  ĐÚNG DÃY   sổ khai dãy X → kế hoạch phải ra đúng dãy X.
  PHẢI DỪNG  sổ khai thứ vô nghĩa (màn không có, lặp màn, ít hơn sàn) → phải DỪNG có lý do,
             KHÔNG được lặng lẽ chữa cháy rồi dựng ra một bộ khác.
  CỔNG ĐỎ    sổ và kế hoạch lệch nhau → cổng phải báo đỏ ĐÚNG CHỖ (gọi thẳng mã cổng thật,
             không chép lại logic — chép lại là đường sinh ra "xanh giả").

Chạy trên cây sản phẩm thật, dùng thư mục lượt tạm `_eval-*` rồi dọn sạch.

    python scripts/aso_listing/order_eval.py --product MA --locale en
    python scripts/aso_listing/order_eval.py --product MA --locale en --keep   # giữ lại để soi
"""
from __future__ import annotations

import argparse
import copy
import json
import shutil
import sys
from pathlib import Path

from common import (ContractError, asset_index, contract, job_dir, read_json, say,
                    screen_catalog, write_json)
import brief as brief_mod
import gate as gate_mod
import plan as plan_mod
import product  # noqa: E402

PREFIX = "_eval-"


# ══════════════════════════════════════════════════════════ khung chạy một ca
class Case:
    def __init__(self, name: str, want, *, locale: str, order=None, tweak=None,
                 note: str = ""):
        self.name, self.want, self.locale = name, want, locale
        self.order, self.tweak, self.note = order, tweak, note


def _seed_brand(jdir: Path, code: str) -> Path:
    """Mượn brand.json của lượt bất kỳ đã có; không có thì dựng lại từ bộ nhận diện."""
    dst = jdir / "brand.json"
    if dst.is_file():
        return dst
    root = job_dir("x", code=code).parent
    for cand in sorted(root.glob("*/brand.json")):
        if not cand.parent.name.startswith(PREFIX):
            shutil.copy(cand, dst)
            return dst
    raise ContractError(
        "Chưa lượt nào có brand.json để mượn — chạy resolve_brand_pack.py một lần trước.")


def run_case(c: Case, code: str) -> dict:
    job = f"{PREFIX}{c.name}"
    jdir = job_dir(job, code=code, ensure=True)
    out = {"name": c.name, "note": c.note, "want": c.want}
    try:
        _seed_brand(jdir, code)
        data = brief_mod.new_brief(job, code, c.locale, "mature", "eval", order=c.order)
        # Chữ giả — bộ thử này soi THỨ TỰ, không soi câu chữ. Cổng chữ có bộ thử riêng.
        for f in data["frames"]:
            f["headline"] = f["headline"] or f"H{f['order']}"
            f["subcaption"] = f["subcaption"] or f"S{f['order']}"
        if c.tweak:
            data = c.tweak(copy.deepcopy(data))
        write_json(jdir / "brief.json", data)
        pl = plan_mod.build_plan(job, code, jdir / "brand.json")
        write_json(jdir / contract()["output"]["plan_name"], pl)
    except ContractError as exc:
        out.update(stopped=str(exc).splitlines()[0].strip(), got=None)
        out["pass"] = (c.want == "DỪNG")
        return out
    except Exception as exc:  # noqa: BLE001
        out.update(crash=f"{type(exc).__name__}: {exc}", got=None, **{"pass": False})
        return out

    got = list(pl["screen_sequence"])
    out.update(got=got, fp=pl["fingerprint"], n=len(got), source=pl["order_source"])
    reds = [f for f in gate_mod.check_plan_only(pl, job, code, contract()["gate"])
            if f["level"] == "đỏ"]
    out["reds"] = [f"{f['gate']} {f['msg']}" for f in reds]
    if isinstance(c.want, list):
        out["pass"] = (got == c.want) and not reds
    elif isinstance(c.want, str) and c.want.startswith("ĐỎ:"):
        out["pass"] = any(f.startswith(c.want[3:].strip()) for f in out["reds"])
    else:
        out["pass"] = False
    return out


# ══════════════════════════════════════════════════════════════════ các ca thử
def build_cases(locale: str, code: str) -> list[Case]:
    cat = screen_catalog(locale, code=code)
    S = cat["screens"]                       # MỌI màn hình có thật, xếp theo số
    # Dãy MẶC ĐỊNH khác dãy đầy đủ: mặc định lấy MỘT màn cho mỗi ô số, theo chuỗi liên tục
    # từ 01. Hai file cùng số 05 thì chỉ một cái vào bộ mặc định — cái kia vẫn gọi được qua
    # --order. Bộ thử phải kỳ vọng đúng thứ đó, không thì chính nó báo sai.
    import re as _re
    _pat = _re.compile(contract()["asset"]["name_pattern"])
    _idx = asset_index(locale, code=code)
    default_seq = []
    for i in range(1, len(contract()["roles"]) + 1):
        if i not in _idx:
            break
        default_seq.append(_pat.match(_idx[i][0].name.lower()).group("screen_id"))
    if len(S) < 5:
        raise ContractError(
            f"Ngôn ngữ '{locale}' chỉ có {len(S)} màn hình theo quy ước — cần ≥5 để thử "
            f"đảo thứ tự. Đang có: {S or '(không có)'}")
    first, last = S[0], S[-1]
    mid = S[len(S) // 2]
    cs: list[Case] = []

    cs.append(Case("mac-dinh", list(default_seq), locale=locale,
                   note="không khai gì → thứ tự tiền tố số trong tên file"))
    cs.append(Case("dao-nguoc", list(reversed(S)), locale=locale, order=list(reversed(S)),
                   note="đảo ngược toàn bộ"))
    cs.append(Case("dua-cuoi-len-dau", [last] + S[:-1], locale=locale,
                   order=[last] + S[:-1],
                   note="màn cuối lên khung 01, các màn khác dồn xuống"))
    cs.append(Case("dua-dau-ve-cuoi", S[1:] + [first], locale=locale,
                   order=S[1:] + [first], note="màn đầu xuống khung cuối"))
    cs.append(Case("hoan-vi-dau-cuoi", [last] + S[1:-1] + [first], locale=locale,
                   order=[last] + S[1:-1] + [first], note="đổi chỗ khung đầu với khung cuối"))
    cs.append(Case("bo-ngan-5", S[:5], locale=locale, order=S[:5],
                   note="bộ 5 khung — brief nói ngắn thì phải ra ngắn"))
    cs.append(Case("bo-ngan-4-dung-san", S[:4], locale=locale, order=S[:4],
                   note="đúng sàn tối thiểu"))
    cs.append(Case("bo-3-duoi-san", "DỪNG", locale=locale, order=S[:3],
                   note="dưới sàn → phải DỪNG, không tự thêm khung cho đủ"))
    cs.append(Case("chon-loc-bo-giua", [first, mid, last] + [s for s in S[1:-1] if s != mid][:1],
                   locale=locale,
                   order=[first, mid, last] + [s for s in S[1:-1] if s != mid][:1],
                   note="chọn lọc màn, bỏ hẳn vài màn khỏi bộ"))
    cs.append(Case("man-khong-co-that", "DỪNG", locale=locale,
                   order=[first, "man-hinh-khong-ton-tai", last, mid],
                   note="gõ sai tên màn → DỪNG kèm danh sách màn có thật"))
    cs.append(Case("lap-man-trong-order", "DỪNG", locale=locale,
                   order=[first, mid, first, last],
                   note="dãy khai lặp màn → DỪNG ngay lúc tạo sổ"))
    cs.append(Case("order-bang-ten-file", [cat["by_screen"][last].name and last] + S[:3],
                   locale=locale,
                   order=[cat["by_screen"][last].name] + S[:3],
                   note="gọi bằng TÊN FILE thay vì tên màn — vẫn nhận"))

    # ── ca sửa tay sổ: những đường người thật hay đi ─────────────────────────
    def pin_dup(d):
        """Ghim màn cuối lên khung 01 mà QUÊN gỡ nó ở khung cũ — cách sinh trùng tự nhiên nhất."""
        d["frames"][0]["app_image"] = cat["by_screen"][last].name
        d["frames"][0]["screen"] = last
        return d

    def pin_ghost(d):
        d["frames"][1]["app_image"] = "99-khong-co-that.png"
        return d

    def pin_forget_screen(d):
        """Đổi ảnh mà quên đổi trường `screen` → chữ thành lời hứa sai, G10 phải bắt."""
        d["frames"][0]["app_image"] = cat["by_screen"][last].name
        return d

    def drop_a_frame(d):
        d["frames"] = d["frames"][:-1]
        for i, f in enumerate(d["frames"], start=1):
            f["order"] = i
        return d

    cs.append(Case("ghim-tay-quen-go-man-cu", "DỪNG", locale=locale, tweak=pin_dup,
                   note="ghim màn X lên khung đầu, để nguyên màn X ở khung cũ → trùng"))
    cs.append(Case("ghim-tay-file-ma", "DỪNG", locale=locale, tweak=pin_ghost,
                   note="ghim tên file không tồn tại → DỪNG"))
    cs.append(Case("ghim-tay-quen-doi-screen", "ĐỎ: G10", locale=locale, tweak=pin_forget_screen,
                   note="đổi ảnh mà quên đổi `screen` → cổng G10 bắt trôi"))
    cs.append(Case("bot-mot-khung-sau-khi-viet", default_seq[:-1], locale=locale,
                   tweak=drop_a_frame,
                   note="bớt khung cuối rồi đánh số lại → bộ ngắn đi một cách trung thực"))
    return cs


# ═══════════════════════════════════════════════════ ca riêng: vân tay & cổng
def determinism_cases(locale: str, code: str, rows: list) -> None:
    """Đảo thứ tự KHÔNG được làm mất tính chạy-đồng-nhất, và PHẢI đổi vân tay."""
    by = {r["name"]: r for r in rows}
    a, b = by.get("mac-dinh"), by.get("dao-nguoc")
    if a and b and a.get("fp") and b.get("fp"):
        rows.append({"name": "van-tay-doi-khi-dao-thu-tu", "want": "khác nhau",
                     "got": [a["fp"], b["fp"]], "pass": a["fp"] != b["fp"],
                     "note": "hai dãy khác nhau phải cho hai vân tay khác nhau"})
    # chạy lại đúng dãy cũ → phải ra đúng vân tay cũ
    if a:
        job = f"{PREFIX}mac-dinh"
        again = plan_mod.build_plan(job, code, job_dir(job, code=code) / "brand.json")
        rows.append({"name": "van-tay-on-dinh-khi-chay-lai", "want": "giống nhau",
                     "got": [a["fp"], again["fingerprint"]],
                     "pass": again["fingerprint"] == a["fp"],
                     "note": "cùng một dãy chạy hai lần phải ra cùng vân tay"})
    # G12: sửa lén kế hoạch cho lệch sổ → cổng phải đỏ
    if a and a.get("n", 0) >= 2:
        job = f"{PREFIX}mac-dinh"
        jdir = job_dir(job, code=code)
        pl = read_json(jdir / contract()["output"]["plan_name"])
        pl = copy.deepcopy(pl)
        pl["frames"][0], pl["frames"][1] = pl["frames"][1], pl["frames"][0]
        pl["frames"][0]["order"], pl["frames"][1]["order"] = 1, 2
        pl["screen_sequence"] = [f["screen"] for f in pl["frames"]]
        reds = [f["gate"] for f in gate_mod.check_plan_only(pl, job, code, contract()["gate"])
                if f["level"] == "đỏ"]
        rows.append({"name": "G12-bat-ke-hoach-lech-so", "want": "ĐỎ: G12", "got": reds,
                     "pass": "G12" in reds,
                     "note": "kế hoạch đi dãy khác sổ → cổng phải đỏ, không im lặng"})


def loop_cases(locale: str, code: str, rows: list) -> None:
    """Vòng lặp DUYỆT — chỗ brief bị vứt lặng lẽ nhiều nhất, vì nó xảy ra ở lượt thứ HAI.

    Người duyệt xem bản 1 rồi nói "đưa màn X lên khung 01". Mọi ca ở trên đều là lượt ĐẦU;
    những ca dưới đây bắt đầu từ một sổ ĐÃ CÓ, đúng như đời thật.
    """
    cat = screen_catalog(locale, code=code)
    S = cat["screens"]
    job = f"{PREFIX}vonglap"
    jdir = job_dir(job, code=code, ensure=True)
    _seed_brand(jdir, code)

    # dựng sổ gốc + chữ giả để có cái mà giữ lại
    base = brief_mod.new_brief(job, code, locale, "mature", "eval", order=S[:5])
    for f in base["frames"]:
        f["headline"], f["subcaption"] = f"H-{f['screen']}", f"S-{f['screen']}"
    write_json(jdir / "brief.json", base)

    # ── 1 · chạy lại --new với dãy MỚI trên lượt đã có → phải DỪNG ───────────
    stopped = ""
    try:
        brief_mod.new_brief(job, code, locale, "mature", "eval", order=list(reversed(S[:5])))
        # new_brief tự nó không biết sổ đã tồn tại — cổng nằm ở main(); gọi thẳng CLI:
        import subprocess
        r = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("brief.py")), "--new", job,
             "--product", code, "--locale", locale, "--order", ",".join(reversed(S[:5]))],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
            cwd=str(Path(__file__).resolve().parents[2]))
        stopped = (r.stderr or r.stdout or "").strip().splitlines()[0] if r.returncode else ""
    except ContractError as exc:
        stopped = str(exc).splitlines()[0]
    rows.append({"name": "new-lai-voi-day-moi-phai-dung", "want": "DỪNG",
                 "got": stopped or None, "stopped": stopped, "pass": bool(stopped),
                 "note": "người duyệt bảo đổi thứ tự → chạy lại --new: phải DỪNG, "
                         "không được báo thành công rồi dựng lại dãy CŨ"})

    # ── 2 · --reorder: dãy đổi, chữ đi THEO MÀN ─────────────────────────────
    want = list(reversed(S[:5]))
    data = brief_mod.reorder(job, code, want)
    got = [f["screen"] for f in data["frames"]]
    kept = all(f["headline"] == f"H-{f['screen']}" for f in data["frames"])
    rows.append({"name": "reorder-giu-chu-theo-man", "want": want, "got": got,
                 "pass": got == want and kept,
                 "note": "sắp lại sổ đã có: dãy đổi, chữ đi theo màn hình chứ không theo vị trí"})

    # ── 3 · nhóm người xem: viết hoa thì CHUẨN HOÁ, ngoài bảng thì DỪNG ─────
    def with_audience(value):
        b = dict(data)
        b["audience"] = value
        write_json(jdir / "brief.json", b)
        try:
            return plan_mod.build_plan(job, code, jdir / "brand.json")["background_set"], ""
        except ContractError as exc:
            return None, str(exc).splitlines()[0]

    bset_hoa, _ = with_audience("  Young ")
    bset_thuong, _ = with_audience("young")
    rows.append({"name": "nhom-viet-hoa-van-dung-bo-nen", "want": "cùng bộ nền",
                 "got": [bset_hoa, bset_thuong], "pass": bset_hoa == bset_thuong is not None,
                 "note": "viết hoa / thừa dấu cách vẫn ra ĐÚNG bộ nền của nhóm đó"})

    _, stop_msg = with_audience("gen-z")
    rows.append({"name": "nhom-ngoai-bang-phai-dung", "want": "DỪNG", "got": stop_msg or None,
                 "stopped": stop_msg, "pass": bool(stop_msg),
                 "note": "nhóm không có trong bảng: trước đây lặng lẽ đổi sang bộ nền nhóm khác"})


def cleanup(code: str) -> int:
    root = job_dir("x", code=code).parent
    n = 0
    for d in sorted(root.glob(f"{PREFIX}*")):
        if d.is_dir():
            shutil.rmtree(d, ignore_errors=True)
            n += 1
    return n


def main() -> int:
    ap = argparse.ArgumentParser(description="Bộ thử thứ tự màn hình theo sổ")
    ap.add_argument("--product")
    ap.add_argument("--locale", default="en")
    ap.add_argument("--keep", action="store_true", help="giữ lại thư mục lượt tạm để soi")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    code = args.product or product.focus()

    cleanup(code)
    rows = [run_case(c, code) for c in build_cases(args.locale, code)]
    determinism_cases(args.locale, code, rows)
    loop_cases(args.locale, code, rows)

    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
    else:
        print("=" * 100)
        for r in rows:
            mark = "PASS" if r.get("pass") else "FAIL"
            print(f"{mark}  {r['name']:<28} {r.get('note','')}")
            if r.get("stopped"):
                print(f"        DỪNG: {r['stopped'][:84]}")
            elif r.get("crash"):
                print(f"        VỠ  : {r['crash'][:84]}")
            elif isinstance(r.get("got"), list) and r.get("fp"):
                print(f"        dãy : {' > '.join(r['got'])}")
                if r.get("reds"):
                    print(f"        đỏ  : {'; '.join(r['reds'])}")
            elif r.get("got") is not None:
                print(f"        được: {r['got']}")
            if not r.get("pass") and isinstance(r.get("want"), list):
                print(f"        muốn: {' > '.join(r['want'])}")
        print("=" * 100)

    if not args.keep:
        cleanup(code)
    else:
        say(f"giữ lại thư mục lượt tạm trong {job_dir('x', code=code).parent}")

    passed = sum(1 for r in rows if r.get("pass"))
    say(f"{passed}/{len(rows)} ca đạt — ngôn ngữ '{args.locale}', sản phẩm {code}")
    return 0 if passed == len(rows) else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ContractError as exc:
        print(f"[aso-listing] DỪNG — {exc}", file=sys.stderr)
        raise SystemExit(2)
