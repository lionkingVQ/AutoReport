#!/usr/bin/env python3
"""Kéo BẢNG NÓNG của cộng đồng Reddit theo thị trường — không tài khoản, không phí API.

Vì sao có script này:
Reddit là chỗ người ta nói *tại sao* họ quan tâm một chuyện, chứ không chỉ *có* quan tâm.
Bảng tin báo cho biết toà soạn đăng gì; bảng nóng Reddit cho biết cộng đồng chịu bỏ thời gian
tranh luận về cái gì. Hai thứ đó thường lệch nhau, và chỗ lệch mới là tín hiệu.
Script này lấy đúng bảng nóng theo NGÀY (hot / top-day / rising) của các subreddit khai trong
`config/market_sources.json` → `markets.<MÃ>.reddit_subs`, đổ về cùng một lược đồ tín hiệu với
mọi nguồn xu hướng khác (`scripts/trendkit.py`) để tầng phân tích gộp liên nguồn được.

Bộ này đo THỊ TRƯỜNG ĐANG QUAN TÂM GÌ. Không lọc theo sản phẩm, không có khái niệm
"tin này không liên quan app của tôi" — thị trường sốt bóng đá thì bảng ra bóng đá.

------------------------------------------------------------------ LẤY ĐƯỢC GÌ
  * Tiêu đề bài, subreddit, thứ hạng trong bảng, thời điểm đăng, đường dẫn thật.
  * Điểm (score) + số bình luận + cờ flair — KHI đường lấy được cho (xem bảng bên dưới).
  * Cờ bài đã bị gỡ (`extra_json.removed` = moderator|reddit|deleted) để không đọc bài đã bay
    như bài đang nóng, và cờ bài ghim (`extra_json.pinned_guess`).
  * Nhãn chủ đề phổ quát (thể thao / chiến sự / kinh tế / ...) do `trendkit.classify` gán,
    chạy trên tiêu đề + phần đầu nội dung bài.
  * Ba kiểu sắp xếp: `hot` (thuật toán nóng của Reddit), `top` (theo cửa sổ ngày/tuần...),
    `rising` (đang lên nhanh). Có cả `new`, `controversial` nếu gọi tay.
  * Nền toàn cầu qua `--world` (r/popular, r/all) để so bảng thị trường với bảng thế giới.

------------------------------------------------------------ KHÔNG LẤY ĐƯỢC GÌ
  * **Không có "Reddit theo quốc gia".** Reddit không cắt bảng theo nước. Cái ta gọi là
    "bảng của thị trường JP" chỉ là bảng của mấy subreddit *về* Nhật (r/japan, r/japanlife) —
    người viết trong đó phần lớn là người nước ngoài ở Nhật hoặc quan tâm tới Nhật, KHÔNG phải
    dân bản địa. Đây là hạn chế của nền tảng, không phải lỗi script.
  * **Không có số lượt xem.** Reddit không phát hành view của bài cho người ngoài.
  * **Không có nhân khẩu học** (tuổi, giới, tỉnh/thành) — Reddit không cung cấp.
  * **Không có lịch sử bảng nóng.** "Hôm 12/08 bảng nóng r/japan có gì" là câu KHÔNG trả lời
    được sau đó: hot/rising là ảnh chụp thời điểm. Muốn có lịch sử thì phải chạy script này
    theo lịch mỗi ngày. Chỉ `top` với cửa sổ ngày là còn dựng lại được gần đúng từ kho lưu.

--------------------------------------- BỐN ĐƯỜNG LẤY, TỰ TỤT CẤP (đo ngày 21/08/2026)
Thứ tự thử: `reddit_json` → `reddit_rss` → `pullpush` → `arctic`. Manifest ghi rõ mỗi ô
đã đi bằng đường nào (cột Nguồn ghi `reddit:<đường>`), vì chất lượng số của bốn đường KHÁC NHAU:

| Đường | Thứ hạng | Điểm/bình luận | Trạng thái từ môi trường này |
|---|---|---|---|
| `reddit_json` www.reddit.com/r/X/hot.json | thật | thật, tức thời | **CHẶN** — `HTTP 403 Blocked` (mọi sort, cả api.reddit.com) |
| `reddit_rss` www.reddit.com/r/X/hot.rss | thật (đúng thứ tự bảng) | KHÔNG có trong feed → đi vay ở kho lưu | **CHẠY nhưng NHỎ GIỌT** — đo được ~1 lượt thành công mỗi 20-50 giây (gọi cách 8s → 2/6 lượt qua; cách 15s → 1/6), còn lại `HTTP 429` |
| `pullpush` api.pullpush.io | *xấp xỉ* (kho lưu không có "hot") | có nhưng hay là số lúc mới đăng | **KHÔNG DÙNG ĐƯỢC cho bảng ngày** — kho đã ĐỨNG: bài mới nhất trả về là ~19/05/2025; thêm `HTTP 429 {"error":"Rate limit exceeded. This website does not provide free scraping resources for agents..."}` |
| `arctic` arctic-shift.photon-reddit.com | *xấp xỉ* | có, tin được KHI bài đã được quét lại | **CHẠY**, giới hạn nhẹ |

Vì PullPush đứng ở T5/2025, mọi lượt gọi có `after` trong 24-48h đều trả 0 bài → script coi đó là
đường chết và tụt tiếp xuống Arctic Shift. **Đừng "chữa" bằng cách bỏ tham số `after`**: bỏ ra thì
PullPush trả bài top mọi thời đại (Abe 2022, 13.717 điểm) và ta dán nhãn "bảng nóng hôm nay" lên
một bài bốn năm trước. Script cố tình ném lỗi thay vì làm việc đó, và bỏ hẳn đường này sau 2 lần
liên tiếp trong cùng lượt chạy (mỗi lượt gọi vô ích vẫn bị tính vào hạn mức).

Vì hạn mức RSS nhỏ giọt, script CHỜ chứ không bỏ: mỗi lượt 429 sẽ đợi 20s → 45s → 75s rồi thử
lại (`--rss-patience`, mặc định 2 lần chờ). Bỏ sớm là mất THỨ TỰ BẢNG THẬT — thứ duy nhất kho lưu
không dựng lại được. Hệ quả cần biết trước: một lượt 10 ô có thể mất 5-10 phút; đây là việc chạy
theo lịch nền, không phải việc bấm-là-có.

Đường phụ đã thử và loại: `old.reddit.com/r/X/hot.json` và `old.reddit.com/r/X/hot/.rss` trả trang
HTML chào mừng chứ không phải dữ liệu (XML lỗi `invalid token`); `api.reddit.com/r/X/hot` trả
`HTTP 403 Blocked`; UA kiểu `curl/8.x` bị xử nặng hơn UA trình duyệt (thêm cả 403); `min_score` /
`sort=score` của Arctic Shift không tồn tại (`{"error":"Unknown query parameter: 'min_score'"}`,
`{"error":"'sort' must be one of asc, desc"}`).

-------------------------------------- CẢNH BÁO ĐỌC SỐ (bắt buộc hiểu trước khi dùng)
 1. **Reddit lệch mạnh về người dùng tiếng Anh, đô thị, phương Tây, trẻ, nam.** Với phần lớn
    thị trường châu Á nó KHÔNG đại diện cho dân số thị trường đó: r/japan bàn tiếng Anh,
    r/VietNam nhỏ hơn Facebook Việt Nam vài bậc độ lớn. Dùng Reddit làm **tín hiệu bổ sung**
    (bắt sớm, đọc lý lẽ, thấy tranh luận) — TUYỆT ĐỐI không làm nền cho kết luận về thị trường.
    Kết luận phải neo vào nguồn bản địa (báo trong nước, Wikipedia ngôn ngữ bản địa, YouTube
    theo vùng) rồi mới lấy Reddit đối chiếu.
 2. **Bộ sắp xếp quyết định mẫu — chọn sort là đã chọn kết luận.** `top` thiên vị bài tương tác
    cao (chuyện lớn, ảnh đẹp, drama) và bỏ rơi chuyện nhiều người quan tâm nhưng ít vote.
    `controversial` chọn mẫu BẰNG XUNG ĐỘT: nó cố tình nhặt bài chia rẽ nhất, nên
    **TUYỆT ĐỐI KHÔNG dùng dữ liệu `controversial` cho bất kỳ chỉ số cảm xúc / sentiment /
    "cộng đồng nghĩ gì" nào** — số đó nói về cách Reddit xếp hạng, không nói về cộng đồng.
    Cột `extra_json.sampling_bias` đánh dấu sẵn các sort có lệch mẫu đã biết.
 3. **`date_utc` = NGÀY QUAN SÁT BẢNG, không phải ngày đăng bài.** Một bài đăng 3 ngày trước
    vẫn nằm trong bảng nóng hôm nay. Ngày đăng nằm ở `extra_json.created_date`. Muốn đếm
    "bài mới theo ngày" thì dùng `created_date`; muốn đọc "hôm đó bảng nóng gì" thì dùng `date_utc`.
 4. **Điểm (score) có ba trạng thái, đừng cộng lẫn nhau** — xem `extra_json.score_state`:
    `live` (số thật lúc gọi, chỉ có ở `reddit_json`), `recheck` (kho lưu KHAI đã quét lại bài,
    dấu `_meta.retrieved_2nd_on` → số tin được), `ingest_placeholder` (kho lưu chỉ có số lúc bài
    vừa đăng). Với `ingest_placeholder`, script để `volume_value` TRỐNG chứ không ghi 1 — ghi 1
    là dựng ra một sự thật sai. Đo thực tế 21/08/2026: bài dưới ~24h phần lớn còn ở trạng thái
    này (score=1, comments=0-1), bài 1-2 ngày trở lên thì đa số đã được quét lại.
    **Không được đoán trạng thái theo giá trị** ("score=1 chắc là số giả"): bài đã quét lại vẫn
    có bài đúng 1 điểm thật, còn bài chưa quét lại có thể ra score=1/comments=1 — đoán theo giá
    trị là sai cả hai đầu. Chỉ dấu `retrieved_2nd_on` mới là bằng chứng.
    Hệ quả cần chấp nhận: chạy lúc nửa đêm thì phần lớn bài trong ngày chưa có điểm; muốn bảng
    có điểm dày thì chạy thêm một lượt hôm sau (`date_utc` khác nhau nên không đè nhau).
 5. **Thứ hạng của `pullpush`/`arctic` KHÔNG phải thứ hạng bảng nóng.** Kho lưu không có khái
    niệm "hot"; script xếp lại theo điểm hoặc theo thời gian và ghi vào
    `extra_json.rank_semantics` (`board` = thứ tự bảng thật · `score_desc` · `recency`).
    So thứ hạng giữa hai ô mà `rank_semantics` khác nhau là so hai thứ khác loại.
 6. **Một bài xuất hiện ở nhiều sort là bình thường**, không phải trùng lặp: khoá khử trùng
    lặp gồm cả sort (`source_detail = r/<sub>:<sort>`). Đếm "số bài nóng" thì phải khử theo
    `item_norm`, không đếm thô số dòng.
 7. **Subreddit khai trong config là lựa chọn của người khai**, không phải toàn bộ cộng đồng
    thị trường đó. Thay `reddit_subs` là đổi luôn cái mà bảng này "thấy".
 8. **Hạng 1-2 của bảng hot thường là bài GHIM**, không phải bài nóng: mấy sub lớn ghim thường trú
    một "directory / megathread / mod notice". Feed RSS không mang cờ ghim, nên script suy bằng
    tuổi bài và đánh `extra_json.pinned_guess=1` (bài >14 ngày mà vẫn ở bảng hot/rising) kèm
    `extra_json.age_days`. **Cờ này để LỌC KHI ĐỌC — script không tự xoá dòng**, vì lặng lẽ bỏ
    dòng là sửa dữ liệu thô. Đọc top-N của bảng thì trừ các dòng `pinned_guess=1` ra trước.
 9. **Tỉ lệ `topic_primary=OTHER` trên Reddit rất cao (đo được ~2/3 dòng).** Tiêu đề Reddit là câu
    chuyện trò ("Anyone else feel like..."), không phải cụm từ khoá như tiêu đề báo, nên bộ luật
    chủ đề bắt được ít hơn hẳn. Đừng đọc phân bổ chủ đề của Reddit như phân bổ chủ đề của thị
    trường — dùng nó để BẮT bài đáng đọc, rồi đọc tay.
10. **Cột `lang` cố tình để TRỐNG.** Nội dung r/japan, r/VietNam, r/indonesia phần lớn viết bằng
    tiếng Anh; suy ngôn ngữ từ mã thị trường là gán nhãn sai. Muốn biết ngôn ngữ thì đọc `item_raw`.

------------------------------------------------------------------------ CÁCH DÙNG
    python scripts/reddit_trends_pull.py                             # mọi thị trường lõi, sorts từ config
    python scripts/reddit_trends_pull.py --markets JP,VN
    python scripts/reddit_trends_pull.py --markets JP --sorts hot,rising
    python scripts/reddit_trends_pull.py --markets JP --sorts top --top-window week
    python scripts/reddit_trends_pull.py --markets JP --subs japan,japanlife,japanpics
    python scripts/reddit_trends_pull.py --world                     # nền toàn cầu (r/popular, r/all)
    python scripts/reddit_trends_pull.py --world --world-subs popular
    python scripts/reddit_trends_pull.py --markets ID --limit 50 --pause 3
    python scripts/reddit_trends_pull.py --markets VN --source arctic   # ép một đường, khỏi tụt cấp
    python scripts/reddit_trends_pull.py --markets VN --no-enrich       # không đi vay điểm ở kho lưu
    python scripts/reddit_trends_pull.py --markets JP --rss-patience 3   # chờ lâu hơn để giành thứ tự bảng thật
    python scripts/reddit_trends_pull.py --markets JP --rss-patience 0   # nhanh, chấp nhận tụt xuống kho lưu
    python scripts/reddit_trends_pull.py --dry-run                    # chỉ in kế hoạch, không gọi mạng
    python scripts/reddit_trends_pull.py --check-sources              # nguồn nào còn sống, không ghi

------------------------------------------------------------------------- ĐẦU RA
    Raw Data/Market Trends/reddit/reddit_trending_<YYYYMMDD>.csv                (lược đồ SIGNAL_COLS
                                                                                + 6 cột nhãn chủ đề)
    Raw Data/Market Trends/reddit/reddit_trending_<YYYYMMDD>-<HHMM>_manifest.md (bản đồ năng lực
                                                                                từng lượt chạy)

    Một CSV cho cả ngày (mọi lượt chạy gộp vào), một manifest cho mỗi lượt — chạy lại buổi chiều
    không xoá bản đồ năng lực của lượt sáng.

    Chạy lại nhiều lần trong ngày là an toàn: dòng cùng khoá bị ghi đè, không nhân bản.
    "0 dòng" là LỖI (mã thoát 1), không phải "cộng đồng không có gì nóng".
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import trendkit as tk  # noqa: E402

SOURCE = "reddit"

#: Các đường lấy, theo đúng thứ tự tụt cấp.
TIERS = ["reddit_json", "reddit_rss", "pullpush", "arctic"]

#: Sort Reddit hỗ trợ + cửa sổ thời gian có ý nghĩa với sort đó.
SORTS_WITH_WINDOW = ("top", "controversial")
KNOWN_SORTS = ("hot", "top", "rising", "new", "controversial")

#: Lệch mẫu đã biết của từng sort — ghi thẳng vào extra_json để người đọc không quên.
SAMPLING_BIAS = {
    "hot": "thuật toán nóng: ưu tiên bài mới + tăng nhanh",
    "top": "thiên vị bài tương tác cao trong cửa sổ",
    "rising": "mẫu nhỏ, biến động mạnh theo giờ",
    "new": "chưa qua sàng lọc cộng đồng, nhiều rác",
    "controversial": "CHỌN MẪU BẰNG XUNG ĐỘT — cấm dùng cho mọi chỉ số cảm xúc",
}

REDDIT_BASE = "https://www.reddit.com"
PULLPUSH_URL = "https://api.pullpush.io/reddit/search/submission/"
ARCTIC_SEARCH = "https://arctic-shift.photon-reddit.com/api/posts/search"
ARCTIC_IDS = "https://arctic-shift.photon-reddit.com/api/posts/ids"

#: Reddit trả 429 khi gọi dồn; 1 giây trong config là quá gần cho nguồn này.
REDDIT_PAUSE_FLOOR = 2.0

#: Đo thực tế 21/08/2026 từ máy này: reddit.com chỉ cho ~1 lượt RSS thành công mỗi 20-50 giây
#: (gọi cách nhau 8s → 2/6 lượt qua; cách nhau 15s → 1/6). Nên mỗi lượt phải CHỜ, không phải bỏ.
RSS_WAITS = [20, 45, 75]

#: Tự khai danh tính là bộ đọc feed. Đo được: UA trình duyệt và UA này ăn 429 như nhau, nhưng
#: `curl/8.x` bị xử nặng hơn (có lượt trả 403) → không dùng UA kiểu công cụ dòng lệnh.
REDDIT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; market-trends-feedreader/1.0)",
    "Accept": "application/atom+xml,application/rss+xml,application/xml;q=0.9,*/*;q=0.8",
}

#: Cửa sổ thời gian (giây) mà kho lưu dùng để xấp xỉ từng sort.
ARCHIVE_WINDOW_SEC = {
    "hot": 36 * 3600,
    "rising": 12 * 3600,
    "new": 12 * 3600,
    "top": {"hour": 3600, "day": 86400, "week": 7 * 86400,
            "month": 30 * 86400, "year": 365 * 86400, "all": 5 * 365 * 86400},
    "controversial": {"hour": 3600, "day": 86400, "week": 7 * 86400,
                      "month": 30 * 86400, "year": 365 * 86400, "all": 5 * 365 * 86400},
}

_ID_RE = re.compile(r"/comments/([a-z0-9]+)")


# ------------------------------------------------------------------ tiện ích nhỏ


def _dedupe_subs(subs: list[str]) -> list[str]:
    """Bỏ subreddit trùng nhau khi chỉ khác chữ hoa/thường.

    Config thật có `["VietNam", "vietnam"]` — cùng một subreddit. Gọi hai lần là đốt hạn mức
    của Reddit và đẻ ra hai khối dòng y hệt nhau dưới hai tên khác nhau.
    """
    out, seen = [], set()
    for s in subs:
        k = (s or "").strip().lstrip("r/").lower()
        if not k or k in seen:
            continue
        seen.add(k)
        out.append((s or "").strip().lstrip("r/"))
    return out


def _window_sec(sort: str, window: str) -> int:
    spec = ARCHIVE_WINDOW_SEC.get(sort, 86400)
    if isinstance(spec, dict):
        return spec.get(window, 86400)
    return int(spec)


def _post_id(link: str) -> str:
    m = _ID_RE.search(link or "")
    return m.group(1) if m else ""


def _iso_day(ts) -> str:
    try:
        return datetime.fromtimestamp(float(ts), timezone.utc).strftime("%Y-%m-%d")
    except Exception:  # noqa: BLE001
        return ""


def _age_days(created_date: str, day: str) -> str:
    """Bài trong bảng nóng đã đăng bao lâu. Rỗng khi không biết ngày đăng."""
    try:
        d0 = datetime.strptime(created_date, "%Y-%m-%d")
        d1 = datetime.strptime(day, "%Y-%m-%d")
        return str((d1 - d0).days)
    except Exception:  # noqa: BLE001
        return ""


def _clean(text: str, limit: int = 400) -> str:
    return re.sub(r"\s+", " ", (text or "")).strip()[:limit]


def _strip_html(text: str) -> str:
    """Nội dung RSS của Reddit là HTML đã escape — lấy phần chữ để phân loại chủ đề."""
    t = (text or "")
    t = re.sub(r"<[^>]+>", " ", t)
    t = (t.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
          .replace("&quot;", '"').replace("&#39;", "'").replace("&nbsp;", " "))
    t = re.sub(r"<[^>]+>", " ", t)
    return _clean(t, 600)


def _score_state(post: dict, *, live: bool) -> str:
    """Điểm này tin được tới mức nào — xem cảnh báo đọc số #4.

    Quy tắc CỨNG, không suy diễn từ giá trị: kho lưu chỉ đáng tin khi CHÍNH NÓ khai đã quét lại
    bài (`_meta.retrieved_2nd_on`). Đừng đoán theo kiểu "score=1 thì là số lúc mới đăng" — đo
    được cả hai chiều: bài đã quét lại vẫn có bài đúng 1 điểm (điểm thật), còn bài chưa quét lại
    thì score=1 kèm num_comments=1 (số giả) → đoán theo giá trị là sai cả hai đầu.
    """
    if live:
        return "live"
    if (post.get("_meta") or {}).get("retrieved_2nd_on"):
        return "recheck"
    return "ingest_placeholder"


# ------------------------------------------------------------------ bốn đường lấy
# Mỗi hàm trả list[dict] "post thô đã chuẩn hoá": id, title, selftext, subreddit, score,
# num_comments, flair, created_utc, permalink, score_state. Ném tk.FetchError khi hỏng.


def _norm_post(p: dict, *, live: bool) -> dict:
    pid = (p.get("id") or "").replace("t3_", "")
    meta = p.get("_meta") or {}
    permalink = p.get("permalink") or ""
    if permalink and not permalink.startswith("http"):
        permalink = REDDIT_BASE + permalink
    return {
        "id": pid,
        "title": _clean(p.get("title") or "", 300),
        "selftext": _clean(p.get("selftext") or "", 400),
        "subreddit": p.get("subreddit") or "",
        "score": p.get("score"),
        "num_comments": p.get("num_comments"),
        "flair": p.get("link_flair_text") or "",
        "author": p.get("author") or "",
        "created_utc": p.get("created_utc"),
        "over_18": 1 if p.get("over_18") else 0,
        "permalink": permalink or (f"{REDDIT_BASE}/comments/{pid}" if pid else ""),
        "score_state": _score_state(p, live=live),
        # Kho lưu khai luôn bài nào đã bị xoá/gỡ — bài mod gỡ không còn là bài "đang nóng".
        "removed": meta.get("removal_type") or "",
    }


def fetch_reddit_json(sub: str, sort: str, limit: int, window: str, pause: float,
                      patience: int = 0) -> list[dict]:
    """Đường chính thống: bảng thật + điểm thật. Từ môi trường này trả 403 Blocked."""
    url = f"{REDDIT_BASE}/r/{sub}/{sort}.json?limit={min(limit, 100)}&raw_json=1"
    if sort in SORTS_WITH_WINDOW:
        url += f"&t={window}"
    data = tk.fetch_json(url, retries=1, timeout=25, pause=pause)
    children = ((data.get("data") or {}).get("children") or [])
    out = []
    for ch in children:
        if ch.get("kind") != "t3":
            continue
        out.append(_norm_post(ch.get("data") or {}, live=True))
    return out


def _rss_fetch(url: str, patience: int, pause: float) -> bytes:
    """Gọi reddit.com một cách KIÊN NHẪN — hạn mức của họ chỉ nhả ~1 lượt mỗi 20-50 giây.

    Chờ dài (20s → 45s → 75s) chứ không bỏ sớm: bỏ sớm là mất THỨ TỰ BẢNG THẬT, thứ duy nhất
    mà kho lưu không dựng lại được. Backoff 3-6-9s của trendkit quá ngắn cho nguồn này.
    """
    last = ""
    for i in range(max(1, patience + 1)):
        try:
            return tk.fetch(url, retries=1, timeout=25, headers=REDDIT_HEADERS, pause=pause)
        except tk.FetchError as exc:
            last = str(exc)
            if "429" not in last or i >= patience:
                raise
            time.sleep(RSS_WAITS[min(i, len(RSS_WAITS) - 1)])
    raise tk.FetchError(last)


def fetch_reddit_rss(sub: str, sort: str, limit: int, window: str, pause: float,
                     patience: int = 2) -> list[dict]:
    """Đường RSS: giữ ĐÚNG thứ tự bảng nóng, nhưng feed không mang điểm/bình luận/flair."""
    url = f"{REDDIT_BASE}/r/{sub}/{sort}.rss?limit={min(limit, 100)}"
    if sort in SORTS_WITH_WINDOW:
        url += f"&t={window}"
    raw = _rss_fetch(url, patience, pause)
    items = tk.rss_items(raw)
    out = []
    for it in items:
        link = it.get("link") or ""
        pid = _post_id(link)
        created = tk.parse_date(it.get("published") or "")
        out.append({
            "id": pid,
            "title": _clean(it.get("title") or "", 300),
            "selftext": _strip_html(it.get("description") or ""),
            "subreddit": sub,
            "score": None,
            "num_comments": None,
            "flair": "",
            "author": (it.get("source") or "").strip(),
            "created_utc": None,
            "created_date": created,
            "over_18": 0,
            "permalink": link,
            "score_state": "absent",
        })
    return out


def fetch_pullpush(sub: str, sort: str, limit: int, window: str, pause: float,
                   patience: int = 0) -> list[dict]:
    """Kho lưu PullPush: có điểm/bình luận, KHÔNG có 'hot' → xấp xỉ bằng điểm trong cửa sổ."""
    after = int(time.time()) - _window_sec(sort, window)
    sort_type = "num_comments" if sort == "rising" else ("created_utc" if sort == "new" else "score")
    url = (f"{PULLPUSH_URL}?subreddit={sub}&size={min(limit, 100)}"
           f"&sort=desc&sort_type={sort_type}&after={after}")
    data = tk.fetch_json(url, retries=2, timeout=45, pause=pause)
    rows = data.get("data")
    if not isinstance(rows, list):
        raise tk.FetchError(f"{url} -> phản hồi không có mảng 'data'")
    if not rows:
        # TUYỆT ĐỐI không bỏ `after` để "cho có dữ liệu": bỏ ra là nhận bài từ 2022 rồi dán
        # nhãn bảng-nóng-hôm-nay lên đó.
        raise tk.FetchError(
            f"{url} -> kho lưu không có bài nào trong cửa sổ "
            f"{_window_sec(sort, window) // 3600}h. Đo 21/08/2026: bài mới nhất PullPush trả về là "
            "~19/05/2025 → kho đã ĐỨNG, không dùng được cho bảng nóng theo ngày")
    return [_norm_post(p, live=False) for p in rows]


def fetch_arctic(sub: str, sort: str, limit: int, window: str, pause: float,
                 patience: int = 0) -> list[dict]:
    """Kho lưu Arctic Shift: chỉ xếp theo thời gian (`sort` chỉ nhận asc/desc).

    Không có tham số điểm, nên bảng lấy về là theo độ mới. Script tự xếp lại theo điểm khi có
    đủ bài đã được quét lại (`_meta.retrieved_2nd_on`) — phần này ghi ở `rank_semantics`.
    """
    after_day = (datetime.now(timezone.utc)
                 - timedelta(seconds=_window_sec(sort, window))).strftime("%Y-%m-%d")
    url = (f"{ARCTIC_SEARCH}?subreddit={sub}&limit={min(limit, 100)}"
           f"&sort=desc&after={after_day}")
    data = tk.fetch_json(url, retries=2, timeout=45, pause=pause)
    rows = data.get("data")
    if not isinstance(rows, list):
        raise tk.FetchError(f"{url} -> phản hồi không có mảng 'data'")
    return [_norm_post(p, live=False) for p in rows]


FETCHERS = {
    "reddit_json": fetch_reddit_json,
    "reddit_rss": fetch_reddit_rss,
    "pullpush": fetch_pullpush,
    "arctic": fetch_arctic,
}


# ------------------------------------------------------------------ vay điểm ở kho lưu


def enrich_scores(posts: list[dict], pause: float) -> tuple[int, str]:
    """Đi vay điểm/bình luận/flair ở Arctic Shift cho các bài chưa có số.

    Trả (số bài được vá, ghi chú). Bài mà kho lưu chỉ có số lúc mới đăng thì để TRỐNG —
    xem cảnh báo đọc số #4, ghi score=1 vào đó là dựng ra sự thật sai.
    """
    need = [p for p in posts if p.get("id")
            and p.get("score_state") not in ("live", "recheck")]
    if not need:
        return 0, ""
    patched = 0
    notes: list[str] = []
    for i in range(0, len(need), 40):
        chunk = need[i:i + 40]
        url = ARCTIC_IDS + "?ids=" + ",".join(p["id"] for p in chunk)
        try:
            data = tk.fetch_json(url, retries=2, timeout=45, pause=pause)
        except tk.FetchError as exc:
            notes.append(str(exc)[:160])
            continue
        by_id = {}
        for r in (data.get("data") or []):
            rid = (r.get("id") or "").replace("t3_", "")
            if rid:
                by_id[rid] = r
        for p in chunk:
            r = by_id.get(p["id"])
            if not r:
                continue
            state = _score_state(r, live=False)
            p["score_state"] = state
            p["flair"] = p.get("flair") or (r.get("link_flair_text") or "")
            p["author"] = p.get("author") or (r.get("author") or "")
            if r.get("created_utc"):
                p["created_utc"] = r.get("created_utc")
            p["removed"] = p.get("removed") or ((r.get("_meta") or {}).get("removal_type") or "")
            if state == "recheck":
                p["score"] = r.get("score")
                p["num_comments"] = r.get("num_comments")
                patched += 1
            else:
                # kho lưu chưa quét lại bài → KHÔNG mượn số ingest làm điểm
                p["score"] = None
                p["num_comments"] = None
    return patched, "; ".join(notes)


# ------------------------------------------------------------------ dựng dòng tín hiệu


def build_rows(market: str, sub: str, sort: str, tier: str, posts: list[dict],
               *, window: str, day: str, observed: str) -> list[dict]:
    """Biến post thô thành dòng tín hiệu theo lược đồ chung."""
    # `score or ""` là bẫy: bài 0 điểm là chuyện thật (bị vote xuống), lấy 0 làm "không có số"
    # thì mất đúng nhóm bài gây tranh cãi nhất.
    def _has_score(p: dict) -> bool:
        return (p.get("score_state") in ("live", "recheck")
                and p.get("score") is not None and str(p.get("score")) != "")

    trusted = [p for p in posts if _has_score(p)]
    if tier in ("reddit_json", "reddit_rss"):
        rank_semantics = "board"
        ordered = posts
    elif len(trusted) >= 5:
        rank_semantics = "score_desc"
        ordered = sorted(posts,
                         key=lambda p: (float(p.get("score")) if _has_score(p) else float("-inf")),
                         reverse=True)
    else:
        rank_semantics = "recency"
        ordered = posts

    rows = []
    for idx, p in enumerate(ordered, 1):
        title = p.get("title") or ""
        if not title:
            continue
        context = f"{title} {p.get('selftext') or ''}".strip()
        created = p.get("created_date") or _iso_day(p.get("created_utc"))
        age = _age_days(created, day)
        # Bài ghim (directory / megathread / notice của mod) nằm thường trú ở hạng 1-2 của bảng
        # nóng và KHÔNG phải xu hướng. RSS không mang cờ `stickied`, nên suy bằng tuổi: bài quá
        # 14 ngày mà vẫn ở bảng hot/rising thì gần như chắc là ghim. Đánh cờ, KHÔNG tự loại —
        # loại lặng lẽ là sửa dữ liệu thô.
        pinned = 1 if (age and int(age) > 14 and sort in ("hot", "rising")) else 0
        state = p.get("score_state") or "absent"
        show_score = _has_score(p)
        cls = tk.classify(title, context)
        row = tk.signal(
            market,
            SOURCE,
            source_detail=f"r/{sub}:{sort}",
            date_utc=day,
            observed_at=observed,
            rank=idx,
            item_raw=title,
            context_text=context,
            volume_value=p.get("score") if show_score else "",
            volume_type="score" if show_score else "none",
            lang="",
            url=p.get("permalink") or "",
            extra={
                "tier": tier,
                "sort": sort,
                "top_window": window if sort in SORTS_WITH_WINDOW else "",
                "subreddit": p.get("subreddit") or sub,
                "post_id": p.get("id") or "",
                "created_date": created,
                "age_days": age,
                "pinned_guess": pinned,
                "num_comments": (p.get("num_comments") if p.get("num_comments") is not None else "") if show_score else "",
                "flair": p.get("flair") or "",
                "author": p.get("author") or "",
                "over_18": p.get("over_18") or 0,
                "score_state": state,
                "removed": p.get("removed") or "",
                "rank_semantics": rank_semantics,
                "sampling_bias": SAMPLING_BIAS.get(sort, ""),
            },
        )
        row.update(cls)
        rows.append(row)
    return rows


# ------------------------------------------------------------------ vòng chạy chính


def plan_targets(markets: list[str], args) -> list[tuple[str, list[str]]]:
    """Danh sách (thị trường, subs). Thị trường chưa khai reddit_subs vẫn được liệt kê để báo trống."""
    manual = _dedupe_subs([s for s in (args.subs or "").split(",") if s.strip()]) if args.subs else []
    out: list[tuple[str, list[str]]] = []
    if not args.world_only:
        for code in markets:
            subs = manual or _dedupe_subs(tk.market_conf(code).get("reddit_subs") or [])
            out.append((code, subs))
    if args.world:
        world = _dedupe_subs([s for s in (args.world_subs or "").split(",") if s.strip()])
        out.append(("WORLD", world))
    return out


def check_sources(pause: float) -> int:
    """Chỉ thử xem bốn đường còn sống hay không. Không ghi gì."""
    print("== Thử bốn đường lấy bảng nóng Reddit (không ghi dữ liệu) ==")
    probes = [
        ("reddit_json", lambda: fetch_reddit_json("japan", "hot", 5, "day", 0)),
        ("reddit_rss", lambda: fetch_reddit_rss("japan", "hot", 5, "day", 0, patience=1)),
        ("pullpush", lambda: fetch_pullpush("japan", "top", 5, "day", 0)),
        ("arctic", lambda: fetch_arctic("japan", "top", 5, "day", 0)),
    ]
    alive = 0
    for name, fn in probes:
        try:
            rows = fn()
            if rows:
                alive += 1
                first = rows[0]
                print(f"  SỐNG  {name:12s} {len(rows)} bài · ví dụ: {first['title'][:52]!r} "
                      f"· điểm={first.get('score')} ({first.get('score_state')})")
            else:
                print(f"  TRỐNG {name:12s} gọi được nhưng 0 bài — coi là LỖI, cần soi lại tham số")
        except tk.FetchError as exc:
            print(f"  CHẶN  {name:12s} {exc}")
        except Exception as exc:  # noqa: BLE001
            print(f"  LỖI   {name:12s} {type(exc).__name__}: {exc}")
        time.sleep(pause)
    print(f"\n{alive}/4 đường còn sống.")
    return 0 if alive else 1


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Kéo bảng nóng Reddit theo thị trường (hot / top-day / rising).",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    tk.add_common_args(ap)
    ap.add_argument("--sorts", help="Kiểu sắp xếp, ngăn bằng phẩy: hot,top,rising,new,controversial. "
                                    "Bỏ trống = lấy từ config defaults.reddit.sorts")
    ap.add_argument("--top-window", help="Cửa sổ cho sort top/controversial: hour|day|week|month|year|all")
    ap.add_argument("--subs", help="Subreddit truyền tay (ngăn bằng phẩy), ghi đè reddit_subs của config.")
    ap.add_argument("--world", action="store_true", help="Kéo thêm bảng nền toàn cầu (r/popular, r/all).")
    ap.add_argument("--world-only", action="store_true", help="CHỈ kéo bảng toàn cầu, bỏ qua thị trường.")
    ap.add_argument("--world-subs", default="popular,all", help="Bảng toàn cầu dùng sub nào (mặc định popular,all).")
    ap.add_argument("--limit", type=int, help="Số bài mỗi bảng (mặc định lấy từ config defaults.reddit.limit).")
    ap.add_argument("--source", help="Ép một đường: " + "|".join(TIERS) + " (mặc định tự tụt cấp).")
    ap.add_argument("--rss-patience", type=int, default=2,
                    help="Số lần chờ-rồi-thử-lại khi reddit.com trả 429 (chờ 20s/45s/75s). "
                         "0 = bỏ ngay, mất thứ tự bảng thật. Mặc định 2.")
    ap.add_argument("--no-enrich", action="store_true",
                    help="Không đi vay điểm/bình luận ở kho lưu cho các bảng thiếu số.")
    args = ap.parse_args()

    conf = tk.defaults()
    rconf = conf.get("reddit") or {}
    pause = args.pause if args.pause is not None else max(float(conf.get("request_pause_sec") or 1.0),
                                                          REDDIT_PAUSE_FLOOR)
    limit = args.limit or int(rconf.get("limit") or 100)
    window = args.top_window or str(rconf.get("top_window") or "day")
    sorts = [s.strip() for s in (args.sorts or ",".join(rconf.get("sorts") or ["hot", "top"])).split(",") if s.strip()]
    for s in sorts:
        if s not in KNOWN_SORTS:
            print(f"⚠ sort '{s}' không có trong danh sách Reddit hỗ trợ: {', '.join(KNOWN_SORTS)}")
            return 2
    if "controversial" in sorts:
        print("⚠ Đang lấy sort 'controversial': mẫu này được CHỌN BẰNG XUNG ĐỘT. "
              "Cấm dùng cho mọi chỉ số cảm xúc/sentiment.")
    if args.world_only:
        args.world = True

    if args.world and args.subs:
        print("⚠ --subs chỉ áp cho bảng thị trường, bảng toàn cầu vẫn dùng --world-subs.")

    if args.subs and not args.world_only:
        many = tk.resolve_markets(args.markets, allow_guessed=True)
        if len(many) > 1:
            print("⚠ --subs áp CHUNG cho mọi thị trường được chọn → cùng một subreddit sẽ bị gán "
                  f"nhãn của cả {len(many)} thị trường ({', '.join(many)}), tạo ra dòng sai thị trường. "
                  "Chạy từng thị trường một: --markets <MÃ> --subs ...")
            return 2

    tiers = [args.source] if args.source else list(TIERS)
    for t in tiers:
        if t not in FETCHERS:
            print(f"⚠ --source '{t}' không hợp lệ. Chọn: {', '.join(TIERS)}")
            return 2

    if args.check_sources:
        return check_sources(pause)

    markets = tk.resolve_markets(args.markets, allow_guessed=args.allow_guessed_locale or args.dry_run or args.check_sources)
    targets = plan_targets(markets, args)
    out_root = Path(args.out) if args.out else tk.out_dir(SOURCE)
    day = tk.today_utc()
    observed = tk.now_utc()
    csv_path = out_root / f"reddit_trending_{day.replace('-', '')}.csv"
    # Manifest mang cả GIỜ chạy: chạy lại trong ngày (đổi sort, thêm --world) mà ghi đè cùng một
    # tên là xoá luôn bản đồ năng lực của lượt trước — mất đúng cái sổ dùng để truy nguồn.
    manifest_path = (out_root /
                     f"reddit_trending_{day.replace('-', '')}-"
                     f"{datetime.now(timezone.utc).strftime('%H%M')}_manifest.md")
    command = "python scripts/reddit_trends_pull.py " + " ".join(sys.argv[1:])

    if args.dry_run:
        print("== KẾ HOẠCH (không gọi mạng) ==")
        print(f"  Thứ tự đường lấy : {' -> '.join(tiers)}")
        print(f"  Sort             : {', '.join(sorts)} (cửa sổ top = {window})")
        print(f"  Số bài mỗi bảng  : {limit} · giãn cách {pause}s · vay điểm kho lưu: "
              f"{'không' if args.no_enrich else 'có'}")
        print(f"  Ghi ra           : {csv_path}")
        n = 0
        for code, subs in targets:
            if not subs:
                print(f"  {code}: (chưa khai reddit_subs trong config/market_sources.json) → sẽ báo TRỐNG")
                continue
            for sub in subs:
                for sort in sorts:
                    suffix = f"&t={window}" if sort in SORTS_WITH_WINDOW else ""
                    print(f"  {code}: {REDDIT_BASE}/r/{sub}/{sort}.rss?limit={min(limit,100)}{suffix}")
                    n += 1
        print(f"\n  Tổng {n} lượt gọi dự kiến (chưa tính tụt cấp + vay điểm).")
        return 0

    results: list[dict] = []
    all_rows: list[dict] = []
    tier_used: dict[str, int] = {}
    # Đường đã chặn 2 lần liên tiếp thì thôi gọi nữa trong lượt này — mỗi lượt gọi vô ích vẫn
    # bị Reddit tính vào hạn mức, và cái làm 429 nổ là số lượt, không phải số lượt thành công.
    tier_fails: dict[str, int] = {}
    tier_giveup: dict[str, str] = {}
    GIVEUP_AFTER = 2

    for code, subs in targets:
        if not subs:
            results.append({"market": code, "source": f"{SOURCE}:-", "status": "EMPTY", "rows": 0,
                            "note": "chưa khai reddit_subs trong config/market_sources.json "
                                    "→ Reddit không cắt bảng theo quốc gia, phải khai tay subreddit"})
            continue
        for sub in subs:
            for sort in sorts:
                errors: list[str] = []
                got: list[dict] = []
                used = ""
                for tier in tiers:
                    if tier in tier_giveup:
                        errors.append(f"{tier}: bỏ qua từ lần thứ {GIVEUP_AFTER + 1} "
                                      f"({tier_giveup[tier]})")
                        continue
                    try:
                        got = FETCHERS[tier](sub, sort, limit, window, pause,
                                             args.rss_patience)
                    except tk.FetchError as exc:
                        errors.append(f"{tier}: {exc}")
                        tier_fails[tier] = tier_fails.get(tier, 0) + 1
                        if tier_fails[tier] >= GIVEUP_AFTER and len(tiers) > 1:
                            tier_giveup[tier] = str(exc)[:120]
                        continue
                    except Exception as exc:  # noqa: BLE001
                        errors.append(f"{tier}: {type(exc).__name__}: {exc}")
                        tier_fails[tier] = tier_fails.get(tier, 0) + 1
                        continue
                    if got:
                        used = tier
                        tier_fails[tier] = 0
                        break
                    errors.append(f"{tier}: gọi được nhưng 0 bài")
                    tier_fails[tier] = tier_fails.get(tier, 0) + 1

                label = f"{SOURCE}:{used or 'không đường nào'} r/{sub}:{sort}"
                if not got:
                    results.append({"market": code, "source": label, "status": "FAIL", "rows": 0,
                                    "note": " | ".join(errors)[:290] or "không rõ nguyên nhân"})
                    print(f"  [FAIL] {code} r/{sub}:{sort} — {errors[0] if errors else ''}"[:200])
                    continue

                note_bits = []
                if not args.no_enrich:
                    patched, enote = enrich_scores(got, pause)
                    if patched:
                        note_bits.append(f"vay điểm kho lưu cho {patched}/{len(got)} bài")
                    if enote:
                        note_bits.append(f"vay điểm lỗi: {enote}")
                rows = build_rows(code, sub, sort, used, got,
                                  window=window, day=day, observed=observed)
                if errors:
                    note_bits.append("đã tụt cấp: " + " | ".join(errors)[:150])
                blank = sum(1 for r in rows if r["volume_type"] == "none")
                if blank:
                    note_bits.append(f"{blank}/{len(rows)} dòng chưa có điểm tin được (score_state)")

                all_rows.extend(rows)
                tier_used[used] = tier_used.get(used, 0) + 1
                results.append({"market": code, "source": label, "status": "OK",
                                "rows": len(rows), "note": "; ".join(note_bits)[:290]})
                print(f"  [OK]   {code} r/{sub}:{sort} qua {used}: {len(rows)} bài")

    if all_rows:
        new, total = tk.write_signals(csv_path, all_rows, cols=tk.CLASSIFIED_COLS)
        print(f"\nGhi {csv_path.name}: +{new} dòng mới · {total} dòng trong file")
    else:
        print("\nKhông có dòng nào để ghi.")

    caveats = [
        "Reddit lệch mạnh về người dùng tiếng Anh/đô thị/phương Tây — với thị trường châu Á "
        "KHÔNG đại diện. Dùng làm tín hiệu bổ sung, không làm nền kết luận.",
        "Reddit KHÔNG cắt bảng theo quốc gia. 'Bảng của thị trường X' chỉ là bảng của các "
        "subreddit về X khai trong config — người viết phần lớn không phải dân bản địa.",
        "Sort quyết định mẫu: 'top' thiên vị bài tương tác cao; 'controversial' chọn mẫu BẰNG "
        "XUNG ĐỘT nên cấm dùng cho mọi chỉ số cảm xúc/sentiment.",
        "date_utc = ngày quan sát bảng, KHÔNG phải ngày đăng bài (ngày đăng ở extra_json.created_date).",
        "Điểm chỉ tin được khi extra_json.score_state = live hoặc recheck. "
        "'ingest_placeholder' là số lúc bài vừa đăng (score=1) → script để volume_value TRỐNG.",
        "Thứ hạng của pullpush/arctic không phải thứ hạng bảng nóng — xem extra_json.rank_semantics "
        "(board | score_desc | recency).",
        f"Đường lấy dùng thực tế lần này: {tier_used or 'không có'}.",
    ]
    tk.write_manifest(manifest_path, tool="reddit_trends_pull.py", command=command,
                      markets=[c for c, _ in targets], results=results, caveats=caveats)
    print(f"Manifest: {manifest_path.name}")

    return tk.report(results)


if __name__ == "__main__":
    raise SystemExit(main())
