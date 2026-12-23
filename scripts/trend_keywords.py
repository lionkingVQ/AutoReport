#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rút KEYWORD của một thị trường ra từ chính khối nội dung đang thịnh hành ở đó.

ĐỌC SỐ THẾ NÀO — đọc trước khi dùng bảng
────────────────────────────────────────
Bảng này KHÔNG phải "người ta gõ gì vào ô tìm kiếm". Không nguồn nào ta có đo được
điều đó cho cả 9 thị trường. Thứ nó đo là: trong khối nội dung ĐANG THỊNH HÀNH ở
một nước (video xem nhiều nhất, bài báo đang chạy, hashtag đang nổi), những TỪ nào
xuất hiện dày và xuất hiện RIÊNG ở nước đó.

Ba điều nó KHÔNG nói:
  * KHÔNG phải số người quan tâm. Cột `attention` là lượt xem / số giờ trên bảng của
    chính nguồn đó — mỗi nguồn một đơn vị khác nhau — đã quy về thứ hạng phần trăm
    TRONG NGUỒN, nên chỉ so được bên trong một nguồn.
  * KHÔNG so ngang được giữa hai nước bằng cột `score`. Điểm tính trên mẫu số của
    chính nước đó; nước có nhiều nguồn hơn thì điểm dày hơn.
  * KHÔNG phải chủ đề. Cột `topic` là nhãn của MỤC chứa từ đó, thừa hưởng từ bộ luật
    chủ đề — cùng một từ có thể mang nhãn khác nhau ở hai mục.

Cách chấm — ba thành phần, in riêng từng cột để soi được:
  df        số MỤC riêng biệt ở nước đó có chứa từ. Không đếm số lần lặp: một bài dài
            nhắc 20 lần vẫn chỉ tính 1.
  distinct  tỉ trọng df ở nước này chia cho tổng tỉ trọng df của cả 9 nước. Đây là thứ
            tách "tin nóng toàn cầu" khỏi "điều nước này thật sự quan tâm": từ xuất
            hiện đều ở 9 nước có distinct ≈ 0,11; từ chỉ có ở 1 nước thì ≈ 1,0.
  attention trung bình thứ hạng phần trăm (0..1) của các mục chứa từ, tính TRONG từng
            nguồn rồi mới gộp.
  conc      độ tập trung chủ đề: tỉ lệ các mục chứa từ rơi vào MỘT nhóm chủ đề (không
            tính nhóm OTHER). Đây là thứ tách TỪ CHỨC NĂNG khỏi keyword thật — hai loại
            này có mật độ giống hệt nhau nên ngưỡng tần suất không tách được. Đo thật
            07/09/2026: "nach" có mặt ở 7,1% số mục tiếng Đức, "sachsen" 7,0% — gần như
            bằng nhau; nhưng "sachsen" dồn vào một chủ đề còn "nach" rải khắp 18 nhóm.
  score     = df × distinct × (1 + attention) × conc

Lọc từ chức năng KHÔNG dùng từ điển tay: từ nào có mặt ở hơn `--stop-ratio` (mặc định
12%) số mục CỦA CHÍNH NƯỚC ĐÓ thì coi là từ chức năng và loại. Cách này chạy được cho
mọi ngôn ngữ, kể cả ngôn ngữ chưa ai viết stopword list.

Tách từ: `jieba` [zh] · `janome` [ja] · `pythainlp` [th] — ba hệ chữ không đặt khoảng
trắng giữa từ. Thiếu bộ nào thì script NÓI RA và rơi về n-gram ký tự cho hệ chữ đó,
không im lặng.

CHẠY
    python scripts/trend_keywords.py --date 2026-09-07
    python scripts/trend_keywords.py --since 2026-09-01 --until 2026-09-07 --top 100
    python scripts/trend_keywords.py --date 2026-09-07 --markets DE,CN --stdout

GHI RA
    Audited/market-trends/keywords_<market>_<nhóm>_<kỳ>.csv   mỗi nhóm nền tảng một file
    Audited/market-trends/keywords_<market>_all_<kỳ>.csv      gộp mọi nguồn của nước đó
    Audited/market-trends/keywords_manifest_<kỳ>.md           sổ tay: mẫu số, trần đo được
"""
from __future__ import annotations

import argparse
import csv
import glob
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import registry  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
AUDITED = ROOT / "Audited" / "market-trends"

# Nhóm nền tảng — khai MỘT chỗ. Nguồn lạ rơi vào "khac" và script nói ra.
GROUPS = {
    "search": {"google_trends"},
    "social": {"x_trends", "tiktok", "reddit"},
    "video": {"youtube"},
    "news": {"google_news", "news_outlet", "gdelt"},
    "reference": {"wikipedia"},
}
GROUP_OF = {src: g for g, srcs in GROUPS.items() for src in srcs}

# Nguồn mà MỤC ĐÃ LÀ KEYWORD sẵn — bảng trend, hashtag, tên bài bách khoa, truy vấn.
# Tách từ những mục này là bẻ vụn đúng thứ cần giữ: một trend tên "Sachsen-Anhalt" bị
# tách ra thì không còn là cái người ta đang nói tới. Nguồn văn xuôi (tin báo, tiêu đề
# video) thì ngược lại — phải tách mới ra được từ.
ITEM_IS_KEYWORD = {"x_trends", "google_trends", "wikipedia"}

# Tên nền tảng / từ khung của tiêu đề — có ở mọi chủ đề nên không nói gì về thị trường.
PLATFORM_NOISE = {
    "google", "youtube", "facebook", "instagram", "tiktok", "twitter", "reddit",
    "wikipedia", "telegram", "whatsapp", "shopee", "news", "video", "shorts",
    "official", "live", "full", "the", "and", "for", "with", "này", "được",
    "apos", "quot", "amp", "nbsp", "http", "https",
}

_TOKEN_RE = re.compile(r"[0-9A-Za-zÀ-ɏḀ-ỿ]+", re.U)
_HAN = re.compile(r"[㐀-鿿]")
_KANA = re.compile(r"[぀-ヿ]")
_HANGUL = re.compile(r"[가-힯]")
_THAI = re.compile(r"[฀-๿]")


class Seg:
    """Bộ tách từ cho ba ngôn ngữ không có khoảng trắng. Thiếu thì nói ra."""

    def __init__(self) -> None:
        self.missing: list[str] = []
        self._zh = self._ja = self._th = None
        try:
            import jieba
            jieba.setLogLevel(60)
            self._zh = jieba
        except Exception:
            self.missing.append("jieba [zh]")
        try:
            from janome.tokenizer import Tokenizer
            self._ja = Tokenizer()
        except Exception:
            self.missing.append("janome [ja]")
        try:
            from pythainlp.tokenize import word_tokenize as thai_cut
            self._th = thai_cut
        except Exception:
            self.missing.append("pythainlp [th]")

    @staticmethod
    def _ngram(s: str, n: int = 2) -> list[str]:
        s = re.sub(r"\s+", "", s)
        return [s[i:i + n] for i in range(len(s) - n + 1)]

    def cut(self, text: str, lang: str) -> list[str]:
        text = re.sub(r"&[a-z]{2,6};", " ", text or "")   # &apos; &quot; &amp; …
        text = unicodedata.normalize("NFKC", text)
        latin = [m.group(0).lower() for m in _TOKEN_RE.finditer(text)]
        out: list[str] = list(latin)
        # GHÉP ĐÔI cho chữ viết rời âm tiết. Tiếng Việt viết mỗi âm tiết một "từ" nên token
        # đơn ra toàn mảnh vụn ("việt", "quốc", "tịch"); ghép đôi mới ra đơn vị đọc được
        # ("việt nam", "chủ tịch", "khởi tố"). Cụm rác sinh ra bị lọc ở tầng sau bằng
        # ngưỡng tần suất + độ tập trung chủ đề, nên ghép thừa không hại.
        out += [f"{a} {b}" for a, b in zip(latin, latin[1:]) if len(a) >= 2 and len(b) >= 2]
        cjk = "".join(ch for ch in text if _HAN.search(ch) or _KANA.search(ch))
        thai = "".join(ch for ch in text if _THAI.search(ch) or ch.isspace())
        hangul = "".join(ch if _HANGUL.search(ch) or ch.isspace() else " " for ch in text)

        if cjk:
            if lang == "ja" and self._ja is not None:
                out += [t.surface for t in self._ja.tokenize(cjk)]
            elif self._zh is not None:
                out += list(self._zh.cut(cjk))
            else:
                out += self._ngram(cjk)
        if thai.strip():
            out += self._th(thai) if self._th is not None else self._ngram(thai)
        if hangul.strip():
            out += [w for w in hangul.split() if w]
        return out


def keep(tok: str) -> bool:
    tok = tok.strip()
    if not tok or tok in PLATFORM_NOISE or tok.isdigit():
        return False
    if " " in tok:                       # cụm ghép đôi
        a, b = tok.split(" ", 1)
        return a not in PLATFORM_NOISE and b not in PLATFORM_NOISE and not (a.isdigit() and b.isdigit())
    cjk = bool(_HAN.search(tok) or _KANA.search(tok) or _THAI.search(tok) or _HANGUL.search(tok))
    return len(tok) >= (2 if cjk else 4)


def load_rows(paths: list[Path], markets: set[str] | None) -> list[dict]:
    rows: list[dict] = []
    for p in paths:
        with open(p, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                if str(r.get("is_noise") or "0") == "1":
                    continue
                if str(r.get("probe") or "0") == "1":
                    continue
                if markets and r.get("market") not in markets:
                    continue
                rows.append(r)
    return rows


def pct_rank_within_source(rows: list[dict]) -> dict[int, float]:
    """Thứ hạng phần trăm 0..1 của mỗi mục, tính TRONG từng (thị trường, nguồn).

    Mỗi nguồn một đơn vị (lượt xem · số giờ trên bảng · nhóm độ lớn) nên không so
    thẳng được với nhau; quy về thứ hạng phần trăm rồi mới gộp.
    """
    buckets: dict[tuple, list[tuple[float, int]]] = defaultdict(list)
    for i, r in enumerate(rows):
        try:
            v = float(r.get("volume_value") or 0)
        except ValueError:
            v = 0.0
        if not v:
            try:
                rk = float(r.get("rank") or 0)
                v = 1.0 / rk if rk > 0 else 0.0
            except ValueError:
                v = 0.0
        buckets[(r.get("market"), r.get("source"))].append((v, i))
    out: dict[int, float] = {}
    for items in buckets.values():
        items.sort()
        n = len(items)
        for pos, (_, i) in enumerate(items):
            out[i] = (pos + 1) / n if n > 1 else 0.5
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--date")
    ap.add_argument("--since")
    ap.add_argument("--until")
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--markets")
    ap.add_argument("--top", type=int, default=100)
    ap.add_argument("--min-df", type=int, default=3,
                    help="Bỏ từ xuất hiện ở dưới N mục.")
    ap.add_argument("--stop-ratio", type=float, default=0.10,
                    help="Từ có mặt ở hơn tỉ lệ này số mục CỦA CHÍNH NƯỚC ĐÓ = từ chức năng.")
    ap.add_argument("--min-conc", type=float, default=0.06,
                    help="Bỏ từ có độ tập trung chủ đề dưới mức này (rải đều mọi nhóm = từ chức năng).")
    ap.add_argument("--stdout", action="store_true")
    args = ap.parse_args()

    if args.date:
        lo = hi = args.date
    elif args.since:
        lo, hi = args.since, (args.until or args.since)
    else:
        hi = date.today().isoformat()
        lo = (date.today() - timedelta(days=args.days - 1)).isoformat()
    period = lo if lo == hi else f"{lo}_{hi}"

    paths = [Path(p) for p in sorted(glob.glob(str(AUDITED / "signals_classified_*.csv")))]
    if not paths:
        print("Chưa có bảng đã gán nhãn nào. Chạy scripts/market_trends_build.py trước.")
        return 1

    want = {m.strip().upper() for m in args.markets.split(",")} if args.markets else None
    rows = [r for r in load_rows(paths, want) if lo <= (r.get("date_utc") or "")[:10] <= hi]
    if not rows:
        print(f"Không có dòng nào trong cửa sổ {lo} → {hi}.")
        return 1

    seg = Seg()
    if seg.missing:
        print("  ⚠ THIẾU BỘ TÁCH TỪ: " + " · ".join(seg.missing) +
              " → ngôn ngữ đó rơi về n-gram ký tự, từ rút ra sẽ vụn hơn. Cài: python setup.py")

    attention = pct_rank_within_source(rows)
    locale_of: dict[str, str] = {}
    for code in sorted({r.get("market") for r in rows if r.get("market")}):
        try:
            locale_of[code] = str(registry.market(code).get("locale", "en")).split("-")[0]
        except Exception:
            locale_of[code] = "en"

    df: dict[tuple, Counter] = defaultdict(Counter)
    att: dict[tuple, float] = defaultdict(float)
    topics: dict[tuple, Counter] = defaultdict(Counter)
    example: dict[tuple, dict] = {}
    n_items: Counter = Counter()
    unknown_src: Counter = Counter()

    for i, r in enumerate(rows):
        mkt = r.get("market") or "?"
        src = r.get("source") or "?"
        grp = GROUP_OF.get(src)
        if grp is None:
            unknown_src[src] += 1
            grp = "khac"
        lang = str(r.get("lang") or locale_of.get(mkt, "en")).split("-")[0]
        if src in ITEM_IS_KEYWORD or (src == "tiktok" and "hashtag" in (r.get("source_detail") or "")):
            raw = (r.get("item_norm") or r.get("item_raw") or "").strip().lower()
            toks = {raw} if raw and raw not in PLATFORM_NOISE and len(raw) >= 2 else set()
        else:
            blob = f"{r.get('item_raw', '')} {r.get('context_text', '')}"
            toks = {t for t in seg.cut(blob, lang) if keep(t)}
        a = attention.get(i, 0.5)
        for scope in ((mkt, grp), (mkt, "all")):
            n_items[scope] += 1
            for t in toks:
                df[scope][t] += 1
                att[(scope, t)] += a
                topics[(scope, t)][r.get("topic_primary") or "OTHER"] += 1
                example.setdefault((scope, t), r)

    share: dict[str, dict[str, float]] = {}
    for (mkt, grp), c in df.items():
        if grp != "all":
            continue
        n = max(n_items[(mkt, "all")], 1)
        share[mkt] = {t: v / n for t, v in c.items()}
    tot_share: Counter = Counter()
    for d in share.values():
        for t, v in d.items():
            tot_share[t] += v

    AUDITED.mkdir(parents=True, exist_ok=True)
    written: list[tuple] = []
    for (mkt, grp), c in sorted(df.items()):
        n = n_items[(mkt, grp)]
        out_rows = []
        floor = 1 if grp in ("social", "search", "reference") else args.min_df
        for t, d in c.items():
            if d < floor or d / max(n, 1) > args.stop_ratio:
                continue
            dist = (share.get(mkt, {}).get(t, 0.0) / tot_share[t]) if tot_share.get(t) else 0.0
            a = att[((mkt, grp), t)] / d
            tc = topics[((mkt, grp), t)]
            named = [(c, k) for k, c in tc.items() if k != "OTHER"]
            top_c, top_k = max(named) if named else (0, "OTHER")
            conc = top_c / max(sum(tc.values()), 1)
            if conc < args.min_conc:
                continue
            ex = example[((mkt, grp), t)]
            out_rows.append({
                "market": mkt, "platform_group": grp, "keyword": t,
                "score": round(d * dist * (1 + a) * conc, 3),
                "df": d, "distinct": round(dist, 3), "attention": round(a, 3),
                "conc": round(conc, 3), "topic": top_k,
                "n_items_scanned": n,
                "example_item": (ex.get("item_raw") or "")[:180],
                "example_source": ex.get("source_detail") or ex.get("source") or "",
                "example_date": ex.get("date_utc") or "",
                "example_url": ex.get("url") or "",
            })
        out_rows.sort(key=lambda x: -x["score"])
        out_rows = out_rows[:args.top]
        if not out_rows:
            continue
        out = AUDITED / f"keywords_{mkt}_{grp}_{period}.csv"
        with open(out, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(out_rows[0].keys()))
            w.writeheader()
            w.writerows(out_rows)
        written.append((mkt, grp, len(out_rows), n, out))

    man = AUDITED / f"keywords_manifest_{period}.md"
    with open(man, "w", encoding="utf-8") as fh:
        fh.write(f"# Sổ tay rút keyword — kỳ {lo} → {hi}\n\n")
        fh.write("Cách đọc bảng nằm ở đầu `scripts/trend_keywords.py`. Ba điều tóm tắt: "
                 "đây KHÔNG phải truy vấn tìm kiếm · `score` không so ngang giữa hai nước · "
                 "`attention` chỉ so được trong cùng một nguồn.\n\n")
        fh.write("Bộ tách từ thiếu: "
                 f"{' · '.join(seg.missing) if seg.missing else 'không thiếu cái nào'}\n\n")
        fh.write("| thị trường | nhóm nền tảng | số keyword | số mục đã quét | đạt trần? |\n")
        fh.write("|---|---|---:|---:|---|\n")
        for mkt, grp, k, n, _ in written:
            ok = "có" if k >= args.top else f"KHÔNG — trần đo được là {k}"
            fh.write(f"| {mkt} | {grp} | {k} | {n} | {ok} |\n")
        if unknown_src:
            fh.write(f"\nNguồn chưa khai nhóm (rơi vào `khac`): {dict(unknown_src)}\n")

    print(f"\n{len(written)} bảng keyword · kỳ {lo} → {hi}")
    for mkt, grp, k, n, _ in written:
        flag = "" if k >= args.top else f"   ⚠ trần đo được {k} < {args.top}"
        print(f"  {mkt:3s} {grp:10s} {k:4d} keyword / {n:5d} mục{flag}")
    if unknown_src:
        print(f"  ⚠ nguồn chưa khai nhóm: {dict(unknown_src)}")
    print(f"→ {man}")

    if args.stdout:
        for mkt in sorted({m for m, *_ in written}):
            f = AUDITED / f"keywords_{mkt}_all_{period}.csv"
            if not f.exists():
                continue
            top = list(csv.DictReader(open(f, encoding="utf-8-sig")))[:12]
            print(f"\n== {mkt} — 12 keyword đầu ==")
            for r in top:
                print(f"  {r['score']:>8s}  {r['keyword'][:24]:24s} df={r['df']:>3s} "
                      f"riêng={r['distinct']:>5s}  [{r['topic']}]  {r['example_item'][:52]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
