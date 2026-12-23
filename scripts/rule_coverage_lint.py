#!/usr/bin/env python3
"""Kiểm LUẬT ĐÃ RỜI KHỎI CLAUDE.md vẫn còn nhà — chống mất luật trong im lặng.

Vì sao có script này (23/08/2026): CLAUDE.md rút từ ~16.100 xuống ~5.500 token bằng cách
chuyển luật sang ba chỗ giữ được tốt hơn — cổng máy, tài liệu skill nạp-khi-cần, tài liệu
tra cứu. Rủi ro DUY NHẤT của việc rút gọn là một luật biến mất mà không ai biết: không
crash, không cảnh báo, chỉ là một ngày nào đó không ai còn làm theo nữa.

Script này biến rủi ro đó thành phép kiểm chạy được. Mỗi luật khai trong
`config/rule_coverage.json` kèm địa chỉ nhà mới + một chuỗi neo đặc trưng. Nhà mất, hoặc
chuỗi neo bị xoá → báo đỏ ngay.

Chỉ dùng thư viện chuẩn (giữ zero-setup).

CLI:
    python scripts/rule_coverage_lint.py            # kiểm; exit 1 nếu có luật mất nhà
    python scripts/rule_coverage_lint.py --json     # máy đọc
    python scripts/rule_coverage_lint.py --stats    # thống kê theo mức cưỡng chế
    python scripts/rule_coverage_lint.py --selftest # bộ ca thử (không đụng file thật)
"""
from __future__ import annotations

import argparse
import json
import sys
import unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
REGISTRY = REPO / "config" / "rule_coverage.json"

LEVEL_LABEL = {
    "gate": "cổng máy chặn",
    "skill": "tài liệu skill (nạp khi chạy)",
    "rule": "rule tự nạp theo đường dẫn",
    "doc": "tài liệu tra cứu",
}


def norm(text: str) -> str:
    """Chuẩn hoá để so chuỗi neo: NFC + gộp khoảng trắng.

    Cần NFC vì cùng một chữ tiếng Việt có thể được lưu ở hai dạng tổ hợp khác nhau
    (file do máy khác nhau ghi), so thô sẽ trượt mà không ai hiểu vì sao.
    """
    return " ".join(unicodedata.normalize("NFC", text).split())


def load_registry(path: Path = REGISTRY) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def check_one(rule: dict, root: Path) -> dict:
    rid = rule.get("id") or "<thiếu id>"
    home = rule.get("home") or ""
    anchor = rule.get("anchor") or ""
    homes = [home] + [h for h in [rule.get("also")] if h]
    problems = []
    hits = []
    for rel in homes:
        target = root / rel
        if not target.is_file():
            problems.append(f"không thấy file: {rel}")
            continue
        try:
            body = norm(target.read_text(encoding="utf-8", errors="replace"))
        except Exception as exc:  # pragma: no cover — lỗi đọc hiếm
            problems.append(f"đọc lỗi {rel}: {exc}")
            continue
        # anchor "#" = chỉ cần file tồn tại và không rỗng
        if anchor.strip() == "#":
            if not body.strip():
                problems.append(f"{rel} rỗng")
            else:
                hits.append(rel)
            continue
        if norm(anchor) in body:
            hits.append(rel)
        elif rel == home:
            problems.append(f"{rel} không còn chuỗi neo: {anchor!r}")
    return {
        "id": rid,
        "name": rule.get("name") or "",
        "enforcement": rule.get("enforcement") or "?",
        "home": home,
        "ok": not problems,
        "hits": hits,
        "problems": problems,
    }


def run(root: Path = REPO, registry_path: Path = REGISTRY) -> list:
    cfg = load_registry(registry_path)
    return [check_one(r, root) for r in cfg.get("rules") or []]


def check_budget(root: Path = REPO, registry_path: Path = REGISTRY) -> list:
    """Trần kích thước cho file luôn-nạp — thứ giữ cho CLAUDE.md không phình lại.

    Rút gọn một lần thì dễ; giữ cho nó gọn mới khó. Không có trần thì mỗi lần có sự cố
    lại thêm một đoạn vào file luôn-nạp, và sau vài tháng nó về đúng chỗ cũ.
    """
    cfg = load_registry(registry_path)
    out = []
    for item in ((cfg.get("budget") or {}).get("files") or []):
        rel = item.get("path") or ""
        cap = int(item.get("max_chars") or 0)
        target = root / rel
        if not target.is_file() or cap <= 0:
            continue
        size = len(target.read_text(encoding="utf-8", errors="replace"))
        out.append({
            "path": rel,
            "chars": size,
            "max_chars": cap,
            "tokens_uoc": size // 4,
            "ok": size <= cap,
            "pct": round(100 * size / cap, 1),
        })
    out.extend(check_rules_budget(root, cfg))
    return out


def check_rules_budget(root: Path, cfg: dict) -> list:
    """Trần kích thước cho TẦNG RULE tự-nạp — cùng lý do với trần của file luôn-nạp.

    Rule nạp theo ngữ cảnh, nhưng chi phí context thì y hệt: đọc MỘT file khớp glob là kéo
    theo TRỌN rule. Đo 22/09/2026: `.claude/rules/ua-portfolio-report.md` 159.425 ký tự
    (~40.000 token) tự nạp mỗi khi Claude đọc bất kỳ file nào trong `scripts/ua_portfolio/`,
    trong khi trần của CLAUDE.md — file luôn-nạp — chỉ là 20.000. Tầng sinh ra để giữ core
    gọn lại là tầng không ai canh.

    Rule vượt trần phải có tên trong `ratchet` và CHỈ ĐƯỢC CO LẠI.
    """
    spec = (cfg.get("budget") or {}).get("rules") or {}
    cap = int(spec.get("max_chars") or 0)
    if cap <= 0:
        return []
    ratchet = spec.get("ratchet") or {}
    rules_dir = root / ".claude" / "rules"
    if not rules_dir.is_dir():
        return []
    out = []
    for path in sorted(rules_dir.glob("*.md")):
        rel = path.relative_to(root).as_posix()
        size = len(path.read_text(encoding="utf-8", errors="replace"))
        if size <= cap:
            ok, limit = True, cap
        elif rel in ratchet:
            limit = int(ratchet[rel])
            ok = size <= limit          # nợ đã ghi nhận: chỉ được co lại
        else:
            ok, limit = False, cap      # vượt trần mà chưa ghi nhận → đỏ
        out.append({
            "path": rel, "chars": size, "max_chars": limit,
            "tokens_uoc": size // 4, "ok": ok,
            "pct": round(100 * size / limit, 1) if limit else 0,
        })
    return out


def _selftest() -> int:
    """Chứng minh script biết BÁO ĐỎ, không chỉ biết in xanh."""
    import tempfile

    tmp = Path(tempfile.mkdtemp(prefix="rule-coverage-"))
    (tmp / "co-luat.md").write_text("# Tài liệu\n\nCổng 8 — Kỷ luật abc\n", encoding="utf-8")
    (tmp / "mat-luat.md").write_text("# Tài liệu\n\nnội dung khác\n", encoding="utf-8")
    reg = tmp / "reg.json"
    reg.write_text(
        json.dumps(
            {
                "rules": [
                    {"id": "OK-1", "name": "còn neo", "enforcement": "skill",
                     "home": "co-luat.md", "anchor": "Cổng 8 — Kỷ luật"},
                    {"id": "FAIL-1", "name": "mất neo", "enforcement": "skill",
                     "home": "mat-luat.md", "anchor": "Cổng 8 — Kỷ luật"},
                    {"id": "FAIL-2", "name": "mất file", "enforcement": "doc",
                     "home": "khong-ton-tai.md", "anchor": "#"},
                    {"id": "OK-2", "name": "chỉ cần file tồn tại", "enforcement": "doc",
                     "home": "co-luat.md", "anchor": "#"},
                ]
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    rows = run(tmp, reg)
    by = {r["id"]: r["ok"] for r in rows}
    cases = [
        ("neo còn → xanh", by.get("OK-1") is True),
        ("neo mất → ĐỎ", by.get("FAIL-1") is False),
        ("file mất → ĐỎ", by.get("FAIL-2") is False),
        ("anchor '#' chỉ cần file có nội dung → xanh", by.get("OK-2") is True),
    ]
    print("[rule-coverage] tự kiểm")
    for label, ok in cases:
        print(f"  {'PASS' if ok else 'FAIL'}  {label}")
    passed = sum(1 for _, ok in cases if ok)
    print(f"\n{passed}/{len(cases)} ca pass")
    return 0 if passed == len(cases) else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Kiểm luật đã rời CLAUDE.md vẫn còn nhà")
    ap.add_argument("--json", action="store_true", help="xuất JSON máy đọc")
    ap.add_argument("--stats", action="store_true", help="thống kê theo mức cưỡng chế")
    ap.add_argument("--selftest", action="store_true", help="bộ ca thử, không đụng file thật")
    args = ap.parse_args()

    if args.selftest:
        return _selftest()

    rows = run()
    bad = [r for r in rows if not r["ok"]]
    budget = check_budget()
    over = [b for b in budget if not b["ok"]]

    if args.json:
        print(json.dumps({"total": len(rows), "failed": len(bad), "rules": rows,
                          "budget": budget, "budget_over": len(over)},
                         ensure_ascii=False, indent=2))
        return 1 if (bad or over) else 0

    if args.stats:
        counts = {}
        for r in rows:
            counts[r["enforcement"]] = counts.get(r["enforcement"], 0) + 1
        print("[rule-coverage] luật đã rời CLAUDE.md, theo mức cưỡng chế")
        for level in ("gate", "skill", "rule", "doc"):
            if level in counts:
                print(f"  {counts[level]:>3}  {LEVEL_LABEL.get(level, level)}")
        print(f"  {len(rows):>3}  TỔNG")
        return 0

    if over:
        print("[rule-coverage] ĐỎ — file luôn-nạp vượt trần:", file=sys.stderr)
        for b in over:
            print(f"  - {b['path']}: {b['chars']:,} ký tự (~{b['tokens_uoc']:,} token) "
                  f"> trần {b['max_chars']:,} — {b['pct']}%", file=sys.stderr)
        print("  Muốn thêm luật vào file luôn-nạp thì phải bỏ một luật khác ra, hoặc",
              file=sys.stderr)
        print("  chứng minh nó không sống được ở cổng máy / tài liệu skill / rule tự nạp.",
              file=sys.stderr)

    if bad:
        print(f"[rule-coverage] ĐỎ — {len(bad)}/{len(rows)} luật mất nhà:", file=sys.stderr)
        for r in bad:
            print(f"  - {r['id']} ({r['name']})", file=sys.stderr)
            for p in r["problems"]:
                print(f"      {p}", file=sys.stderr)
        print("\n  Luật rút khỏi CLAUDE.md mà không còn nhà = mất luật trong im lặng.",
              file=sys.stderr)
        print("  Sửa: trả nội dung về file đích, hoặc cập nhật config/rule_coverage.json.",
              file=sys.stderr)
        return 1

    if over:
        return 1

    print(f"[rule-coverage] OK — {len(rows)}/{len(rows)} luật rời CLAUDE.md đều còn nhà.")
    for b in budget:
        print(f"           {b['path']}: {b['chars']:,} ký tự (~{b['tokens_uoc']:,} token) "
              f"— {b['pct']}% trần")
    return 0


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:
                pass
    raise SystemExit(main())
