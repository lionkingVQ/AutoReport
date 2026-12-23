#!/usr/bin/env python3
"""Đo SỰ CHÚ Ý của thị trường bằng lượt xem bách khoa mở (Wikimedia Pageviews).

VÌ SAO CÓ SCRIPT NÀY
--------------------
Cả bộ đo xu hướng chỉ có duy nhất nguồn này cho hai thứ mà mọi nguồn khác không có:

  1. **Số TUYỆT ĐỐI thật.** Bảng Google Trends cho chỉ số 0-100 tương đối (hai nước không so
     trực tiếp được, hai lượt gọi khác nhau cũng không). Ở đây mỗi dòng là "bao nhiêu lượt xem",
     cộng trừ được, chia được, đối chiếu năm ngoái được.
  2. **Danh sách DÀI.** Bảng Google Trends trả 10 mục/nước/lượt, X trả 50. Ở đây mỗi ngày
     tới ~1.000 mục/ngôn ngữ — đủ sâu để thấy cái đang lên ở hạng 300, chưa nổi lên mặt báo.

Thêm một thứ không nguồn nào khác trong bộ có: **MẪU SỐ**. Endpoint `aggregate` cho tổng lượt
xem toàn bộ một wiki trong ngày, nên phát biểu "chủ đề X chiếm bao nhiêu phần chú ý" có cơ sở
chia, thay vì đếm ô bảng trend (số ô phụ thuộc nhịp mình cào, không phụ thuộc thị trường).

Bộ này đo **thị trường đang quan tâm gì**, KHÔNG đo "cái gì liên quan tới sản phẩm của tôi".
Bảng đầu ra vì vậy có cả bóng đá, thiên tai, phim ảnh, người nổi tiếng, chính trị — giữ nguyên,
không lọc theo ngành. Việc nối tín hiệu về một sản phẩm là việc của tầng phân tích phía sau.

LẤY ĐƯỢC GÌ
-----------
  (a) **Top bài xem nhiều nhất theo NGÀY theo NGÔN NGỮ** — tới ~1.000 mục/ngày/ngôn ngữ,
      kèm lượt xem thật và thứ hạng.
  (b) **Top bài theo NƯỚC** (`--per-country`) — cùng dữ liệu nhưng cắt theo nước người xem,
      gộp mọi wiki (một dòng có thể là bài en.wikipedia người trong nước đó đọc). Đây là cách
      **bù đúng chỗ hụt** của cắt-theo-ngôn-ngữ, xem phần cảnh báo.
  (c) **Chuỗi theo bài** (`--articles`) — lượt xem theo ngày/theo tháng của từng bài, dài bao lâu
      cũng được (dữ liệu có từ 07/2015), dùng để đo mùa vụ và so sức hút giữa các chủ đề.
  (d) **Mẫu số** — tổng lượt xem (agent=user) của cả wiki trong ngày, ghi kèm mỗi dòng top
      cùng `share_pct_of_lang_day` để tính tỷ trọng chú ý.
  (e) **Nhãn chủ đề + cờ nhiễu** — mỗi dòng được gán chủ đề phổ quát (thể thao/chính trị/
      chiến sự/...) bằng bộ luật dùng chung, và đánh dấu trang hệ thống / trang điều hướng.

KHÔNG LẤY ĐƯỢC GÌ (đã thử, có lỗi nguyên văn)
---------------------------------------------
  * **Bảng theo NƯỚC của Việt Nam: KHÔNG CÓ.** Đã thử `top-per-country/VN` với `all-access`
    và `desktop`, các ngày 2026/08/15, 2026/08/18, 2026/08/19, 2026/06/15, 2026/01/15,
    2025/12/15 — tất cả trả:
        `HTTP 404 Not Found` · body: `{"detail":"The date(s) you used are valid, but we either
        do not have data for those date(s), or the country you asked for is not loaded yet"}`
    Cùng lúc đó JP/ID/TW/US/PH/TH/KR đều trả 200 cho ngày 2026/08/15 ⇒ đây là **nước bị loại
    khỏi bộ dữ liệu theo nước**, không phải lỗi ngày. Với VN chỉ có cắt theo ngôn ngữ (`vi`).
  * **Endpoint `top` KHÔNG có tham số `agent`.** Đã thử chèn: `top/vi.wikipedia/all-access/user/
    2026/08/19` → `HTTP 404 Not Found`. Không chọn được thước đo ⇒ phải TỰ KIỂM bằng đường
    per-article (đã cài sẵn `--verify-top`, kết quả đo thật ở cảnh báo 3).
  * **Gọi dày là bị chặn tần suất.** Đo 21/08/2026: chạy với `--pause 0.3` thì cả hai đường
    đều trả `HTTP 429 Too Many Requests`, body của `api.php`:
        `You are making too many requests to the API. Please follow the best practices at
        <https://www.mediawiki.org/wiki/Wikimedia_APIs/Rate_limits>.`
    Không có khoá/tài khoản nào nới được trong khuôn khổ này ⇒ script tự đặt sàn giãn cách
    **1 giây** (đường `api.php` lấy mô tả còn chậm hơn: sàn 1,2 giây) và thử lại 4 lượt có chờ
    tăng dần. Kéo 1.000 mục × 5 ngôn ngữ là việc **tính bằng chục phút**, không tính bằng giây —
    đừng ép `--pause` xuống dưới 1 rồi kết luận "nguồn hỏng".
  * **Không có dữ liệu của ngày hôm qua.** Đo 21/08/2026: `top/vi.wikipedia/.../2026/08/19`
    trả 200 nhưng `.../2026/08/20` trả `HTTP 404 Not Found`. Vì vậy mặc định script lấy
    **T-2**, và KHÔNG tự lùi ngày im lặng khi người dùng chỉ định `--date` cụ thể.
  * **Không có mirror thứ hai.** `https://api.wikimedia.org/wikimedia/v1/metrics/pageviews/top/...`
    không trả JSON (`JSONDecodeError: Expecting value: line 1 column 1`) — chỉ có một đường:
    `wikimedia.org/api/rest_v1`.
  * **Không đếm được NGƯỜI.** Đây là lượt xem trang, một người xem 5 lần là 5 lượt. Mọi phát
    biểu dạng "bao nhiêu % người quan tâm" từ nguồn này là bịa.

CẢNH BÁO ĐỌC SỐ — BẮT BUỘC HIỂU TRƯỚC KHI DÙNG
----------------------------------------------
  1. **Wikipedia cắt theo NGÔN NGỮ, KHÔNG theo NƯỚC.** `vi.wikipedia` là người đọc tiếng Việt
     ở khắp thế giới; người ở Việt Nam đọc `en.wikipedia` thì không nằm trong `vi`. Mọi câu
     "thị trường X đang quan tâm ..." lấy từ bảng ngôn ngữ phải nói rõ **theo ngôn ngữ**.
     Muốn cắt theo nước thì bật `--per-country` (trừ VN, xem trên).
  2. **Bản `zh` phần lớn KHÔNG phải người ở Trung Quốc đại lục** (Wikipedia bị chặn ở đó).
     Đọc `zh` như tín hiệu của cộng đồng đọc bản `zh` ở ngoài đại lục (Đài Loan, Hồng Kông,
     Ma Cao, hải ngoại), không đọc như tín hiệu của đại lục.
  3. **Bảng top ĐANG LÀ `agent=user` — đã ĐO, không phải suy đoán.** Endpoint `top` không cho
     chọn `agent` nên phải kiểm bằng đường khác: lấy lại đúng từng mục qua per-article.
     Kết quả **19/08/2026, 10/10 mục của `vi` và `ja`: số bảng top TRÙNG KHÍT tới đơn vị với
     `agent=user`** (`Trang Chính` 28.201 = 28.201 · `メインページ` 716.250 = 716.250 ·
     `岸惠子` 316.962 = 316.962 · dải giá trị 7.383 → 716.250 nên không thể trùng ngẫu nhiên).
     Cùng lúc đó `all-agents` của chính những mục ấy cao hơn hẳn: `vi` Trang Chính **+126,2%**,
     `vi` ô tìm kiếm **+226,7%**, `ja` メインページ **+67,3%**, `ja` 特別:検索 **+40,8%**,
     bài thường **+4,0% → +25,4%**.
     ⇒ Hai kết luận thực hành: **(i)** số bảng top là số người thật, dùng được ngay;
     **(ii)** thứ thổi số 27-44% mà mọi người hay nhắc chính là `all-agents` của đường
     per-article — **không phải** bảng top. Vì Wikimedia có thể đổi âm thầm, `--verify-top N`
     vẫn chạy mặc định 10 mục/ngày/ngôn ngữ và ghi `verify_user_views` + `verify_gap_pct` vào
     từng dòng; **`verify_gap_pct` khác 0 = giả định trên đã đổ, dừng đọc số và kiểm lại.**
  4. **Đường per-article LUÔN dùng `agent=user`** trong script này — đây là chỗ BẮT BUỘC, vì
     `all-agents` ở đường này thổi số **+4% đến +227% tuỳ bài** (số đo ở cảnh báo 3; bài càng
     "hạ tầng" như trang chính/ô tìm kiếm càng bị bot ăn nhiều). Trên chuỗi DÀI cũng vậy: đo
     20 tháng 01/2025-08/2026 của `en`, `all-agents` thổi **+23,9%** (`FIFA World Cup`:
     19.291.759 vs 15.565.552) và **+25,8%** (`Olympic Games`: 2.545.945 vs 2.024.224). Chỉ khi bật `--compare-agents`
     mới kéo thêm `all-agents` — và những dòng đó là **tang vật kiểm toán**, có `source_detail`
     riêng (`<lang>/<granularity>/all-agents`), không phải số để báo cáo.
  5. **Bảng theo NƯỚC là số LÀM TRÒN LÊN** (`views_ceil`, làm tròn tới hàng trăm để bảo vệ
     danh tính người đọc ở nước nhỏ) ⇒ `volume_type` của những dòng đó là `pageviews_ceil`.
     **Không cộng dồn** cột này rồi gọi là tổng.
  6. **Độ dài danh sách theo nước rất khác nhau** (đo 15/08/2026: JP 1.000 · US 1.000 ·
     TW 137 · PH 72 · ID 69 · KR 57 · TH 42 mục). Nước ít mục không có nghĩa "ít quan tâm",
     mà là ngưỡng riêng tư cắt bớt. Đừng so độ dài danh sách giữa các nước.
  7. **Trang hệ thống và trang điều hướng luôn đứng đầu bảng** (trang chính, ô tìm kiếm, trang
     định hướng). Script KHÔNG xoá chúng — đánh dấu `is_noise=1` + `noise_reason` trong
     `extra_json` để đếm được và để biết bảng đã bị cắt bao nhiêu. Khi báo cáo thì lọc
     `is_noise=0`; khi kiểm tra chất lượng dữ liệu thì đọc cả hai.
  8. **Bảng top có nội dung người lớn** và bộ luật nhiễu dùng chung KHÔNG bắt hết. Đo
     19/08/2026: `ja` có 2 mục trong 50 mục đầu; `id` có `XNXX` ở hạng 3 (mô tả Wikidata:
     "situs pornografi") mà **không** bị đánh dấu, vì luật bắt chuỗi `xxx` còn tên này là
     `xnxx`. Tương tự, tên bản địa (中文/日本語/tiếng Việt) phần lớn không có mẫu. Trước khi
     đưa bảng cho người khác đọc, **soi mắt thường phần đầu bảng** — đừng tin `is_noise` là
     đã sạch.
  9. **Một ngôn ngữ có thể phục vụ nhiều thị trường** (`en` cho cả US và PH...). Khi nhiều thị
     trường cùng xin một ngôn ngữ, script gọi mạng MỘT lần rồi ghi dòng cho từng thị trường —
     nghĩa là **cùng một số xuất hiện ở nhiều `market`**, cột `extra_json.lang_shared_with`
     ghi rõ. Đừng cộng các thị trường đó lại.
 10. **Ô THÁNG KHÔNG TRỌN — bẫy nặng nhất của chuỗi theo tháng.** Endpoint per-article cộng
     đúng **phần tháng giao với cửa sổ mình xin**, không cộng cả tháng. Đo thật (`en`,
     `FIFA World Cup`): xin `--from 2025-01-01 --to 2026-08-01` thì ô "tháng 8/2026" trả
     **14.963** — đúng bằng lượt của một ngày 01/08 — trong khi tổng 01→19/08 là **171.353**.
     Đọc thẳng ra sẽ thành "sụt 97%", hoàn toàn sai. Cắt đầu cũng vậy: xin `15/01→31/03/2025`
     thì ô tháng 1 chỉ có **138.074** so với tháng 1 trọn là **248.099**. Script tự đánh dấu
     `partial_bucket` + `bucket_days_covered`/`bucket_days_in_month` cho cả ô đầu và ô cuối,
     và in cảnh báo; **lọc bỏ chúng trước khi vẽ biểu đồ hay tính tăng trưởng**.
     Ngoài ra, cửa sổ tháng nằm GỌN trong một tháng chưa trọn thì API từ chối hẳn:
     `monthly/20260801/20260819` → `HTTP 400 Bad Request`. Muốn số của tháng đang chạy thì
     dùng `--granularity daily` rồi tự cộng.
 11. **Mẫu số `aggregate` dùng `agent=user`**, và tử số (bảng top) đo ra cũng là `user`
     (cảnh báo 3) ⇒ `share_pct_of_lang_day` là tỷ trọng **cùng thước đo**, dùng trực tiếp được.
     Ngày nào `verify_gap_pct` khác 0 thì tỷ trọng ngày đó không còn cùng thước — bỏ.

CÁCH DÙNG
---------
    # Bảng top ngày T-2 cho các thị trường mặc định trong registry
    python scripts/wikipedia_trends_pull.py

    # Chỉ định thị trường + ngày cụ thể (lấp ngày cũ)
    python scripts/wikipedia_trends_pull.py --markets JP,VN --date 2026-08-19

    # Ép theo ngôn ngữ, bỏ qua bản đồ thị trường (dùng khi muốn soi một wiki bất kỳ)
    python scripts/wikipedia_trends_pull.py --langs vi,ja,en --date 2026-08-19

    # Lấp một dải ngày, lấy sâu 1.000 mục, kiểm 25 mục đầu bằng agent=user
    # (chạy lâu — xem phần rào tần suất: mỗi mục kiểm là một lượt gọi riêng)
    python scripts/wikipedia_trends_pull.py --from 2026-08-15 --to 2026-08-19 --top-limit 1000 --verify-top 25

    # Thêm bảng cắt theo NƯỚC (bù chỗ hụt của cắt-theo-ngôn-ngữ). VN không có, sẽ báo FAIL.
    python scripts/wikipedia_trends_pull.py --markets JP --per-country --date 2026-08-15

    # Chuỗi theo bài, theo ngày (agent=user) — mặc định 30 ngày gần nhất
    python scripts/wikipedia_trends_pull.py --articles "<Tên bài A>,<Tên bài B>" --markets VN

    # Chuỗi theo THÁNG nhiều tháng + đo luôn độ lệch bot
    python scripts/wikipedia_trends_pull.py --articles "FIFA World Cup" --langs en \\
        --granularity monthly --from 2025-01-01 --to 2026-08-01 --compare-agents

    # Vừa chuỗi vừa bảng top trong một lượt
    python scripts/wikipedia_trends_pull.py --articles "<Tên bài A>" --markets VN --with-top

    python scripts/wikipedia_trends_pull.py --dry-run          # chỉ in kế hoạch gọi, không chạm mạng
    python scripts/wikipedia_trends_pull.py --check-sources    # chỉ thử nguồn còn sống, không ghi

    Tên bài luôn truyền từ dòng lệnh — script KHÔNG giữ danh sách chủ đề của sản phẩm nào.

ĐẦU RA (Raw Data/Market Trends/wikipedia/)
-----------------------------------------
    wiki_top_<YYYYMMDD>.csv    một file mỗi ngày. Mỗi dòng = 1 bài × 1 lát cắt.
                               `source_detail` = mã ngôn ngữ (`vi`, `ja`) cho lát cắt ngôn ngữ,
                               `country:XX` cho lát cắt theo nước.
    wiki_article_series.csv    gộp dồn (ô không trọn KHÔNG được ghi đè ô đã trọn — xem
                               `drop_partial_overwrites`). Mỗi dòng = 1 bài × 1 mốc × 1 lát cắt;
                               `source_detail` = `<lang>/<daily|monthly>/<user|all-agents>`
                               (ghép như vậy để hai thước đo khác nhau không ghi đè lên nhau).
    wiki_manifest_<...>.md     bản đồ năng lực lần chạy: nguồn nào chạy, nguồn nào hỏng vì gì.

    Khử trùng lặp theo (market, source, source_detail, date_utc, item_norm, **url**). Phải có
    `url` vì `item_norm` bỏ dấu câu để gom cụm liên nguồn, nên hai bài KHÁC NHAU vẫn trùng khoá
    chung — đo thật ngày 19/08/2026: `君の名は` (kịch truyền thanh) và `君の名は。` (phim) cho
    cùng `item_norm`. Khi phân tích mà gom theo `item_norm`, biết là mình đang gộp cả hai.

    Cột chung theo lược đồ `trendkit.CLASSIFIED_COLS` (có thêm nhãn chủ đề + cờ nhiễu).
    `source` = `wikipedia` · `volume_type` = `pageviews` (hoặc `pageviews_ceil` cho lát cắt nước).

GIẤY TỜ KỸ THUẬT
----------------
Wikimedia yêu cầu User-Agent định danh có đường liên lạc. Script gửi
`MarketTrendsBot/1.0 (+<liên lạc>)`; đổi bằng `--contact` hoặc biến môi trường
`MARKET_TRENDS_CONTACT`. Không cần tài khoản, không cần khoá, không tốn phí.
"""
from __future__ import annotations

import argparse
import json
import os
import statistics
import sys
import time
import urllib.parse
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import trendkit as tk  # noqa: E402

SOURCE = "wikipedia"
REST = "https://wikimedia.org/api/rest_v1/metrics/pageviews"
LAG_DAYS = 2          # T-1 chưa có dữ liệu (đo 21/08/2026), nên mặc định lùi 2 ngày
META_MAX_TITLES = 50  # api.php cho tối đa 50 tên/lượt với người dùng thường
META_MAX_URL = 3000   # tên bài CJK bị mã hoá phình ~9 byte/ký tự → tự chẻ theo độ dài URL
#: Khoá khử trùng lặp = khoá chung + `url`. VÌ SAO thêm `url`: khoá chung dùng `item_norm`,
#: mà `item_norm` bỏ dấu câu để gom cụm liên nguồn — nên HAI BÀI KHÁC NHAU có thể trùng khoá.
#: Đo thật (ja, 19/08/2026): `君の名は` (kịch truyền thanh) và `君の名は。` (phim) cùng ra
#: `君の名は` ⇒ lấy 60 mục chỉ ghi được 59 dòng, mất im lặng một bài. `url` mang tên bài gốc
#: nên tách được hai bài, mà chạy lại cùng một ngày vẫn ghi đè đúng chỗ.
DEDUP_KEY = tk.SIGNAL_KEY + ["url"]
MIN_PAUSE = 1.0       # sàn giãn cách: dưới mức này Wikimedia trả 429 (đo 21/08/2026)
MIN_PAUSE_API = 1.2   # đường api.php (lấy mô tả) siết hơn đường REST analytics
RETRIES = 4           # 429 là chuyện thường → chờ tăng dần rồi thử lại, đừng bỏ nguồn
COOLDOWN_429 = 20.0   # bị siết cả cụm thì nghỉ hẳn 20 giây rồi vào lại một lượt nữa


# ---------------------------------------------------------------- tiện ích nhỏ


def wiki_headers(contact: str) -> dict:
    """Wikimedia đòi User-Agent định danh + đường liên lạc; thiếu thì có thể bị chặn."""
    ua = f"MarketTrendsBot/1.0 (+{contact}) python-urllib"
    return {"User-Agent": ua, "Api-User-Agent": ua, "Accept": "application/json"}


def today_utc_date() -> date:
    """Hôm nay theo UTC.

    VÌ SAO KHÔNG DÙNG `date.today()`: `date.today()` là ngày theo MÚI GIỜ CỦA MÁY, còn
    Wikimedia phát hành theo UTC và cả bộ công cụ này ghi `date_utc`. Máy ở UTC+7 chạy lúc
    6 giờ sáng thì `date.today()` đã sang ngày mới trong khi UTC còn hôm trước ⇒ mặc định
    T-2 thành T-1 theo UTC, mà T-1 thì Wikimedia CHƯA CÓ dữ liệu (HTTP 404) — cả lượt chạy
    trắng tay vì lệch múi giờ, không phải vì nguồn hỏng.
    """
    return datetime.now(timezone.utc).date()


def parse_day(value: str) -> date:
    v = (value or "").strip().replace("/", "-")
    for fmt in ("%Y-%m-%d", "%Y%m%d"):
        try:
            return datetime.strptime(v, fmt).date()
        except ValueError:
            continue
    raise SystemExit(f"Ngày không đọc được: {value!r} (dùng YYYY-MM-DD)")


def day_span(a: date, b: date) -> list[date]:
    if b < a:
        a, b = b, a
    return [a + timedelta(days=i) for i in range((b - a).days + 1)]


def title_display(article: str) -> str:
    """Tên bài trong API dùng gạch dưới; đổi sang khoảng trắng để đọc và để dò nhiễu."""
    return (article or "").replace("_", " ").strip()


def enc_title(article: str) -> str:
    return urllib.parse.quote(article.replace(" ", "_"), safe="")


# ---------------------------------------------------------------- gọi mạng


def call_retry_429(fn, *a, **kw):
    """Wikimedia siết theo CỤM lượt gọi: nghỉ hẳn một nhịp dài rồi vào lại thường là qua.

    Chỉ nghỉ-và-thử-lại với 429. Lỗi khác (404 = không có dữ liệu, 400 = tham số sai) thì ném
    luôn, vì thử lại cũng vô nghĩa và làm người đọc tưởng nguồn chập chờn.
    """
    try:
        return fn(*a, **kw)
    except tk.FetchError as exc:
        if "429" not in str(exc):
            raise
        time.sleep(COOLDOWN_429)
        return fn(*a, **kw)


def get_top_lang(lang: str, day: date, limit: int, hdrs: dict, pause: float) -> list[dict]:
    """Top bài xem nhiều nhất của một wiki ngôn ngữ trong một ngày.

    LƯU Ý: endpoint này KHÔNG có tham số `agent` (chèn vào là 404) nên không chọn được thước
    đo. Đã kiểm bằng per-article: số của nó trùng khít `agent=user` (19/08/2026, 10/10 mục) —
    xem cảnh báo 3 ở đầu file. `--verify-top` chạy lại phép kiểm đó mỗi lượt.
    """
    url = f"{REST}/top/{lang}.wikipedia/all-access/{day:%Y/%m/%d}"
    data = tk.fetch_json(url, headers=hdrs, pause=pause, retries=RETRIES)
    arts = ((data.get("items") or [{}])[0].get("articles") or [])
    return arts[: max(1, limit)]


def get_top_country(country: str, day: date, limit: int, hdrs: dict, pause: float) -> list[dict]:
    """Top bài theo NƯỚC người xem, gộp mọi wiki. Số đã làm tròn lên (`views_ceil`)."""
    url = f"{REST}/top-per-country/{country}/all-access/{day:%Y/%m/%d}"
    data = tk.fetch_json(url, headers=hdrs, pause=pause, retries=RETRIES)
    arts = ((data.get("items") or [{}])[0].get("articles") or [])
    return arts[: max(1, limit)]


def get_total_user(lang: str, day: date, hdrs: dict,
                   pause: float) -> tuple[int | None, str]:
    """Mẫu số: tổng lượt xem toàn wiki trong ngày, agent=user.

    Trả (số, lý do hỏng). Mất mẫu số KHÔNG được im lặng: thiếu nó thì cột tỷ trọng biến mất
    mà bảng vẫn trông bình thường — nên lý do hỏng phải đi vào manifest.
    """
    url = (f"{REST}/aggregate/{lang}.wikipedia/all-access/user/daily/"
           f"{day:%Y%m%d}/{day:%Y%m%d}")
    try:
        data = call_retry_429(tk.fetch_json, url, headers=hdrs, pause=pause, retries=RETRIES)
        items = data.get("items") or []
        return (int(items[0]["views"]) if items else None,
                "" if items else "API trả 200 nhưng không có mốc nào")
    except Exception as exc:  # noqa: BLE001
        return None, f"{type(exc).__name__}: {exc}"


def get_series(lang: str, article: str, granularity: str, start: date, end: date,
               agent: str, hdrs: dict, pause: float) -> list[dict]:
    """Chuỗi lượt xem của một bài. `agent` LUÔN nên là `user` cho báo cáo."""
    url = (f"{REST}/per-article/{lang}.wikipedia/all-access/{agent}/"
           f"{enc_title(article)}/{granularity}/{start:%Y%m%d}/{end:%Y%m%d}")
    data = tk.fetch_json(url, headers=hdrs, pause=pause, retries=RETRIES)
    return data.get("items") or []


def get_article_day_user(lang: str, article: str, day: date, hdrs: dict,
                         pause: float) -> int | None:
    """Lượt xem agent=user của một bài trong một ngày — dùng để KIỂM bảng top đang đếm ai."""
    try:
        items = get_series(lang, article, "daily", day, day, "user", hdrs, pause)
        return int(items[0]["views"]) if items else None
    except Exception:  # noqa: BLE001
        return None


def _title_batches(titles: list[str]) -> list[list[str]]:
    """Chẻ danh sách tên bài theo CẢ hai giới hạn: 50 tên/lượt và độ dài URL."""
    out, cur, cur_len = [], [], 0
    for t in titles:
        enc = len(urllib.parse.quote(t, safe="")) + 3
        if cur and (len(cur) >= META_MAX_TITLES or cur_len + enc > META_MAX_URL):
            out.append(cur)
            cur, cur_len = [], 0
        cur.append(t)
        cur_len += enc
    if cur:
        out.append(cur)
    return out


def get_page_meta(lang: str, titles: list[str], hdrs: dict,
                  pause: float) -> tuple[dict, list[str]]:
    """Lấy `ns` + mô tả ngắn + cờ trang định hướng cho một loạt tên bài.

    Vì sao cần: tên bài là danh từ riêng rất ngắn, bộ luật chủ đề không có gì để bám vào.
    Mô tả ngắn (từ Wikidata, bằng chính ngôn ngữ đó) mới là chỗ có tín hiệu để phân loại —
    ví dụ "cầu thủ bóng đá" → THỂ THAO. Đồng thời `ns != 0` bắt trang hệ thống và
    `pageprops.disambiguation` bắt trang điều hướng, chính xác hơn dò chữ theo từng ngôn ngữ.

    Trả (bảng tra theo tên hiển thị, danh sách lỗi nguyên văn).
    """
    meta: dict[str, dict] = {}
    errs: list[str] = []
    base = f"https://{lang}.wikipedia.org/w/api.php"
    for batch in _title_batches(titles):
        qs = urllib.parse.urlencode({
            "action": "query", "format": "json", "formatversion": "2",
            "prop": "description|pageprops", "ppprop": "disambiguation",
            "titles": "|".join(batch),
        })
        data = None
        for attempt in (1, 2):
            try:
                data = tk.fetch_json(f"{base}?{qs}", headers=hdrs,
                                     pause=max(pause, MIN_PAUSE_API), retries=RETRIES)
                break
            except Exception as exc:  # noqa: BLE001
                if attempt == 1 and "429" in str(exc):
                    # đường api.php siết theo cụm; nghỉ dài rồi vào lại còn hơn mất cả lô mô tả
                    time.sleep(COOLDOWN_429)
                    continue
                errs.append(f"{type(exc).__name__}: {exc}")
        if data is None:
            continue
        q = data.get("query") or {}
        alias = {n.get("from"): n.get("to") for n in (q.get("normalized") or [])}
        pages = {p.get("title"): p for p in (q.get("pages") or [])}
        for t in batch:
            p = pages.get(alias.get(t, t)) or pages.get(t) or {}
            meta[t] = {
                "ns": p.get("ns"),
                "description": p.get("description") or "",
                "disambiguation": "disambiguation" in (p.get("pageprops") or {}),
                "missing": bool(p.get("missing")),
            }
    return meta, errs


# ---------------------------------------------------------------- dò nhiễu


def noise_flags(display: str, meta: dict | None) -> tuple[int, str, dict]:
    """Ghép hai lớp dò nhiễu, KHÔNG xoá dòng nào.

    Lớp 1 — bộ luật dùng chung `trendkit.classify` (trang chính, `Special:`, 首页, メインページ...).
    Lớp 2 — cấu trúc thật của wiki: `ns != 0` = trang hệ thống (ô tìm kiếm là `ns = -1`),
             `pageprops.disambiguation` = trang điều hướng. Lớp này bắt được thứ lớp 1 bỏ sót
             ở ngôn ngữ chưa có mẫu (ví dụ `Đặc biệt:Tìm kiếm` của bản `vi`).

    Trả (is_noise, lý do, kết quả phân loại chủ đề).
    """
    cls = tk.classify(display, (meta or {}).get("description", ""))
    reasons = []
    if cls.get("is_noise"):
        reasons.append("bộ luật nhiễu dùng chung")
    if meta:
        ns = meta.get("ns")
        if isinstance(ns, int) and ns != 0:
            reasons.append(f"trang hệ thống (ns={ns})")
        if meta.get("disambiguation"):
            reasons.append("trang điều hướng (định hướng)")
    return (1 if reasons else 0), " + ".join(reasons), cls


# ---------------------------------------------------------------- dựng dòng


def rows_for_top_lang(markets: list[str], lang: str, day: date, arts: list[dict],
                      metas: dict, total_user: int | None,
                      verified: dict[str, int]) -> list[dict]:
    rows: list[dict] = []
    for a in arts:
        raw = a.get("article") or ""
        disp = title_display(raw)
        meta = metas.get(disp)
        is_noise, reason, cls = noise_flags(disp, meta)
        views = a.get("views")
        extra = {
            "cut": "language",
            "project": f"{lang}.wikipedia",
            "agent": "endpoint top không cho chọn agent; đã đo trùng khít agent=user "
                     "(xem verify_gap_pct)",
            "article_key": raw,
        }
        if meta and meta.get("description"):
            extra["description"] = meta["description"]
        if reason:
            extra["noise_reason"] = reason
        if total_user:
            extra["total_views_user_day"] = total_user
            try:
                extra["share_pct_of_lang_day"] = round(float(views) * 100.0 / total_user, 4)
            except Exception:  # noqa: BLE001
                pass
        uv = verified.get(raw)
        if uv is not None:
            # đã kiểm lại bằng per-article agent=user. Đo 19/08/2026: khớp tuyệt đối ⇒ bảng top
            # chính là số người thật. Khác 0 nghĩa là Wikimedia đã đổi thước đo — xem cảnh báo 3.
            extra["verify_user_views"] = uv
            try:
                extra["verify_gap_pct"] = round((float(views) - uv) * 100.0 / float(views), 2)
            except Exception:  # noqa: BLE001
                pass
        if len(markets) > 1:
            extra["lang_shared_with"] = markets
        for mk in markets:
            row = tk.signal(
                mk, SOURCE,
                source_detail=lang,
                date_utc=f"{day:%Y-%m-%d}",
                rank=a.get("rank", ""),
                item_raw=disp,
                context_text=(meta or {}).get("description", ""),
                volume_value=views,
                volume_type="pageviews",
                lang=lang,
                url=f"https://{lang}.wikipedia.org/wiki/{enc_title(raw)}",
                extra=extra,
            )
            row.update(cls)
            row["is_noise"] = is_noise
            rows.append(row)
    return rows


def rows_for_top_country(market: str, country: str, day: date, arts: list[dict],
                         metas_by_lang: dict) -> list[dict]:
    rows: list[dict] = []
    for a in arts:
        raw = a.get("article") or ""
        disp = title_display(raw)
        project = a.get("project") or ""
        plang = project.split(".")[0] if "." in project else ""
        meta = (metas_by_lang.get(plang) or {}).get(disp)
        is_noise, reason, cls = noise_flags(disp, meta)
        extra = {
            "cut": "country",
            "country": country,
            "project": project,
            "agent": "endpoint top-per-country không cho chọn agent",
            "rounding": "views_ceil — làm tròn LÊN vì lý do riêng tư, KHÔNG cộng dồn",
            "article_key": raw,
        }
        if meta and meta.get("description"):
            extra["description"] = meta["description"]
        if reason:
            extra["noise_reason"] = reason
        row = tk.signal(
            market, SOURCE,
            source_detail=f"country:{country}",
            date_utc=f"{day:%Y-%m-%d}",
            rank=a.get("rank", ""),
            item_raw=disp,
            context_text=(meta or {}).get("description", ""),
            volume_value=a.get("views_ceil", a.get("views", "")),
            volume_type="pageviews_ceil",
            lang=plang,
            url=(f"https://{project}.org/wiki/{enc_title(raw)}" if project else ""),
            extra=extra,
        )
        row.update(cls)
        row["is_noise"] = is_noise
        rows.append(row)
    return rows


def month_end(d: date) -> date:
    nxt = date(d.year + (d.month == 12), (d.month % 12) + 1, 1)
    return nxt - timedelta(days=1)


def rows_for_series(markets: list[str], lang: str, article: str, granularity: str,
                    agent: str, items: list[dict], meta: dict | None,
                    win: tuple[date, date] | None = None) -> list[dict]:
    disp = title_display(article)
    is_noise, reason, cls = noise_flags(disp, meta)
    rows: list[dict] = []
    for it in items:
        ts = str(it.get("timestamp") or "")
        day = f"{ts[0:4]}-{ts[4:6]}-{ts[6:8]}" if len(ts) >= 8 else ""
        extra = {
            "cut": "article_series",
            "project": f"{lang}.wikipedia",
            "agent": agent,
            "granularity": granularity,
            "article_key": article.replace(" ", "_"),
        }
        # Ô THÁNG KHÔNG TRỌN: Wikimedia cộng đúng phần THÁNG GIAO VỚI CỬA SỔ mình xin, chứ
        # không cộng cả tháng. Xin tới 01/08 thì ô "tháng 8" chỉ có 1 ngày (đo: 14.963 lượt,
        # trong khi 01→19/08 là 171.353). Không đánh dấu là đọc ra "sụt 97%" hoàn toàn sai.
        if granularity == "monthly" and win and len(ts) >= 8:
            try:
                b0 = date(int(ts[0:4]), int(ts[4:6]), 1)
                b1 = month_end(b0)
                lo, hi = max(b0, win[0]), min(b1, win[1])
                covered = (hi - lo).days + 1
                if covered < (b1 - b0).days + 1:
                    extra["partial_bucket"] = True
                    extra["bucket_days_covered"] = covered
                    extra["bucket_days_in_month"] = (b1 - b0).days + 1
            except Exception:  # noqa: BLE001
                pass
        if agent != "user":
            extra["warning"] = "all-agents gồm bot — dòng kiểm toán, KHÔNG dùng để báo cáo"
        if meta and meta.get("description"):
            extra["description"] = meta["description"]
        if reason:
            extra["noise_reason"] = reason
        for mk in markets:
            row = tk.signal(
                mk, SOURCE,
                source_detail=f"{lang}/{granularity}/{agent}",
                date_utc=day,
                rank="",
                item_raw=disp,
                context_text=(meta or {}).get("description", ""),
                volume_value=it.get("views"),
                volume_type="pageviews",
                lang=lang,
                url=f"https://{lang}.wikipedia.org/wiki/{enc_title(article)}",
                extra=extra,
            )
            row.update(cls)
            row["is_noise"] = is_noise
            rows.append(row)
    return rows


def drop_partial_overwrites(path: Path, rows: list[dict]) -> tuple[list[dict], int]:
    """Không cho ô KHÔNG TRỌN ghi đè ô ĐÃ TRỌN của lần kéo trước.

    Vì sao cần: khử trùng lặp coi lần kéo sau là bản cập nhật của cùng quan sát nên ghi đè.
    Nhưng ô tháng chỉ phủ một phần cửa sổ lại là con số NHỎ HƠN của cùng ô đó — kéo lại với
    cửa sổ lệch một hôm là âm thầm thay 248.099 (tháng 1 trọn) bằng 138.074 (từ 15/01).
    Ở đây ô không trọn bị bỏ nếu trên đĩa đã có ô trọn cùng khoá.
    """
    old = tk.read_signals(path)
    if not old:
        return rows, 0
    full = {tuple(str(r.get(c, "")) for c in DEDUP_KEY) for r in old
            if '"partial_bucket": true' not in (r.get("extra_json") or "")}
    keep, dropped = [], 0
    for r in rows:
        part = '"partial_bucket": true' in (r.get("extra_json") or "")
        if part and tuple(str(r.get(c, "")) for c in DEDUP_KEY) in full:
            dropped += 1
            continue
        keep.append(r)
    return keep, dropped


# ---------------------------------------------------------------- bản đồ ngôn ngữ


def lang_map(markets: list[str], langs_arg: str | None) -> tuple[dict, list[str]]:
    """Trả (ngôn ngữ -> danh sách thị trường xin nó, ghi chú theo thị trường).

    Gọi mạng MỘT lần cho mỗi ngôn ngữ dù nhiều thị trường cùng xin — rồi ghi dòng cho từng
    thị trường (xem cảnh báo 9 ở đầu file).
    """
    notes: list[str] = []
    if langs_arg:
        out = {}
        for l in [x.strip() for x in langs_arg.split(",") if x.strip()]:
            out.setdefault(l, []).append("WORLD")
        return out, ["Chạy theo --langs: cột market = WORLD (không gán về thị trường nào)."]
    out: dict[str, list[str]] = {}
    for code in markets:
        conf = tk.market_conf(code)
        # CHẶN CỨNG: nguồn này cắt theo NGÔN NGỮ. Thị trường chưa khai locale thì ngôn ngữ đang bị
        # ĐOÁN là 'en' ⇒ nếu vẫn ghi thì ta dán nhãn bảng tiếng Anh thành "xu hướng của nước đó".
        # Đã đo: chạy cho một thị trường chưa khai ra bảng TRÙNG KHÍT 200/200 với bảng tiếng Anh.
        # Đây là dữ liệu bịa, nên từ chối ghi thay vì chỉ cảnh báo.
        if not conf.get("locale_known", True):
            notes.append(
                f"{code}: BỎ QUA — chưa khai `locale` trong config/markets.json. Bách khoa mở cắt "
                f"theo NGÔN NGỮ nên nếu chạy tiếp sẽ lấy bảng tiếng Anh rồi dán nhãn thành xu hướng "
                f"của {code}. Khai locale (và wikipedia_langs nếu cần) rồi chạy lại.")
            continue
        if conf.get("derived"):
            notes.append(f"{code}: chưa khai trong market_sources.json → dùng ngôn ngữ suy ra "
                         f"({','.join(conf['wikipedia_langs'])})")
        if conf.get("notes"):
            notes.append(f"{code}: {conf['notes']}")
        for l in conf["wikipedia_langs"]:
            out.setdefault(l, []).append(code)
    return out, notes


# ---------------------------------------------------------------- các chế độ chạy


def run_top(args, markets, hdrs, pause, days, out, results, samples) -> list[dict]:
    lmap, notes = lang_map(markets, args.langs)
    all_rows_by_day: dict[str, list[dict]] = {}
    bot_gaps: list[float] = []

    for day in days:
        for lang, owners in lmap.items():
            label = f"top/{lang}"
            try:
                arts = call_retry_429(get_top_lang, lang, day, args.top_limit, hdrs, pause)
            except tk.FetchError as exc:
                why = ("404 = ngày đó chưa sẵn sàng (Wikimedia trễ ~2 ngày) hoặc wiki không có "
                       "trong bộ dữ liệu" if "404" in str(exc)
                       else "lỗi tạm thời — chạy lại với --pause cao hơn")
                results.append({"market": ",".join(owners), "source": label, "status": "FAIL",
                                "rows": 0, "note": f"{exc} · {why}"})
                continue
            if not arts:
                results.append({"market": ",".join(owners), "source": label, "status": "EMPTY",
                                "rows": 0, "note": "API trả 200 nhưng danh sách rỗng — coi là LỖI"})
                continue

            titles = [title_display(a.get("article") or "") for a in arts]
            metas: dict = {}
            if not args.no_describe:
                metas, merrs = get_page_meta(lang, titles[: args.describe_limit], hdrs, pause)
                if merrs:
                    results.append({"market": ",".join(owners), "source": f"meta/{lang}",
                                    "status": "FAIL", "rows": 0, "note": "; ".join(merrs[:2])})

            verified: dict[str, int] = {}
            if args.verify_top > 0:
                picked = 0
                for a in arts:
                    if picked >= args.verify_top:
                        break
                    raw = a.get("article") or ""
                    disp = title_display(raw)
                    uv = get_article_day_user(lang, raw, day, hdrs, pause)
                    picked += 1
                    if uv is None:
                        continue
                    verified[raw] = uv
                    try:
                        gap = (float(a.get("views")) - uv) * 100.0 / float(a.get("views"))
                        bot_gaps.append(gap)
                    except Exception:  # noqa: BLE001
                        pass
                    # dòng per-article agent=user cũng là dữ liệu thật → ghi luôn vào chuỗi
                    samples.setdefault("series", []).extend(rows_for_series(
                        owners, lang, raw, "daily", "user",
                        [{"timestamp": f"{day:%Y%m%d}00", "views": uv}], metas.get(disp)))

            total_user, terr = get_total_user(lang, day, hdrs, pause)
            if total_user is None:
                results.append({"market": ",".join(owners), "source": f"aggregate/{lang}",
                                "status": "FAIL", "rows": 0,
                                "note": f"{terr} · mất mẫu số ⇒ dòng của ngày này KHÔNG có "
                                        f"share_pct_of_lang_day"})
            rows = rows_for_top_lang(owners, lang, day, arts, metas, total_user, verified)
            all_rows_by_day.setdefault(f"{day:%Y%m%d}", []).extend(rows)
            noise = sum(1 for r in rows if r.get("is_noise"))
            results.append({"market": ",".join(owners), "source": label, "status": "OK",
                            "rows": len(rows),
                            "note": f"{len(arts)} mục · {noise} dòng đánh dấu nhiễu"
                                    f"{' · đã kiểm agent=user ' + str(len(verified)) + ' mục' if verified else ''}"})

        if args.per_country:
            for code in markets:
                try:
                    arts = call_retry_429(get_top_country, code, day, args.top_limit,
                                          hdrs, pause)
                except tk.FetchError as exc:
                    why = ("404 ở đây nghĩa là NƯỚC không có trong bộ dữ liệu theo nước (đã xác "
                           "nhận với VN qua 6 ngày khác nhau), KHÔNG phải lỗi tạm thời"
                           if "404" in str(exc)
                           else "lỗi tạm thời — chạy lại với --pause cao hơn")
                    results.append({"market": code, "source": f"top-per-country/{code}",
                                    "status": "FAIL", "rows": 0, "note": f"{exc} · {why}"})
                    continue
                if not arts:
                    results.append({"market": code, "source": f"top-per-country/{code}",
                                    "status": "EMPTY", "rows": 0, "note": "danh sách rỗng"})
                    continue
                metas_by_lang: dict[str, dict] = {}
                if not args.no_describe:
                    by_lang: dict[str, list[str]] = {}
                    for a in arts[: args.describe_limit]:
                        proj = a.get("project") or ""
                        if proj.endswith(".wikipedia"):
                            by_lang.setdefault(proj.split(".")[0], []).append(
                                title_display(a.get("article") or ""))
                    for l, tl in by_lang.items():
                        m, _ = get_page_meta(l, tl, hdrs, pause)
                        metas_by_lang[l] = m
                rows = rows_for_top_country(code, code, day, arts, metas_by_lang)
                all_rows_by_day.setdefault(f"{day:%Y%m%d}", []).extend(rows)
                noise = sum(1 for r in rows if r.get("is_noise"))
                results.append({"market": code, "source": f"top-per-country/{code}",
                                "status": "OK", "rows": len(rows),
                                "note": f"{len(arts)} mục (số làm tròn lên) · {noise} nhiễu"})

    for note in notes:
        results.append({"market": "-", "source": "cấu hình", "status": "OK", "rows": 0,
                        "note": note})

    written = []
    for stamp, rows in all_rows_by_day.items():
        path = out / f"wiki_top_{stamp}.csv"
        new, total = tk.write_signals(path, rows, cols=tk.CLASSIFIED_COLS,
                                      key_cols=DEDUP_KEY)
        print(f"[top] {path.name}: +{new} dòng mới, tổng {total}")
        written.append(path)
    if bot_gaps:
        med = statistics.median(bot_gaps)
        verdict = ("khớp — bảng top chính là agent=user"
                   if abs(med) < 0.01 else
                   "LỆCH — thước đo đã đổi, dừng đọc số và kiểm lại")
        print(f"[kiểm thước đo] lệch bảng-top vs agent=user: trung vị {med:.2f}% trên "
              f"{len(bot_gaps)} mục (thấp nhất {min(bot_gaps):.2f}%, "
              f"cao nhất {max(bot_gaps):.2f}%) → {verdict}")
        samples["bot_gap_median"] = med
        samples["bot_gap_n"] = len(bot_gaps)
    return written


def run_series(args, markets, hdrs, pause, out, results, samples) -> None:
    lmap, notes = lang_map(markets, args.langs)
    arts = [a.strip() for a in args.articles.split(",") if a.strip()]
    gran = args.granularity
    end = parse_day(args.to) if args.to else (today_utc_date() - timedelta(days=LAG_DAYS))
    if args.from_:
        start = parse_day(args.from_)
    elif gran == "monthly":
        start = date(end.year - 1, end.month, 1)
    else:
        start = end - timedelta(days=30)

    agents = ["user"] + (["all-agents"] if args.compare_agents else [])
    rows: list[dict] = list(samples.get("series", []))
    for lang, owners in lmap.items():
        metas: dict = {}
        if not args.no_describe:
            metas, _ = get_page_meta(lang, [title_display(a) for a in arts], hdrs, pause)
        for art in arts:
            per_agent: dict[str, int] = {}
            for agent in agents:
                label = f"per-article/{lang}/{agent}"
                try:
                    items = call_retry_429(get_series, lang, art, gran, start, end,
                                           agent, hdrs, pause)
                except tk.FetchError as exc:
                    results.append({"market": ",".join(owners), "source": label, "status": "FAIL",
                                    "rows": 0, "note": f"[{art}] {exc}"})
                    continue
                if not items:
                    results.append({"market": ",".join(owners), "source": label, "status": "EMPTY",
                                    "rows": 0, "note": f"[{art}] không có mốc nào trong khoảng — "
                                                       f"kiểm lại tên bài (phân biệt chữ hoa/dấu)"})
                    continue
                new_rows = rows_for_series(owners, lang, art, gran, agent, items,
                                           metas.get(title_display(art)), win=(start, end))
                part = [r for r in new_rows
                        if '"partial_bucket": true' in (r.get("extra_json") or "")]
                if part:
                    print(f"[ô không trọn] {lang}:{art} — {len(part) // max(1, len(owners))} ô "
                          f"tháng chỉ phủ một phần cửa sổ (đã đánh dấu partial_bucket), "
                          f"đừng đọc như tháng đủ")
                rows.extend(new_rows)
                per_agent[agent] = sum(int(i.get("views") or 0) for i in items)
                results.append({"market": ",".join(owners), "source": label, "status": "OK",
                                "rows": len(new_rows),
                                "note": f"[{art}] {len(items)} mốc {gran} "
                                        f"{start:%Y-%m-%d}→{end:%Y-%m-%d}"})
            if len(per_agent) == 2 and per_agent.get("user"):
                gap = (per_agent["all-agents"] - per_agent["user"]) * 100.0 / per_agent["user"]
                print(f"[lệch bot] {lang}:{art} — all-agents thổi +{gap:.1f}% so với user "
                      f"({per_agent['all-agents']:,} vs {per_agent['user']:,})")
                samples.setdefault("agent_gaps", []).append((f"{lang}:{art}", round(gap, 1)))

    for note in notes:
        results.append({"market": "-", "source": "cấu hình", "status": "OK", "rows": 0,
                        "note": note})
    if rows:
        path = out / "wiki_article_series.csv"
        rows, dropped = drop_partial_overwrites(path, rows)
        if dropped:
            print(f"[giữ số trọn] bỏ {dropped} ô không trọn vì trên đĩa đã có ô trọn cùng chỗ")
        new, total = tk.write_signals(path, rows, cols=tk.CLASSIFIED_COLS,
                                      key_cols=DEDUP_KEY)
        print(f"[chuỗi] {path.name}: +{new} dòng mới, tổng {total}")


def run_check(args, markets, hdrs, pause, results) -> None:
    """Chỉ thử nguồn còn sống hay không — KHÔNG ghi dữ liệu."""
    day = parse_day(args.date) if args.date else (today_utc_date() - timedelta(days=LAG_DAYS))
    lmap, _ = lang_map(markets, args.langs)
    for lang, owners in lmap.items():
        try:
            arts = call_retry_429(get_top_lang, lang, day, 5, hdrs, pause)
            results.append({"market": ",".join(owners), "source": f"top/{lang}",
                            "status": "OK" if arts else "EMPTY", "rows": len(arts),
                            "note": f"{day:%Y-%m-%d} · mục đầu: "
                                    f"{title_display((arts[0] or {}).get('article','')) if arts else '-'}"})
        except tk.FetchError as exc:
            results.append({"market": ",".join(owners), "source": f"top/{lang}",
                            "status": "FAIL", "rows": 0, "note": str(exc)})
        try:
            m, errs = get_page_meta(lang, ["Wikipedia"], hdrs, pause)
            results.append({"market": ",".join(owners), "source": f"meta/{lang}",
                            "status": "OK" if m and not errs else "FAIL", "rows": len(m),
                            "note": "; ".join(errs) or "api.php trả mô tả bình thường"})
        except Exception as exc:  # noqa: BLE001
            results.append({"market": ",".join(owners), "source": f"meta/{lang}",
                            "status": "FAIL", "rows": 0, "note": f"{type(exc).__name__}: {exc}"})
    for code in markets:
        try:
            arts = call_retry_429(get_top_country, code, day, 5, hdrs, pause)
            results.append({"market": code, "source": f"top-per-country/{code}",
                            "status": "OK" if arts else "EMPTY", "rows": len(arts),
                            "note": f"{day:%Y-%m-%d}"})
        except tk.FetchError as exc:
            results.append({"market": code, "source": f"top-per-country/{code}",
                            "status": "FAIL", "rows": 0,
                            "note": f"{exc} · " + ("nước này không có trong bộ dữ liệu theo "
                                    "nước" if "404" in str(exc) else "lỗi tạm thời — chạy lại "
                                    "với --pause cao hơn")})


def print_plan(args, markets, days) -> None:
    lmap, notes = lang_map(markets, args.langs)
    print("== KẾ HOẠCH GỌI (dry-run, không chạm mạng) ==")
    print(f"Thị trường: {', '.join(markets)}")
    print(f"Ngôn ngữ  : " + ", ".join(f"{l} ← {'+'.join(o)}" for l, o in lmap.items()))
    for n in notes:
        print(f"  ghi chú : {n}")
    if args.articles:
        gran = args.granularity
        end = parse_day(args.to) if args.to else (today_utc_date() - timedelta(days=LAG_DAYS))
        start = (parse_day(args.from_) if args.from_
                 else (date(end.year - 1, end.month, 1) if gran == "monthly"
                       else end - timedelta(days=30)))
        agents = ["user"] + (["all-agents"] if args.compare_agents else [])
        for lang in lmap:
            for art in [a.strip() for a in args.articles.split(",") if a.strip()]:
                for agent in agents:
                    print(f"  GET {REST}/per-article/{lang}.wikipedia/all-access/{agent}/"
                          f"{enc_title(art)}/{gran}/{start:%Y%m%d}/{end:%Y%m%d}")
    if not args.articles or args.with_top:
        for day in days:
            for lang in lmap:
                print(f"  GET {REST}/top/{lang}.wikipedia/all-access/{day:%Y/%m/%d}"
                      f"   (lấy {args.top_limit} mục đầu; endpoint này không cho chọn agent)")
                print(f"  GET {REST}/aggregate/{lang}.wikipedia/all-access/user/daily/"
                      f"{day:%Y%m%d}/{day:%Y%m%d}   (mẫu số)")
                if not args.no_describe:
                    print(f"  GET https://{lang}.wikipedia.org/w/api.php?action=query&"
                          f"prop=description|pageprops&titles=...   "
                          f"(≤{args.describe_limit} tên, chẻ theo lô)")
                if args.verify_top:
                    print(f"  GET {REST}/per-article/{lang}.wikipedia/all-access/user/"
                          f"<mục>/daily/{day:%Y%m%d}/{day:%Y%m%d}   "
                          f"× {args.verify_top} mục đầu (kiểm bảng top đang đếm ai)")
            if args.per_country:
                for code in markets:
                    print(f"  GET {REST}/top-per-country/{code}/all-access/{day:%Y/%m/%d}")
    print("\nKhông có lượt gọi nào được thực hiện.")


# ---------------------------------------------------------------- CLI


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Kéo lượt xem Wikipedia (top theo ngày/ngôn ngữ, top theo nước, chuỗi theo bài).")
    tk.add_common_args(ap)
    ap.add_argument("--date", help="Một ngày cụ thể (YYYY-MM-DD). Mặc định T-2 vì T-1 chưa có dữ liệu.")
    ap.add_argument("--from", dest="from_",
                    help="Ngày đầu của dải (lấp ngày cũ). Bỏ trống: bảng top lấy đúng --date; "
                         "chuỗi theo ngày lấy 30 ngày gần nhất; chuỗi theo tháng lấy 12 tháng.")
    ap.add_argument("--to", help="Ngày cuối của dải.")
    ap.add_argument("--top-limit", type=int, default=None,
                    help="Số mục lấy mỗi bảng (mặc định đọc từ config defaults.wikipedia.top_limit).")
    ap.add_argument("--langs", help="Ép danh sách ngôn ngữ wiki (vd vi,ja,en), bỏ qua bản đồ thị trường.")
    ap.add_argument("--per-country", action="store_true",
                    help="Kéo thêm bảng cắt theo NƯỚC (bù chỗ hụt của cắt theo ngôn ngữ).")
    ap.add_argument("--articles", help="Danh sách tên bài, ngăn bằng dấu phẩy → chuỗi theo bài (agent=user).")
    ap.add_argument("--granularity", choices=["daily", "monthly"], default="daily",
                    help="Độ mịn của chuỗi theo bài.")
    ap.add_argument("--compare-agents", action="store_true",
                    help="Kéo thêm chuỗi all-agents để ĐO độ thổi của bot (dòng kiểm toán).")
    ap.add_argument("--with-top", action="store_true",
                    help="Khi đã có --articles thì kéo LUÔN cả bảng top.")
    ap.add_argument("--verify-top", type=int, default=10,
                    help="Kiểm N mục đầu bảng top bằng per-article agent=user (0 = tắt). Bảng top "
                         "không cho chọn agent nên đây là cách duy nhất biết nó đang đếm ai.")
    ap.add_argument("--no-describe", action="store_true",
                    help="Không lấy mô tả ngắn/namespace → phân loại chủ đề kém hẳn, dò nhiễu yếu hơn.")
    ap.add_argument("--describe-limit", type=int, default=200,
                    help="Chỉ lấy mô tả cho N mục đầu mỗi bảng (giữ số lượt gọi có kiểm soát).")
    ap.add_argument("--contact", default=os.environ.get("MARKET_TRENDS_CONTACT", ""),
                    help="Đường liên lạc gắn vào User-Agent (Wikimedia yêu cầu định danh).")
    args = ap.parse_args()

    dflt = tk.defaults()
    wconf = dflt.get("wikipedia") or {}
    if args.top_limit is None:
        args.top_limit = int(wconf.get("top_limit") or 200)
    pause = args.pause if args.pause is not None else float(dflt.get("request_pause_sec") or 1.0)
    if pause < MIN_PAUSE:
        print(f"[giãn cách] {pause}s quá dày — Wikimedia trả 429. Tự nâng lên {MIN_PAUSE}s.")
        pause = MIN_PAUSE
    contact = args.contact or "market-trends toolkit, xem config/market_sources.json"
    hdrs = wiki_headers(contact)

    markets = tk.resolve_markets(args.markets, allow_guessed=args.allow_guessed_locale or args.dry_run or args.check_sources)
    out = Path(args.out) if args.out else (tk.OUT_ROOT / SOURCE)
    if not args.dry_run:   # dry-run không được để lại dấu vết trên đĩa, kể cả thư mục rỗng
        out.mkdir(parents=True, exist_ok=True)

    if args.date and (args.from_ or args.to) and not args.articles:
        print("Chọn một trong hai: --date HOẶC --from/--to.", file=sys.stderr)
        return 2
    if args.date:
        days = [parse_day(args.date)]
    elif args.from_ and not args.articles:
        end = parse_day(args.to) if args.to else (today_utc_date() - timedelta(days=LAG_DAYS))
        days = day_span(parse_day(args.from_), end)
    else:
        days = [today_utc_date() - timedelta(days=LAG_DAYS)]

    # bọc lại dấu ngoặc cho tham số có khoảng trắng — manifest phải dán chạy lại được ngay
    cmd = "python scripts/wikipedia_trends_pull.py " + " ".join(
        (f'"{a}"' if (" " in a or "|" in a) else a) for a in sys.argv[1:])
    scope = markets if not args.langs else [f"(--langs {args.langs} → market = WORLD)"]

    if args.dry_run:
        print_plan(args, markets, days)
        return 0

    results: list[dict] = []
    samples: dict = {}

    if args.check_sources:
        run_check(args, markets, hdrs, pause, results)
        tk.write_manifest(
            out / f"wiki_manifest_{datetime.now():%Y%m%d-%H%M%S}_check.md",
            tool="wikipedia_trends_pull.py (--check-sources)", command=cmd,
            markets=scope, results=results,
            caveats=["Chế độ kiểm nguồn: KHÔNG ghi dữ liệu, chỉ dò nguồn còn sống."])
        return tk.report(results)

    if args.articles:
        if args.with_top:
            run_top(args, markets, hdrs, pause, days, out, results, samples)
        run_series(args, markets, hdrs, pause, out, results, samples)
    else:
        run_top(args, markets, hdrs, pause, days, out, results, samples)
        # các dòng per-article agent=user sinh ra ở bước kiểm thước đo cũng là dữ liệu thật →
        # ghi vào cùng bảng chuỗi, đừng để rơi
        leftover = samples.get("series") or []
        if leftover:
            path = out / "wiki_article_series.csv"
            new, total = tk.write_signals(path, leftover, cols=tk.CLASSIFIED_COLS,
                                          key_cols=DEDUP_KEY)
            print(f"[chuỗi] {path.name}: +{new} dòng mới, tổng {total} (từ bước kiểm agent=user)")

    caveats = [
        "Wikipedia cắt theo NGÔN NGỮ, không theo NƯỚC. Mọi phát biểu 'thị trường X quan tâm' "
        "lấy từ dòng có source_detail là mã ngôn ngữ phải nói rõ 'theo ngôn ngữ'.",
        "Bản zh phần lớn là người đọc bản đó NGOÀI Trung Quốc đại lục (Wikipedia bị chặn "
        "ở đó) — đừng đọc như tín hiệu của đại lục.",
        "Bảng top không cho chọn agent, nhưng đã kiểm bằng per-article: số của nó TRÙNG KHÍT "
        "với agent=user (đo 19/08/2026, 10/10 mục vi+ja) ⇒ là số người thật. Dòng nào có "
        "verify_gap_pct khác 0 là dấu hiệu Wikimedia đổi thước đo — dừng đọc số ngày đó.",
        "Chuỗi per-article luôn agent=user; dòng có source_detail kết thúc bằng '/all-agents' "
        "là tang vật kiểm toán, KHÔNG dùng để báo cáo — all-agents thổi +4% đến +227% tuỳ bài "
        "(đo 19/08/2026).",
        "Dòng theo nước dùng volume_type=pageviews_ceil (làm tròn LÊN vì lý do riêng tư) — "
        "không cộng dồn thành tổng.",
        "Dòng is_noise=1 (trang chính, ô tìm kiếm, trang định hướng) được GIỮ LẠI để đếm được; "
        "khi báo cáo thì lọc is_noise=0.",
        "Đây là LƯỢT XEM, không phải NGƯỜI. Một người xem 5 lần là 5 lượt.",
    ]
    if samples.get("bot_gap_median") is not None:
        med = samples["bot_gap_median"]
        caveats.append(
            f"Đo trong lần chạy này: lệch bảng-top vs agent=user trung vị {med:.2f}% trên "
            f"{samples['bot_gap_n']} mục đã kiểm — "
            + ("khớp, bảng top là số người thật."
               if abs(med) < 0.01 else
               "KHÁC 0: thước đo đã đổi, không dùng số này để báo cáo."))
    for name, gap in samples.get("agent_gaps", []):
        caveats.append(f"Đo trong lần chạy này: all-agents thổi +{gap}% so với user ở {name}.")

    tk.write_manifest(out / f"wiki_manifest_{datetime.now():%Y%m%d-%H%M%S}.md",
                      tool="wikipedia_trends_pull.py", command=cmd, markets=scope,
                      results=results, caveats=caveats)
    return tk.report(results)


if __name__ == "__main__":
    raise SystemExit(main())
