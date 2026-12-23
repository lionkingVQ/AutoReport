#!/usr/bin/env python3
"""Sinh README.md cho từng skill — bản đồ "skill này đọc gì, đổi gì khi nhân bản".

Vì sao SINH TỰ ĐỘNG thay vì viết tay (docs/add-new-product.md):
README viết tay cho 33 skill sẽ trôi khỏi thực tế trong vài tuần — đúng cái bệnh mà
`data-registry` và `scripts/README.md` đã mắc. Nội dung ở đây đều đọc từ chính skill
lúc chạy: mô tả lấy từ frontmatter, cây thư mục lấy từ đĩa, danh sách file cấu hình /
KB mà skill đọc lấy từ chính văn bản skill, và số token riêng-sản-phẩm lấy từ cùng bộ
đếm với `agnostic_census.py`.

Chạy lại sau mỗi lần sửa skill:
    python scripts/gen_skill_readme.py            # sinh cho mọi skill
    python scripts/gen_skill_readme.py --skill copywriter
    python scripts/gen_skill_readme.py --check    # exit 1 nếu có README lệch thực tế
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

REPO_ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[1])
sys.path.insert(0, str(REPO_ROOT / "scripts"))

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:
            pass

SKILL_ROOTS = [REPO_ROOT / ".claude" / "skills", REPO_ROOT / ".agents" / "skills"]
SKIP_DIRS = {"_shared", "evals", "__pycache__"}

# Nơi giá trị riêng-dự-án được phép sống (skill đọc lúc chạy thay vì nhúng cứng)
RUNTIME_SOURCES = [
    (re.compile(r"config/[\w.-]+\.json"), "config"),
    (re.compile(r"knowledge-base/[\w./-]+\.(?:md|csv|json)"), "knowledge-base"),
    (re.compile(r"references/product-info/[\w./-]+\.(?:md|json)"), "product-info"),
    (re.compile(r"scripts/[\w./-]+\.(?:py|mjs)"), "script"),
]


def load_tokens() -> tuple[dict, list, list]:
    """Bộ đếm token dùng CHUNG với agnostic_census.py — một nguồn, không đếm hai kiểu.

    Đi qua scripts/lib/agnostic_tokens.py để cũng nhận pattern SINH TỪ registry dự án.
    Đọc thẳng file JSON là đếm thiếu: từ bản đa sản phẩm, token của từng sản phẩm không
    còn gõ cứng trong file token nữa — README skill sẽ báo "không còn token nào" trong khi
    census vẫn thấy, tức hai bộ đếm nói hai chuyện khác nhau.
    """
    import json

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        from lib.agnostic_tokens import load_tokens_config
        cfg = load_tokens_config(REPO_ROOT)
    except Exception:
        cfg = json.loads((REPO_ROOT / "config" / "agnostic_tokens.json").read_text(encoding="utf-8-sig"))
    classes = {}
    for name, spec in (cfg.get("token_classes") or {}).items():
        pats = []
        for p in spec.get("patterns", []):
            try:
                pats.append(re.compile(p))
            except re.error:
                pass
        classes[name] = {"label": spec.get("label", name), "severity": spec.get("severity", "medium"), "re": pats}
    return classes, cfg.get("allowlist") or [], cfg.get("exclude_globs") or []


def glob_re(pat: str):
    i, n, out = 0, len(pat), ["^"]
    while i < n:
        if pat.startswith("**/", i):
            out.append("(?:.*/)?"); i += 3
        elif pat.startswith("**", i):
            out.append(".*"); i += 2
        elif pat[i] == "*":
            out.append("[^/]*"); i += 1
        else:
            out.append(re.escape(pat[i])); i += 1
    out.append("$")
    return re.compile("".join(out))


def parse_frontmatter(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    block, out, key = text[3:end], {}, None
    for line in block.split("\n"):
        m = re.match(r"^(\w[\w-]*):\s*(.*)$", line)
        if m:
            key = m.group(1)
            out[key] = m.group(2).strip().lstrip(">").strip()
        elif key and line.strip():
            out[key] = (out[key] + " " + line.strip()).strip()
    return out


def first_sentence(s: str, limit: int = 240) -> str:
    s = re.sub(r"\s+", " ", s or "").strip()
    for sep in (". ", " — ", ". "):
        if sep in s[:limit]:
            return s[: s.index(sep) + 1].strip()
    return (s[:limit] + "…") if len(s) > limit else s


def triggers_from(desc: str) -> list:
    """Rút cụm kích hoạt trong dấu ngoặc kép — đó là cơ chế skill tự bật."""
    return re.findall(r'"([^"]{3,60})"', desc or "")[:12]


def tree(d: Path) -> list:
    rows = []
    for sub in sorted(p for p in d.iterdir() if p.is_dir() and p.name not in SKIP_DIRS):
        files = sorted(f.name for f in sub.rglob("*") if f.is_file())
        rows.append((sub.name + "/", len(files), files[:6]))
    loose = sorted(f.name for f in d.iterdir() if f.is_file() and f.name not in {"README.md"})
    return rows, loose


def runtime_sources(text: str) -> dict:
    found: dict[str, set] = {}
    for rx, kind in RUNTIME_SOURCES:
        for m in rx.findall(text):
            found.setdefault(kind, set()).add(m)
    return {k: sorted(v) for k, v in found.items()}


def scan_tokens(d: Path, classes: dict, allowlist: list, excludes: list) -> dict:
    counts: dict[str, int] = {}
    for f in d.rglob("*"):
        if not f.is_file() or f.suffix.lower() not in {".md", ".json", ".py", ".js", ".mjs", ".css", ".tmpl", ".html"}:
            continue
        if f.name == "README.md":
            continue  # chính file này — đếm nó vào là kết quả đổi mỗi lần chạy
        rel = f.relative_to(REPO_ROOT).as_posix()
        if any(glob_re(g).match(rel) for g in excludes):
            continue
        skip = set()
        for rule in allowlist:
            if glob_re(rule.get("path_glob", "")).match(rel):
                skip.update(rule.get("token_classes") or [])
        try:
            text = f.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        for cname, info in classes.items():
            if cname in skip:
                continue
            n = sum(len(rx.findall(text)) for rx in info["re"])
            if n:
                counts[cname] = counts.get(cname, 0) + n
    return counts


MARK = "<!-- SINH TỰ ĐỘNG bởi scripts/gen_skill_readme.py — sửa tay sẽ bị ghi đè -->"


def build(d: Path, classes, allowlist, excludes) -> str:
    sk = d / "SKILL.md"
    text = sk.read_text(encoding="utf-8") if sk.exists() else ""
    fm = parse_frontmatter(text)
    name = fm.get("name") or d.name
    desc = fm.get("description") or ""
    trig = triggers_from(desc)
    subs, loose = tree(d)
    srcs = runtime_sources(text + "\n".join(
        p.read_text(encoding="utf-8", errors="ignore") for p in d.rglob("*.md") if p.name != "README.md"
    ))
    counts = scan_tokens(d, classes, allowlist, excludes)
    # So trên đường dẫn TƯƠNG ĐỐI với gốc repo: worktree sống trong `.claude/worktrees/...`
    # nên `".claude" in d.parts` đúng cho MỌI skill khi chạy trong worktree → dán nhãn sai
    # cây cho skill bên `.agents/` (và xoá mất dòng "đồng bộ 2 cây").
    rel_parts = d.relative_to(REPO_ROOT).parts
    where = ".claude" if ".claude" in rel_parts else ".agents"

    L = [
        f"# Skill `{name}`",
        "",
        MARK,
        "",
        f"> {first_sentence(desc) or '(SKILL.md chưa có mô tả)'}",
        f"> **Vị trí:** `{d.relative_to(REPO_ROOT).as_posix()}/` · **Cây:** `{where}`"
        + (f" · **Đồng bộ 2 cây:** có (`scripts/sync_skills.py`)" if where == ".agents" else ""),
        "",
    ]

    if trig:
        L += ["## Khi nào skill này tự bật", "",
              "Claude tự gọi skill khi câu của bạn khớp các cụm sau (lấy từ `description` trong SKILL.md — "
              "đây là **cơ chế định tuyến**, sửa là đổi hành vi tự-bật):", ""]
        L += ["- " + " · ".join(f"`{t}`" for t in trig[i:i + 3]) for i in range(0, len(trig), 3)]
        L.append("")

    L += ["## Có gì trong thư mục", "", "| Thư mục / file | Số file | Nội dung |", "|---|---:|---|"]
    if sk.exists():
        L.append(f"| `SKILL.md` | 1 | Quy trình + vai trò + output format (file chính) |")
    for sub, n, sample in subs:
        hint = {
            "references/": "Khung/phương pháp skill đọc khi cần chi tiết",
            "templates/": "Mẫu output — không chứa số liệu dự án",
            "modes/": "Từng chế độ chạy tách file",
            "agents/": "Đơn vị fan-out riêng của skill",
            "scripts/": "Script kèm skill",
            "projects/": "**Context theo dự án** — nơi đặt thông tin riêng sản phẩm",
            "assets/": "Tài nguyên tĩnh",
            "eval-viewer/": "Công cụ xem kết quả eval",
        }.get(sub, ", ".join(sample[:3]))
        L.append(f"| `{sub}` | {n} | {hint} |")
    for f in loose:
        if f != "SKILL.md":
            L.append(f"| `{f}` | 1 | — |")
    L.append("")

    if srcs:
        L += ["## Skill này đọc gì lúc chạy", "",
              "Giá trị riêng của dự án **không nằm trong skill** — skill đọc từ những nguồn dưới đây. "
              "Nhân bản sang sản phẩm khác thì sửa các nguồn này, không sửa skill.", ""]
        label = {"config": "Cấu hình máy đọc", "knowledge-base": "Tri thức dự án",
                 "product-info": "Thông tin sản phẩm / brand", "script": "Công cụ gọi kèm"}
        for kind in ("config", "knowledge-base", "product-info", "script"):
            if kind in srcs:
                L.append(f"**{label[kind]}**")
                for s in srcs[kind][:14]:
                    L.append(f"- `{s}`")
                if len(srcs[kind]) > 14:
                    L.append(f"- … và {len(srcs[kind]) - 14} nguồn nữa")
                L.append("")

    L += ["## Nhân bản sang sản phẩm khác", ""]
    if counts:
        sev = {c: classes[c]["severity"] for c in counts}
        high = [c for c in counts if sev.get(c) == "high"]
        L += [
            "Skill này **còn chứa token riêng của sản phẩm hiện tại** — đếm bằng cùng bộ đo với `scripts/agnostic_census.py`:",
            "",
            "| Loại | Mức | Lượt |",
            "|---|---|---:|",
        ]
        for c, n in sorted(counts.items(), key=lambda x: -x[1]):
            L.append(f"| {classes[c]['label']} | {classes[c]['severity']} | {n} |")
        L.append("")
        if high:
            L.append("⚠️ Có token mức **high** — đây là loại làm sản phẩm khác **chạy sai mà không báo lỗi**. "
                     "Xử lý trước khi nhân bản.")
        else:
            L.append("Tất cả đều mức trung bình/nhẹ — phần lớn là **ví dụ minh hoạ**, không ảnh hưởng logic. "
                     "Xem `docs/add-new-product.md` để biết cái nào cần đổi, cái nào để nguyên được.")
    else:
        L.append("✅ **Không còn token riêng sản phẩm nào** — skill chạy được cho sản phẩm khác mà không cần sửa gì trong thư mục này.")
    L += [
        "",
        "Việc chung khi thêm sản phẩm (áp cho mọi skill): xem **[`docs/add-new-product.md`](../../../docs/add-new-product.md)**.",
        "",
        "---",
        "",
        # KHÔNG đóng dấu ngày vào output: dấu ngày làm mỗi lượt chạy lại đẻ ra diff ở cả 40
        # README dù nội dung không đổi một chữ — nhiễu đó che mất lượt sửa thật, và ai nhìn
        # `git status` cũng mất công lọc. Muốn biết sinh lúc nào thì đọc `git log` của file.
        "*Sinh tự động bởi `scripts/gen_skill_readme.py`. "
        "Sửa nội dung skill rồi chạy lại script để cập nhật file này.*",
        "",
    ]
    return "\n".join(L)


def strip_date(s: str) -> str:
    """Bỏ dòng chân trang khi so sánh. Giữ cả khuôn CŨ (`*Sinh lúc <ngày>`) để README chưa
    sinh lại không bị báo lệch oan trong lượt chuyển tiếp."""
    return "\n".join(ln for ln in s.split("\n")
                     if not ln.startswith(("*Sinh lúc ", "*Sinh tự động bởi ")))


def main() -> int:
    ap = argparse.ArgumentParser(description="Sinh README cho từng skill")
    ap.add_argument("--skill", help="chỉ sinh cho 1 skill")
    ap.add_argument("--check", action="store_true", help="exit 1 nếu README lệch nội dung skill")
    args = ap.parse_args()

    classes, allowlist, excludes = load_tokens()
    written, stale = 0, []
    for root in SKILL_ROOTS:
        if not root.exists():
            continue
        for d in sorted(root.iterdir()):
            if not d.is_dir() or d.name in SKIP_DIRS or d.name.endswith("-workspace"):
                continue
            if not (d / "SKILL.md").exists():
                continue
            if args.skill and d.name != args.skill:
                continue
            content = build(d, classes, allowlist, excludes)
            out = d / "README.md"
            if args.check:
                cur = out.read_text(encoding="utf-8") if out.exists() else ""
                if strip_date(cur) != strip_date(content):
                    stale.append(out.relative_to(REPO_ROOT).as_posix())
                continue
            # newline="\n": `.gitattributes` khai `*.md text eol=lf`, nên bản ghi CRLF của Windows
            # làm 40 file README hiện lên "đã sửa" trong git status dù không đổi một ký tự nội dung
            # — đúng thứ đã khiến một lượt ghép ngày 26/08/2026 tưởng nhầm là phiên khác đang sửa dở.
            out.write_text(content, encoding="utf-8", newline="\n")
            written += 1

    if args.check:
        if stale:
            print(f"[skill-readme] {len(stale)} README lệch thực tế — chạy `python scripts/gen_skill_readme.py`:", file=sys.stderr)
            for s in stale[:12]:
                print("  -", s, file=sys.stderr)
            return 1
        print("[skill-readme] OK — mọi README khớp nội dung skill.")
        return 0

    print(f"[skill-readme] Đã sinh {written} file README.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
