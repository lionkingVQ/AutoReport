"""Phan loai 100 bai HeyKorea theo pillar + tong hop tuong tac (reactions/comments/shares) theo pillar.
Rule-based (hashtag + cau truc + tu khoa), output CSV co nhan de soi tay + bang aggregate.
Chay: python scripts/classify_heykorea_pillars.py
"""
from __future__ import annotations
import csv, re, sys, json
from pathlib import Path
from collections import defaultdict

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
COMMENTS_DIR = product.raw_dir("Social Data", "research_comments")  # products/<MÃ>/Raw Data/Social Data/research_comments
OUTDIR = COMMENTS_DIR
IN = OUTDIR / "heykorea_100posts.csv"
OUT = OUTDIR / "heykorea_100posts_labeled.csv"


def classify(text: str) -> str:
    t = text.lower()
    # 6. Cross-promo he sinh thai (san pham anh em)
    if "[httt]" in t or "meup" in t or "migii news" in t or "migii topik" in t \
       or "mẹ hú" in t or "đài migii" in t or ("migii" in t and "workshop" in t):
        return "Cross-promo hệ sinh thái"
    # 4. Campaign UGC (Tho san tien thuong / Bang vang / Challenge)
    if "thợ săn" in t or "bảng vàng" in t or "challenge" in t or "truy nã" in t \
       or "cơ cấu giải thưởng" in t or "3 bước nhận thưởng" in t or "coming soon" in t \
       or ("view" in t and "thưởng" in t):
        return "Campaign UGC (Thợ săn/Bảng vàng)"
    # 5. Product / Sale / Promo (gioi thieu tinh nang / tai app / khao sat / goi hoc / uu dai Premium)
    if ("giảm 70%" in t or "ưu đãi cực lớn" in t or ("premium" in t and ("giảm" in t or "ưu đãi" in t or "mã giảm" in t))
        or "tải app" in t or "tải heykorea" in t or "heyspeak" in t or ("hangul" in t and "heykorea" in t)
        or "trải nghiệm ngay" in t or "khảo sát" in t or "quyển này" in t or "mấy quyển" in t
        or ("app" in t and ("tính năng" in t or "trợ lý" in t))):
        return "Product / Sale / Promo"
    # 2. Bai hoc tieng Han (ngu phap/tu vung co giai thich)
    lesson_markers = ["ngữ pháp", "phân biệt", "khác nhau", "cách dùng", "cách nói", "cách từ chối",
                      "1 phút", "lưu về", "lưu ngay", "cấu trúc", "v +", "n +", "ví dụ:",
                      "người bản xứ", "phát âm", "từ vựng", "khác nhau thế nào", "văn hóa"]
    has_korean = bool(re.search(r"[가-힣]", text))
    if any(m in t for m in lesson_markers) and (has_korean or len(text) > 120):
        return "Bài học tiếng Hàn"
    # 3. K-culture / bat trend (tham chieu THAT den phim/idol/drama — KHONG tinh #bts2026=back-to-school)
    if any(k in t for k in ["choi san", "running man", "ajuma", "phim hàn", "spoil", "kịch bản",
                            "idol", "kpop", "xem phim", "nhân vật", "cảnh sát"]):
        return "Bắt trend K-culture"
    # 1. Meme / dong cam (mac dinh: caption ngan vui, than tho hoc tieng Han)
    return "Meme đồng cảm / Giải trí"


def main() -> int:
    rows = list(csv.DictReader(open(IN, encoding="utf-8-sig")))
    def i(v):
        try: return int(v)
        except: return 0
    labeled = []
    for r in rows:
        p = classify(r["post_text"])
        labeled.append({**r, "pillar": p})
    with OUT.open("w", encoding="utf-8-sig", newline="") as h:
        w = csv.DictWriter(h, fieldnames=list(rows[0].keys()) + ["pillar"]); w.writeheader(); w.writerows(labeled)

    agg = defaultdict(lambda: {"posts": 0, "react": 0, "cmt": 0, "share": 0})
    for r in labeled:
        a = agg[r["pillar"]]
        a["posts"] += 1; a["react"] += i(r["reactions"]); a["cmt"] += i(r["comments_count"]); a["share"] += i(r["shares"])
    total_posts = len(labeled)
    print(f"{'PILLAR':<34} {'#bai':>4} {'%bai':>5} | {'React':>6} {'R/bai':>6} | {'Cmt':>4} {'C/bai':>5} | {'Share':>5} {'S/bai':>5}")
    print("-"*104)
    for pil, a in sorted(agg.items(), key=lambda x: -x[1]["react"]):
        print(f"{pil:<34} {a['posts']:>4} {100*a['posts']/total_posts:>4.0f}% | "
              f"{a['react']:>6} {a['react']/a['posts']:>6.1f} | {a['cmt']:>4} {a['cmt']/a['posts']:>5.1f} | "
              f"{a['share']:>5} {a['share']/a['posts']:>5.1f}")
    # engagement rate proxy = (react+cmt+share)
    print("\nTop 10 bai reach cao nhat:")
    for r in sorted(labeled, key=lambda x: -i(x["reactions"]))[:10]:
        print(f"  R{i(r['reactions']):>4} C{i(r['comments_count']):>2} S{i(r['shares']):>2} [{r['pillar'][:22]:<22}] {r['post_text'][:50]}")
    (OUTDIR / "heykorea_pillar_agg.json").write_text(
        json.dumps({k: v for k, v in agg.items()}, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
