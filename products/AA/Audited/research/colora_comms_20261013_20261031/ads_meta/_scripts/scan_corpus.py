#!/usr/bin/env python3
"""Quét kho chữ (chữ chính + tiêu đề của 51 quảng cáo; lời thoại + OCR của các video đã trích) tìm: ưu đãi/giá/dùng thử,
chủ đề mùa lễ/Halloween, tên Didi/Ohuhu/đối thủ, claim 'AI'. In số khớp để làm bằng chứng phủ."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model as M  # noqa: E402

PATTERNS = {
    "uu_dai_gia": r"\bfree\b|\btrial\b|discount|% ?off|\boff\b|\$ ?\d|€ ?\d|£ ?\d|premium|subscri|limited time|\bsale\b|\bdeal\b|gratis|kostenlos|gratuit|gratuito|ilmainen|rabatt|korting|alennus|prueba|essai|probeer|testa|\bpro\b|upgrade|unlock|paywall|\bprice\b|per (week|month|year)",
    "mua_le_halloween": r"halloween|spooky|christmas|xmas|holiday|thanksgiving|black friday|autumn|\bfall\b|pumpkin|witch|ghost|noël|weihnacht|navidad|kerst|joulu|\bjul\b|seasonal|cozy fall|hygge",
    "didi_ohuhu": r"didi|plums|ohuhu",
    "dau_hieu_ai": r"\bai\b|artificial|tekoäl|\bia\b|ki-generiert|generated",
    "doi_thu_ten": r"recolor|colorfy|pigment|lake\b|happy color|color pop|colorpop|zen color|paint by number|tayasui",
    "link_play": r"play\.google|google play",
}


def main():
    recs = M.load_all()
    ex = M.MEDIA / "extract"
    corpus = {}
    for r in recs:
        corpus[f"ad:{r['id']}"] = f"{r['title']} || {r['body']} || {r['link']}"
    n_manifest = 0
    for mp in sorted(ex.glob("*/manifest.json")):
        m = json.loads(mp.read_text(encoding="utf-8"))
        n_manifest += 1
        t = " ".join(s["text"] for s in m["transcript"]["segments"])
        o = " ".join(f["ocr_text"] for f in m["frames"])
        corpus[f"vo:{mp.parent.name}"] = t
        corpus[f"ocr:{mp.parent.name}"] = o
    print("kho chữ:", len(corpus), "mục;", n_manifest, "manifest video;", sum(1 for k in corpus if k.startswith('ad:')), "quảng cáo")
    for name, rx in PATTERNS.items():
        hits = []
        for k, v in corpus.items():
            for m in re.finditer(rx, v, re.I):
                s = max(0, m.start() - 30)
                hits.append((k, v[s:m.end() + 30].replace("\n", " ")))
        print(f"== {name}: {len(hits)} khớp")
        for k, snip in hits[:12]:
            print("   ", k, "|", snip)


if __name__ == "__main__":
    main()
