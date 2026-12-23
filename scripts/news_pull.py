#!/usr/bin/env python3
"""Kéo TIN BÁO theo thị trường — đo *thị trường đang bận chuyện gì*, không đo sản phẩm.

VÌ SAO CÓ SCRIPT NÀY
Ba vế của đề bài "quét xu hướng thị trường" cần một nguồn trả lời được câu hỏi
"hôm nay nước này đang nói về cái gì, và mấy trang báo nào đang đẩy chuyện đó".
Bảng trending của Google/X chỉ cho **tên** xu hướng — danh từ riêng 3-5 ký tự, không đủ
chữ để phân loại chủ đề. Tin báo thì có **câu dài** (tiêu đề + mô tả), nên đây là nguồn
duy nhất trong bộ này vừa cho biết *chuyện gì* vừa cho biết *thuộc nhóm chủ đề nào*,
bằng đúng tiếng bản địa, miễn phí, không cần tài khoản.
Script chỉ THU THẬP + PHÂN LOẠI CHỦ ĐỀ PHỔ QUÁT. Nó KHÔNG lọc theo sản phẩm nào:
thị trường đang sốt bóng đá thì bảng ra bóng đá, đang nóng chiến sự thì ra chiến sự.
Việc nối tín hiệu về một sản phẩm là việc của tầng phân tích phía sau.

LẤY ĐƯỢC GÌ (4 đường, đã probe sống 21/08/2026)
  (a) top      Bảng tin đầu trang Google News theo nước — `news.google.com/rss?hl&gl&ceid`.
               Đây là "top các trang báo lớn" mà Google chọn cho nước đó. Trả 25-70 mục/lượt.
  (b) topics   Bảng tin theo MỤC: WORLD · NATION · BUSINESS · TECHNOLOGY · ENTERTAINMENT ·
               SPORTS · SCIENCE · HEALTH. Trả 50-70 mục/mục/lượt. Đây là chỗ trả lời trực
               tiếp "thị trường đang quan tâm NHÓM chủ đề nào" mà KHÔNG cần bộ từ khoá nào cả
               — nên nó không mang định kiến của người viết từ khoá.
  (c) query    Tìm theo từ khoá, có cửa sổ ngày qua toán tử `after:` / `before:`. Lùi được
               nhiều năm bằng cách cắt lát. Trả tối đa 100 bài/truy vấn (xem CẢNH BÁO 1).
  (d) outlets  RSS của từng toà soạn, khai trong `config/market_sources.json` -> news_outlets.
               Dùng để đối chiếu: Google chọn gì so với chính trang báo đó đẩy gì.
  (e) Tên toà soạn được trích cho MỌI bài (Google News để tên trong thẻ <source>, và dán
      " - Tên báo" vào cuối tiêu đề) rồi đếm tần suất → `--outlet-rank` in bảng "top trang báo".

KHÔNG LẤY ĐƯỢC (đã thử, có lỗi nguyên văn — đừng dò lại)
  * **Số người đọc / lượt xem một bài.** Google News và RSS toà soạn không phát hành chỉ số
    này. Mọi con số trong file này là SỐ BÀI, không phải số người.
  * **Danh sách dài hơn trần.** `&num=50`, `&limit=50`, `&hours=168` bị bỏ qua; đường tìm
    theo từ khoá vẫn trần 100 dù cửa sổ là 1 tháng hay 1 ngày.
  * **Mục lạ báo lỗi, không trả rỗng.** `/topic/BOGUSTOPIC` trả trang HTML →
    `XML hỏng: syntax error: line 1, column 0`. Nên sai tên mục là FAIL, không phải "không có tin".
  * **Vài feed toà soạn đã chết** (đo 21/08/2026): `rss.kompas.com/api/feed -> HTTP 403 Forbidden`,
    `rss.detik.com/index.php/detikcom -> RemoteDisconnected`,
    `vietnamnet.vn/rss/tin-moi-nhat.rss -> HTTP 404 Not Found`,
    `thaipbsworld.com/feed/ -> XML hỏng` (trang đã đổi sang HTML, không còn RSS).
    Các đường sống thay thế đã cập nhật vào `config/market_sources.json`. Feed chết KHÔNG bị
    xoá tự động — nó hiện ra ở `--check-sources` để người đọc biết ô nào trống và vì sao.

CẢNH BÁO ĐỌC SỐ — BẮT BUỘC HIỂU TRƯỚC KHI DÙNG
  1. **Trần 100 bài/truy vấn tìm-theo-từ-khoá.** Đo thật: một từ khoá thường gặp cho cửa sổ
     1 tháng → 100 mục; **thu về 1 ngày → vẫn 100 mục** (đo trên JP `選挙`, VN `"World Cup"`
     3 ngày, 21/08/2026). Chạm trần thì mọi so sánh tháng-với-tháng thành đường
     thẳng. Vì vậy script TỰ CẮT LÁT nhỏ dần (chia đôi cửa sổ) mỗi khi một lát trả đúng trần;
     lát 1 ngày mà vẫn trần thì ghi `volume_type="censored"`, **để trống `volume_value`** và ghi
     `">=100, không đo được"` vào `extra_json` — KHÔNG báo 100 như số thật (ghi 100 thì người
     sau cộng lại thành chỉ số giả). Chỉ được cộng số đếm khi `volume_type="articles"`.
  2. **`rank` là thứ tự Google/feed trả về, KHÔNG phải mức quan tâm.** Không có lượng đọc đi
     kèm để kiểm; đừng đọc hạng 1 là "được đọc nhiều nhất".
  3. **Số mục mỗi lượt không cố định** (25-70 với đường Google). Vì vậy tỷ trọng chủ đề phải
     tính theo NGÀY và kèm mẫu số tuyệt đối, không so giữa hai lượt kéo có số mục khác nhau.
  4. **Feed toà soạn = trang "mới nhất" của báo đó**, không phải toàn bộ bài của báo đó, và mỗi
     báo phát hành độ dài khác nhau (đo được: 7 → 1.000 mục). **Cấm** dùng số bài của feed để
     nói "báo A nói nhiều hơn báo B".
  5. **Tên toà soạn ở đường Google là nhãn Google gán.** Cùng một báo có thể ra hai cách viết
     giữa các thị trường; bảng `--outlet-rank` là ảnh chụp của lượt kéo này, không phải bảng
     xếp hạng ngành.
  6. **Ngày là ngày xuất bản theo feed, quy về UTC.** Lệch tới ±1 ngày so với giờ địa phương —
     đối chiếu với lịch đăng bài thì phải quy đổi trước.
  7. **0 dòng là LỖI, không phải "không có tin".** Trạng thái EMPTY/FAIL hiện đỏ ở cuối lượt
     chạy và trong manifest; mã thoát 1 khi cả lượt không ra dòng nào.

CÁCH DÙNG (mã thị trường đọc từ registry — `--markets` chỉ để hẹp lại)
    # mặc định: bảng tin đầu trang + RSS toà soạn, mọi thị trường trong registry
    python scripts/news_pull.py
    python scripts/news_pull.py --markets VN,JP

    # theo mục chủ đề (không cần từ khoá) — "thị trường quan tâm nhóm nào"
    python scripts/news_pull.py --markets JP --topics SPORTS,TECHNOLOGY,BUSINESS
    python scripts/news_pull.py --markets VN --topics all
    python scripts/news_pull.py --list-topics

    # tìm theo từ khoá, có cửa sổ ngày (tự cắt lát khi chạm trần 100)
    python scripts/news_pull.py --markets JP --query "選挙" --from 2026-08-18 --to 2026-08-20
    python scripts/news_pull.py --markets VN --query "World Cup" --query "bão" --from 2026-07-01 --to 2026-07-31
    python scripts/news_pull.py --markets TW --query "颱風" --from 2026-08-19 --to 2026-08-20 --max-requests 20

    # gộp nhiều đường trong 1 lượt + bảng top trang báo
    python scripts/news_pull.py --markets VN,JP --topics WORLD,SPORTS --top --outlets --outlet-rank

    # hai chế độ không ghi dữ liệu
    python scripts/news_pull.py --topics all --dry-run            # chỉ in kế hoạch gọi, không tải gì
    python scripts/news_pull.py --markets ID,TH --check-sources   # feed nào sống/chết + lỗi nguyên văn

ĐẦU RA
    Raw Data/Market Trends/news/news_<YYYYMMDD>.csv   — gộp dồn, khử trùng lặp, utf-8-sig.
        Lược đồ = tk.CLASSIFIED_COLS (lược đồ tín hiệu chung + nhãn chủ đề).
        source="google_news" cho (a)(b)(c) · source="news_outlet" cho (d).
        source_detail: "top" | "topic:SPORTS" | "search:<từ khoá>" | "search_count:<từ khoá>" | "<tên báo>".
        Dòng `search_count:` là dòng ĐẾM (1 dòng/lát ngày), phần còn lại là 1 dòng/bài.
    Raw Data/Market Trends/news/manifest_news_<YYYYMMDD-HHMMSS>.md — bản đồ năng lực lượt chạy.
"""
from __future__ import annotations

import argparse
import re
import sys
import urllib.parse
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import trendkit as tk  # noqa: E402

GN_ROOT = "https://news.google.com/rss"

#: Mục chủ đề Google News phát hành cho mọi thị trường (đã probe sống cả 8).
TOPICS = ["WORLD", "NATION", "BUSINESS", "TECHNOLOGY",
          "ENTERTAINMENT", "SPORTS", "SCIENCE", "HEALTH"]

#: Trần cứng của đường tìm-theo-từ-khoá. Xem CẢNH BÁO 1.
SEARCH_CEILING = 100

CAVEATS = [
    "Trần 100 bài/truy vấn tìm-theo-từ-khoá: lát nào `volume_type=censored` thì số đếm để trống, "
    "chỉ đọc được là \">=100, không đo được\". Chỉ cộng các lát có `volume_type=articles`.",
    "`rank` = thứ tự Google/feed trả về, KHÔNG phải mức quan tâm hay lượt đọc.",
    "Số mục mỗi lượt không cố định (25-70 với đường Google, 7-1.000 với feed toà soạn) → "
    "tỷ trọng chủ đề phải tính theo NGÀY và luôn in kèm mẫu số tuyệt đối.",
    "Cấm so số bài giữa hai toà soạn: feed là trang 'mới nhất' của báo đó, độ dài do báo tự chọn.",
    "Tên toà soạn ở đường Google là nhãn Google gán, có thể khác cách viết giữa các thị trường.",
    "date_utc = ngày xuất bản theo feed, quy về UTC (lệch tới ±1 ngày so với giờ địa phương).",
    "0 dòng = LỖI của phép đo, KHÔNG phải 'thị trường không có tin'.",
]


class Budget:
    """Đếm lượt gọi mạng. Cắt lát tự động có thể nở ra rất nhiều lượt — phải có trần."""

    def __init__(self, limit: int):
        self.limit = limit
        self.used = 0

    def spend(self) -> None:
        if self.used >= self.limit:
            raise tk.FetchError(
                f"hết hạn mức lượt gọi (--max-requests {self.limit}) — chạy lại với cửa sổ ngày hẹp hơn")
        self.used += 1


# ---------------------------------------------------------------- dựng URL


def _gn_query(conf: dict) -> str:
    gn = conf["google_news"]
    return urllib.parse.urlencode({"hl": gn["hl"], "gl": gn["gl"], "ceid": gn["ceid"]})


def url_top(conf: dict) -> str:
    return f"{GN_ROOT}?{_gn_query(conf)}"


def url_topic(conf: dict, topic: str) -> str:
    return f"{GN_ROOT}/headlines/section/topic/{topic}?{_gn_query(conf)}"


def url_search(conf: dict, q: str) -> str:
    return f"{GN_ROOT}/search?q={urllib.parse.quote(q)}&{_gn_query(conf)}"


# ---------------------------------------------------------------- bóc nội dung

_TAGS = re.compile(r"<[^>]+>")
_WS = re.compile(r"\s+")
_SEP = " - "


def _clean(text: str) -> str:
    return _WS.sub(" ", _TAGS.sub(" ", text or "")).strip()


def split_outlet(item: dict, declared: str = "") -> tuple[str, str]:
    """Tách (tên toà soạn, tiêu đề sạch).

    Google News để tên nguồn trong thẻ <source> VÀ dán " - Tên báo" vào cuối tiêu đề; đuôi này
    có thể bị cắt cụt nên phải so bằng tiền tố đã chuẩn hoá, không so bằng chuỗi thô.
    Với feed của chính toà soạn thì tên đã biết trước (`declared`) — không đoán lại.
    """
    title = (item.get("title") or "").strip()
    outlet = declared or (item.get("source") or "").strip()
    if _SEP in title:
        head, tail = title.rsplit(_SEP, 1)
        head, tail = head.strip(), tail.strip()
        n_tail, n_outlet = tk.norm_item(tail), tk.norm_item(outlet)
        if not outlet:
            outlet, title = tail, head
        elif n_tail and (n_tail == n_outlet or n_outlet.startswith(n_tail)):
            title = head
    return outlet, title


def _context(title: str, description: str) -> str:
    """Chuỗi cho bộ phân loại chủ đề đọc: tiêu đề + mô tả, đã bỏ thẻ HTML, không lặp tiêu đề."""
    desc = _clean(description)
    if desc and tk.norm_item(desc).startswith(tk.norm_item(title)[:40]):
        desc = ""
    return f"{title} · {desc}" if desc else title


def article_rows(items: list[dict], *, market: str, source: str, source_detail: str,
                 lang: str, max_items: int, declared_outlet: str = "",
                 extra_base: dict | None = None) -> list[dict]:
    """Mỗi bài = 1 dòng theo lược đồ chung, đã gắn nhãn chủ đề."""
    rows: list[dict] = []
    for i, it in enumerate(items[:max_items], 1):
        outlet, title = split_outlet(it, declared_outlet)
        if not title:
            continue
        ctx = _context(title, it.get("description", ""))
        extra = dict(extra_base or {})
        extra["outlet"] = outlet
        row = tk.signal(
            market, source,
            source_detail=source_detail,
            date_utc=tk.parse_date(it.get("published", "")),
            rank=i,
            item_raw=title,
            context_text=ctx,
            volume_type="none",
            lang=lang,
            url=(it.get("link") or ""),
            extra=extra,
        )
        row.update(tk.classify(title, ctx))
        rows.append(row)
    return rows


def count_row(market: str, *, query: str, day_from: date, day_to: date, n: int,
              lang: str, url: str) -> dict:
    """Dòng ĐẾM cho một lát ngày của một truy vấn.

    Chạm trần → `volume_type="censored"` và BỎ TRỐNG số đếm. Xem CẢNH BÁO 1.
    """
    censored = n >= SEARCH_CEILING
    extra = {
        "window": f"{day_from.isoformat()}..{day_to.isoformat()}",
        "days": (day_to - day_from).days + 1,
        "raw_items": n,
    }
    if censored:
        extra["note"] = ">=100, không đo được (trần Google News cho 1 truy vấn)"
        extra["ceiling"] = SEARCH_CEILING
    ctx = (f"đếm bài cho truy vấn \"{query}\" trong {extra['window']}: "
           + (">=100 — chạm trần, không đo được" if censored else f"{n} bài"))
    row = tk.signal(
        market, "google_news",
        source_detail=f"search_count:{query}",
        date_utc=day_from.isoformat(),
        rank="",
        item_raw=query,
        context_text=ctx,
        volume_value=("" if censored else n),
        volume_type=("censored" if censored else "articles"),
        lang=lang,
        url=url,
        extra=extra,
    )
    row.update(tk.classify(query, ctx))
    return row


# ---------------------------------------------------------------- gọi mạng


def feed(url: str, *, pause: float, budget: Budget, retries: int = 3) -> list[dict]:
    budget.spend()
    return tk.rss_items(tk.fetch(url, retries=retries, pause=pause))


def _res(market: str, source: str, status: str, rows: int, note: str = "") -> dict:
    return {"market": market, "source": source, "status": status, "rows": rows, "note": note}


def pull_feed(market: str, label: str, url: str, *, pause: float, budget: Budget,
              rows: list[dict], results: list[dict], **kw) -> None:
    """Kéo 1 feed. Một feed hỏng KHÔNG được làm chết cả lượt chạy."""
    try:
        items = feed(url, pause=pause, budget=budget)
    except tk.FetchError as exc:
        results.append(_res(market, label, "FAIL", 0, str(exc)))
        print(f"   [FAIL] {market} {label}: {str(exc)[:150]}")
        return
    new = article_rows(items, market=market, **kw)
    rows.extend(new)
    status = "OK" if new else "EMPTY"
    note = "" if new else f"feed trả 0 mục — {url}"
    results.append(_res(market, label, status, len(new), note))
    print(f"   [{status}] {market} {label}: {len(new)} bài")


def pull_query(market: str, conf: dict, query: str, *, day_from: date | None, day_to: date | None,
               pause: float, budget: Budget, max_items: int,
               rows: list[dict], results: list[dict]) -> None:
    """Tìm theo từ khoá, TỰ CẮT LÁT khi chạm trần 100 (xem CẢNH BÁO 1)."""
    lang = conf["lang"]
    label = f"google_news search:{query}"

    if not (day_from and day_to):
        url = url_search(conf, query)
        try:
            items = feed(url, pause=pause, budget=budget)
        except tk.FetchError as exc:
            results.append(_res(market, label, "FAIL", 0, str(exc)))
            print(f"   [FAIL] {market} {label}: {str(exc)[:150]}")
            return
        new = article_rows(items, market=market, source="google_news",
                           source_detail=f"search:{query}", lang=lang, max_items=max_items)
        today = date.fromisoformat(tk.today_utc())
        new.append(count_row(market, query=query, day_from=today, day_to=today,
                             n=len(items), lang=lang, url=url))
        rows.extend(new)
        n_articles = len(new) - 1  # trừ dòng đếm — trạng thái phải tính theo SỐ BÀI
        status = "OK" if n_articles else "EMPTY"
        if len(items) >= SEARCH_CEILING:
            note = "chạm trần 100 — không có cửa sổ ngày nên KHÔNG cắt lát được, số đếm bị kiểm duyệt"
        elif not n_articles:
            note = f"truy vấn không có bài nào — {url}"
        else:
            note = "1 lát đếm (không có cửa sổ ngày)"
        results.append(_res(market, label, status, n_articles, note))
        print(f"   [{status}] {market} {label}: {len(items)} bài"
              + (" (CHẠM TRẦN — thêm --from/--to để cắt lát)" if len(items) >= SEARCH_CEILING else ""))
        return

    todo: list[tuple[date, date]] = [(day_from, day_to)]
    n_articles = n_slices = n_censored = 0
    notes: list[str] = []
    while todo:
        a, b = todo.pop(0)
        q = f"{query} after:{a.isoformat()} before:{(b + timedelta(days=1)).isoformat()}"
        url = url_search(conf, q)
        try:
            items = feed(url, pause=pause, budget=budget)
        except tk.FetchError as exc:
            notes.append(f"{a}..{b}: {exc}")
            print(f"   [FAIL] {market} {label} {a}..{b}: {str(exc)[:120]}")
            continue

        new = article_rows(items, market=market, source="google_news",
                           source_detail=f"search:{query}", lang=lang, max_items=max_items,
                           extra_base={"window": f"{a.isoformat()}..{b.isoformat()}"})
        rows.extend(new)
        n_articles += len(new)

        if len(items) >= SEARCH_CEILING and a < b:
            # Chạm trần mà lát còn chẻ được → chẻ tiếp, KHÔNG ghi dòng đếm cho lát này
            # (ghi 100 ở đây là ghi một con số bịa).
            mid = a + timedelta(days=(b - a).days // 2)
            todo.insert(0, (mid + timedelta(days=1), b))
            todo.insert(0, (a, mid))
            print(f"   … {market} \"{query}\" {a}..{b} chạm trần {SEARCH_CEILING} → cắt lát")
            continue

        rows.append(count_row(market, query=query, day_from=a, day_to=b,
                              n=len(items), lang=lang, url=url))
        n_slices += 1
        if len(items) >= SEARCH_CEILING:
            n_censored += 1
            notes.append(f"{a}: lát 1 ngày vẫn >=100 → không đo được")
            print(f"   ! {market} \"{query}\" {a}: lát 1 ngày vẫn >={SEARCH_CEILING} → censored")

    # `rows` trong manifest = SỐ BÀI. Dòng đếm KHÔNG được tính vào đây, nếu không thì một
    # truy vấn không ra bài nào vẫn báo xanh nhờ mấy dòng bookkeeping (0 dòng phải là LỖI).
    status = "OK" if n_articles else "EMPTY"
    notes.insert(0, f"{n_slices} lát đếm ghi kèm")
    if n_censored:
        notes.insert(0, f"{n_censored}/{n_slices} lát bị trần 100 → volume_value để trống")
    if not n_articles:
        notes.insert(0, "không có bài nào trong cửa sổ")
    results.append(_res(market, label, status, n_articles, "; ".join(notes)[:280]))
    print(f"   [{status}] {market} {label}: {n_articles} bài · {n_slices} lát đếm"
          + (f" · {n_censored} lát bị trần" if n_censored else ""))


# ---------------------------------------------------------------- chế độ phụ


def plan_urls(markets: list[str], *, do_top: bool, topics: list[str], queries: list[str],
              do_outlets: bool, day_from: date | None,
              day_to: date | None) -> list[tuple[str, str, str]]:
    """(thị trường, nhãn, url) — dùng cho --dry-run và --check-sources."""
    out: list[tuple[str, str, str]] = []
    for m in markets:
        conf = tk.market_conf(m)
        if do_top:
            out.append((m, "google_news top", url_top(conf)))
        for t in topics:
            out.append((m, f"google_news topic:{t}", url_topic(conf, t)))
        for q in queries:
            qq = (f"{q} after:{day_from.isoformat()} before:{(day_to + timedelta(days=1)).isoformat()}"
                  if day_from and day_to else q)
            out.append((m, f"google_news search:{q}", url_search(conf, qq)))
        if do_outlets:
            for o in conf["news_outlets"]:
                out.append((m, f"news_outlet {o['name']}", o["rss"]))
            if not conf["news_outlets"]:
                out.append((m, "news_outlet (chưa khai)", ""))
    return out


def check_sources(plan: list[tuple[str, str, str]], *, pause: float,
                  budget: Budget) -> list[dict]:
    """Chỉ thử nguồn còn sống. KHÔNG ghi dòng dữ liệu nào."""
    results: list[dict] = []
    print(f"{'Thị trường':<11} {'Nguồn':<34} {'Trạng thái':<11} {'Mục':>5}  Lỗi nguyên văn")
    print("-" * 110)
    for market, label, url in plan:
        if not url:
            results.append(_res(market, label, "EMPTY", 0,
                                "chưa khai news_outlets cho thị trường này trong config/market_sources.json"))
        else:
            try:
                items = feed(url, pause=pause, budget=budget, retries=1)
                results.append(_res(market, label, "OK" if items else "EMPTY", len(items),
                                    "" if items else f"feed trả 0 mục — {url}"))
            except tk.FetchError as exc:
                results.append(_res(market, label, "FAIL", 0, str(exc)))
        r = results[-1]
        print(f"{r['market']:<11} {r['source'][:34]:<34} {r['status']:<11} {r['rows']:>5}  {r['note'][:62]}")
    return results


def _outlet_of(row: dict) -> str:
    """Đọc tên toà soạn đã cất trong extra_json (không nạp json cho từng dòng)."""
    blob = row.get("extra_json") or ""
    m = re.search(r'"outlet":\s*"((?:[^"\\]|\\.)*)"', blob)
    return (m.group(1).replace('\\"', '"') if m else "") or "(không rõ)"


def print_outlet_rank(rows: list[dict], top: int = 20) -> None:
    """Bảng 'top trang báo' — đếm tần suất theo toà soạn. Là ảnh chụp của lượt kéo này."""
    per: dict[str, Counter] = {}
    for r in rows:
        if r.get("source_detail", "").startswith("search_count:"):
            continue
        per.setdefault(r["market"], Counter())[_outlet_of(r)] += 1
    print("\n== Top trang báo trong lượt kéo này (số BÀI, không phải số người đọc)")
    for market, cnt in per.items():
        tot = sum(cnt.values())
        print(f"\n  {market} — {tot} bài / {len(cnt)} toà soạn")
        for i, (name, n) in enumerate(cnt.most_common(top), 1):
            print(f"    {i:>2}. {name[:44]:<46} {n:>4} bài  ({n / tot * 100:.1f}%)")


def print_topic_mix(rows: list[dict], top: int = 8) -> None:
    """Tỷ trọng nhóm chủ đề — câu trả lời cho 'thị trường đang quan tâm nhóm nào'."""
    per: dict[str, Counter] = {}
    for r in rows:
        if r.get("source_detail", "").startswith("search_count:"):
            continue
        per.setdefault(r["market"], Counter())[r.get("topic_primary", "OTHER")] += 1
    print("\n== Nhóm chủ đề (bộ luật chủ đề phổ quát, KHÔNG lọc theo sản phẩm nào)")
    if not per:
        print("  (lượt này không có dòng bài nào — chỉ có dòng đếm truy vấn)")
    for market, cnt in per.items():
        tot = sum(cnt.values())
        mix = " · ".join(f"{k} {v}({v / tot * 100:.0f}%)" for k, v in cnt.most_common(top))
        print(f"  {market} (n={tot}): {mix}")


def print_sample(rows: list[dict], n: int) -> None:
    """In vài dòng thật để người đọc tự soi xem có phải rác không."""
    if n <= 0 or not rows:
        return
    step = max(1, len(rows) // n)
    print(f"\n== Dòng dữ liệu mẫu ({min(n, len(rows))}/{len(rows)} dòng — tự soi xem có phải rác không)")
    for r in rows[::step][:n]:
        print(f"  [{r['market']}·{r['source']}·{r['source_detail'][:26]}] {r['date_utc']} "
              f"r{r['rank'] or '-'} {r['topic_primary']}: {r['item_raw'][:88]}")


# ---------------------------------------------------------------- CLI


def _day(value: str | None, flag: str) -> date | None:
    if not value:
        return None
    try:
        return date.fromisoformat(value.strip())
    except ValueError:
        raise SystemExit(f"{flag} phải theo dạng YYYY-MM-DD, nhận được: {value!r}")


def _stamp() -> str:
    return tk.now_utc().replace("-", "").replace(":", "").replace("T", "-").rstrip("Z")


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Kéo tin báo theo thị trường (Google News: đầu trang / mục chủ đề / từ khoá; "
                    "và RSS từng toà soạn). Đo thị trường đang bận chuyện gì, KHÔNG lọc theo sản phẩm.",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    tk.add_common_args(ap)
    ap.add_argument("--top", action=argparse.BooleanOptionalAction, default=None,
                    help="Bảng tin đầu trang theo nước. Mặc định: BẬT khi không dùng --topics/--query.")
    ap.add_argument("--outlets", action=argparse.BooleanOptionalAction, default=None,
                    help="RSS từng toà soạn khai trong config/market_sources.json. Mặc định như --top.")
    ap.add_argument("--topics", help=f"Mục chủ đề, ngăn bằng phẩy, hoặc 'all'. Có: {', '.join(TOPICS)}")
    ap.add_argument("--query", action="append", default=[],
                    help="Từ khoá tìm (dùng nhiều lần được). Chạm trần 100 → script tự cắt lát.")
    ap.add_argument("--from", dest="date_from", help="Ngày đầu cửa sổ tìm (YYYY-MM-DD) — toán tử after:")
    ap.add_argument("--to", dest="date_to", help="Ngày cuối cửa sổ tìm (YYYY-MM-DD) — toán tử before:")
    ap.add_argument("--max-items", type=int, default=None,
                    help="Trần số bài lấy mỗi feed (mặc định: defaults.google_news.max_items).")
    ap.add_argument("--max-requests", type=int, default=None,
                    help="Trần lượt gọi mạng cả lượt chạy — chặn cắt lát nở vô hạn. "
                         "Bỏ trống thì tự suy từ chính kế hoạch gọi (số lượt đã lên kế hoạch + biên "
                         "cho cắt lát), nên thêm feed vào config KHÔNG làm lượt chạy chết giữa chừng.")
    ap.add_argument("--outlet-rank", action="store_true", help="In bảng đếm theo toà soạn (top trang báo).")
    ap.add_argument("--sample", type=int, default=3, help="Số dòng mẫu in ra cuối lượt (0 = tắt).")
    ap.add_argument("--list-topics", action="store_true", help="In danh sách mục chủ đề rồi thoát.")
    args = ap.parse_args()

    if args.list_topics:
        print("Mục chủ đề Google News (đường /rss/headlines/section/topic/<TOPIC>):")
        for t in TOPICS:
            print(f"  {t}")
        return 0

    dflt = tk.defaults()
    pause = args.pause if args.pause is not None else float(dflt.get("request_pause_sec", 1.0))
    max_items = args.max_items or int((dflt.get("google_news") or {}).get("max_items", 100))
    markets = tk.resolve_markets(args.markets, allow_guessed=args.allow_guessed_locale or args.dry_run or args.check_sources)

    topics: list[str] = []
    if args.topics:
        raw = [t.strip().upper() for t in args.topics.split(",") if t.strip()]
        topics = list(TOPICS) if "ALL" in raw else raw
        bad = [t for t in topics if t not in TOPICS]
        if bad:
            raise SystemExit(f"Mục chủ đề không có: {', '.join(bad)}. Xem --list-topics.")

    queries = [q.strip() for q in args.query if q.strip()]
    day_from, day_to = _day(args.date_from, "--from"), _day(args.date_to, "--to")
    if bool(day_from) != bool(day_to):
        raise SystemExit("--from và --to phải đi cùng nhau (cửa sổ ngày cho đường tìm từ khoá).")
    if day_from and day_to and day_from > day_to:
        raise SystemExit(f"--from ({day_from}) sau --to ({day_to}).")
    if (day_from or day_to) and not queries:
        print("⚠ --from/--to chỉ áp cho --query; bảng đầu trang và mục chủ đề luôn là ảnh chụp hiện tại.")

    explicit = bool(topics or queries)
    do_top = args.top if args.top is not None else (not explicit)
    do_outlets = args.outlets if args.outlets is not None else (not explicit)
    if not (do_top or do_outlets or topics or queries):
        raise SystemExit("Không còn đường nào để kéo — bỏ --no-top/--no-outlets, hoặc thêm --topics/--query.")

    outdir = Path(args.out) if args.out else (tk.OUT_ROOT / "news")
    if not args.dry_run:   # dry-run không được để lại dấu vết trên đĩa, kể cả thư mục rỗng
        outdir.mkdir(parents=True, exist_ok=True)
    command = "python scripts/news_pull.py " + " ".join(sys.argv[1:])
    plan = plan_urls(markets, do_top=do_top, topics=topics, queries=queries,
                     do_outlets=do_outlets, day_from=day_from, day_to=day_to)
    # Trần lượt gọi: SUY TỪ KẾ HOẠCH, không phải hằng số. Trần cứng 120 cũ được đặt khi cấu hình
    # mới có 38 feed toà soạn; thêm feed vào config/market_sources.json là lượt chạy chết giữa
    # chừng ở đúng con số đó mà không ai sửa script. Biên cộng thêm dành cho đường tìm-theo-từ-khoá
    # (mỗi truy vấn có thể tự cắt lát nhiều lượt) — đó mới là thứ trần này sinh ra để chặn.
    max_requests = args.max_requests if args.max_requests is not None else len(plan) + max(60, len(plan) // 2)
    budget = Budget(max_requests)
    csv_path = outdir / f"news_{tk.today_utc().replace('-', '')}.csv"

    if args.dry_run:
        print(f"== Kế hoạch gọi (KHÔNG tải gì) · {len(markets)} thị trường · {len(plan)} lượt "
              f"· giãn cách {pause}s · trần {max_requests} lượt"
              f"{'' if args.max_requests is not None else ' (tự suy từ kế hoạch)'}")
        print(f"   Ghi ra: {csv_path}")
        for market, label, url in plan:
            print(f"   {market:<5} {label:<40} {url or '(chưa khai nguồn)'}")
        if queries and not (day_from and day_to):
            print(f"   ⚠ Truy vấn không có cửa sổ ngày → không cắt lát được khi chạm trần {SEARCH_CEILING}.")
        if queries and day_from and day_to:
            print(f"   ⓘ Cắt lát tự động có thể tốn tới ~{(day_to - day_from).days * 2 + 1} "
                  f"lượt/truy vấn/thị trường.")
        return 0

    if args.check_sources:
        results = check_sources(plan, pause=pause, budget=budget)
        tk.write_manifest(outdir / f"manifest_check_sources_{_stamp()}.md",
                          tool="news_pull.py --check-sources", command=command,
                          markets=markets, results=results,
                          caveats=CAVEATS + ["Chế độ --check-sources KHÔNG ghi dòng dữ liệu nào."])
        return tk.report(results)

    rows: list[dict] = []
    results: list[dict] = []
    for market in markets:
        conf = tk.market_conf(market)
        gn = conf["google_news"]
        print(f"\n-- {market} (hl={gn['hl']} gl={gn['gl']} ceid={gn['ceid']}"
              f"{' · dùng mặc định suy ra' if conf['derived'] else ''})")

        if do_top:
            pull_feed(market, "google_news top", url_top(conf), pause=pause, budget=budget,
                      rows=rows, results=results, source="google_news", source_detail="top",
                      lang=conf["lang"], max_items=max_items)
        for t in topics:
            pull_feed(market, f"google_news topic:{t}", url_topic(conf, t), pause=pause,
                      budget=budget, rows=rows, results=results, source="google_news",
                      source_detail=f"topic:{t}", lang=conf["lang"], max_items=max_items,
                      extra_base={"topic_section": t})
        for q in queries:
            pull_query(market, conf, q, day_from=day_from, day_to=day_to, pause=pause,
                       budget=budget, max_items=max_items, rows=rows, results=results)
        if do_outlets:
            if not conf["news_outlets"]:
                results.append(_res(market, "news_outlet", "EMPTY", 0,
                                    "chưa khai news_outlets cho thị trường này trong config/market_sources.json"))
                print("   [EMPTY] news_outlet: chưa khai nguồn nào trong config/market_sources.json")
            for o in conf["news_outlets"]:
                pull_feed(market, f"news_outlet {o['name']}", o["rss"], pause=pause, budget=budget,
                          rows=rows, results=results, source="news_outlet",
                          source_detail=o["name"], lang=conf["lang"], max_items=max_items,
                          declared_outlet=o["name"], extra_base={"feed": o["rss"]})

    added, total = tk.write_signals(csv_path, rows, cols=tk.CLASSIFIED_COLS)
    print(f"\n== Ghi {csv_path}: +{added} dòng mới / {total} dòng trong file "
          f"({len(rows)} dòng kéo lượt này, phần chênh là dòng trùng đã gộp)")

    tk.write_manifest(outdir / f"manifest_news_{_stamp()}.md", tool="news_pull.py", command=command,
                      markets=markets, results=results,
                      caveats=CAVEATS + [f"Đã dùng {budget.used}/{budget.limit} lượt gọi mạng.",
                                         f"File dữ liệu: {csv_path.as_posix()}"])

    if rows:
        print_topic_mix(rows)
        if args.outlet_rank:
            print_outlet_rank(rows)
        print_sample(rows, args.sample)
    return tk.report(results)


if __name__ == "__main__":
    raise SystemExit(main())
