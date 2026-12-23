#!/usr/bin/env python3
"""Kéo dữ liệu Google Trends theo thị trường — KHÔNG cần tài khoản, KHÔNG tốn phí.

Vì sao có script này:
Google có API Trends *chính thức* nhưng vẫn ở diện alpha xin-cấp-quyền (công bố 24/07/2025,
tới nay vẫn phải chờ danh sách) → không dùng được để chạy định kỳ. Ba đường sau lấy đúng
dữ liệu mà trang trends.google.com hiển thị, miễn phí, chạy được ngay:

  trending  Bảng "Trending now" theo nước, dạng RSS công khai (trends.google.com/trending/rss?geo=XX).
            Ổn định nhất, không giới hạn thực tế. Dùng để bắt sóng chủ đề đang lên.
  interest  Mức quan tâm theo thời gian của từ khoá mình chọn (chỉ số 0-100), đường mà chính
            trang Trends gọi khi vẽ biểu đồ. Dùng để đo mùa vụ + so sức hút giữa các từ khoá.
  related   Từ khoá liên quan (Top + Rising) của mỗi từ khoá — nguồn phát hiện nhu cầu mới cho ASO.

Cảnh báo đọc số (BẮT BUỘC hiểu trước khi dùng):
  * Chỉ số 0-100 là TƯƠNG ĐỐI trong cùng một lượt gọi, KHÔNG phải lượt tìm kiếm tuyệt đối.
    Muốn so nhiều từ khoá với nhau thì chúng phải nằm trong CÙNG một lượt gọi (tối đa 5 từ).
    Quá 5 từ, script tự chèn 1 từ khoá "mốc" (anchor) vào các lượt sau rồi quy về cùng thang —
    cột `scale_note` ghi rõ lượt nào đã quy đổi.
  * Chỉ số của hai nước KHÔNG so trực tiếp được với nhau (mỗi nước chuẩn hoá riêng).
  * Mốc thời gian quyết định độ mịn: <8 ngày → theo giờ, <9 tháng → theo ngày, dài hơn → theo tuần.
  * Điểm cuối chuỗi thường là kỳ chưa đóng (`is_partial=1`) — đừng đọc như một tuần/ngày đủ.

Dùng:
    python scripts/google_trends_pull.py                                   # trending now, mọi thị trường lõi
    python scripts/google_trends_pull.py --markets JP,VN --trending
    python scripts/google_trends_pull.py --keywords "<từ khoá A>,<từ khoá B>" --markets JP
    python scripts/google_trends_pull.py --keywords "<từ khoá A>" --markets VN --window "today 5-y"
    python scripts/google_trends_pull.py --keywords "<từ khoá A>" --markets JP --from 2026-01-01 --to 2026-08-19
    python scripts/google_trends_pull.py --keywords "<từ khoá A>" --markets BD --no-related
    python scripts/google_trends_pull.py --keywords "<từ khoá A>" --geo-world       # toàn cầu
    python scripts/google_trends_pull.py --dry-run

    Từ khoá luôn truyền từ dòng lệnh — script KHÔNG giữ danh sách từ khoá của sản phẩm nào.

Đầu ra (Raw Data/Social Data/google_trends/):
    gt_trending_now.csv        mỗi dòng = 1 chủ đề đang lên tại 1 ngày (đã khử trùng lặp)
    gt_interest_over_time.csv  mỗi dòng = 1 từ khoá × 1 mốc thời gian × 1 thị trường
    gt_related_queries.csv     mỗi dòng = 1 từ khoá liên quan (kind=top|rising)
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from http.cookiejar import CookieJar
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from registry import market, market_codes, repo_root  # noqa: E402

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:
            pass

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
HEADERS = {
    "User-Agent": UA,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip",
}
BASE = "https://trends.google.com"
MAX_PER_CALL = 5          # Google chỉ so được 5 từ khoá trong 1 lượt
PAUSE = 2.0               # giãn cách giữa các lượt gọi (đường nội bộ chặn nhanh nếu dồn)

TRENDING_COLS = ["market", "snapshot_utc", "date_utc", "rank", "trend_name",
                 "approx_traffic", "started_utc", "top_news_title", "top_news_source",
                 "search_url"]
INTEREST_COLS = ["market", "keyword", "window", "resolution", "period_start",
                 "value", "is_partial", "scale_note", "pulled_at"]
RELATED_COLS = ["market", "keyword", "window", "kind", "rank", "related_query",
                "value", "formatted_value", "pulled_at"]

_JAR = CookieJar()
_OPENER = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(_JAR))
_WARMED: set = set()


# ------------------------------------------------------------------ hạ tầng


def fetch(url: str, referer: str | None = None, retries: int = 4, timeout: int = 30) -> bytes:
    """Tải 1 URL, trả bytes thô. Gặp 429 (gọi dồn quá nhanh) thì chờ tăng dần rồi thử lại."""
    headers = dict(HEADERS)
    if referer:
        headers["Referer"] = referer
    last = None
    for attempt in range(retries):
        try:
            with _OPENER.open(urllib.request.Request(url, headers=headers), timeout=timeout) as resp:
                raw = resp.read()
                if resp.headers.get("Content-Encoding") == "gzip":
                    raw = gzip.decompress(raw)
                return raw
        except urllib.error.HTTPError as exc:
            last = f"HTTP {exc.code}"
            if exc.code in (429, 500, 502, 503):
                time.sleep(5 * (attempt + 1))
                continue
            raise
        except Exception as exc:  # noqa: BLE001
            last = f"{type(exc).__name__}: {exc}"
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"Không tải được {url}: {last}")


def warm(geo: str) -> None:
    """Đường nội bộ của Trends chỉ trả dữ liệu khi phiên đã có cookie NID. Lấy 1 lần mỗi nước."""
    if geo in _WARMED:
        return
    try:
        fetch(f"{BASE}/trends/?geo={geo}" if geo else f"{BASE}/trends/", retries=2)
    except Exception:  # noqa: BLE001
        pass
    _WARMED.add(geo)


def load_json(raw: bytes) -> dict:
    """Trends chèn tiền tố chống-chèn-mã trước JSON — cắt tới dấu ngoặc nhọn đầu tiên."""
    i = raw.find(b"{")
    if i < 0:
        raise ValueError(f"Không phải JSON: {raw[:120]!r}")
    return json.loads(raw[i:].decode("utf-8", "replace"))


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ------------------------------------------------------------------ thị trường


def geo_of(code: str) -> str:
    """Google Trends dùng mã ISO-2 làm mã nước — trùng mã thị trường trong registry."""
    code = code.strip().upper()
    if code in ("WORLD", "ALL", ""):
        return ""
    m = None
    try:
        m = market(code)
    except BaseException:  # noqa: BLE001 - mã ngoài registry vẫn hợp lệ nếu là ISO-2
        m = None
    if m and m.get("tier") == "bucket":
        raise SystemExit(
            f"`{code}` là NHÓM GỘP trong config/markets.json, không phải một nước. "
            "Google Trends chỉ nhận mã nước — bỏ khỏi lệnh chạy."
        )
    if not re.fullmatch(r"[A-Z]{2}", code):
        raise SystemExit(f"`{code}` không phải mã nước ISO-2 — Google Trends không nhận.")
    return code


def default_markets() -> list:
    return [c for c in market_codes() if re.fullmatch(r"[A-Z]{2}", c)]


# ------------------------------------------------------------------ trending now (RSS)


_ITEM = re.compile(rb"<item>(.*?)</item>", re.S)


def _tag(block: bytes, name: str) -> str:
    m = re.search(rf"<{name}>(.*?)</{name}>".encode(), block, re.S)
    if not m:
        return ""
    txt = m.group(1).decode("utf-8", "replace").strip()
    if txt.startswith("<![CDATA["):
        txt = txt[9:-3].strip()
    return re.sub(r"\s+", " ", txt)


def pull_trending(code: str, geo: str) -> list:
    raw = fetch(f"{BASE}/trending/rss?geo={geo}" if geo else f"{BASE}/trending/rss")
    stamp = now_utc()
    rows = []
    for rank, block in enumerate(_ITEM.findall(raw), start=1):
        news = re.search(rb"<ht:news_item>(.*?)</ht:news_item>", block, re.S)
        rows.append({
            "market": code,
            "snapshot_utc": stamp,
            "date_utc": stamp[:10],
            "rank": rank,
            "trend_name": _tag(block, "title"),
            "approx_traffic": _tag(block, "ht:approx_traffic"),
            "started_utc": _tag(block, "pubDate"),
            "top_news_title": _tag(news.group(1), "ht:news_item_title") if news else "",
            "top_news_source": _tag(news.group(1), "ht:news_item_source") if news else "",
            "search_url": _tag(block, "link"),
        })
    return rows


# ------------------------------------------------------------------ interest + related


def explore(keywords: list, geo: str, window: str, hl: str = "en-US", tz: int = -420) -> dict:
    """Lượt gọi mở phiên: trả token cho từng khối dữ liệu (biểu đồ, từ khoá liên quan...)."""
    req = {
        "comparisonItem": [{"keyword": k, "geo": geo, "time": window} for k in keywords],
        "category": 0,
        "property": "",
    }
    url = f"{BASE}/trends/api/explore?" + urllib.parse.urlencode(
        {"hl": hl, "tz": str(tz), "req": json.dumps(req, ensure_ascii=False)})
    return load_json(fetch(url, referer=f"{BASE}/trends/"))


def widget_data(kind: str, widget: dict, hl: str = "en-US", tz: int = -420) -> dict:
    path = {"multiline": "multiline", "relatedsearches": "relatedsearches"}[kind]
    url = f"{BASE}/trends/api/widgetdata/{path}?" + urllib.parse.urlencode({
        "hl": hl, "tz": str(tz),
        "req": json.dumps(widget["request"], ensure_ascii=False),
        "token": widget["token"],
    })
    return load_json(fetch(url, referer=f"{BASE}/trends/"))


def _mean(vals: list) -> float:
    vals = [v for v in vals if v is not None]
    return sum(vals) / len(vals) if vals else 0.0


def _kw_of_widget(widget: dict, call_kws: list | None = None) -> str:
    """Lấy từ khoá mà khối 'từ khoá liên quan' đang gắn vào.

    Trends dùng 2 cách xếp cấu trúc tuỳ khối; hết cách thì suy từ số thứ tự trong id
    (RELATED_QUERIES_2 = từ khoá thứ 3 trong lượt gọi).
    """
    req = widget.get("request", {}) or {}
    for holder in (req.get("restriction", {}) or {}, req):
        for item in ([holder] + list(holder.get("comparisonItem", []) or [])):
            if not isinstance(item, dict):
                continue
            kw = ((item.get("complexKeywordsRestriction", {}) or {}).get("keyword")
                  or item.get("keyword"))
            if isinstance(kw, list) and kw and isinstance(kw[0], dict):
                val = kw[0].get("value", "")
                if val:
                    return val
            if isinstance(kw, dict) and kw.get("value"):
                return kw["value"]
            if isinstance(kw, str) and kw:
                return kw
    if call_kws:
        m = re.search(r"_(\d+)$", str(widget.get("id", "")))
        if m and int(m.group(1)) < len(call_kws):
            return call_kws[int(m.group(1))]
    return ""


def pull_keywords(code: str, geo: str, keywords: list, window: str,
                  want_related: bool = True, verbose: bool = True) -> tuple:
    """Kéo mức quan tâm (+ từ khoá liên quan) cho danh sách từ khoá của 1 nước.

    Quá 5 từ khoá thì cắt thành nhiều lượt; lượt sau chèn 1 từ khoá mốc để quy về cùng thang.
    """
    warm(geo)
    stamp = now_utc()
    interest, related = [], []
    scaled: dict = {}          # từ khoá -> {mốc thời gian: giá trị đã quy thang}
    anchor = None

    batches, rest = [], list(keywords)
    while rest:
        size = MAX_PER_CALL if not batches else MAX_PER_CALL - 1
        batches.append(rest[:size])
        rest = rest[size:]

    for bi, batch in enumerate(batches):
        call_kws = batch if bi == 0 else [anchor] + batch
        data = explore(call_kws, geo, window)
        widgets = data.get("widgets", [])
        ts = [w for w in widgets if w.get("id") == "TIMESERIES"]
        if not ts:
            raise RuntimeError(
                f"{code}: Trends không trả biểu đồ cho {call_kws} — thường là lượng tìm quá thấp.")
        time.sleep(PAUSE)
        series = widget_data("multiline", ts[0])
        points = series.get("default", {}).get("timelineData", [])
        resolution = ts[0].get("request", {}).get("resolution", "")

        raw: dict = {k: {} for k in call_kws}
        partial: dict = {}
        for p in points:
            day = datetime.fromtimestamp(int(p["time"]), tz=timezone.utc).strftime("%Y-%m-%d")
            partial[day] = 1 if p.get("isPartial") else 0
            for k, v in zip(call_kws, p.get("value", [])):
                raw[k][day] = v

        # quy về cùng thang với lượt đầu qua từ khoá mốc
        factor, note = 1.0, ""
        if bi > 0 and anchor:
            a_raw = _mean(list(raw.get(anchor, {}).values()))
            a_scaled = _mean(list(scaled.get(anchor, {}).values()))
            if a_raw > 0 and a_scaled > 0:
                factor = a_scaled / a_raw
                note = f"quy thang x{factor:.3f} theo mốc '{anchor}'"
            else:
                note = (f"KHÔNG quy được thang (mốc '{anchor}' quá ít dữ liệu) — "
                        "chỉ so được trong lượt này")

        for k in batch:
            for day, v in raw[k].items():
                val = round(v * factor, 2) if factor != 1.0 else v
                scaled.setdefault(k, {})[day] = val
                interest.append({
                    "market": code, "keyword": k, "window": window,
                    "resolution": resolution, "period_start": day,
                    "value": val, "is_partial": partial.get(day, 0),
                    "scale_note": note, "pulled_at": stamp,
                })
        if bi == 0:
            anchor = max(batch, key=lambda k: _mean(list(raw[k].values())))

        if want_related:
            for w in [x for x in widgets if str(x.get("id", "")).startswith("RELATED_QUERIES")]:
                kw = _kw_of_widget(w, call_kws)
                if kw not in batch:
                    continue
                time.sleep(PAUSE)
                try:
                    rdata = widget_data("relatedsearches", w)
                except Exception as exc:  # noqa: BLE001
                    if verbose:
                        print(f"  [!] {code}/{kw}: không lấy được từ khoá liên quan ({exc})")
                    continue
                for li, lst in enumerate(rdata.get("default", {}).get("rankedList", [])):
                    kind = "top" if li == 0 else "rising"
                    for rank, item in enumerate(lst.get("rankedKeyword", []), start=1):
                        related.append({
                            "market": code, "keyword": kw, "window": window,
                            "kind": kind, "rank": rank,
                            "related_query": item.get("query", ""),
                            "value": item.get("value", ""),
                            "formatted_value": item.get("formattedValue", ""),
                            "pulled_at": stamp,
                        })
        time.sleep(PAUSE)
    return interest, related


# ------------------------------------------------------------------ ghi file


def merge_csv(path: Path, cols: list, rows: list, key_cols: list) -> int:
    """Gộp vào file có sẵn, khử trùng lặp theo key_cols (bản mới thắng). Trả tổng số dòng."""
    if not rows:
        return 0
    path.parent.mkdir(parents=True, exist_ok=True)
    merged: dict = {}
    if path.exists():
        with path.open(encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                merged[tuple(str(r.get(c, "")) for c in key_cols)] = {c: r.get(c, "") for c in cols}
    for r in rows:
        merged[tuple(str(r.get(c, "")) for c in key_cols)] = r
    out = sorted(merged.values(), key=lambda r: tuple(str(r.get(c, "")) for c in key_cols))
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(out)
    return len(out)


# ------------------------------------------------------------------ CLI


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Kéo Google Trends (trending now / mức quan tâm / từ khoá liên quan).")
    ap.add_argument("--markets", default="",
                    help="Mã thị trường, cách nhau bằng dấu phẩy (mặc định: thị trường lõi).")
    ap.add_argument("--geo-world", action="store_true", help="Kéo mức toàn cầu (không giới hạn nước).")
    ap.add_argument("--trending", action="store_true",
                    help="Kéo bảng Trending now (mặc định khi không có --keywords).")
    ap.add_argument("--keywords", default="", help="Từ khoá cần đo, cách nhau bằng dấu phẩy.")
    ap.add_argument("--window", default="today 12-m",
                    help="Mốc thời gian kiểu Trends: 'now 7-d', 'today 3-m', 'today 12-m', 'today 5-y', 'all'.")
    ap.add_argument("--from", dest="date_from", default="", help="Ngày đầu (YYYY-MM-DD) — thay cho --window.")
    ap.add_argument("--to", dest="date_to", default="", help="Ngày cuối (YYYY-MM-DD).")
    ap.add_argument("--no-related", action="store_true", help="Bỏ phần từ khoá liên quan.")
    ap.add_argument("--out", default="Raw Data/Social Data/google_trends", help="Thư mục đầu ra.")
    ap.add_argument("--dry-run", action="store_true", help="Chỉ in kế hoạch gọi, không tải.")
    args = ap.parse_args()

    if args.date_from and args.date_to:
        args.window = f"{args.date_from} {args.date_to}"
    keywords = [k.strip() for k in args.keywords.split(",") if k.strip()]
    do_trending = args.trending or not keywords

    codes = ([c.strip().upper() for c in args.markets.split(",") if c.strip()]
             or (["WORLD"] if args.geo_world else default_markets()))
    if args.geo_world and "WORLD" not in codes:
        codes.append("WORLD")
    targets = [(c, geo_of(c)) for c in codes]

    plan = []
    if do_trending:
        plan.append(f"trending now: {len(targets)} nước")
    if keywords:
        extra = max(0, len(keywords) - MAX_PER_CALL)
        n_batch = 1 + -(-extra // (MAX_PER_CALL - 1))
        plan.append(f"mức quan tâm: {len(keywords)} từ khoá × {len(targets)} nước "
                    f"({n_batch} lượt/nước, mốc '{args.window}')")
        if not args.no_related:
            plan.append(f"từ khoá liên quan: tối đa {len(keywords) * len(targets)} khối")
    print("Kế hoạch: " + " | ".join(plan))
    print("Nước: " + ", ".join(c for c, _ in targets))
    if args.dry_run:
        return 0

    out_dir = repo_root() / args.out
    trend_rows, interest_rows, related_rows = [], [], []

    for code, geo in targets:
        if do_trending:
            try:
                rows = pull_trending(code, geo)
                trend_rows += rows
                print(f"[{code}] trending now: {len(rows)} chủ đề")
            except Exception as exc:  # noqa: BLE001
                print(f"[{code}] trending now THẤT BẠI: {exc}")
            time.sleep(1.0)
        if keywords:
            try:
                iv, rl = pull_keywords(code, geo, keywords, args.window, not args.no_related)
                interest_rows += iv
                related_rows += rl
                print(f"[{code}] mức quan tâm: {len(iv)} điểm dữ liệu | từ khoá liên quan: {len(rl)} dòng")
            except Exception as exc:  # noqa: BLE001
                print(f"[{code}] mức quan tâm THẤT BẠI: {exc}")

    if trend_rows:
        p = out_dir / "gt_trending_now.csv"
        n = merge_csv(p, TRENDING_COLS, trend_rows, ["market", "date_utc", "trend_name"])
        print(f"\nĐã ghi {p.relative_to(repo_root()).as_posix()}: {n} dòng (chủ đề × ngày)")
    if interest_rows:
        p = out_dir / "gt_interest_over_time.csv"
        n = merge_csv(p, INTEREST_COLS, interest_rows, ["market", "keyword", "window", "period_start"])
        print(f"Đã ghi {p.relative_to(repo_root()).as_posix()}: {n} dòng")
    if related_rows:
        p = out_dir / "gt_related_queries.csv"
        n = merge_csv(p, RELATED_COLS, related_rows,
                      ["market", "keyword", "window", "kind", "related_query"])
        print(f"Đã ghi {p.relative_to(repo_root()).as_posix()}: {n} dòng")
    if not (trend_rows or interest_rows or related_rows):
        print("Không lấy được dòng nào — xem lỗi từng nước ở trên.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
