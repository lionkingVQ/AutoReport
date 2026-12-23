#!/usr/bin/env python3
"""Loop Framework — FAMILY 'content' (unit = dòng text quảng cáo). PRODUCT-AGNOSTIC.

Lo phần chung của domain content (mọi nguồn/context): nhận diện ngôn ngữ từ câu chữ,
đặc điểm cấu trúc, dựng unit + derived ratio, gom segment cho distill, worksheet APPLY.
KHÔNG chứa tiêu chí chấm (verifier riêng từng context).
"""
import re
from collections import defaultdict

UNIT_COLS = ["unit_id", "source", "asset_id", "market", "language", "field_type", "text",
             "theme", "impr", "clicks", "conv", "cost", "ctr", "cost_per_conv", "cvr",
             "ctr_pct", "eff_pct", "vol_pct", "composite", "tier", "clickbait",
             "features", "period", "cycle", "distilled"]
LEDGER_COLS = UNIT_COLS

_VI = re.compile(r"[ăâđêôơưĂÂĐÊÔƠƯàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]", re.I)

# Tách ngôn ngữ Latin (en/id/tl) — script-range không phân biệt được. Dùng từ-đánh-dấu
# đặc trưng (function words + từ domain). Token chung trung tính (jlpt, kanji, n5, mazii...) bỏ qua.
_LATIN_MARKERS = {
    "id": {"dan", "yang", "untuk", "dengan", "belajar", "kamus", "bahasa", "gratis", "mudah",
           "cepat", "tepat", "aplikasi", "kata", "kosakata", "latihan", "soal", "jepang",
           "terjemahan", "terjemahkan", "terjemah", "praktis", "lulus", "ujian", "menguasai",
           "raih", "tata", "kuasai", "jawaban", "pembahasan", "ribet", "seru", "coba", "asli",
           "skor", "pasti", "dipakai", "nasional", "belajarlah", "mimpimu", "mimpi",
           "layar", "ponsel", "anda", "sangat", "lebih", "semua", "bisa", "tanpa", "ini", "itu",
           "dari", "juga", "sudah", "akan", "kalimat", "contoh", "mahir", "pemula", "harian",
           "kuis", "pelajari", "menghafal", "pelafalan", "ucapan", "huruf", "menerjemahkan"},
    "tl": {"ng", "mga", "ang", "sa", "para", "aralin", "wika", "libre", "matuto", "salita",
           "hapon", "mong", "iyong", "kahit", "wikang", "pag-aaral"},
    "en": {"the", "and", "for", "with", "your", "learn", "free", "easy", "fast", "dictionary",
           "translate", "study", "app", "words", "japanese", "master", "practice", "vocabulary",
           "grammar", "quick", "best", "daily", "help", "make", "you", "lookup", "simple"},
}


def _latin_lang(t):
    toks = re.findall(r"[a-z]+", t.lower())
    if not toks:
        return "en"
    scores = {lg: sum(1 for w in toks if w in mk) for lg, mk in _LATIN_MARKERS.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "en"


def detect_lang(t):
    if not t:
        return ""
    if re.search(r"[぀-ヿ]", t):
        return "ja"
    if re.search(r"[가-힯]", t):
        return "ko"
    if re.search(r"[฀-๿]", t):
        return "th"
    if _VI.search(t):
        return "vi"
    if re.search(r"[一-鿿]", t):
        return "zh"
    return _latin_lang(t)


def features(t):
    return {
        "len": len(t), "has_number": bool(re.search(r"\d", t)),
        "is_question": t.strip().endswith(("?", "？")),
        "has_exclaim": "!" in t or "！" in t, "has_percent": "%" in t,
        "has_money": bool(re.search(r"[$€£¥₫]|VND|đ\b", t)),
        "has_cjk": bool(re.search(r"[぀-ヿ一-鿿가-힯]", t)),
        "n_words": len(t.split()),
    }


def build_units(raw):
    """raw unit (từ adapter) = {source,asset_id,market,field_type,text,impr,clicks,cost,conv}
    → unit đầy đủ derived + lang + features + unit_id."""
    out = []
    for r in raw:
        txt = r.get("text", "") or ""
        impr, clk, cost, conv = r["impr"], r["clicks"], r["cost"], r["conv"]
        src = r.get("source", "google_ads")
        out.append({
            "unit_id": f"{src}:{r['asset_id']}:{r['market']}:{r['field_type']}",
            "source": src, "asset_id": r["asset_id"], "market": r["market"],
            "language": detect_lang(txt), "field_type": r["field_type"], "text": txt,
            "impr": int(impr), "clicks": int(clk), "conv": round(conv, 1), "cost": round(cost),
            "ctr": round(clk / impr * 100, 3) if impr else 0,
            "cost_per_conv": round(cost / conv) if conv else None,
            "cvr": round(conv / clk * 100, 2) if clk else 0,
            "features": features(txt) if txt else {}, "text_missing": txt == "",
        })
    return out


def analysis_segments(rows):
    """Gom các ledger row (đã đọc từ CSV) theo nhóm peer, cho distill prepare / phân tích."""
    seg = defaultdict(list)
    for r in rows:
        if not r.get("text"):
            continue
        seg[f"{r['market']}|{r['language']}|{r['field_type']}"].append({
            "text": r["text"], "tier": r["tier"], "ctr": r["ctr"],
            "cost_per_conv": r["cost_per_conv"], "conv": r["conv"],
            "clickbait": r["clickbait"], "features": r["features"],
        })
    return seg


def _fnum(x):
    try:
        return float(x)
    except Exception:
        return 0


def apply_worksheet(rows, context_id, playbook_rel, market=None, language=None, top=15):
    cut = [r for r in rows if r["tier"] == "CUT" and r.get("text")]
    if market:
        cut = [r for r in cut if r["market"] == market]
    if language:
        cut = [r for r in cut if r["language"] == language]
    grp = defaultdict(list)
    for r in cut:
        grp[(r["market"], r["language"], r["field_type"])].append(r)

    L = [f"# Apply Worksheet — {context_id}", ""]
    L.append(f"> Dòng nên CẮT (tier CUT, chấm bằng số thật) + chỗ viết lại theo playbook `{playbook_rel}`. "
             "Người dán kết quả vào nền tảng (loop chỉ đọc).")
    L.append("> ⚠️ Trước khi cắt: kiểm dòng có conv lớn bất thường (nghi dominant-asset) — đừng cắt nhầm dòng đang gánh đơn.")
    L.append("")
    for (m, lg, fld), rs in sorted(grp.items()):
        rs.sort(key=lambda r: -_fnum(r["cost_per_conv"]))
        L.append(f"## {m} · {lg} · {fld}")
        L.append("| Dòng nên CẮT | CTR% | cost/đổi | conv | clickbait |")
        L.append("|---|---|---|---|---|")
        for r in rs[:top]:
            cb = "⚠️" if str(r["clickbait"]) == "True" else ""
            L.append(f"| {r['text']} | {r['ctr']} | {r['cost_per_conv']} | {r['conv']} | {cb} |")
        L.append("")
        L.append(f"**→ Viết lại {min(len(rs), top)} dòng thay thế** (theo công thức WIN của {m}·{lg} trong playbook):")
        L.append("- [ ] (copywriter điền — bám pattern thắng, tránh clickbait, ưu tiên cụ thể/đo được)")
        L.append("")
    return "\n".join(L), len(cut), len(grp)
