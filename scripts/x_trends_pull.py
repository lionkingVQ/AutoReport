#!/usr/bin/env python3
"""Kéo bảng trending của X (Twitter) theo thị trường — KHÔNG cần tài khoản, KHÔNG tốn phí API.

Vì sao có script này:
X đã bỏ bậc miễn phí của API; lệnh trend chính thức (`/2/trends/by/woeid/...`) tính tiền
theo lượt gọi VÀ chỉ trả ảnh chụp hiện tại (không có lịch sử). Hai trang tổng hợp lại
trend của X — trends24.in và getdaytrends.com — cho đúng dữ liệu đó, miễn phí, kèm lịch
sử theo giờ. Script này kéo về, chuẩn hoá, đổ vào Raw Data/ để so được theo thời gian.

Nguồn (xếp theo thứ tự tin cậy — `--source auto` tự tụt cấp khi nguồn trên hỏng):
  x            LẤY THẲNG TỪ X. Đường khách (guest token) của chính X, không cần tài khoản,
               không tốn phí. Trả 1 ảnh chụp tại thời điểm gọi + `tweet_volume` khi X có.
               Đây là số gốc — hai nguồn dưới chỉ chép lại từ đây.
  trends24     Trang chép lại. 1 lần gọi/thị trường = 24 ảnh chụp theo giờ của 24h gần nhất.
  getdaytrends Trang chép lại. 1 lần gọi/giờ = 1 ảnh chụp, có kho lưu trữ theo ngày (lấp ngày cũ).

Độ phủ thị trường: đọc `x_woeid` + `x_trends_slug` trong config/markets.json.
Danh sách vùng chính chủ (467 vùng) lấy bằng `--list-places`.
Thị trường khai `null` = X không phát hành trend cho nơi đó (vd Đài Loan) — script báo rõ,
KHÔNG im lặng bỏ qua.

Dùng:
    python scripts/x_trends_pull.py                                  # tự chọn nguồn tốt nhất còn sống
    python scripts/x_trends_pull.py --check-sources                  # soi 3 nguồn: nguồn nào sống/chết
    python scripts/x_trends_pull.py --source x                       # ép lấy thẳng từ X
    python scripts/x_trends_pull.py --source x,trends24              # số gốc + 24h lịch sử trong 1 lượt
    python scripts/x_trends_pull.py --markets JP,VN                  # chọn thị trường
    python scripts/x_trends_pull.py --source getdaytrends --date 2026-08-19   # lấp ngày cũ
    python scripts/x_trends_pull.py --from 2026-08-15 --to 2026-08-19 --source getdaytrends
    python scripts/x_trends_pull.py --dry-run                        # chỉ in kế hoạch gọi

Đầu ra (Raw Data/Social Data/x_trends/):
    x_trends_snapshots.csv   mỗi dòng = 1 trend tại 1 mốc giờ (đã khử trùng lặp)
    x_trends_daily.csv       gom theo ngày: hạng tốt nhất, số giờ trụ trên bảng, mốc đầu/cuối
"""
from __future__ import annotations

import argparse
import csv
import gzip
import io
import json
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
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
SNAP_COLS = ["market", "source", "snapshot_utc", "date_utc", "hour_utc", "rank",
             "trend_name", "tweet_count", "search_url"]
DAILY_COLS = ["market", "date_utc", "trend_name", "best_rank", "hours_on_board",
              "first_seen_utc", "last_seen_utc", "max_tweet_count"]


# ------------------------------------------------------------------ hạ tầng


def fetch(url: str, referer: str | None = None, retries: int = 3, timeout: int = 30) -> str:
    """Tải 1 trang. Trang lưu trữ của getdaytrends chỉ trả nội dung khi có Referer."""
    headers = dict(HEADERS)
    if referer:
        headers["Referer"] = referer
    last = None
    for attempt in range(retries):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read()
                if resp.headers.get("Content-Encoding") == "gzip":
                    raw = gzip.decompress(raw)
                return raw.decode("utf-8", errors="ignore")
        except urllib.error.HTTPError as e:
            last = e
            if e.code == 404:
                raise
            time.sleep(1.5 * (attempt + 1))
        except Exception as e:  # timeout, reset, DNS...
            last = e
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Không tải được {url}: {last}")


def slug_of(code: str) -> str:
    m = market(code)
    if "x_trends_slug" not in m:
        raise SystemExit(
            f"Thị trường {code} chưa khai `x_trends_slug` trong config/markets.json. "
            "Thêm khai báo rồi chạy lại — script KHÔNG tự đoán tên trang."
        )
    slug = m["x_trends_slug"]
    if not slug:
        raise SystemExit(
            f"X không phát hành bảng trending cho {code} ({m.get('name_vi', code)}). "
            "Không có nguồn nào lấy được — bỏ thị trường này khỏi lệnh chạy."
        )
    return slug


def supported_markets(include_inactive: bool = False) -> list:
    """Thị trường lõi có nguồn trend. Thị trường X không phát hành trend được báo ra, không im lặng."""
    out, missing = [], []
    for code in market_codes(include_inactive=include_inactive):
        m = market(code)
        if m.get("x_woeid") or m.get("x_trends_slug"):
            out.append(code)
        else:
            missing.append(code)
    if missing:
        print(f"Bỏ qua (X không có bảng trending): {', '.join(missing)}")
    return out


# ------------------------------------------------------------------ bóc tách

_T24_CARD = re.compile(
    r'<h3 class=title data-timestamp=([0-9.]+)>.*?<ol class=trend-card__list>(.*?)</ol>',
    re.S)
_T24_ITEM = re.compile(
    r'<li><span class=trend-name><a href="([^"]+)"[^>]*>(.*?)</a>'
    r'(?:<span class=tweet-count data-count="([^"]*)")?', re.S)
_GDT_ROW = re.compile(
    r'<th scope="row" class="pos">(\d+)</th>\s*<td class="main">\s*<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>',
    re.S)
# Trang getdaytrends có 4 bảng: 2 bảng xếp hạng trend (chính + phần "xem thêm") và 2 bảng
# phụ "hashtag nhiều tweet nhất / trụ lâu nhất". Hai bảng phụ đánh số lại từ 1 → nếu bóc cả
# trang thì hạng bị trộn. Chỉ lấy 2 bảng có class "ranking trends".
_GDT_TABLE = re.compile(r'<table[^>]*class="[^"]*ranking trends[^"]*"[^>]*>(.*?)</table>', re.S)


def _clean(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    for a, b in (("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&#39;", "'")):
        text = text.replace(a, b)
    return text.strip()


def parse_trends24(html: str, code: str) -> list:
    """1 trang trends24 = 24 ảnh chụp theo giờ của 24h gần nhất."""
    rows = []
    for ts, block in _T24_CARD.findall(html):
        snap = datetime.fromtimestamp(float(ts), tz=timezone.utc)
        for rank, (url, name, count) in enumerate(_T24_ITEM.findall(block), start=1):
            name = _clean(name)
            if not name:
                continue
            rows.append({
                "market": code,
                "source": "trends24",
                "snapshot_utc": snap.strftime("%Y-%m-%d %H:%M:%S"),
                "date_utc": snap.strftime("%Y-%m-%d"),
                "hour_utc": snap.strftime("%H"),
                "rank": rank,
                "trend_name": name,
                "tweet_count": (count or "").strip(),
                "search_url": url,
            })
    return rows


def parse_getdaytrends(html: str, code: str, snap: datetime) -> list:
    rows = []
    body = "".join(_GDT_TABLE.findall(html))
    seen = set()
    for rank, href, name in _GDT_ROW.findall(body):
        name = _clean(name)
        if not name or name in seen:
            continue
        seen.add(name)
        rows.append({
            "market": code,
            "source": "getdaytrends",
            "snapshot_utc": snap.strftime("%Y-%m-%d %H:%M:%S"),
            "date_utc": snap.strftime("%Y-%m-%d"),
            "hour_utc": snap.strftime("%H"),
            "rank": int(rank),
            "trend_name": name,
            "tweet_count": "",
            "search_url": "https://getdaytrends.com" + href,
        })
    return rows


# ------------------------------------------------------------------ nguồn X (gốc)

X_BEARER = ("AAAAAAAAAAAAAAAAAAAAANRILgAAAAAAnNwIzUejRCOuH5E6I8xnZz4puTs%3D"
            "1Zv7ttfk8LF81IUq16cHjhLTvJu4FA33AGWWjCpTnA")
"""Khoá công khai gắn sẵn trong trang web x.com — ai mở trang cũng gửi đúng khoá này.
KHÔNG phải khoá riêng của ai, không gắn với tài khoản nào, không tốn phí."""


def woeid_of(code: str) -> int:
    m = market(code)
    if "x_woeid" not in m:
        raise SystemExit(
            f"Thị trường {code} chưa khai `x_woeid` trong config/markets.json. "
            "Lấy mã vùng bằng `python scripts/x_trends_pull.py --list-places` rồi khai vào registry."
        )
    if not m["x_woeid"]:
        raise SystemExit(
            f"X không phát hành bảng trending cho {code} ({m.get('name_vi', code)}) — "
            "không có trong danh sách vùng chính chủ. Bỏ thị trường này khỏi lệnh chạy."
        )
    return int(m["x_woeid"])


def guest_token() -> str:
    req = urllib.request.Request(
        "https://api.x.com/1.1/guest/activate.json", data=b"",
        headers={**HEADERS, "Authorization": f"Bearer {X_BEARER}"}, method="POST")
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read()
        if resp.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
        return json.loads(raw.decode("utf-8"))["guest_token"]


def fetch_x_json(url: str, token: str, timeout: int = 30):
    req = urllib.request.Request(url, headers={
        **HEADERS, "Authorization": f"Bearer {X_BEARER}", "x-guest-token": token})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read()
        if resp.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
        return json.loads(raw.decode("utf-8"))


def list_places() -> int:
    """In danh sách vùng X có phát hành trend — nguồn chính chủ, dùng để khai x_woeid."""
    data = fetch_x_json("https://api.x.com/1.1/trends/available.json", guest_token())
    countries = [p for p in data if p["placeType"]["name"] in ("Country", "Supername")]
    print(f"X phát hành trend cho {len(data)} vùng ({len(countries)} cấp quốc gia):")
    for p in sorted(countries, key=lambda x: x["name"]):
        print(f"  {p['woeid']:>10}  {p['name']}")
    return 0


def pull_x(codes: list, sleep: float, dry: bool) -> list:
    rows, token = [], None
    for code in codes:
        wid = woeid_of(code)
        url = f"https://api.x.com/1.1/trends/place.json?id={wid}"
        if dry:
            print(f"  [dry] {code}: {url}")
            continue
        if token is None:
            token = guest_token()
        data = fetch_x_json(url, token)
        block = data[0]
        snap = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
        for rank, t in enumerate(block.get("trends", []), start=1):
            name = (t.get("name") or "").strip()
            if not name:
                continue
            rows.append({
                "market": code,
                "source": "x",
                "snapshot_utc": snap.strftime("%Y-%m-%d %H:%M:%S"),
                "date_utc": snap.strftime("%Y-%m-%d"),
                "hour_utc": snap.strftime("%H"),
                "rank": rank,
                "trend_name": name,
                "tweet_count": t.get("tweet_volume") or "",
                "search_url": (t.get("url") or "").replace("http://", "https://"),
            })
        print(f"  {code}: {len(block.get('trends', []))} trend (mốc {snap:%H}h UTC)")
        time.sleep(sleep)
    return rows


def check_sources(codes: list) -> int:
    """Soi từng nguồn còn sống không — chạy trước khi nghi ngờ số liệu."""
    probe = codes[0] if codes else "VN"
    checks = [
        ("x (thẳng từ X)", lambda: len(fetch_x_json(
            f"https://api.x.com/1.1/trends/place.json?id={woeid_of(probe)}",
            guest_token())[0]["trends"])),
        ("trends24", lambda: len(parse_trends24(fetch(f"https://trends24.in/{slug_of(probe)}/"), probe))),
        ("getdaytrends", lambda: len(parse_getdaytrends(
            fetch(f"https://getdaytrends.com/{slug_of(probe)}/",
                  referer="https://getdaytrends.com/"), probe, datetime.now(timezone.utc)))),
    ]
    alive = 0
    print(f"Soi nguồn (thử trên thị trường {probe}):")
    for name, fn in checks:
        try:
            n = fn()
            state = "SỐNG" if n else "TRỐNG"
            alive += 1 if n else 0
            print(f"  {name:18} {state}  ({n} dòng)")
        except Exception as e:
            print(f"  {name:18} HỎNG  ({type(e).__name__}: {str(e)[:80]})")
    print(f"{alive}/3 nguồn dùng được.")
    return 0 if alive else 1


# ------------------------------------------------------------------ kéo dữ liệu


def pull_trends24(codes: list, sleep: float, dry: bool) -> list:
    rows = []
    for code in codes:
        url = f"https://trends24.in/{slug_of(code)}/"
        if dry:
            print(f"  [dry] {code}: {url}")
            continue
        got = parse_trends24(fetch(url), code)
        print(f"  {code}: {len(got)} dòng / {len({r['snapshot_utc'] for r in got})} mốc giờ")
        rows += got
        time.sleep(sleep)
    return rows


def pull_getdaytrends(codes: list, days: list, hours: list, sleep: float, dry: bool) -> list:
    rows = []
    for code in codes:
        slug = slug_of(code)
        ref = f"https://getdaytrends.com/{slug}/"
        got_market = 0
        for day in days:
            for hh in hours:
                url = f"https://getdaytrends.com/{slug}/{day}/{hh:02d}/"
                if dry:
                    print(f"  [dry] {code}: {url}")
                    continue
                snap = datetime.strptime(f"{day} {hh:02d}", "%Y-%m-%d %H").replace(tzinfo=timezone.utc)
                try:
                    got = parse_getdaytrends(fetch(url, referer=ref), code, snap)
                except urllib.error.HTTPError as e:
                    print(f"  {code} {day} {hh:02d}h: bỏ qua ({e.code})")
                    continue
                rows += got
                got_market += len(got)
                time.sleep(sleep)
        if not dry:
            print(f"  {code}: {got_market} dòng")
    return rows


# ------------------------------------------------------------------ ghi đĩa


def read_csv(path: Path) -> list:
    if not path.exists():
        return []
    with io.open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, cols: list, rows: list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with io.open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})


def merge_snapshots(old: list, new: list) -> list:
    """Khử trùng lặp theo (thị trường, nguồn, mốc giờ, tên trend) — chạy lại nhiều lần vẫn sạch."""
    seen, out = {}, []
    for r in old + new:
        key = (r["market"], r["source"], r["snapshot_utc"], r["trend_name"])
        if key in seen:
            out[seen[key]] = r  # lần kéo sau ghi đè lần trước
            continue
        seen[key] = len(out)
        out.append(r)
    out.sort(key=lambda r: (r["market"], r["snapshot_utc"], int(r["rank"])))
    return out


def build_daily(snaps: list) -> list:
    agg = {}
    for r in snaps:
        key = (r["market"], r["date_utc"], r["trend_name"])
        a = agg.setdefault(key, {"ranks": [], "hours": set(), "seen": [], "counts": []})
        a["ranks"].append(int(r["rank"]))
        a["hours"].add(r["hour_utc"])
        a["seen"].append(r["snapshot_utc"])
        if r.get("tweet_count"):
            a["counts"].append(r["tweet_count"])
    out = []
    for (mk, day, name), a in agg.items():
        out.append({
            "market": mk,
            "date_utc": day,
            "trend_name": name,
            "best_rank": min(a["ranks"]),
            "hours_on_board": len(a["hours"]),
            "first_seen_utc": min(a["seen"]),
            "last_seen_utc": max(a["seen"]),
            "max_tweet_count": max(a["counts"]) if a["counts"] else "",
        })
    out.sort(key=lambda r: (r["market"], r["date_utc"], r["best_rank"]))
    return out


# ------------------------------------------------------------------ CLI


def main() -> int:
    ap = argparse.ArgumentParser(description="Kéo bảng trending của X theo thị trường (miễn phí, không cần tài khoản)")
    ap.add_argument("--markets", help="Mã thị trường, cách nhau bởi dấu phẩy. Mặc định: mọi thị trường có khai x_trends_slug")
    ap.add_argument("--source", default="auto",
                    help="auto (mặc định) = thử x → trends24 → getdaytrends, nguồn nào chạy được thì dùng. "
                         "Hoặc chỉ định: x | trends24 | getdaytrends, ngăn cách bởi dấu phẩy để chạy nhiều nguồn")
    ap.add_argument("--check-sources", action="store_true", help="Chỉ soi 3 nguồn còn sống không rồi thoát")
    ap.add_argument("--list-places", action="store_true", help="In danh sách vùng X có phát hành trend (nguồn chính chủ)")
    ap.add_argument("--date", help="Một ngày cụ thể YYYY-MM-DD (chỉ getdaytrends)")
    ap.add_argument("--from", dest="date_from", help="Ngày bắt đầu YYYY-MM-DD (chỉ getdaytrends)")
    ap.add_argument("--to", dest="date_to", help="Ngày kết thúc YYYY-MM-DD (chỉ getdaytrends)")
    ap.add_argument("--hours", default="0-23", help="Giờ UTC cần lấy, vd '0-23' hoặc '0,6,12,18' (chỉ getdaytrends)")
    ap.add_argument("--sleep", type=float, default=1.5, help="Giãn cách giữa 2 lần gọi, giây (mặc định 1.5)")
    ap.add_argument("--out", default="Raw Data/Social Data/x_trends", help="Thư mục đầu ra")
    ap.add_argument("--dry-run", action="store_true", help="Chỉ in danh sách trang sẽ gọi")
    args = ap.parse_args()

    codes = [c.strip().upper() for c in args.markets.split(",")] if args.markets else supported_markets()
    if not codes:
        raise SystemExit("Không thị trường nào khai x_trends_slug trong config/markets.json.")

    if args.list_places:
        return list_places()
    if args.check_sources:
        return check_sources(codes)

    hours = []
    for part in args.hours.split(","):
        if "-" in part:
            a, b = part.split("-")
            hours += list(range(int(a), int(b) + 1))
        else:
            hours.append(int(part))

    days = []
    if args.date:
        days = [args.date]
    elif args.date_from:
        d0 = datetime.strptime(args.date_from, "%Y-%m-%d")
        d1 = datetime.strptime(args.date_to or args.date_from, "%Y-%m-%d")
        while d0 <= d1:
            days.append(d0.strftime("%Y-%m-%d"))
            d0 += timedelta(days=1)
    else:
        days = [datetime.now(timezone.utc).strftime("%Y-%m-%d")]

    print(f"Thị trường: {', '.join(codes)} | nguồn: {args.source}")

    def run(src: str) -> list:
        if src == "x":
            print("x — lấy thẳng từ X (ảnh chụp hiện tại):")
            return pull_x(codes, args.sleep, args.dry_run)
        if src == "trends24":
            print("trends24 (24h gần nhất):")
            return pull_trends24(codes, args.sleep, args.dry_run)
        if src == "getdaytrends":
            print(f"getdaytrends (ngày {days[0]}→{days[-1]}, {len(hours)} mốc giờ):")
            return pull_getdaytrends(codes, days, hours, args.sleep, args.dry_run)
        raise SystemExit(f"Nguồn '{src}' không có. Chọn: auto | x | trends24 | getdaytrends")

    rows = []
    if args.source == "auto":
        # tụt cấp: nguồn gốc trước, trang chép lại sau — nguồn nào ra dữ liệu thì dừng
        for src in ("x", "trends24", "getdaytrends"):
            try:
                rows = run(src)
            except Exception as e:
                print(f"  nguồn '{src}' không dùng được ({type(e).__name__}) → thử nguồn dự phòng")
                continue
            if rows or args.dry_run:
                break
        if not rows and not args.dry_run:
            print("Cả 3 nguồn đều không ra dữ liệu — chạy `--check-sources` để biết nguồn nào hỏng.")
            return 1
    else:
        for src in [x.strip() for x in args.source.split(",") if x.strip()]:
            try:
                rows += run(src)
            except Exception as e:
                print(f"  nguồn '{src}' lỗi: {type(e).__name__}: {str(e)[:120]}")

    if args.dry_run:
        return 0
    if not rows:
        print("Không lấy được dòng nào — kiểm tra lại mạng hoặc thị trường.")
        return 1

    out_dir = repo_root() / args.out
    snap_path = out_dir / "x_trends_snapshots.csv"
    daily_path = out_dir / "x_trends_daily.csv"
    before = len(read_csv(snap_path))
    merged = merge_snapshots(read_csv(snap_path), rows)
    write_csv(snap_path, SNAP_COLS, merged)
    daily = build_daily(merged)
    write_csv(daily_path, DAILY_COLS, daily)

    span = f"{min(r['snapshot_utc'] for r in merged)} → {max(r['snapshot_utc'] for r in merged)}"
    print(f"\nĐã ghi {snap_path.relative_to(repo_root()).as_posix()}: "
          f"{len(merged)} dòng (+{len(merged) - before} mới), khoảng {span}")
    print(f"Đã ghi {daily_path.relative_to(repo_root()).as_posix()}: {len(daily)} trend-ngày")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
