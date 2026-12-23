#!/usr/bin/env python3
"""Census token product-specific trên tầng generic của repo — cái CÂN cho việc agnostic-hoá.

Vì sao có script này (docs/plan-product-agnostic-migration.md, P0-2):
audit đưa ra con số "662 file / 280 dính / 2.094 lượt" nhưng không ai tái lập được.
Không có cân thì không biết đang tiến hay lùi, và mốc chỉ-giảm (ratchet) không có gì để so.

Nguyên tắc: script này KHÔNG hardcode tên sản phẩm nào. Mọi token + định nghĩa tầng
đọc từ config/agnostic_tokens.json. Đổi sản phẩm = sửa mỗi file config đó.

Chỉ dùng thư viện chuẩn Python (giữ zero-setup — không thêm dependency).

CLI:
    python scripts/agnostic_census.py                      # bảng theo tầng
    python scripts/agnostic_census.py --by-class           # thêm bảng theo loại token
    python scripts/agnostic_census.py --json               # máy đọc
    python scripts/agnostic_census.py --files              # liệt kê file dính (nhiều nhất trước)
    python scripts/agnostic_census.py --update-baseline    # chốt mốc hiện tại
    python scripts/agnostic_census.py --baseline           # so với mốc; exit 1 nếu TĂNG ở bất kỳ tầng nào
    python scripts/agnostic_census.py --fail-over N        # exit 1 nếu tổng lượt > N

Exit code: 0 = đạt; 1 = vượt ngưỡng / tăng so với baseline; 2 = lỗi cấu hình.
"""
from __future__ import annotations

import argparse

import json
import os
import re
import sys
from pathlib import Path

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:
            pass

CONFIG_REL = "config/agnostic_tokens.json"
BASELINE_REL = "config/agnostic_baseline.json"


def repo_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parent.parent


def load_config(root: Path) -> dict:
    """Đọc khai báo token, ĐÃ bơm pattern sinh từ registry dự án.

    Bộ sinh sống ở scripts/lib/agnostic_tokens.py để cân (census) và cổng ghi (guard)
    dùng CÙNG một nguồn — hai bộ đếm lệch nhau thì mốc chỉ-giảm mất nghĩa.
    """
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        from lib.agnostic_tokens import load_tokens_config
        cfg = load_tokens_config(root)
    except Exception as exc:  # pragma: no cover - cấu hình hỏng
        print(f"[census] Không đọc được {CONFIG_REL}: {exc}", file=sys.stderr)
        raise SystemExit(2)
    for w in ((cfg.get("_derived") or {}).get("warnings") or []):
        print(f"[census] LƯU Ý: {w}", file=sys.stderr)
    return cfg


_LIT_ESCAPED_AS_CHAR = set(". \\ / - # \" ' , : ; _ = @ ! % & ~ `".split(" ")) | {" "}
_LIT_FORBIDDEN = set("|[]?*+{}()")


def _required_literal(src: str):
    """Rút một CHUỖI CHỮ bắt buộc phải có, để lọc nhanh trước khi chạy regex.

    Trả `(literal_thường, có_bỏ_qua_hoa_thường)` hoặc `None` khi không chắc chắn — không
    chắc thì trả None để vẫn quét đầy đủ. Đây thuần tuý là bộ lọc: file không chứa chuỗi
    này thì regex chắc chắn không khớp, nên **con số đếm không đổi**. Điều đó bắt buộc, vì
    mốc chỉ-giảm so theo giá trị tuyệt đối.

    Bỏ cuộc (trả None) khi pattern có lựa chọn `|`, lớp ký tự `[...]`, lượng từ `? * + {}`
    hay nhóm `( )` — những thứ khiến "chuỗi chữ nhìn thấy" không còn là bắt buộc.
    """
    ci = False
    s = src
    while s.startswith("(?"):
        end = s.find(")")
        if end == -1:
            return None
        flags = s[2:end]
        if not flags or any(ch not in "aiLmsux" for ch in flags):
            return None  # không phải cụm cờ thuần → có nhóm thật, bỏ cuộc
        ci = ci or ("i" in flags)
        s = s[end + 1:]
    if any(ch in _LIT_FORBIDDEN for ch in s):
        return None

    best, cur, i = "", "", 0
    while i < len(s):
        ch = s[i]
        if ch == "\\":
            nxt = s[i + 1] if i + 1 < len(s) else ""
            if nxt in _LIT_ESCAPED_AS_CHAR:
                cur += nxt
            else:
                if len(cur) > len(best):
                    best = cur
                cur = ""
            i += 2
            continue
        if ch in ".^$":
            if len(cur) > len(best):
                best = cur
            cur = ""
            i += 1
            continue
        cur += ch
        i += 1
    if len(cur) > len(best):
        best = cur
    if len(best) < 3:
        return None
    return (best.lower() if ci else best, ci)


def compile_classes(cfg: dict) -> dict:
    out = {}
    for name, spec in (cfg.get("token_classes") or {}).items():
        pats = []
        for p in spec.get("patterns", []):
            try:
                pats.append(re.compile(p))
            except re.error as exc:
                print(f"[census] Regex hỏng ở token_classes.{name}: {p} ({exc})", file=sys.stderr)
                raise SystemExit(2)
        out[name] = {"label": spec.get("label", name), "severity": spec.get("severity", "medium"),
                     "re": pats, "lit": [_required_literal(p.pattern) for p in pats]}
    return out


_GLOB_CACHE: dict = {}


def glob_re(pat: str):
    """Dịch glob (hỗ trợ ** xuyên nhiều cấp) sang regex. Cache vì gọi rất nhiều lần."""
    rx = _GLOB_CACHE.get(pat)
    if rx is not None:
        return rx
    i, n, out = 0, len(pat), ["^"]
    while i < n:
        c = pat[i]
        if pat.startswith("**/", i):
            out.append("(?:.*/)?")
            i += 3
        elif pat.startswith("**", i):
            out.append(".*")
            i += 2
        elif c == "*":
            out.append("[^/]*")
            i += 1
        elif c == "?":
            out.append("[^/]")
            i += 1
        else:
            out.append(re.escape(c))
            i += 1
    out.append("$")
    rx = re.compile("".join(out))
    _GLOB_CACHE[pat] = rx
    return rx


def is_excluded(rel: str, excludes: list) -> bool:
    return any(glob_re(g).match(rel) for g in excludes)


# thư mục cắt ngay khi duyệt — không đi vào (nguồn chính của việc chậm)
PRUNE_DIRS = {".git", "__pycache__", "node_modules", "dist", "worktrees", "_scratch", "drafts"}


def walk_repo(root: Path, excludes: list) -> list:
    """Duyệt repo MỘT lần, cắt sớm thư mục rác. Trả danh sách đường dẫn tương đối."""
    bases = [".claude/skills", ".claude/agents", ".claude/workflows", ".claude/rules",
             ".agents", "scripts", "tools", "config"]
    files = []
    for base in bases:
        bpath = root / base
        if not bpath.exists():
            continue
        for dirpath, dirnames, filenames in os.walk(bpath):
            rel_dir = Path(dirpath).relative_to(root).as_posix()
            dirnames[:] = [
                d for d in dirnames
                if d not in PRUNE_DIRS and not is_excluded(f"{rel_dir}/{d}", excludes)
            ]
            for fn in filenames:
                rel = f"{rel_dir}/{fn}"
                if not is_excluded(rel, excludes):
                    files.append(rel)
    for fn in ("CLAUDE.md", "AGENTS.md", "setup.py", "build.py"):
        if (root / fn).exists() and not is_excluded(fn, excludes):
            files.append(fn)
    return _drop_gitignored(root, files)


def _drop_gitignored(root: Path, files: list) -> list:
    """Bỏ file bị .gitignore chặn (chìa khoá local, cache) — chúng không bao giờ lên repo
    nên không phải nợ product-agnostic của tầng generic; đếm vào thì mốc lệch theo từng máy.
    Không gọi được git → giữ nguyên danh sách (đếm dư còn hơn đếm thiếu)."""
    if not files:
        return files
    try:
        import subprocess
        # -z + bytes: chế độ text trên Windows đổi \n thành \r\n → git đọc sai đường dẫn
        r = subprocess.run(["git", "-C", str(root), "check-ignore", "-z", "--stdin"],
                           input="\0".join(files).encode("utf-8"), capture_output=True,
                           timeout=60)
        if r.returncode not in (0, 1):
            return files
        ignored = {p for p in r.stdout.decode("utf-8", "replace").split("\0") if p}
    except Exception:
        return files
    return [f for f in files if f not in ignored]


def glob_layer(all_files: list, patterns: list) -> set:
    rxs = [glob_re(p) for p in patterns]
    return {rel for rel in all_files if any(rx.match(rel) for rx in rxs)}


def allowlist_for(rel: str, allowlist: list) -> set:
    """Trả tập token_class được miễn trừ cho file này."""
    skip = set()
    for rule in allowlist:
        if glob_re(rule.get("path_glob", "")).match(rel):
            skip.update(rule.get("token_classes") or [])
    return skip


def scan(root: Path, cfg: dict) -> dict:
    classes = compile_classes(cfg)
    excludes = cfg.get("exclude_globs") or []
    allowlist = cfg.get("allowlist") or []
    marker = cfg.get("inline_skip_marker") or "agnostic-ok:"

    all_files = walk_repo(root, excludes)
    layers = cfg.get("generic_layers") or []
    assigned: dict = {}
    layer_files: dict = {}
    for layer in layers:
        files = glob_layer(all_files, layer.get("include") or [])
        # tầng khai exclude_ids: bỏ file đã thuộc tầng khác (vd skill-refs bỏ SKILL.md)
        for other in layer.get("exclude_ids") or []:
            files -= layer_files.get(other, set())
        # một file chỉ thuộc đúng 1 tầng — tầng khai trước thắng
        files = {f for f in files if f not in assigned}
        layer_files[layer["id"]] = files
        for f in files:
            assigned[f] = layer["id"]

    result = {"layers": [], "totals": {"files": 0, "hit_files": 0, "hits": 0}, "by_class": {}, "files": []}

    for layer in layers:
        lid = layer["id"]
        files = sorted(layer_files.get(lid, set()))
        lf = lhf = lh = 0
        for rel in files:
            lf += 1
            try:
                text = (root / rel).read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            skip_classes = allowlist_for(rel, allowlist)
            # chỉ trả giá cho việc dò dòng khi file thật sự có marker miễn trừ
            has_marker = marker in text
            low = text.lower()
            per_class = {}
            for cname, cinfo in classes.items():
                if cname in skip_classes:
                    continue
                n = 0
                lits = cinfo.get("lit") or []
                for ix, rx in enumerate(cinfo["re"]):
                    # Bộ lọc chuỗi chữ: `in` là tìm chuỗi con ở tầng C, rẻ hơn nhiều so với
                    # chạy máy trạng thái regex trên cả file. Không có chuỗi bắt buộc thì
                    # regex chắc chắn không khớp → bỏ qua mà không đổi con số nào.
                    lit = lits[ix] if ix < len(lits) else None
                    if lit is not None and lit[0] not in (low if lit[1] else text):
                        continue
                    if not has_marker:
                        n += sum(1 for _ in rx.finditer(text))
                        continue
                    for m in rx.finditer(text):
                        line_start = text.rfind("\n", 0, m.start()) + 1
                        line_end = text.find("\n", m.end())
                        line = text[line_start: line_end if line_end != -1 else len(text)]
                        if marker in line:
                            continue
                        n += 1
                if n:
                    per_class[cname] = n
            tot = sum(per_class.values())
            if tot:
                lhf += 1
                lh += tot
                result["files"].append({"file": rel, "layer": lid, "hits": tot, "by_class": per_class})
                for c, n in per_class.items():
                    result["by_class"][c] = result["by_class"].get(c, 0) + n
        layer_by_class: dict = {}
        for f in result["files"]:
            if f["layer"] != lid:
                continue
            for c, n in f["by_class"].items():
                layer_by_class[c] = layer_by_class.get(c, 0) + n
        result["layers"].append({
            "id": lid, "label": layer.get("label", lid),
            "files": lf, "hit_files": lhf, "hits": lh,
            "pct": round(100 * lhf / lf) if lf else 0,
            "by_class": layer_by_class,
        })
        result["totals"]["files"] += lf
        result["totals"]["hit_files"] += lhf
        result["totals"]["hits"] += lh

    result["files"].sort(key=lambda x: (-x["hits"], x["file"]))
    result["layers"].sort(key=lambda x: -x["hits"])
    return result


def print_table(res: dict, cfg: dict, show_class: bool) -> None:
    print("| Tầng | File | Dính | % | Lượt |")
    print("|---|---:|---:|---:|---:|")
    for L in res["layers"]:
        print(f"| {L['label']} | {L['files']} | {L['hit_files']} | {L['pct']}% | {L['hits']} |")
    t = res["totals"]
    pct = round(100 * t["hit_files"] / t["files"]) if t["files"] else 0
    print(f"| **TỔNG** | **{t['files']}** | **{t['hit_files']} ({pct}%)** | | **{t['hits']}** |")
    if show_class:
        classes = cfg.get("token_classes") or {}
        print()
        print("| Loại token | Mức | Lượt |")
        print("|---|---|---:|")
        for c, n in sorted(res["by_class"].items(), key=lambda x: -x[1]):
            spec = classes.get(c, {})
            print(f"| {spec.get('label', c)} | {spec.get('severity', '-')} | {n} |")


def compare_baseline(res: dict, baseline: dict) -> list:
    """Trả danh sách chỗ TĂNG so với baseline (mốc chỉ được giảm).

    So ở mức (TẦNG × LOẠI TOKEN) khi baseline có `by_layer_class` — nhờ vậy mở hạn mức
    cho một loại token (vì thước đo đổi, xem `--rebaseline-scope`) không mở luôn hạn mức
    cho mọi loại khác ở cùng tầng. Baseline định dạng cũ (chỉ có tổng theo tầng) vẫn đọc
    được để không phải chốt lại mốc chỉ vì nâng script.
    """
    base_layers = {L["id"]: L for L in baseline.get("layers", [])}
    has_class_detail = any((L.get("by_class") is not None) for L in baseline.get("layers", []))
    grown = []
    for L in res["layers"]:
        old_layer = base_layers.get(L["id"])
        if old_layer is None:
            if L["hits"]:
                grown.append((L["label"], "mới", L["hits"]))
            continue
        if not has_class_detail:
            if L["hits"] > old_layer.get("hits", 0):
                grown.append((L["label"], old_layer.get("hits", 0), L["hits"]))
            continue
        old_by_class = old_layer.get("by_class") or {}
        for cname, n in sorted((L.get("by_class") or {}).items()):
            old_n = old_by_class.get(cname, 0)
            if n > old_n:
                grown.append((f"{L['label']} · {cname}", old_n, n))
    return grown


def tokens_version(cfg: dict) -> int:
    """Số phiên bản của THƯỚC ĐO (config/agnostic_tokens.json).

    Đổi định nghĩa token = đổi thước. Con số census sau đó không so được với mốc cũ; ghi
    version vào cả thước lẫn mốc để cổng nói rõ 'thước đã đổi' thay vì báo 'repo bẩn thêm'.
    """
    try:
        return int(cfg.get("tokens_version") or 0)
    except Exception:
        return 0


def _baseline_payload(res: dict, cfg: dict, previous: dict | None = None) -> dict:
    payload = {
        "_doc": "Mốc census — mốc chỉ-giảm cho việc agnostic-hoá. Sinh bởi scripts/agnostic_census.py "
                "--update-baseline. Con số chỉ được GIẢM; cổng commit báo khi tăng. So ở mức "
                "(tầng × loại token).",
        "_doc_rebaseline": "Mở hạn mức chỉ được làm bằng --rebaseline-scope <loại> --reason \"<lý do>\" "
                           "và luôn để lại một dòng trong rebaseline_log — không có đường mở lặng lẽ.",
        "tokens_version": tokens_version(cfg),
        "totals": res["totals"],
        "layers": [
            {
                "id": L["id"], "label": L["label"], "files": L["files"],
                "hit_files": L["hit_files"], "hits": L["hits"],
                "by_class": dict(sorted((L.get("by_class") or {}).items())),
            }
            for L in res["layers"]
        ],
        "by_class": res["by_class"],
    }
    log = list((previous or {}).get("rebaseline_log") or [])
    if log:
        payload["rebaseline_log"] = log
    return payload


def _read_baseline(root: Path) -> dict:
    path = root / BASELINE_REL
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception:
        return {}


def main() -> int:
    ap = argparse.ArgumentParser(description="Census token product-specific trên tầng generic")
    ap.add_argument("--json", action="store_true", help="in JSON thay vì bảng")
    ap.add_argument("--by-class", action="store_true", help="thêm bảng theo loại token")
    ap.add_argument("--files", type=int, nargs="?", const=30, help="liệt kê N file dính nhiều nhất (mặc định 30)")
    ap.add_argument("--layer", help="chỉ in file của 1 tầng (dùng với --files)")
    ap.add_argument("--update-baseline", action="store_true", help="ghi mốc hiện tại vào config/agnostic_baseline.json")
    ap.add_argument("--baseline", action="store_true", help="so với mốc; exit 1 nếu TĂNG ở bất kỳ (tầng × loại token)")
    ap.add_argument("--fail-over", type=int, help="exit 1 nếu tổng lượt vượt N")
    ap.add_argument("--rebaseline-scope", metavar="LOẠI",
                    help="mở hạn mức cho ĐÚNG MỘT loại token (dùng khi thước đo đổi). Bắt buộc kèm --reason")
    ap.add_argument("--reason", help="lý do mở hạn mức — ghi vào rebaseline_log của mốc")
    args = ap.parse_args()

    root = repo_root()
    cfg = load_config(root)
    res = scan(root, cfg)

    if args.rebaseline_scope:
        cname = args.rebaseline_scope
        if cname not in (cfg.get("token_classes") or {}):
            print(f"[census] Loại token '{cname}' không có trong {CONFIG_REL}. "
                  f"Hợp lệ: {', '.join(sorted(cfg.get('token_classes') or {}))}", file=sys.stderr)
            return 2
        if not (args.reason or "").strip():
            print("[census] Mở hạn mức PHẢI kèm --reason \"<lý do>\" — không có đường mở lặng lẽ.", file=sys.stderr)
            return 2
        prev = _read_baseline(root)
        if not prev:
            print(f"[census] Chưa có {BASELINE_REL} để mở hạn mức — chạy --update-baseline trước.", file=sys.stderr)
            return 2
        new = json.loads(json.dumps(prev))
        cur_layers = {L["id"]: L for L in res["layers"]}
        delta_rows = []
        for L in new.get("layers", []):
            cur = cur_layers.get(L["id"])
            if cur is None:
                continue
            old_n = (L.get("by_class") or {}).get(cname, 0)
            new_n = (cur.get("by_class") or {}).get(cname, 0)
            if old_n == new_n:
                continue
            L.setdefault("by_class", {})[cname] = new_n
            L["hits"] = L.get("hits", 0) - old_n + new_n
            L["by_class"] = dict(sorted(L["by_class"].items()))
            delta_rows.append((L["label"], old_n, new_n))
        new["totals"]["hits"] = sum(L.get("hits", 0) for L in new.get("layers", []))
        new["by_class"] = dict(res["by_class"])
        new["tokens_version"] = tokens_version(cfg)
        new.setdefault("rebaseline_log", []).append({
            "class": cname,
            "reason": args.reason.strip(),
            "tokens_version": tokens_version(cfg),
            "delta": [{"layer": lbl, "from": a, "to": b} for lbl, a, b in delta_rows],
        })
        (root / BASELINE_REL).write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[census] Đã mở hạn mức loại '{cname}' — lý do: {args.reason.strip()}")
        for lbl, a, b in delta_rows:
            print(f"[census]   {lbl}: {a} → {b}")
        print(f"[census] Tổng mốc mới: {new['totals']['hits']} lượt")
        return 0

    if args.update_baseline:
        payload = _baseline_payload(res, cfg, _read_baseline(root))
        (root / BASELINE_REL).write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[census] Đã chốt mốc vào {BASELINE_REL}: {res['totals']['hits']} lượt / {res['totals']['hit_files']} file")
        return 0

    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print_table(res, cfg, args.by_class)
        if args.files:
            rows = res["files"]
            if args.layer:
                rows = [r for r in rows if r["layer"] == args.layer]
            print()
            print(f"— {min(args.files, len(rows))} file dính nhiều nhất —")
            for r in rows[: args.files]:
                cls = ", ".join(f"{k}:{v}" for k, v in sorted(r["by_class"].items(), key=lambda x: -x[1]))
                print(f"  {r['hits']:5d}  {r['file']}   [{cls}]")

    rc = 0
    if args.baseline:
        try:
            baseline = json.loads((root / BASELINE_REL).read_text(encoding="utf-8-sig"))
        except Exception:
            print(f"[census] Chưa có {BASELINE_REL} — chạy --update-baseline trước.", file=sys.stderr)
            return 2
        base_ver, cur_ver = int(baseline.get("tokens_version") or 0), tokens_version(cfg)
        grown = compare_baseline(res, baseline)
        if grown:
            print("[census] TĂNG so với mốc (mốc chỉ cho phép giảm):", file=sys.stderr)
            for label, old, new in grown:
                print(f"  - {label}: {old} → {new}", file=sys.stderr)
            if base_ver != cur_ver:
                print(
                    f"[census] LƯU Ý: thước đo đã đổi (tokens_version mốc={base_ver}, hiện tại={cur_ver}). "
                    "Nếu số tăng vì ĐỔI ĐỊNH NGHĨA TOKEN chứ không vì repo bẩn thêm, mở hạn mức đúng loại: "
                    "--rebaseline-scope <loại> --reason \"<lý do>\" (để lại dấu vết trong rebaseline_log).",
                    file=sys.stderr,
                )
            rc = 1
        else:
            print(f"[census] OK — không chỗ nào tăng (tổng {res['totals']['hits']} lượt).")

    if args.fail_over is not None and res["totals"]["hits"] > args.fail_over:
        print(f"[census] Tổng {res['totals']['hits']} lượt > ngưỡng {args.fail_over}", file=sys.stderr)
        rc = 1

    return rc


if __name__ == "__main__":
    raise SystemExit(main())
