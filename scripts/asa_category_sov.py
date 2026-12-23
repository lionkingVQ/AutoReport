#!/usr/bin/env python3
"""Thị phần hiển thị (SOV) + hành động bid theo NHÓM TỪ KHOÁ, cấp danh mục nhiều app.

Khác hai script họ hàng:
  - `asa_portfolio_analyze.py` đi theo TỪNG TRUY VẤN lẻ (app nào giữ, app nào lùi);
  - `asa_bid_headroom.py` chỉ trả lời "bid dư bao nhiêu";
  - script này gom truy vấn thành **nhóm đọc được** rồi mới tính SOV và ra hành động, để trả
    lời câu hỏi cấp danh mục: *cả nhà mình đang giữ bao nhiêu phần hiển thị của từng nhóm từ khoá,
    nhóm nào nên tăng bid, nhóm nào nên hạ, chỗ nào các app nhà mình đang đấu nhau.*

Hai trục phân loại độc lập (khai trong `config/keyword_taxonomy.json → portfolio_categories`):
  - **nhóm ngôn ngữ của truy vấn** (JA/ZH/KO/DE/NONE) — gán theo ba bước: truy vấn gọi thẳng tên
    ngôn ngữ → thuật ngữ chỉ thuộc một ngôn ngữ (kỳ thi, hệ chữ, giáo trình) → brand app nhà mình.
    KHÔNG suy từ app đang bid. Truy vấn còn lại (`NONE`) là tập chung, app khác ngôn ngữ tranh nhau;
  - **ý định** (Brand mình / Brand cùng nhà / Brand đối thủ / Công cụ-AI / Luyện thi / Từ điển /
    Dịch / Hệ chữ / Học-Ngữ pháp / Tên ngôn ngữ chung / Khác).
Nhãn brand đọc từ `config/asa_portfolio.json` để không có hai nguồn sự thật.

Thang đo (giữ nguyên quy ước của báo cáo ASA danh mục):
  - SOV nhóm trên MỘT truy vấn = tổng phần hiển thị các app cùng nhà **theo từng ngày** (Apple trả
    dải nên cộng cả cạnh thấp và cạnh cao, chặn ở 100%), rồi bình quân trên số ngày truy vấn đó
    xuất hiện. Lên cấp nhóm: bình quân trên các truy vấn — **mỗi truy vấn một phiếu**.
  - Không trộn độ phổ biến (bậc 1–5 của Apple) thành trọng số: bậc phổ biến KHÔNG phải lượt tìm.
    Thay vào đó xuất thêm cột riêng cho tập truy vấn bậc ≥3 và một file tách theo từng bậc.
  - CPI = chi ÷ **lượt tải mới** (`totalNewDownloads`). avgCPT = chi ÷ lượt bấm.

Đọc: `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/` (do `asa_portfolio_pull.py` sinh).
Ghi:  `Portfolio/Audited/asa-category/`.

CLI:
  python scripts/asa_category_sov.py --product MA --apps MJ,TJ,MA,HJ \
      --window 2026-05-25_2026-08-22 \
      --compare-window 2026-02-24_2026-05-24 --compare-label pop \
      --yoy-window 2025-05-25_2025-08-22 --yoy-label yoy
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from product import portfolio_dir  # noqa: E402

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass

RAW = portfolio_dir("Raw Data", "UA", "Paid Ads", "ASA Portfolio")
OUT = portfolio_dir("Audited", "asa-category", ensure=True)

RANK_ORDER = {"ONE": 1, "TWO": 2, "THREE": 3, "FOUR": 4, "FIVE": 5, "GREATER_THAN_FIVE": 6}


# ---------------------------------------------------------------- cấu hình

def _json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


class Classifier:
    """Gán (ngôn ngữ truy vấn, ý định) cho một truy vấn/từ khoá."""

    def __init__(self, apps: list[str]) -> None:
        tax = _json(ROOT / "config" / "keyword_taxonomy.json")["portfolio_categories"]
        pf = _json(ROOT / "config" / "asa_portfolio.json")
        self.labels = tax["intents"]["labels"]
        self.order = tax["intents"]["order"]
        self.groups = tax["language_groups"]
        self.lang_re = {k: re.compile(v, re.I) for k, v in tax["language_markers"].items()}
        self.domain_re = {k: re.compile(v, re.I)
                          for k, v in tax["domain_markers"].items() if not k.startswith("_")}
        self.intent_re = {k: re.compile(v, re.I) for k, v in tax["intents"]["rules"].items()}
        self.noise_re = re.compile(tax["noise"], re.I)
        self.lang_labels = {k: (v.get("label") or k) for k, v in tax["language_groups"].items()}
        self.lang_labels["NONE"] = "Chung (không nêu ngôn ngữ)"

        owner = pf.get("owner_brand_aliases") or {}
        sib = pf.get("sibling_brand_aliases") or {}
        # App trong nhóm đang phân tích = brand của mình; app cùng nhà ngoài nhóm = sibling.
        own_pat = [v for k, v in owner.items() if k in apps] + [v for k, v in sib.items() if k in apps]
        sib_pat = [v for k, v in owner.items() if k not in apps] + [v for k, v in sib.items() if k not in apps]
        self.own_re = re.compile("|".join(own_pat), re.I) if own_pat else None
        self.sib_re = re.compile("|".join(sib_pat), re.I) if sib_pat else None
        self.rival_re = re.compile(pf.get("rival_brand_terms") or r"(?!x)x", re.I)
        # Gồm cả sibling_brand_aliases: mọi app ngoài nhóm tiếng Nhật đều khai ở sổ sibling, nên
        # bản cũ chỉ đọc `owner` làm cột brand của app trống trơn với các nhóm KO/ZH/DE.
        self.brand_of = {k: re.compile(v, re.I)
                         for k, v in {**owner, **sib}.items() if k in apps}
        # Brand app nhà mình → ngôn ngữ của app đó (dùng khi truy vấn brand không nêu ngôn ngữ).
        self.brand_lang = [(re.compile(v, re.I), self.lang_of_app(k))
                           for k, v in list(owner.items()) + list(sib.items())]
        self._cache: dict[str, tuple[str, str, str]] = {}

    def lang_of_app(self, code: str) -> str:
        for g, spec in self.groups.items():
            if code in (spec.get("apps") or []):
                return g
        return "?"

    def classify(self, term: str) -> tuple[str, str, str]:
        """→ (nhóm ngôn ngữ, cách gán ngôn ngữ, nhóm ý định).

        Thứ tự gán ngôn ngữ: gọi thẳng tên ngôn ngữ → thuật ngữ riêng của ngôn ngữ → brand app
        nhà mình → CHUNG. Truy vấn ở nhóm CHUNG (kiểu "từ điển", "học online") là tập mà app
        khác ngôn ngữ có thể tranh nhau — tách riêng chứ không nhồi vào nhóm nào.
        """
        t = (term or "").strip()
        if not t:
            return "NONE", "không xác định", "Other"
        hit = self._cache.get(t)
        if hit:
            return hit
        lang, how = "NONE", "không xác định"
        for code, rx in self.lang_re.items():
            if rx.search(t):
                lang, how = code, "gọi tên ngôn ngữ"
                break
        if lang == "NONE":
            for code, rx in self.domain_re.items():
                if rx.search(t):
                    lang, how = code, "thuật ngữ riêng"
                    break
        intent = "Other"
        if self.noise_re.search(t):
            intent = "Other"
        elif self.own_re is not None and self.own_re.search(t):
            intent = "BrandOwn"
        elif self.sib_re is not None and self.sib_re.search(t):
            intent = "BrandSibling"
        elif self.rival_re.search(t):
            intent = "BrandRival"
        else:
            for name in self.order:
                rx = self.intent_re.get(name)
                if rx is not None and rx.search(t):
                    intent = name
                    break
            else:
                intent = "GenericLang" if lang != "NONE" else "Other"
        if lang == "NONE" and intent in ("BrandOwn", "BrandSibling"):
            for rx, blang in self.brand_lang:
                if blang not in ("", "?") and rx.search(t):
                    lang, how = blang, "brand app nhà mình"
                    break
        out = (lang, how, intent)
        self._cache[t] = out
        return out

    def brand_owner(self, term: str) -> str:
        """Truy vấn brand này là brand của app nào (mã app) — rỗng nếu không phải brand nhà mình."""
        for code, rx in self.brand_of.items():
            if rx.search(term or ""):
                return code
        return ""


# ---------------------------------------------------------------- đọc dữ liệu

def _num(v: Any) -> float:
    try:
        return float(str(v).replace(",", "").strip() or 0)
    except Exception:  # noqa: BLE001
        return 0.0


def _read(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def _suffix(label: str) -> str:
    return f"_{label}" if label else ""


def sov_path(code_tag: str, window: str, label: str) -> Path:
    return RAW / f"asa_pf_sov_{code_tag}_{window}{_suffix(label)}.csv"


def kw_path(code_tag: str, window: str, label: str) -> Path:
    return RAW / f"asa_pf_keywords_{code_tag}_{window}{_suffix(label)}.csv"


def camp_path(code_tag: str, window: str, label: str) -> Path:
    return RAW / f"asa_pf_campaign_daily_{code_tag}_{window}{_suffix(label)}.csv"


def raw_tag(apps: list[str]) -> str:
    """Tên cụm trong tên file bản thô — dò theo TẬP app, không theo thứ tự gõ.

    Bản kéo đặt tên bằng đúng thứ tự gõ ở --apps (`MTK_HKR`), nên gõ `--apps HKR,MTK` sẽ không tìm
    thấy gì mà cũng không báo lỗi — chỉ ra bảng rỗng. Dò theo tập app thì thứ tự hết là bẫy.
    """
    want = set(apps)
    for p in sorted(RAW.glob("asa_pf_campaigns_*.csv")):  # agnostic-ok: dò cụm bản thô theo TẬP mã app ghi trong tên file (so khớp bằng set, không đọc nhầm sản phẩm khác)
        t = p.stem[len("asa_pf_campaigns_"):].split("_pop")[0].split("_yoy")[0]
        if set(t.split("_")) == want:
            return t
    return "_".join(apps)


def group_token(apps: list[str], cls) -> str:
    """Token nhận dạng NHÓM trong tên file kết quả.

    Dùng mã nhóm ngôn ngữ khi cả cụm cùng một nhóm (thường xuyên), vì báo cáo danh mục đọc theo
    nhóm ngôn ngữ. Trước 25/08/2026 file ra chỉ mang tên kỳ, nên chạy cụm thứ hai GHI ĐÈ kết quả
    của cụm thứ nhất — và trang báo cáo hiện bảng của nhóm tiếng Nhật dưới nhãn của mọi nhóm khác.
    """
    langs = {cls.lang_of_app(a) for a in apps} - {"?"}
    return next(iter(langs)) if len(langs) == 1 else "_".join(sorted(apps))


def _win_of(name: str, kind: str, code_tag: str) -> tuple | None:
    """Đọc cửa sổ ngày từ tên file asa_pf_<kind>_<tag>_<từ>_<đến>[_nhãn].csv."""
    m = re.search(rf"asa_pf_{re.escape(kind)}_{re.escape(code_tag)}_(\d{{4}}-\d{{2}}-\d{{2}})_"
                  rf"(\d{{4}}-\d{{2}}-\d{{2}})", name)
    return (m.group(1), m.group(2)) if m else None


def read_window_super(kind: str, apps: list[str], window: str, label: str, date_col: str) -> list:
    """Đọc từ bản kéo GỘP: file có tập app CHỨA nhóm này, rồi lọc lấy đúng app của nhóm.

    Vì sao có đường này: Apple chặn nhịp rất chặt ở endpoint báo cáo tuỳ biến (thị phần hiển thị) —
    lượt kéo 25/08/2026 ăn 15 lần HTTP 429. Kéo một bản GỘP cho cả danh mục thì mỗi cửa sổ chỉ tốn
    2 lượt tạo báo cáo thay vì 10, và mỗi nhóm vẫn có đúng số của mình.
    """
    want = set(apps)
    best = None
    for p in sorted(RAW.glob(f"asa_pf_{kind}_*.csv")):  # agnostic-ok: dò cụm bản thô theo TẬP mã app ghi trong tên file (so khớp bằng set, không đọc nhầm sản phẩm khác)
        stem = p.stem[len(f"asa_pf_{kind}_"):]
        for suf in ("_pop", "_yoy"):
            stem = stem.replace(suf, "")
        m = re.search(r"^(.*)_(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})$", stem)
        if not m:
            continue
        t, lo, hi = m.group(1), m.group(2), m.group(3)
        tag_apps = set(t.split("_"))
        if not want < tag_apps:          # phải là TẬP CHA thật sự, tập bằng nhau đã xử ở trên
            continue
        w_lo, w_hi = window.split("_")
        if not (lo <= w_lo and hi >= w_hi):
            continue
        rows = [r for r in _read(p) if (r.get("app_code") or "") in want]
        rows = [r for r in rows if w_lo <= str(r.get(date_col) or "")[:10] <= w_hi]
        if rows and (best is None or len(rows) > len(best[1])):
            best = (p, rows)
    if not best:
        return []
    print(f"  ↳ lấy {kind} cho nhóm {'+'.join(sorted(want))} từ bản kéo gộp {best[0].name} "
          f"({len(best[1])} dòng)")
    return best[1]


def read_window(kind: str, code_tag: str, window: str, label: str, date_col: str) -> list[dict]:
    """Đọc bản kéo cho ĐÚNG cửa sổ; không có thì cắt từ bản kéo rộng hơn theo ngày.

    Trả list dòng đã lọc theo [từ, đến] của `window`. Không có nguồn nào phủ được → list rỗng.
    """
    exact = RAW / f"asa_pf_{kind}_{code_tag}_{window}{_suffix(label)}.csv"
    if exact.exists():
        rows = _read(exact)
        if rows:
            return rows
        # File RỖNG (bản kéo bị nhà nền tảng chặn giữa đường) không được che mất bản kéo rộng
        # đang có sẵn — nếu không, kỳ này im lặng ra 0 dòng.
        print(f"  ↳ {exact.name} rỗng — tìm bản kéo rộng hơn để cắt")
    want = _win_of(f"asa_pf_{kind}_{code_tag}_{window}", kind, code_tag)
    if not want:
        return []
    lo, hi = want
    best, best_span = None, None
    for p in RAW.glob(f"asa_pf_{kind}_{code_tag}_*.csv"):
        w = _win_of(p.name, kind, code_tag)
        if not w or not (w[0] <= lo and w[1] >= hi):
            continue
        rows = _read(p)
        if not rows or date_col not in rows[0]:
            continue
        days = {str(r.get(date_col) or "")[:10] for r in rows}
        days = {d for d in days if d}
        in_win = {d for d in days if lo <= d <= hi}
        # phải là độ hạt NGÀY: có ít nhất 20 mốc khác nhau trong cửa sổ cần lấy
        if len(in_win) < 20:
            continue
        span = len(days)
        if best is None or span < best_span:
            best, best_span = (p, rows, in_win), span
    if not best:
        return []
    p, rows, in_win = best
    out = [r for r in rows if lo <= str(r.get(date_col) or "")[:10] <= hi]
    print(f"  ↳ cắt {kind} cho kỳ {window} từ {p.name} ({len(in_win)} ngày, {len(out)} dòng)")
    return out


# ---------------------------------------------------------------- SOV theo truy vấn

def term_level_sov(rows: list[dict[str, str]], cls: Classifier) -> dict[tuple[str, str], dict]:
    """(thị trường, truy vấn) → chỉ số SOV nhóm, bình quân theo ngày truy vấn xuất hiện."""
    per_day: dict[tuple[str, str], dict[str, dict]] = defaultdict(lambda: defaultdict(dict))
    for r in rows:
        mkt = (r.get("countryOrRegion") or "").upper()
        term = (r.get("searchTerm") or "").strip()
        if not mkt or not term:
            continue
        day = (r.get("date") or "")[:10]
        code = r.get("app_code") or ""
        per_day[(mkt, term)][day][code] = {
            "low": _num(r.get("lowImpressionShare")),
            "high": _num(r.get("highImpressionShare")),
            "rank": RANK_ORDER.get((r.get("rank") or "").upper(), 9),
            "pop": _num(r.get("searchPopularity")),
        }

    out: dict[tuple[str, str], dict] = {}
    for key, days in per_day.items():
        lows, mids, highs, ranks, napps, pops = [], [], [], [], [], []
        contested = 0
        rank1 = 0
        apps: set[str] = set()
        for _day, per_app in days.items():
            lo = min(1.0, sum(v["low"] for v in per_app.values()))
            hi = min(1.0, sum(v["high"] for v in per_app.values()))
            lows.append(lo)
            highs.append(hi)
            mids.append((lo + hi) / 2)
            best = min((v["rank"] for v in per_app.values()), default=9)
            ranks.append(best)
            if best == 1:
                rank1 += 1
            live = [c for c, v in per_app.items() if v["high"] > 0]
            napps.append(len(live))
            apps.update(live)
            if len([c for c, v in per_app.items() if (v["low"] + v["high"]) / 2 >= 0.05]) >= 2:
                contested += 1
            pops.extend(v["pop"] for v in per_app.values() if v["pop"])
        lang, how, intent = cls.classify(key[1])
        out[key] = {
            "market": key[0],
            "term": key[1],
            "lang": lang,
            "how": how,
            "intent": intent,
            "days": len(days),
            "sov_low": statistics.fmean(lows),
            "sov_mid": statistics.fmean(mids),
            "sov_high": statistics.fmean(highs),
            "best_rank_avg": statistics.fmean(ranks),
            "rank1_day_share": rank1 / len(days),
            "apps": sorted(apps),
            "n_apps_avg": statistics.fmean(napps),
            "contested_day_share": contested / len(days),
            "pop_tier": int(statistics.median(pops)) if pops else 0,
            "pop_tier_max": int(max(pops)) if pops else 0,
        }
    return out


# ---------------------------------------------------------------- tiền theo nhóm

KW_METRICS = ("impressions", "taps", "localSpend", "tapInstalls", "totalInstalls",
              "tapNewDownloads", "totalNewDownloads")


def keyword_rollup(rows: list[dict[str, str]], cls: Classifier) -> dict:
    """Gộp dòng từ khoá (theo ngày) thành 3 mức: nhóm, (nhóm×app), (từ khoá×app)."""
    cell: dict[tuple, dict] = defaultdict(lambda: defaultdict(float))
    cell_app: dict[tuple, dict] = defaultdict(lambda: defaultdict(float))
    kw_app: dict[tuple, dict] = defaultdict(lambda: defaultdict(float))
    kw_meta: dict[tuple, dict] = {}
    market_tot: dict[str, dict] = defaultdict(lambda: defaultdict(float))
    for r in rows:
        mkt = (r.get("market") or "").upper()
        code = r.get("app_code") or ""
        kw = (r.get("keyword") or "").strip()
        if not mkt or not code:
            continue
        lang, how, intent = cls.classify(kw)
        c = (mkt, lang, intent)
        for m in KW_METRICS:
            v = _num(r.get(m))
            cell[c][m] += v
            cell_app[(mkt, lang, intent, code)][m] += v
            kw_app[(mkt, kw.lower(), code)][m] += v
            market_tot[mkt][m] += v
        meta = kw_meta.setdefault((mkt, kw.lower(), code), {
            "keyword": kw, "market": mkt, "app": code, "lang": lang, "intent": intent,
            "matchType": r.get("matchType") or "", "bid": 0.0,
            "campaigns": set(), "adgroups": set(),
        })
        if (r.get("keywordStatus") or "").upper() == "RUNNING":
            meta["bid"] = max(meta["bid"], _num(r.get("bidAmount")))
        meta["campaigns"].add(r.get("campaignName") or "")
        meta["adgroups"].add(r.get("adGroupName") or "")
    return {"cell": cell, "cell_app": cell_app, "kw_app": kw_app,
            "kw_meta": kw_meta, "market": market_tot}


def cpi(d: dict) -> float | None:
    nd = d.get("totalNewDownloads") or 0
    return (d.get("localSpend") or 0) / nd if nd else None


def cpt(d: dict) -> float | None:
    t = d.get("taps") or 0
    return (d.get("localSpend") or 0) / t if t else None


def paired_sov(ts: list[dict], other: dict) -> tuple[int, float, float] | None:
    """SOV bình quân kỳ này vs kỳ so sánh, CHỈ trên các truy vấn có mặt ở cả hai kỳ."""
    pairs = [(t, other[(t["market"], t["term"])]) for t in ts
             if (t["market"], t["term"]) in other]
    if not pairs:
        return None
    return (len(pairs),
            statistics.fmean([a["sov_mid"] for a, _b in pairs]),
            statistics.fmean([b["sov_mid"] for _a, b in pairs]))


def pct(cur: float | None, prev: float | None) -> str:
    if cur is None or prev in (None, 0):
        return ""
    return f"{(cur - prev) / prev * 100:+.1f}"


# ---------------------------------------------------------------- xuất file

def write_csv(path: Path, rows: list[dict], fields: list[str] | None = None) -> None:
    """Ghi CSV; `fields` để trống thì lấy khoá của dòng đầu.

    NHÓM MỘT APP KHÔNG CÓ CHỒNG LẤN, VÀ ĐÓ LÀ SỰ THẬT CHỨ KHÔNG PHẢI LỖI. Bản trước gọi
    `list(rows[0].keys())` ở SÁU chỗ, nên nhóm tiếng Đức (đúng một app: không có app thứ hai để
    đấu từ khoá) làm `IndexError` ở bảng chồng lấn — và nó nổ SAU khi ba bảng thị phần đã ghi
    xong, tức bộ dựng báo cáo đọc được một phần rồi kết luận "nhóm này chưa kéo". Nay bảng rỗng
    ghi ra file CHỈ CÓ HEADER (khi biết được cột) hoặc file trống, và in ra `0 dòng` — "rỗng" và
    "chưa kéo" là hai chuyện khác nhau, file phải nói ra cái nào.
    """
    if fields is None:
        fields = list(rows[0].keys()) if rows else []
    if not fields:
        path.write_text("", encoding="utf-8")
        print(f"  → {path.name}: 0 dòng (nhóm này không có dòng nào cho bảng đó)")
        return
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print(f"  → {path.name}: {len(rows)} dòng")


def f3(x: float | None) -> str:
    return "" if x is None else f"{x:.3f}"


def f2(x: float | None) -> str:
    return "" if x is None else f"{x:.2f}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (chỉ để giải phạm vi đường dẫn; dữ liệu là cấp danh mục)")
    ap.add_argument("--apps", required=True, help="Mã app trong nhóm, vd MJ,TJ,MA,HJ")
    ap.add_argument("--window", required=True, help="vd 2026-05-25_2026-08-22")
    ap.add_argument("--compare-window")
    ap.add_argument("--compare-label", default="pop")
    ap.add_argument("--yoy-window")
    ap.add_argument("--yoy-label", default="yoy")
    ap.add_argument("--min-spend", type=float, default=20.0,
                    help="Chi tối thiểu trong kỳ để một dòng từ khoá được ra hành động (USD)")
    args = ap.parse_args()

    apps = [a.strip().upper() for a in args.apps.split(",") if a.strip()]
    cls = Classifier(apps)
    code_tag = raw_tag(apps)
    gtok = group_token(apps, cls)
    group_langs = {cls.lang_of_app(a) for a in apps}
    print(f"  cụm bản thô: {code_tag} · token nhóm cho file kết quả: {gtok}")

    print(f"[1] Đọc dữ liệu — nhóm {', '.join(apps)} · kỳ {args.window}")
    sov_cur = (read_window("sov", code_tag, args.window, "", "date")
               or read_window_super("sov", apps, args.window, "", "date"))
    kw_cur = read_window("keywords", code_tag, args.window, "", "period_start")
    camp_cur = read_window("campaign_daily", code_tag, args.window, "", "date")
    if not sov_cur or not kw_cur:
        raise SystemExit(f"Thiếu dữ liệu kỳ chính trong {RAW}")
    print(f"  SOV {len(sov_cur)} dòng · từ khoá {len(kw_cur)} dòng · campaign/ngày {len(camp_cur)} dòng")

    sov_pop = ((read_window("sov", code_tag, args.compare_window, args.compare_label, "date")
                or read_window_super("sov", apps, args.compare_window, args.compare_label, "date"))
               if args.compare_window else [])
    kw_pop = (read_window("keywords", code_tag, args.compare_window, args.compare_label, "period_start")
              if args.compare_window else [])
    sov_yoy = ((read_window("sov", code_tag, args.yoy_window, args.yoy_label, "date")
                or read_window_super("sov", apps, args.yoy_window, args.yoy_label, "date"))
               if args.yoy_window else [])
    kw_yoy = (read_window("keywords", code_tag, args.yoy_window, args.yoy_label, "period_start")
              if args.yoy_window else [])

    terms = term_level_sov(sov_cur, cls)
    terms_pop = term_level_sov(sov_pop, cls) if sov_pop else {}
    terms_yoy = term_level_sov(sov_yoy, cls) if sov_yoy else {}
    roll = keyword_rollup(kw_cur, cls)
    roll_pop = keyword_rollup(kw_pop, cls) if kw_pop else None
    roll_yoy = keyword_rollup(kw_yoy, cls) if kw_yoy else None

    # ---------- đối soát: chi cấp từ khoá so với chi cấp campaign
    kw_spend = sum(v["localSpend"] for v in roll["cell"].values())
    camp_spend = sum(_num(r.get("localSpend")) for r in camp_cur)
    cov = kw_spend / camp_spend if camp_spend else 0
    print(f"[2] Đối soát chi: từ khoá {kw_spend:,.0f} / campaign {camp_spend:,.0f} = {cov:.1%} "
          f"(phần thiếu là campaign không chạy theo từ khoá: Discovery/Search Match/CPP)")

    # ---------- 1. SOV theo nhóm (thị trường × ngôn ngữ truy vấn × ý định)
    print("[3] Thị phần hiển thị theo nhóm từ khoá")
    def agg_terms(src: dict, keyf) -> dict:
        g: dict[tuple, list] = defaultdict(list)
        for t in src.values():
            g[keyf(t)].append(t)
        return g

    cur_g = agg_terms(terms, lambda t: (t["market"], t["lang"], t["intent"]))
    pop_g = agg_terms(terms_pop, lambda t: (t["market"], t["lang"], t["intent"])) if terms_pop else {}
    yoy_g = agg_terms(terms_yoy, lambda t: (t["market"], t["lang"], t["intent"])) if terms_yoy else {}

    rows1 = []
    for key, ts in sorted(cur_g.items(), key=lambda kv: -sum(
            roll["cell"].get(kv[0], {}).get("localSpend", 0) for _ in [0])):
        mkt, lang, intent = key
        money = roll["cell"].get(key, {})
        hi = [t for t in ts if t["pop_tier"] >= 3]
        m_pop = (roll_pop or {}).get("cell", {}).get(key, {}) if roll_pop else {}
        m_yoy = (roll_yoy or {}).get("cell", {}).get(key, {}) if roll_yoy else {}
        rows1.append({
            "market": mkt,
            "nhom_ngon_ngu": lang,
            "nhan_ngon_ngu": cls.lang_labels.get(lang, lang),
            "nhom_y_dinh": intent,
            "nhan_y_dinh": cls.labels.get(intent, intent),
            "so_truy_van": len(ts),
            "so_truy_van_pho_bien_3+": len(hi),
            "sov_san": f3(statistics.fmean([t["sov_low"] for t in ts])),
            "sov_giua": f3(statistics.fmean([t["sov_mid"] for t in ts])),
            "sov_tran": f3(statistics.fmean([t["sov_high"] for t in ts])),
            "sov_giua_pho_bien_3+": f3(statistics.fmean([t["sov_mid"] for t in hi])) if hi else "",
            "ty_le_truy_van_hang_1": f3(statistics.fmean([t["rank1_day_share"] for t in ts])),
            "ty_le_truy_van_2_app_tro_len": f3(
                sum(1 for t in ts if t["contested_day_share"] >= 1 / 3) / len(ts)),
            "so_app_binh_quan": f2(statistics.fmean([t["n_apps_avg"] for t in ts])),
            "so_truy_van_ghep_lien_ky": (pr[0] if (pr := paired_sov(ts, terms_pop)) else 0),
            "sov_giua_tap_ghep_lien_ky": f3(pr[1]) if pr else "",
            "sov_giua_lien_ky": f3(pr[2]) if pr else "",
            "so_truy_van_ghep_cung_ky": (yr[0] if (yr := paired_sov(ts, terms_yoy)) else 0),
            "sov_giua_tap_ghep_cung_ky": f3(yr[1]) if yr else "",
            "sov_giua_cung_ky_nam_truoc": f3(yr[2]) if yr else "",
            "chi_usd": f2(money.get("localSpend")),
            "hien_thi": int(money.get("impressions", 0)),
            "luot_bam": int(money.get("taps", 0)),
            "tai_moi": int(money.get("totalNewDownloads", 0)),
            "cpi_moi": f3(cpi(money)) if money else "",
            "gia_bam": f3(cpt(money)) if money else "",
            "chi_lien_ky": f2(m_pop.get("localSpend")) if m_pop else "",
            "cpi_lien_ky": f3(cpi(m_pop)) if m_pop else "",
            "delta_chi_lien_ky_pct": pct(money.get("localSpend"), m_pop.get("localSpend")) if m_pop else "",
            "delta_cpi_lien_ky_pct": pct(cpi(money), cpi(m_pop)) if m_pop else "",
            "chi_cung_ky_nam_truoc": f2(m_yoy.get("localSpend")) if m_yoy else "",
            "delta_cpi_cung_ky_pct": pct(cpi(money), cpi(m_yoy)) if m_yoy else "",
        })
    rows1.sort(key=lambda r: -_num(r["chi_usd"]))
    write_csv(OUT / f"sov_by_category_{gtok}_{args.window}.csv", rows1)

    # ---------- 2. SOV theo bậc phổ biến (không trộn trọng số)
    rows2 = []
    by_tier = agg_terms(terms, lambda t: (t["market"], t["lang"], t["intent"], t["pop_tier"]))
    for (mkt, lang, intent, tier), ts in sorted(by_tier.items()):
        rows2.append({
            "market": mkt, "nhom_ngon_ngu": lang,
            "nhan_ngon_ngu": cls.lang_labels.get(lang, lang), "nhom_y_dinh": intent,
            "nhan_y_dinh": cls.labels.get(intent, intent),
            "bac_pho_bien": tier, "so_truy_van": len(ts),
            "sov_san": f3(statistics.fmean([t["sov_low"] for t in ts])),
            "sov_giua": f3(statistics.fmean([t["sov_mid"] for t in ts])),
            "sov_tran": f3(statistics.fmean([t["sov_high"] for t in ts])),
            "ty_le_hang_1": f3(statistics.fmean([t["rank1_day_share"] for t in ts])),
        })
    write_csv(OUT / f"sov_by_popularity_{gtok}_{args.window}.csv", rows2)

    # ---------- 2b. Tổng theo thị trường × nhóm ngôn ngữ (số đầu bảng)
    rows2b = []
    by_mkt = agg_terms(terms, lambda t: (t["market"], t["lang"]))
    by_mkt_pop = agg_terms(terms_pop, lambda t: (t["market"], t["lang"])) if terms_pop else {}
    by_mkt_yoy = agg_terms(terms_yoy, lambda t: (t["market"], t["lang"])) if terms_yoy else {}
    money_mkt: dict[tuple, dict] = defaultdict(lambda: defaultdict(float))
    for (mkt, lang, _intent), met in roll["cell"].items():
        for k, v in met.items():
            money_mkt[(mkt, lang)][k] += v
    money_mkt_pop: dict[tuple, dict] = defaultdict(lambda: defaultdict(float))
    if roll_pop:
        for (mkt, lang, _intent), met in roll_pop["cell"].items():
            for k, v in met.items():
                money_mkt_pop[(mkt, lang)][k] += v
    for key, ts in by_mkt.items():
        mkt, lang = key
        money = money_mkt.get(key, {})
        mprev = money_mkt_pop.get(key, {})
        hi = [t for t in ts if t["pop_tier"] >= 3]
        rows2b.append({
            "market": mkt, "nhom_ngon_ngu": lang,
            "nhan_ngon_ngu": cls.lang_labels.get(lang, lang),
            "so_truy_van": len(ts), "so_truy_van_pho_bien_3+": len(hi),
            "sov_san": f3(statistics.fmean([t["sov_low"] for t in ts])),
            "sov_giua": f3(statistics.fmean([t["sov_mid"] for t in ts])),
            "sov_tran": f3(statistics.fmean([t["sov_high"] for t in ts])),
            "sov_giua_pho_bien_3+": f3(statistics.fmean([t["sov_mid"] for t in hi])) if hi else "",
            "so_truy_van_ghep_lien_ky": (pr[0] if (pr := paired_sov(ts, terms_pop)) else 0),
            "sov_giua_tap_ghep_lien_ky": f3(pr[1]) if pr else "",
            "sov_giua_lien_ky": f3(pr[2]) if pr else "",
            "so_truy_van_ghep_cung_ky": (yr[0] if (yr := paired_sov(ts, terms_yoy)) else 0),
            "sov_giua_tap_ghep_cung_ky": f3(yr[1]) if yr else "",
            "sov_giua_cung_ky_nam_truoc": f3(yr[2]) if yr else "",
            "ty_le_truy_van_hang_1": f3(statistics.fmean([t["rank1_day_share"] for t in ts])),
            "ty_le_truy_van_2_app_tro_len": f3(
                sum(1 for t in ts if t["contested_day_share"] >= 1 / 3) / len(ts)),
            "chi_usd": f2(money.get("localSpend")) if money else "",
            "tai_moi": int(money.get("totalNewDownloads", 0)),
            "cpi_moi": f3(cpi(money)) if money else "",
            "chi_lien_ky": f2(mprev.get("localSpend")) if mprev else "",
            "delta_chi_lien_ky_pct": pct(money.get("localSpend"), mprev.get("localSpend")) if mprev else "",
            "delta_cpi_lien_ky_pct": pct(cpi(money), cpi(mprev)) if mprev else "",
        })
    rows2b.sort(key=lambda r: -_num(r["chi_usd"]))
    write_csv(OUT / f"sov_by_market_{gtok}_{args.window}.csv", rows2b, list(rows2b[0].keys()))

    # ---------- 3. Chồng lấn nội bộ — theo TỪ KHOÁ (tiền, chính xác)
    print("[4] Chồng lấn nội bộ")
    by_kw: dict[tuple, list] = defaultdict(list)
    for (mkt, kwl, code), met in roll["kw_app"].items():
        by_kw[(mkt, kwl)].append((code, met))
    rows3 = []
    for (mkt, kwl), items in by_kw.items():
        live = [(c, m) for c, m in items if m.get("localSpend", 0) > 0]
        if len(live) < 2:
            continue
        meta = next((v for k, v in roll["kw_meta"].items() if k[0] == mkt and k[1] == kwl), {})
        tot = sum(m["localSpend"] for _, m in live)
        with_cpi = [(c, m, cpi(m)) for c, m in live if cpi(m) is not None]
        best = min(with_cpi, key=lambda x: x[2]) if with_cpi else None
        worst = max(with_cpi, key=lambda x: x[2]) if with_cpi else None
        term_sov = terms.get((mkt, meta.get("keyword", "")))
        saving = 0.0
        enough = False
        if best and worst and worst[0] != best[0] and worst[2] and best[2]:
            # Nhánh RẺ cũng phải đủ mẫu: CPI của một nhánh chi lẻ luôn thấp giả tạo vì nó chỉ
            # nhặt phần hiển thị rẻ. Không kiểm phía này thì "tiền treo" là con số tưởng tượng.
            bm = best[1]
            enough = (bm["localSpend"] >= 50 and bm["totalNewDownloads"] >= 20
                      and (bm["localSpend"] / tot if tot else 0) >= 0.20)
            if enough:
                saving = worst[1]["localSpend"] * max(0.0, 1 - best[2] / worst[2])
        rows3.append({
            "market": mkt,
            "tu_khoa": meta.get("keyword", kwl),
            "nhom_ngon_ngu": meta.get("lang", ""),
            "nhom_y_dinh": meta.get("intent", ""),
            "nhan_y_dinh": cls.labels.get(meta.get("intent", ""), ""),
            "so_app_cung_nha": len(live),
            "cac_app": "+".join(sorted(c for c, _ in live)),
            "chi_tong_usd": f2(tot),
            "app_re_nhat": best[0] if best else "",
            "cpi_re_nhat": f3(best[2]) if best else "",
            "app_dat_nhat": worst[0] if worst else "",
            "cpi_dat_nhat": f3(worst[2]) if worst else "",
            "chenh_cpi_pct": pct(worst[2], best[2]) if best and worst else "",
            "tien_treo_usd": f2(saving),
            "nhanh_re_du_mau": "có" if enough else "không",
            "chi_nhanh_re_usd": f2(best[1]["localSpend"]) if best else "",
            "tai_moi_nhanh_re": int(best[1]["totalNewDownloads"]) if best else 0,
            "sov_nhom_truy_van": f3(term_sov["sov_mid"]) if term_sov else "",
            "chi_tiet_theo_app": " | ".join(
                f"{c}:{m['localSpend']:.0f}$/{int(m['totalNewDownloads'])}tải"
                + (f"/CPI {cpi(m):.2f}" if cpi(m) is not None else "")
                for c, m in sorted(live, key=lambda x: -x[1]["localSpend"])),
        })
    rows3.sort(key=lambda r: -_num(r["tien_treo_usd"]))
    write_csv(OUT / f"overlap_by_keyword_{gtok}_{args.window}.csv", rows3)

    # ---------- 4. Chồng lấn theo HIỂN THỊ (truy vấn có ≥2 app cùng xuất hiện)
    rows4 = []
    for t in terms.values():
        if t["contested_day_share"] < 1 / 3 or len(t["apps"]) < 2:
            continue
        rows4.append({
            "market": t["market"], "truy_van": t["term"],
            "nhom_ngon_ngu": t["lang"], "cach_gan_ngon_ngu": t["how"], "nhom_y_dinh": t["intent"],
            "nhan_y_dinh": cls.labels.get(t["intent"], t["intent"]),
            "bac_pho_bien": t["pop_tier"], "bac_cao_nhat": t["pop_tier_max"], "so_ngay": t["days"],
            "cac_app": "+".join(t["apps"]), "so_app_binh_quan": f2(t["n_apps_avg"]),
            "ty_le_ngay_co_2_app": f3(t["contested_day_share"]),
            "sov_nhom_giua": f3(t["sov_mid"]),
            "brand_cua_app": cls.brand_owner(t["term"]),
        })
    rows4.sort(key=lambda r: (-_num(r["sov_nhom_giua"]), r["market"]))
    write_csv(OUT / f"overlap_by_searchterm_{gtok}_{args.window}.csv", rows4)

    # ---------- 5. Vùng trắng: truy vấn phổ biến mà nhóm giữ ít hiển thị
    rows5 = []
    for t in terms.values():
        if t["pop_tier"] < 3 or t["sov_mid"] >= 0.5 or t["days"] < 7:
            continue
        if t["intent"] == "BrandRival":
            kind = "brand đối thủ"
        elif t["intent"] in ("BrandOwn", "BrandSibling"):
            kind = "brand nhà mình"
        elif t["lang"] in group_langs:
            kind = "trong nhóm ngôn ngữ"
        elif t["lang"] == "NONE":
            kind = "nhóm chung"
        else:
            kind = "ngoài nhóm ngôn ngữ"
        money = roll["kw_app"]
        spent = sum(m.get("localSpend", 0) for (mkt, kwl, _c), m in money.items()
                    if mkt == t["market"] and kwl == t["term"].lower())
        newdl = sum(m.get("totalNewDownloads", 0) for (mkt, kwl, _c), m in money.items()
                    if mkt == t["market"] and kwl == t["term"].lower())
        rows5.append({
            "loai_co_hoi": kind,
            "market": t["market"], "truy_van": t["term"],
            "nhom_ngon_ngu": t["lang"], "cach_gan_ngon_ngu": t["how"], "nhom_y_dinh": t["intent"],
            "nhan_y_dinh": cls.labels.get(t["intent"], t["intent"]),
            "bac_pho_bien": t["pop_tier"], "bac_cao_nhat": t["pop_tier_max"],
            "so_ngay_xuat_hien": t["days"],
            "sov_nhom_giua": f3(t["sov_mid"]), "hang_binh_quan": f2(t["best_rank_avg"]),
            "cac_app_dang_chay": "+".join(t["apps"]),
            "co_tu_khoa_dung_ten_nay": "có" if spent > 0 else "không",
            "chi_usd_tu_khoa_trung_ten": f2(spent),
            "tai_moi_tu_khoa_trung_ten": int(newdl),
            "cpi_tu_khoa_trung_ten": f3(spent / newdl) if newdl else "",
        })
    kind_order = {"trong nhóm ngôn ngữ": 0, "nhóm chung": 1, "brand đối thủ": 2,
                  "brand nhà mình": 3, "ngoài nhóm ngôn ngữ": 4}
    rows5.sort(key=lambda r: (kind_order.get(r["loai_co_hoi"], 9), -r["bac_pho_bien"],
                              _num(r["sov_nhom_giua"])))
    write_csv(OUT / f"whitespace_{gtok}_{args.window}.csv", rows5)

    # ---------- 6. Bảng hành động bid
    print("[5] Bảng hành động bid")
    bids = _read(RAW / f"asa_pf_bids_{code_tag}.csv")
    cur_bid: dict[tuple, float] = {}
    for b in bids:
        # CHỈ nhận bid đang thật sự phục vụ: campaign bật, nhóm quảng cáo bật, từ khoá ACTIVE.
        if (b.get("campaignStatus") or "").upper() != "ENABLED":
            continue
        if (b.get("adGroupStatus") or "").upper() != "ENABLED":
            continue
        if (b.get("keywordStatus") or "").upper() not in ("ACTIVE", ""):
            continue
        k = ((b.get("market") or "").upper(), (b.get("keyword") or "").strip().lower(),
             b.get("app_code") or "")
        v = _num(b.get("keywordBid")) or _num(b.get("defaultBid"))
        if v:
            cur_bid[k] = max(cur_bid.get(k, 0.0), v)

    market_cpi = {m: cpi(v) for m, v in roll["market"].items()}
    cell_sov = {}
    for key, ts in cur_g.items():
        cell_sov[key] = statistics.fmean([t["sov_mid"] for t in ts])

    kw_best: dict[tuple, tuple[str, float]] = {}
    for (mkt, kwl), items in by_kw.items():
        tot_kw = sum(m.get("localSpend", 0) for _c, m in items)
        # Chỉ nhận nhánh rẻ ĐỦ MẪU làm mốc để dồn về: ≥$50 chi, ≥20 lượt tải mới, ≥20% chi từ khoá.
        cands = [(c, cpi(m)) for c, m in items
                 if cpi(m) is not None and m.get("localSpend", 0) >= 50
                 and m.get("totalNewDownloads", 0) >= 20
                 and (m.get("localSpend", 0) / tot_kw if tot_kw else 0) >= 0.20]
        if cands:
            kw_best[(mkt, kwl)] = min(cands, key=lambda x: x[1])

    rows6 = []
    for (mkt, kwl, code), met in roll["kw_app"].items():
        spend = met.get("localSpend", 0)
        newdl = met.get("totalNewDownloads", 0)
        if spend < args.min_spend and newdl < 10:
            continue
        meta = roll["kw_meta"].get((mkt, kwl, code), {})
        key = (mkt, meta.get("lang", "NONE"), meta.get("intent", "Other"))
        sov = cell_sov.get(key)
        my_cpi = cpi(met)
        my_cpt = cpt(met)
        bid = cur_bid.get((mkt, kwl, code)) or meta.get("bid") or 0.0
        ratio = (bid / my_cpt) if (bid and my_cpt) else None
        mcpi = market_cpi.get(mkt)
        best = kw_best.get((mkt, kwl))
        share_of_kw = spend / sum(m.get("localSpend", 0) for (m0, k0, _c), m in roll["kw_app"].items()
                                  if m0 == mkt and k0 == kwl) if spend else 0

        action, step, why, saving = "GIỮ", 0, "", 0.0
        if best and best[0] != code and my_cpi and best[1] and my_cpi > best[1] * 1.5 and share_of_kw < 0.20:
            action, step = "DỪNG", -100
            why = f"đuôi lẻ: chiếm {share_of_kw:.0%} chi của từ khoá, CPI {my_cpi:.2f} vs {best[0]} {best[1]:.2f}"
            saving = spend * max(0.0, 1 - best[1] / my_cpi)
        elif best and best[0] != code and my_cpi and best[1] and my_cpi >= best[1] * 1.25:
            action, step = "DỒN VỀ APP RẺ", -40
            why = f"cùng từ khoá: {code} CPI {my_cpi:.2f} vs {best[0]} {best[1]:.2f}"
            saving = spend * max(0.0, 1 - best[1] / my_cpi)
        elif sov is not None and sov >= 0.70 and bid and ratio and ratio >= 3:
            step = -20 if ratio >= 5 else -15
            action = "HẠ BID"
            why = f"nhóm giữ {sov:.0%} hiển thị, bid {bid:.2f} = {ratio:.0f}× giá bấm {my_cpt:.2f}"
        elif (sov is not None and sov < 0.50 and my_cpi and mcpi and my_cpi <= mcpi * 0.85
              and newdl >= 5):
            base = f"nhóm mới giữ {sov:.0%}, CPI {my_cpi:.2f} thấp hơn mức {mkt} ({mcpi:.2f})"
            if ratio is None or ratio < 3:
                action, step = "TĂNG BID", 25
                ghi = (f"bid {bid:.2f} chỉ gấp {ratio:.1f} lần giá bấm nên trần bid đang là ràng buộc"
                       if ratio is not None else
                       "không tìm thấy bid đang chạy cho dòng này — soát lại từ khoá còn phục vụ hay không")
                why = base + "; " + ghi
            else:
                # Bid đã cao gấp nhiều lần giá thực trả ⇒ trần bid KHÔNG phải thứ đang chặn.
                action, step = "NỚI TRẦN KHÁC", 0
                why = (base + f"; NHƯNG bid {bid:.2f} đã gấp {ratio:.0f} lần giá bấm {my_cpt:.2f} "
                       "⇒ tăng bid không đổi gì. Trần thật cần soát: mục tiêu CPA của nhóm quảng cáo, "
                       "ngân sách campaign, loại khớp, hoặc độ liên quan của app với truy vấn")
        if action == "GIỮ":
            continue
        rows6.append({
            "uu_tien": "P1" if spend >= 200 else ("P2" if spend >= 50 else "P3"),
            "app": code, "market": mkt,
            "nhom_ngon_ngu": meta.get("lang", ""), "nhom_y_dinh": meta.get("intent", ""),
            "nhan_y_dinh": cls.labels.get(meta.get("intent", ""), ""),
            "tu_khoa": meta.get("keyword", kwl), "loai_khop": meta.get("matchType", ""),
            "hanh_dong": action, "buoc_pct": step,
            "bid_hien_tai": f2(bid) if bid else "",
            "bid_de_xuat": f2(bid * (1 + step / 100)) if bid and step not in (0, -100) else "",
            "gia_bam_thuc": f3(my_cpt), "bid_tren_gia_bam": f2(ratio),
            "chi_usd": f2(spend), "tai_moi": int(newdl), "cpi_moi": f3(my_cpi),
            "cpi_thi_truong": f3(mcpi), "sov_nhom_cua_o": f3(sov),
            "tien_treo_usd": f2(saving),
            "ly_do": why,
            "chot_kiem": "giá bấm không tăng >12% · SOV nhóm không tụt >15 điểm · đo lại sau 14 ngày",
            "campaign": " | ".join(sorted(meta.get("campaigns") or [])),
            "ad_group": " | ".join(sorted(meta.get("adgroups") or [])),
        })
    order = {"DỪNG": 0, "DỒN VỀ APP RẺ": 1, "HẠ BID": 2, "TĂNG BID": 3, "NỚI TRẦN KHÁC": 4}
    rows6.sort(key=lambda r: (order.get(r["hanh_dong"], 9), -_num(r["chi_usd"])))
    write_csv(OUT / f"bid_actions_{gtok}_{args.window}.csv", rows6)

    # ---------- tóm tắt màn hình
    print("\n[6] Tóm tắt")
    tot_terms = len(terms)
    print(f"  {tot_terms} cặp thị trường×truy vấn · {len({t['market'] for t in terms.values()})} thị trường")
    langs = defaultdict(int)
    hows = defaultdict(int)
    for t in terms.values():
        langs[t["lang"]] += 1
        hows[t["how"]] += 1
    print("  truy vấn theo nhóm ngôn ngữ:", dict(sorted(langs.items(), key=lambda x: -x[1])))
    print("  cách gán ngôn ngữ:", dict(sorted(hows.items(), key=lambda x: -x[1])))
    print(f"  chi kỳ này (cấp từ khoá): {kw_spend:,.0f} USD · tải mới "
          f"{sum(v['totalNewDownloads'] for v in roll['cell'].values()):,.0f}")
    acts = defaultdict(lambda: [0, 0.0])
    for r in rows6:
        acts[r["hanh_dong"]][0] += 1
        acts[r["hanh_dong"]][1] += _num(r["chi_usd"])
    for a, (n, s) in acts.items():
        print(f"  {a}: {n} dòng · chi liên quan {s:,.0f} USD")
    print(f"  nhóm ngôn ngữ của các app: {sorted(group_langs)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
