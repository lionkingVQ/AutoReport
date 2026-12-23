#!/usr/bin/env python3
"""TikTok Commercial Content Library: tìm theo CÂU quảng cáo đã biết của Colora (từ Meta Ads / reel / mô tả store) —
phòng trường hợp tên nhà quảng cáo khác 'Colora' nhưng chữ quảng cáo giống. Lưu thô; in số kết quả, vài tiêu đề đầu
và mọi bản ghi có chữ đặc trưng (colora, didi, ohuhu, ume labs, marker feel, ruin a page, doomscroll...).

Chạy:  python ttccl_phrases.py
"""
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ttccl_session as S  # noqa: E402

RAW = Path(__file__).resolve().parent.parent / "_raw" / "ttccl_full"
RAW.mkdir(parents=True, exist_ok=True)
PHRASES = [
    "Ever been scared to ruin a page you love?",
    "a place where you can color it again and again",
    "A new page every day by a real artist. Never AI.",
    "I replaced doomscrolling with this",
    "POV: it's 10pm and this is your therapy now",
    "The calm kind of creative",
    "Cozy Pages, Real Marker Feel",
    "the social app for color lovers",
    "POV: you finally found a coloring app that doesn't stress you out",
    "Ohuhu Palette Generator",
]
DISTINCT = re.compile(r"colora(?!d)\b|didi\s?plums|ohuhu|ume\s?labs|marker feel|ruin a page|doomscroll|real artist", re.I)


def slug(s):
    return re.sub(r"[^A-Za-z0-9]+", "_", s)[:50]


def main():
    wins = {
        "A_13oct_3nov": (S.epoch(2026, 10, 13), S.epoch(2026, 11, 3, 23, 59, 59)),
        "B_1jan_12oct": (S.epoch(2026, 1, 1), S.epoch(2026, 10, 12, 23, 59, 59)),
    }
    with sync_playwright() as pw:
        ses = S.Session(pw, seed_query="Colora")
        for q in PHRASES:
            for wname, (s, e) in wins.items():
                recs, total, errs = ses.search_all("all", q, s, e, ad_status=0, max_pages=8)
                (RAW / f"phrase_{slug(q)}__{wname}.json").write_text(
                    json.dumps({"query": q, "window": wname, "total": total, "n": len(recs), "errs": errs, "recs": recs},
                               ensure_ascii=False, indent=1), encoding="utf-8")
                hits = [r for r in recs if DISTINCT.search((r.get("name") or "") + " " + (r.get("title") or ""))]
                print(f"[{q[:48]!r} {wname}] total={total} lấy={len(recs)} lỗi={errs} khớp-đặc-trưng={len(hits)}")
                for r in hits[:5]:
                    print("    HIT", r["id"], "|", r.get("name"), "|", S.day(r["first_shown_date"]), S.day(r["last_shown_date"]),
                          "|", (r.get("title") or "")[:110].replace("\n", " "))
        ses.close()


if __name__ == "__main__":
    main()
