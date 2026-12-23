#!/usr/bin/env python3
"""Bộ ca thử cho bộ dựng ảnh cửa hàng — chứng minh nó biết BÁO ĐỎ, không chỉ biết in xanh.

Chạy trên thư mục tạm, KHÔNG đụng dữ liệu thật, KHÔNG cần mạng, KHÔNG cần trình duyệt.
Mỗi ca thử ứng với một lỗi đã xảy ra thật ngày 23/08/2026:

  1. khớp ảnh theo tiền tố thứ tự — bản không hậu tố thắng bản alt
  2. ngôn ngữ có bộ ảnh đặt tên tự do (kiểu 'tra-tu-vung.jpg') → KHÔNG khớp, coi như trống
  3. thiếu ảnh giữa chừng (01,02,04) → chuỗi liên tục dừng ở 02, không nhảy cóc
  4. chọn bộ nền theo nhóm người xem — cùng đầu vào ra cùng kết quả,
     và nhóm ngoài bảng thì DỪNG chứ không lặng lẽ đổi bộ nền
  5. vân tay kế hoạch ổn định giữa hai lần dựng, và ĐỔI khi nội dung đổi

    python scripts/aso_listing/selftest.py
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

from common import ContractError, contract
import plan as plan_mod

CASES: list[tuple[str, bool]] = []


def case(name: str, ok) -> None:
    CASES.append((name, bool(ok)))


def _index_from(tmp: Path, names: list[str]) -> dict:
    """Dựng bảng tra như asset_index() nhưng trên thư mục tạm."""
    import re
    cfg = contract()["asset"]
    pattern = re.compile(cfg["name_pattern"])
    ext_rank = {e: i for i, e in enumerate(cfg["extension_priority"])}
    for n in names:
        (tmp / n).write_bytes(b"x")
    out: dict[int, list[Path]] = {}
    for path in sorted(tmp.iterdir()):
        m = pattern.match(path.name.lower())
        if not m:
            continue
        out.setdefault(int(m.group("order")), []).append(path)
    for order, paths in out.items():
        def rank(p: Path):
            mm = pattern.match(p.name.lower())
            q = mm.group("qualifier") or ""
            return (0 if (cfg["prefer_unqualified"] and not q) else 1, len(q),
                    ext_rank.get(mm.group("ext"), 99), p.name)
        out[order] = sorted(paths, key=rank)
    return out


def run() -> int:
    con = contract()

    # ── 1 · khớp theo tiền tố, ưu tiên bản không hậu tố ──────────────────────
    with tempfile.TemporaryDirectory() as d:
        idx = _index_from(Path(d), [
            "02-word-detail-alt2.png", "02-word-detail.png", "01-dictionary-search.png"])
        case("khớp theo tiền tố thứ tự", sorted(idx) == [1, 2])
        case("bản KHÔNG hậu tố thắng bản alt",
             idx[2][0].name == "02-word-detail.png")

    # ── 2 · bộ ảnh đặt tên tự do → coi như KHÔNG có ─────────────────────────
    with tempfile.TemporaryDirectory() as d:
        idx = _index_from(Path(d), [
            "tra-tu-vung.jpg", "dich-hoi-thoai.jpg", "s1.png", "cong-dong.jpg"])
        case("tên tự do KHÔNG khớp quy ước (chặn bộ ảnh cũ)", idx == {})

    # ── 3 · đứt giữa chừng thì dừng, không nhảy cóc ─────────────────────────
    with tempfile.TemporaryDirectory() as d:
        idx = _index_from(Path(d), [
            "01-a.png", "02-b.png", "04-d.png", "05-e.png"])
        run_len = 0
        for i in range(1, len(con["roles"]) + 1):
            if i in idx:
                run_len = i
            else:
                break
        case("thiếu khung 03 → chuỗi dừng ở 02, không dồn 04 lên 03", run_len == 2)

    # ── 4 · chọn bộ nền theo nhóm người xem, xác định ───────────────────────
    brand = {"background_sets": [
        {"name": "pastel", "frames": []}, {"name": "mono_navy", "frames": []},
        {"name": "mono_blue", "frames": []}]}
    a = plan_mod.pick_background_set(brand, "mature")["name"]
    b = plan_mod.pick_background_set(brand, "mature")["name"]
    case("nhóm 'mature' → mono_blue", a == "mono_blue")
    case("chọn bộ nền lặp lại ra cùng kết quả", a == b)
    case("nhóm 'young' → pastel",
         plan_mod.pick_background_set(brand, "young")["name"] == "pastel")
    # Nhóm ngoài bảng phải DỪNG, KHÔNG được lặng lẽ rơi về 'unspecified': viết hoa một chữ
    # hay thừa một dấu cách mà đổi cả bộ nền thì người điền sổ không có cách nào biết.
    def stops(value) -> bool:
        try:
            plan_mod.pick_background_set(brand, value)
            return False
        except ContractError:
            return True

    case("nhóm ngoài bảng → DỪNG", stops("khong-co-nhom-nay"))
    case("viết hoa vẫn nhận đúng nhóm",
         plan_mod.pick_background_set(brand, "  Young ")["name"] == "pastel")

    # ── 5 · vân tay ổn định, và đổi khi nội dung đổi ────────────────────────
    sample = {"job": "x", "locale": "en", "frames": [{"order": 1, "headline": "A"}]}
    f1 = plan_mod.fingerprint(dict(sample))
    f2 = plan_mod.fingerprint(dict(sample))
    case("vân tay ổn định với cùng đầu vào", f1 == f2)
    changed = json.loads(json.dumps(sample))
    changed["frames"][0]["headline"] = "B"
    case("vân tay ĐỔI khi chữ đổi", plan_mod.fingerprint(changed) != f1)
    reordered = {"frames": sample["frames"], "locale": "en", "job": "x"}
    case("vân tay KHÔNG đổi khi chỉ đảo thứ tự khoá",
         plan_mod.fingerprint(reordered) == f1)

    print("[aso-listing] tự kiểm")
    for name, ok in CASES:
        print(f"  {'PASS' if ok else 'FAIL'}  {name}")
    passed = sum(1 for _, ok in CASES if ok)
    print(f"\n{passed}/{len(CASES)} ca pass")
    return 0 if passed == len(CASES) else 1


if __name__ == "__main__":
    raise SystemExit(run())
