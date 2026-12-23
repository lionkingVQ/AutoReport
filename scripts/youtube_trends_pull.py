#!/usr/bin/env python3
"""Kéo bảng VIDEO THỊNH HÀNH của YouTube theo NƯỚC — không khoá API, không đăng nhập.

===============================================================================
VÌ SAO CÓ SCRIPT NÀY
===============================================================================
Bộ công cụ này đo *thị trường đang quan tâm gì*. YouTube là nơi thấy rõ nhất phần
"văn hoá đại chúng" của một nước: bài hát nào đang phủ khắp, video nào đang leo nhanh.
Tín hiệu đó không có trong tin báo và không có trong Wikipedia, nên phải kéo riêng.

Cái khó: **YouTube đã BỎ trang thịnh hành chung.** Đo lúc 21/08/2026 từ máy này:
  * `https://www.youtube.com/feed/trending?gl=JP` vẫn trả HTTP 200 nhưng nội dung bên
    trong là feed TRANG CHỦ (`browse_id = FEwhat_to_watch`), không có một khối video nào —
    tức là parser kiểu cũ sẽ trả 0 dòng mà không hề báo lỗi.
  * Gọi thẳng cửa dữ liệu của web YouTube với `browseId=FEtrending` trả nguyên văn
    `HTTP 400 — "Request contains an invalid argument." / INVALID_ARGUMENT` trên CẢ NĂM
    loại client đã thử (WEB, MWEB, ANDROID, IOS, TVHTML5, WEB_REMIX). `FEexplore` cũng vậy.
    Bảng thịnh hành chung đã bị rút, không phải bị chặn.
  * `tools/bin/yt-dlp.exe --flat-playlist --dump-single-json https://www.youtube.com/feed/trending`
    trả nguyên văn: `ERROR: [youtube:tab] trending: The channel/playlist does not exist and
    the URL redirected to youtube.com home page`.
  * Cửa chính thức `youtube/v3/videos?chart=mostPopular&regionCode=..` cần khoá API riêng
    → `HTTP 403 Forbidden`.
  * Các bản sao bên thứ ba (Invidious) đều chặn: `HTTP 403`, `HTTP 401`, hoặc trả trang
    "Making sure you're not a bot!".

Cái CÒN SỐNG và script này dùng: **YouTube Charts** (`charts.youtube.com`) — bảng xếp hạng
CHÍNH CHỦ của YouTube, cắt theo nước, xem công khai không cần tài khoản, không cần khoá
(trang web tự gọi đúng địa chỉ này với khoá rỗng). Đây là đường duy nhất còn trả về một
bảng video có thứ hạng + số lượt xem theo từng nước.

===============================================================================
LẤY ĐƯỢC GÌ
===============================================================================
Ba bảng, chọn bằng `--charts` (mặc định `trending,top`):

  trending  30 video ĐANG LEO NHANH nhất nước đó (chart TRENDING_VIDEOS).
            Có: thứ hạng, tiêu đề, kênh, nghệ sĩ, ngày phát hành, mã video.
            KHÔNG có số lượt xem → `volume_type = none`.
  top       100 video XEM NHIỀU NHẤT trong kỳ (chart VIDEOS, nhịp DAILY hoặc WEEKLY).
            Có thêm: lượt xem trong kỳ, hạng kỳ trước, % thay đổi lượt xem, số kỳ trụ bảng.
            → `volume_type = views`.
  shorts    ~50 bản nhạc được dùng nhiều nhất trong Shorts (SHORTS_TRACKS_BY_USAGE).
            Đây là NHẠC, không phải video — bật riêng khi cần đo trend Shorts.

Hai nguồn phụ:
  --source piped     bảng thịnh hành CHUNG (không chỉ nhạc) qua máy chủ Piped công khai.
                     Xem cảnh báo bên dưới: chỉ ~15 dòng và phần lớn là livestream.
  --source channels  RSS của kênh cụ thể (`--channels`). Đây là THEO DÕI KÊNH,
                     KHÔNG phải bảng thịnh hành — dùng khi cần soi một kênh để đối chiếu.

===============================================================================
KHÔNG LẤY ĐƯỢC GÌ (đã thử, có lỗi nguyên văn — đừng dò lại)
===============================================================================
  * Bảng thịnh hành CHUNG chính chủ theo nước (mọi thể loại): YouTube đã rút, xem phần trên.
  * Bảng "global" của Charts: `country_code=global` và `zz` đều trả `HTTP 400`.
  * Bảng podcast của Charts: các tên `PODCASTS` / `TOP_PODCASTS` / `PODCAST_SHOWS` /
    `TRENDING_PODCASTS` đều trả `HTTP 400` từ máy này.
  * Feed trang chủ cho khách (`FEwhat_to_watch`) có gọi được nhưng KHÔNG trả video nào
    khi chưa đăng nhập → không dùng làm bảng thịnh hành thay thế.
  * Mô tả video: bảng xếp hạng không trả mô tả → `context_text` chỉ có tiêu đề + kênh + nghệ sĩ.
  * Nước không có bảng: một số nước chỉ có `top`, không có `trending` (ví dụ BD trả
    `HTTP 400` cho TRENDING_VIDEOS nhưng `top` vẫn ra 100 dòng). Script ghi FAIL cho ô đó
    và vẫn chạy tiếp ô khác.

===============================================================================
CẢNH BÁO ĐỌC SỐ — BẮT BUỘC HIỂU TRƯỚC KHI DÙNG
===============================================================================
1. **Bảng này bị NHẠC và GIẢI TRÍ chi phối ở gần như mọi thị trường.** Nguồn còn sống là
   YouTube Charts, tức là bảng ÂM NHẠC. Đọc nó như *"văn hoá đại chúng đang tiêu thụ gì"*,
   TUYỆT ĐỐI KHÔNG đọc như *"xã hội đang lo gì"*. Muốn biết xã hội đang lo gì thì đọc
   nguồn tin báo / Wikipedia / GDELT của cùng bộ công cụ này, đừng suy từ đây.
2. **`volume_value` của `top` là lượt xem TRONG KỲ CHỐT BẢNG, không phải tổng lượt xem của
   video.** Cộng dồn nhiều ngày sẽ ra con số vô nghĩa vì cùng một video xuất hiện lại mỗi kỳ.
3. **`trending` KHÔNG có số.** Chỉ có thứ hạng. Xếp hạng bảng này bằng `volume_value`
   = xếp hạng bằng ô trống. Dùng cột `rank`.
4. **Ngày trong `date_utc` là NGÀY CHỐT BẢNG, không phải ngày chạy script.** Charts trả trễ
   (đo 21/08/2026: bảng DAILY chốt tới 18/08, bảng WEEKLY chốt tới 13/08). Đừng gán tín hiệu
   của bảng vào đúng ngày kéo. **Ngoại lệ: bảng `trending` không khai ngày chốt** → script
   ghi ngày QUAN SÁT (hôm kéo) và ghi `chart_end_date` rỗng trong `extra_json`. Muốn biết dòng
   nào là ngày chốt thật, dòng nào là ngày quan sát, đọc `chart_end_date`.
5. **Đây là ĐỌC TRANG CÔNG KHAI, không đăng nhập, không lách.** YouTube đổi cấu trúc là
   parser trả 0 dòng. **0 dòng là LỖI, không phải "nước đó không có video thịnh hành"** —
   script báo đỏ và trả mã thoát 1 để lịch chạy biết mà sửa.
6. **Nguồn `piped` là bản sao bên thứ ba**, chạy trên máy người khác, IP nước khác. Đo được
   ~15 dòng/nước và phần lớn là livestream đang phát, lượt xem chỉ vài nghìn — KHÔNG phải
   bảng xếp hạng quốc gia. Chỉ dùng làm tín hiệu bổ sung, đã ghi rõ trong `source_detail`,
   và đừng so số của nó với số của Charts.
7. **Thứ hạng là của NƯỚC, ngôn ngữ của video thì không.** Bảng Nhật đầy K-pop là chuyện
   thường. Cột `lang` để trống có chủ ý — script không đoán ngôn ngữ video.

===============================================================================
CÁCH DÙNG
===============================================================================
    python scripts/youtube_trends_pull.py                                    # thị trường mặc định trong registry
    python scripts/youtube_trends_pull.py --markets JP,VN                    # chọn thị trường
    python scripts/youtube_trends_pull.py --charts trending,top --limit 0     # lấy hết, không cắt trần
    python scripts/youtube_trends_pull.py --charts trending,top,shorts --limit 100
    python scripts/youtube_trends_pull.py --charts top --period WEEKLY        # bảng tuần
    python scripts/youtube_trends_pull.py --dry-run                          # chỉ in kế hoạch, không gọi mạng
    python scripts/youtube_trends_pull.py --check-sources                    # nguồn nào còn sống, không ghi
    python scripts/youtube_trends_pull.py --source charts,piped              # thêm bảng chung bên thứ ba
    python scripts/youtube_trends_pull.py --source channels --channels UCxxxxxxxxxxxxxxxxxxxxxx
    python scripts/youtube_trends_pull.py --source channels --channels JP:UCxxxx,VN:UCyyyy
    python scripts/youtube_trends_pull.py --markets JP --pause 2             # giãn cách 2 giây/lượt gọi

===============================================================================
ĐẦU RA
===============================================================================
    Raw Data/Market Trends/youtube/youtube_trending_<YYYYMMDD>.csv
        Một dòng = một video trên một bảng của một nước. Lược đồ chung `tk.CLASSIFIED_COLS`
        (lược đồ tín hiệu chung + nhãn chủ đề, gộp + khử trùng lặp mỗi lần chạy lại,
        utf-8-sig để Excel mở đúng chữ Nhật/Việt).
        Khoá khử trùng lặp = khoá chung + `url`, vì một bảng có nhiều video KHÁC NHAU trùng
        tên (MV / instrumental / live) — xem chú thích `DEDUP_KEY` trong code.
        `source = youtube` · `source_detail = charts:trending | charts:top | charts:shorts
        | piped:<máy chủ> | channel:<mã kênh>`.
        Phần riêng của nguồn nằm trong `extra_json`: video_id, channel_id, thời lượng,
        hạng kỳ trước, % thay đổi lượt xem, số kỳ trụ bảng, nghệ sĩ, ngày phát hành,
        loại bảng, ngày chốt bảng.
    Raw Data/Market Trends/youtube/youtube_trending_<YYYYMMDD>_manifest.md
        Bản đồ năng lực: ô nào chạy, ô nào trống, lỗi nguyên văn.

Nhãn chủ đề (`tk.classify`) được gán NGAY LÚC KÉO và ghi vào file, giống bốn nguồn còn lại
của bộ công cụ. Trước đây script chỉ in thử nhãn ra màn hình rồi ghi file 14 cột: tầng tổng hợp
đọc chung nhiều nguồn sẽ thấy nguồn này thiếu hẳn cột chủ đề và âm thầm bỏ nó ra khỏi bảng tỷ
trọng chủ đề. Lưu ý cách đọc: bảng của nguồn này bị âm nhạc chi phối nên nhãn phần lớn rơi vào
ENTERTAINMENT/OTHER — đó là tính chất của nguồn, không phải lỗi bộ luật chủ đề.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import trendkit as tk  # noqa: E402

# --------------------------------------------------------------------- hằng số nguồn

#: Cửa dữ liệu công khai của YouTube Charts. Không cần khoá: trang charts.youtube.com tự gọi
#: đúng địa chỉ này và để INNERTUBE_API_KEY rỗng → đây là đường khách, không phải lách.
CHARTS_URL = "https://charts.youtube.com/youtubei/v1/browse?alt=json"
CHARTS_CLIENT = {"clientName": "WEB_MUSIC_ANALYTICS", "clientVersion": "2.0", "theme": "MUSIC"}
CHARTS_CLIENT_ID = "31"

#: Bảng nào ứng với tham số nào của Charts. `period = None` = bảng không nhận nhịp kỳ.
CHART_SPECS = {
    "trending": {"type": "TRENDING_VIDEOS", "period": None,
                 "desc": "30 video leo nhanh nhất (không có số lượt xem)"},
    "top": {"type": "VIDEOS", "period": "DAILY",
            "desc": "100 video xem nhiều nhất trong kỳ (có lượt xem)"},
    "shorts": {"type": "SHORTS_TRACKS_BY_USAGE", "period": "DAILY",
               "desc": "~50 bản nhạc dùng nhiều nhất trong Shorts (là NHẠC, không phải video)"},
}

#: Máy chủ Piped công khai (bản sao bên thứ ba) — chỉ dùng cho `--source piped`.
#: Khai đè được trong config/market_sources.json → defaults.youtube.piped_instances.
PIPED_FALLBACK = [
    "https://api.piped.private.coffee",
    "https://pipedapi.kavin.rocks",
    "https://pipedapi.ducks.party",
    "https://pipedapi.r4fo.com",
]

#: Khoá khử trùng lặp = khoá chung + `url`.
#: Vì sao phải thêm `url`: một bảng nhạc có NHIỀU video KHÁC NHAU cùng một tên (bản MV, bản
#: instrumental, bản live, bản của kênh khác). Khoá chung của lõi gom theo tên đã chuẩn hoá,
#: mà `norm_item` còn hạ NFKC nên "GACHI MUCHU!" và "GACHI MUCHU！" thành một. Đo thật ngày
#: 21/08/2026: bảng top của JP mất 6/100 dòng, ID mất 9/100 — mất im lặng, không báo lỗi.
#: Thêm `url` (mang mã video) thì hai video khác nhau không đè nhau nữa, còn chạy lại cùng ngày
#: vẫn cập nhật đúng chỗ. Bảng `shorts` không có mã video → `url` rỗng, khoá tự lùi về tên nhạc.
DEDUP_KEY = tk.SIGNAL_KEY + ["url"]


def _label(rows: list[dict]) -> list[dict]:
    """Gán nhãn chủ đề phổ quát cho từng dòng, tại chỗ.

    Bảng xếp hạng video không trả mô tả nên `context_text` chỉ có tiêu đề + kênh + nghệ sĩ;
    nhãn vì thế mỏng hơn nguồn tin báo, nhưng vẫn phải CÓ để tầng tổng hợp gom được nguồn này
    vào cùng bảng tỷ trọng chủ đề với các nguồn khác.
    """
    for r in rows:
        r.update(tk.classify(r.get("item_raw", ""), r.get("context_text", "")))
    return rows

CHANNEL_RSS = "https://www.youtube.com/feeds/videos.xml?channel_id={cid}"
WATCH_URL = "https://www.youtube.com/watch?v={vid}"
VIDEO_ID = re.compile(r"^[\w-]{11}$")


# --------------------------------------------------------------------- hạ tầng gọi mạng


def _post_json(url: str, payload: dict, *, headers: dict, retries: int = 3,
               timeout: int = 40, pause: float = 0.0) -> dict:
    """Gửi POST rồi đọc JSON.

    `tk.fetch` chỉ làm GET nên Charts phải có hàm riêng, nhưng giữ đúng hành vi của lõi:
    chờ tăng dần khi bị dồn (429/5xx), và ném `tk.FetchError` kèm **lỗi nguyên văn** —
    gồm cả phần thân lỗi máy chủ trả về, vì đó là chỗ nói rõ tham số nào sai.
    """
    body = json.dumps(payload).encode("utf-8")
    hdrs = {k: v for k, v in tk.HEADERS.items() if k != "Accept-Encoding"}
    hdrs.update(headers)
    last = ""
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, data=body, headers=hdrs, method="POST")
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read()
            if pause:
                time.sleep(pause)
            return json.loads(raw.decode("utf-8", "replace"))
        except urllib.error.HTTPError as exc:
            detail = ""
            try:
                detail = " ".join(exc.read().decode("utf-8", "replace").split())[:200]
            except Exception:  # noqa: BLE001
                pass
            last = f"HTTP {exc.code} {exc.reason} — {detail}"
            if exc.code in (429, 500, 502, 503, 504):
                time.sleep(3 * (attempt + 1))
                continue
            break
        except Exception as exc:  # noqa: BLE001
            last = f"{type(exc).__name__}: {exc}"
            time.sleep(2 * (attempt + 1))
    raise tk.FetchError(f"{url} -> {last}")


def charts_query(country: str, chart_type: str, period: str | None) -> str:
    """Chuỗi tham số của Charts. Tách hàm riêng để `--dry-run` in ra đúng thứ sẽ gọi thật."""
    q = (f"perspective=CHART_DETAILS&chart_params_country_code={country.lower()}"
         f"&chart_params_chart_type={chart_type}")
    if period:
        q += f"&chart_params_period_type={period}"
    return q


def fetch_chart(country: str, chart_type: str, period: str | None, *,
                pause: float = 0.0) -> dict:
    """Gọi một bảng Charts cho một nước."""
    client = dict(CHARTS_CLIENT)
    client.update({"hl": "en", "gl": country.upper(), "experimentIds": [], "experimentsToken": ""})
    payload = {
        "context": {"client": client, "capabilities": {},
                    "request": {"internalExperimentFlags": []}, "activePlayers": {}},
        "browseId": "FEmusic_analytics_charts_home",
        "query": charts_query(country, chart_type, period),
    }
    headers = {
        "Content-Type": "application/json",
        "Referer": "https://charts.youtube.com/",
        "Origin": "https://charts.youtube.com",
        "X-Youtube-Client-Name": CHARTS_CLIENT_ID,
        "X-Youtube-Client-Version": CHARTS_CLIENT["clientVersion"],
    }
    return _post_json(CHARTS_URL, payload, headers=headers, pause=pause)


# --------------------------------------------------------------------- bóc dữ liệu Charts


def _section(doc: dict) -> dict:
    """Lấy khối nội dung của bảng. Cấu trúc đổi → ném FetchError để lên manifest, KHÔNG trả rỗng."""
    try:
        blocks = doc["contents"]["sectionListRenderer"]["contents"]
    except Exception as exc:  # noqa: BLE001
        raise tk.FetchError(f"Charts đổi cấu trúc, không thấy sectionListRenderer: {exc}") from exc
    for b in blocks:
        sec = (b.get("musicAnalyticsSectionRenderer") or {}).get("content")
        if sec:
            return sec
    raise tk.FetchError("Charts đổi cấu trúc: không có musicAnalyticsSectionRenderer nào")


def _chart_end_date(sec: dict, chart_type: str, period: str | None) -> str:
    """Ngày CHỐT BẢNG do chính Charts khai. Không khai thì trả rỗng — đừng lấy hôm nay thay."""
    infos = (sec.get("perspectiveMetadata") or {}).get("availableChartsInfo") or []
    want_type = f"CHART_TYPE_{chart_type}"
    want_period = f"CHART_PERIOD_TYPE_{period}" if period else None
    for info in infos:
        if info.get("chartType") != want_type:
            continue
        if want_period and info.get("chartPeriodType") != want_period:
            continue
        return info.get("latestEndDate") or ""
    return ""


def _entries(sec: dict) -> tuple[str, list[dict]]:
    """Rút danh sách xếp hạng ra khỏi khối nội dung.

    Charts đặt tên khoá khác nhau cho từng bảng (`videos/videoViews`, `trackTypes/trackViews`…)
    nên tìm theo HÌNH DẠNG thay vì gõ cứng tên khoá — YouTube đổi tên khoá thì vẫn chạy.
    """
    for key, val in sec.items():
        if key == "perspectiveMetadata" or not isinstance(val, list) or not val:
            continue
        block = val[0]
        if not isinstance(block, dict):
            continue
        list_type = str(block.get("listType") or key)
        for inner_key, inner_val in block.items():
            if inner_key != "listType" and isinstance(inner_val, list) and inner_val:
                return list_type, inner_val
    return "", []


def _release_date(item: dict) -> str:
    rd = item.get("releaseDate") or {}
    try:
        return f"{int(rd['year']):04d}-{int(rd['month']):02d}-{int(rd['day']):02d}"
    except Exception:  # noqa: BLE001
        return ""


def rows_from_chart(market: str, chart_key: str, doc: dict, *,
                    limit: int) -> tuple[list[dict], str]:
    """Đổi một bảng Charts thành các dòng đúng lược đồ chung. Trả (dòng, ngày chốt bảng)."""
    spec = CHART_SPECS[chart_key]
    sec = _section(doc)
    end_date = _chart_end_date(sec, spec["type"], spec["period"])
    list_type, items = _entries(sec)
    rows: list[dict] = []

    for item in (items[:limit] if limit else items):
        if not isinstance(item, dict):
            continue
        title = (item.get("title") or item.get("name") or "").strip()
        if not title:
            continue
        artists = [a.get("name", "") for a in (item.get("artists") or []) if a.get("name")]
        channel = (item.get("channelName") or "").strip()
        meta = item.get("chartEntryMetadata") or {}
        vid = str(item.get("id") or "")
        views = item.get("viewCount")
        has_views = str(views).isdigit()

        rows.append(tk.signal(
            market, "youtube",
            source_detail=f"charts:{chart_key}",
            date_utc=end_date or tk.today_utc(),
            rank=meta.get("currentPosition", ""),
            item_raw=title,
            context_text=" · ".join(x for x in (title, channel, ", ".join(artists)) if x),
            volume_value=int(views) if has_views else "",
            volume_type="views" if has_views else "none",
            url=WATCH_URL.format(vid=vid) if VIDEO_ID.match(vid) else "",
            extra={
                "video_id": vid,
                "channel": channel,
                "channel_id": item.get("externalChannelId", ""),
                "artists": artists,
                "duration_sec": item.get("videoDuration", ""),
                "release_date": _release_date(item),
                "previous_position": meta.get("previousPosition", ""),
                "percent_views_change": meta.get("percentViewsChange", ""),
                "periods_on_chart": meta.get("periodsOnChart", ""),
                "chart_type": spec["type"],
                "chart_period": spec["period"] or "",
                "chart_end_date": end_date,
                "list_type": list_type,
            },
        ))
    return rows, end_date


# --------------------------------------------------------------------- nguồn phụ: Piped


def piped_hosts(cli_host: str | None) -> list[str]:
    """Máy chủ Piped để thử, theo thứ tự. Khai báo trong config thắng danh sách dự phòng."""
    if cli_host:
        return [cli_host.rstrip("/")]
    conf = (tk.defaults().get("youtube") or {}).get("piped_instances")
    hosts = list(conf) if conf else list(PIPED_FALLBACK)
    return [h.rstrip("/") for h in hosts]


def rows_from_piped(market: str, region: str, hosts: list[str], *, limit: int,
                    pause: float) -> tuple[list[dict], str, str]:
    """Bảng thịnh hành CHUNG qua máy chủ Piped. Trả (dòng, máy chủ dùng được, lỗi của các máy chết)."""
    errs: list[str] = []
    for host in hosts:
        url = f"{host}/trending?region={region.upper()}"
        try:
            data = tk.fetch_json(url, timeout=25, retries=1, pause=pause)
        except Exception as exc:  # noqa: BLE001
            errs.append(f"{host}: {exc}")
            continue
        if not isinstance(data, list) or not data:
            errs.append(f"{host}: trả rỗng")
            continue
        rows: list[dict] = []
        for i, v in enumerate((data[:limit] if limit else data), 1):
            title = (v.get("title") or "").strip()
            if not title:
                continue
            uploader = (v.get("uploaderName") or "").strip()
            views = v.get("views")
            has_views = isinstance(views, int) and views >= 0
            vid = str(v.get("url") or "").replace("/watch?v=", "")
            rows.append(tk.signal(
                market, "youtube",
                source_detail=f"piped:{urllib.parse.urlparse(host).netloc}",
                date_utc=tk.today_utc(),
                rank=i,
                item_raw=title,
                context_text=" · ".join(
                    x for x in (title, uploader, (v.get("shortDescription") or "").strip()) if x),
                volume_value=int(views) if has_views else "",
                volume_type="views" if has_views else "none",
                url=WATCH_URL.format(vid=vid) if VIDEO_ID.match(vid) else "",
                extra={"video_id": vid, "channel": uploader,
                       "duration_sec": v.get("duration", ""),
                       "uploaded_ms": v.get("uploaded", ""),
                       "mirror": host,
                       "canh_bao": "bản sao bên thứ ba, KHÔNG phải bảng xếp hạng chính chủ"},
            ))
        return rows, host, " | ".join(errs)[:300]
    return [], "", " | ".join(errs)[:400]


# --------------------------------------------------------------------- nguồn phụ: RSS kênh


def parse_channels(spec: str, default_market: str) -> list[tuple[str, str]]:
    """`UCxxx`, `JP:UCxxx`, hoặc URL kênh → [(thị trường, mã kênh)]."""
    out: list[tuple[str, str]] = []
    for chunk in (spec or "").split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        market = default_market
        if ":" in chunk and not chunk.lower().startswith("http"):
            market, chunk = chunk.split(":", 1)
            market, chunk = market.strip().upper(), chunk.strip()
        m = re.search(r"(UC[\w-]{22})", chunk)
        out.append((market, m.group(1) if m else chunk))
    return out


def rows_from_channel(market: str, channel_id: str, *, limit: int, pause: float) -> list[dict]:
    """Bài mới nhất của một kênh qua RSS chính chủ. KHÔNG phải bảng thịnh hành."""
    raw = tk.fetch(CHANNEL_RSS.format(cid=channel_id), timeout=25, retries=2, pause=pause)
    items = tk.rss_items(raw)
    rows: list[dict] = []
    for i, it in enumerate((items[:limit] if limit else items), 1):
        title = (it.get("title") or "").strip()
        if not title:
            continue
        link = it.get("link") or ""
        vid = urllib.parse.parse_qs(urllib.parse.urlparse(link).query).get("v", [""])[0]
        rows.append(tk.signal(
            market, "youtube",
            source_detail=f"channel:{channel_id}",
            date_utc=tk.parse_date(it.get("published", "")) or tk.today_utc(),
            rank="",
            item_raw=title,
            context_text=" · ".join(x for x in (title, it.get("source", ""),
                                                (it.get("description") or "")[:300]) if x),
            volume_value="", volume_type="none",
            url=link,
            extra={"video_id": vid, "channel_id": channel_id, "feed_position": i,
                   "canh_bao": "theo dõi kênh, KHÔNG phải bảng thịnh hành"},
        ))
    return rows


# --------------------------------------------------------------------- chế độ phụ trợ


def do_dry_run(markets: list[str], sources: list[str], chart_keys: list[str],
               channels: list[tuple[str, str]], period: str, limit: int,
               hosts: list[str], pause: float, out_root: Path | None = None) -> int:
    """In kế hoạch gọi, KHÔNG chạm mạng."""
    print("== KẾ HOẠCH (không gọi mạng) ==")
    print(f"Thị trường: {', '.join(markets)}")
    print(f"Nguồn: {', '.join(sources)} · trần dòng mỗi bảng: {limit or 'không giới hạn'} "
          f"· giãn cách {pause}s")
    for code in markets:
        conf = tk.market_conf(code)
        region = conf["youtube_region"]
        tag = "(suy ra)" if conf["derived"] else "(có khai báo)"
        print(f"\n-- {code} · vùng YouTube = {region} {tag}")
        if "charts" in sources:
            for key in chart_keys:
                spec = CHART_SPECS[key]
                per = period if (key == "top" and spec["period"]) else spec["period"]
                print(f"   charts:{key:9s} POST {CHARTS_URL}")
                print(f"       query = {charts_query(region, spec['type'], per)}")
                print(f"       {spec['desc']}")
        if "piped" in sources:
            print(f"   piped         GET  {hosts[0]}/trending?region={region.upper()}"
                  f"   (dự phòng thêm {max(len(hosts) - 1, 0)} máy chủ)")
    if "channels" in sources:
        print("\n-- Kênh theo dõi (không phải bảng thịnh hành)")
        for market, cid in channels:
            print(f"   {market}: GET {CHANNEL_RSS.format(cid=cid)}")
    stamp = tk.today_utc().replace("-", "")
    # Phải in ĐÚNG chỗ sẽ ghi, kể cả khi có --out: kế hoạch nói sai đường ghi thì --dry-run
    # mất tác dụng. KHÔNG gọi tk.out_dir() ở đây vì hàm đó TẠO thư mục — dry-run không tạo gì.
    dest = (out_root or (tk.OUT_ROOT / "youtube")) / f"youtube_trending_{stamp}.csv"
    print(f"\nSẽ ghi: {dest}")
    return 0


def do_check_sources(markets: list[str], sources: list[str], chart_keys: list[str],
                     channels: list[tuple[str, str]], period: str,
                     hosts: list[str], pause: float) -> int:
    """Thử từng nguồn, in sống/chết, KHÔNG ghi dữ liệu."""
    print("== SOI NGUỒN CÒN SỐNG (không ghi dữ liệu) ==")
    alive = 0
    for code in markets:
        region = tk.market_conf(code)["youtube_region"]
        if "charts" in sources:
            for key in chart_keys:
                spec = CHART_SPECS[key]
                per = period if (key == "top" and spec["period"]) else spec["period"]
                try:
                    doc = fetch_chart(region, spec["type"], per, pause=pause)
                    rows, end = rows_from_chart(code, key, doc, limit=0)
                    alive += 1 if rows else 0
                    state = "SỐNG" if rows else "TRỐNG (coi là LỖI)"
                    print(f"  {code} charts:{key:9s} {state} · {len(rows)} dòng "
                          f"· bảng chốt {end or '?'}")
                except Exception as exc:  # noqa: BLE001
                    print(f"  {code} charts:{key:9s} CHẾT · {exc}")
        if "piped" in sources:
            rows, host, err = rows_from_piped(code, region, hosts, limit=0, pause=pause)
            if rows:
                alive += 1
                print(f"  {code} piped         SỐNG · {len(rows)} dòng · {host}")
            else:
                print(f"  {code} piped         CHẾT · {err}")
    if "channels" in sources:
        for market, cid in channels:
            try:
                rows = rows_from_channel(market, cid, limit=0, pause=pause)
                alive += 1 if rows else 0
                print(f"  {market} channel:{cid} {'SỐNG' if rows else 'TRỐNG'} · {len(rows)} dòng")
            except Exception as exc:  # noqa: BLE001
                print(f"  {market} channel:{cid} CHẾT · {exc}")
    if alive == 0:
        print("\n⚠ KHÔNG nguồn nào còn sống — coi đây là LỖI, đừng đọc thành 'không có tin'.")
        return 1
    return 0


# --------------------------------------------------------------------- chương trình chính


CAVEATS = [
    "Bảng còn sống là YouTube Charts = bảng ÂM NHẠC → đọc như 'văn hoá đại chúng đang tiêu thụ "
    "gì', KHÔNG phải 'xã hội đang lo gì'. Muốn biết xã hội lo gì thì đọc nguồn tin báo / "
    "Wikipedia / GDELT của cùng bộ công cụ.",
    "YouTube đã BỎ trang thịnh hành chung: /feed/trending nay trả feed trang chủ "
    "(browse_id=FEwhat_to_watch, 0 khối video); browseId=FEtrending trả HTTP 400 "
    "INVALID_ARGUMENT trên cả 5 loại client; yt-dlp trả 'ERROR: [youtube:tab] trending: The "
    "channel/playlist does not exist and the URL redirected to youtube.com home page'; "
    "youtube/v3 chart=mostPopular trả HTTP 403 vì cần khoá API riêng.",
    "charts:top → volume_value là lượt xem TRONG KỲ CHỐT BẢNG, không phải tổng lượt xem của "
    "video; cộng dồn nhiều kỳ sẽ ra số vô nghĩa.",
    "charts:trending KHÔNG có số lượt xem (volume_type=none) — xếp hạng bằng cột rank.",
    "date_utc = ngày CHỐT BẢNG do Charts khai, KHÔNG phải ngày chạy script (bảng DAILY trễ "
    "2-3 ngày, WEEKLY trễ tới 1 tuần). Riêng charts:trending không khai ngày chốt → date_utc "
    "là ngày QUAN SÁT và chart_end_date trong extra_json để rỗng.",
    "Đây là ĐỌC TRANG CÔNG KHAI, không đăng nhập. Charts đổi cấu trúc → parser trả 0 dòng; "
    "0 dòng là LỖI (mã thoát 1), không phải 'nước đó không có video thịnh hành'.",
    "Nguồn piped là bản sao bên thứ ba (~15 dòng, phần lớn livestream) — đừng so số của nó với "
    "số của Charts.",
    "Bảng 'global' của Charts không lấy được (country_code=global và zz đều HTTP 400).",
    "Cột lang để trống có chủ ý: bảng là của NƯỚC, ngôn ngữ video thì Charts không nói.",
]


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Kéo bảng video thịnh hành YouTube theo nước (YouTube Charts, không cần khoá API).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Bảng còn sống là bảng ÂM NHẠC — đọc như 'văn hoá đại chúng đang tiêu thụ gì', "
               "KHÔNG phải 'xã hội đang lo gì'.")
    tk.add_common_args(ap)
    ap.add_argument("--source", default="charts",
                    help="charts (mặc định) | piped | channels — ngăn bằng dấu phẩy.")
    ap.add_argument("--charts", default="trending,top",
                    help="Bảng nào của Charts: trending, top, shorts (ngăn bằng dấu phẩy).")
    ap.add_argument("--period", default="DAILY", choices=["DAILY", "WEEKLY"],
                    help="Nhịp kỳ cho bảng 'top' (mặc định DAILY).")
    ap.add_argument("--limit", type=int, default=None,
                    help="Trần số dòng mỗi bảng (mặc định: defaults.youtube.max_items; 0 = lấy hết).")
    ap.add_argument("--channels", default="",
                    help="Kênh cho --source channels: UCxxx hoặc JP:UCxxx, ngăn bằng dấu phẩy.")
    ap.add_argument("--channel-market", default="WORLD",
                    help="Thị trường gán cho kênh không ghi tiền tố (mặc định WORLD).")
    ap.add_argument("--piped-api", default=None, help="Ép dùng một máy chủ Piped cụ thể.")
    ap.add_argument("--sample", type=int, default=5, help="Số dòng mẫu in ra cuối lượt chạy.")
    args = ap.parse_args()

    markets = tk.resolve_markets(args.markets, allow_guessed=args.allow_guessed_locale or args.dry_run or args.check_sources)
    sources = [s.strip().lower() for s in args.source.split(",") if s.strip()]
    chart_keys = [c.strip().lower() for c in args.charts.split(",") if c.strip()]
    unknown = [c for c in chart_keys if c not in CHART_SPECS]
    if unknown:
        print(f"Bảng không có thật: {', '.join(unknown)} — chọn trong: {', '.join(CHART_SPECS)}")
        return 2
    unknown_src = [s for s in sources if s not in ("charts", "piped", "channels")]
    if unknown_src:
        print(f"Nguồn không có thật: {', '.join(unknown_src)} — chọn: charts, piped, channels")
        return 2

    conf_yt = tk.defaults().get("youtube") or {}
    limit = args.limit if args.limit is not None else int(conf_yt.get("max_items", 50))
    pause = (args.pause if args.pause is not None
             else float(tk.defaults().get("request_pause_sec", 1.0)))
    hosts = piped_hosts(args.piped_api)
    channels = parse_channels(args.channels, args.channel_market.upper())
    if "channels" in sources and not channels:
        print("--source channels cần --channels UCxxxxxxxxxxxxxxxxxxxxxx (hoặc JP:UCxxxx)")
        return 2

    if args.dry_run:
        # tính đường ghi mà KHÔNG tạo thư mục (dry-run không được để lại dấu vết trên đĩa)
        planned = Path(args.out) if args.out else (tk.OUT_ROOT / "youtube")
        if not planned.is_absolute():
            planned = tk.REPO / planned
        return do_dry_run(markets, sources, chart_keys, channels, args.period,
                          limit, hosts, pause, out_root=planned)
    if args.check_sources:
        return do_check_sources(markets, sources, chart_keys, channels, args.period, hosts, pause)

    stamp = tk.today_utc().replace("-", "")
    out_root = Path(args.out) if args.out else tk.out_dir("youtube")
    if not out_root.is_absolute():
        out_root = tk.REPO / out_root
    out_root.mkdir(parents=True, exist_ok=True)
    out_csv = out_root / f"youtube_trending_{stamp}.csv"
    man_path = out_root / f"youtube_trending_{stamp}_manifest.md"

    all_rows: list[dict] = []
    results: list[dict] = []

    for code in markets:
        region = tk.market_conf(code)["youtube_region"]

        if "charts" in sources:
            for key in chart_keys:
                spec = CHART_SPECS[key]
                per = args.period if (key == "top" and spec["period"]) else spec["period"]
                label = f"youtube/charts:{key}"
                try:
                    doc = fetch_chart(region, spec["type"], per, pause=pause)
                    rows, end = rows_from_chart(code, key, doc, limit=limit)
                except Exception as exc:  # noqa: BLE001
                    # FetchError đã mang lỗi nguyên văn; lỗi khác thì kèm tên loại lỗi vào.
                    note = (str(exc) if isinstance(exc, tk.FetchError)
                            else f"{type(exc).__name__}: {exc}")
                    results.append({"market": code, "source": label, "status": "FAIL",
                                    "rows": 0, "note": note})
                    print(f"  [FAIL] {code} {label}: {note[:160]}")
                    continue
                all_rows += rows
                results.append({
                    "market": code, "source": label,
                    "status": "OK" if rows else "EMPTY", "rows": len(rows),
                    "note": (f"bảng chốt {end or 'không khai'} · {spec['type']}"
                             f"{'/' + per if per else ''}") if rows
                            else "parser trả 0 dòng — Charts có thể đã đổi cấu trúc",
                })
                print(f"  [{'OK' if rows else 'EMPTY'}] {code} {label}: {len(rows)} dòng "
                      f"(bảng chốt {end or '?'})")

        if "piped" in sources:
            rows, host, err = rows_from_piped(code, region, hosts, limit=limit, pause=pause)
            all_rows += rows
            results.append({
                "market": code, "source": "youtube/piped",
                "status": "OK" if rows else "FAIL", "rows": len(rows),
                "note": (f"bản sao bên thứ ba {host} — KHÔNG phải bảng chính chủ"
                         + (f" · máy chết: {err}" if err else "")) if rows
                        else (err or "mọi máy chủ Piped đều không trả dữ liệu"),
            })
            print(f"  [{'OK' if rows else 'FAIL'}] {code} youtube/piped: {len(rows)} dòng")

    if "channels" in sources:
        for market, cid in channels:
            label = f"youtube/channel:{cid}"
            try:
                rows = rows_from_channel(market, cid, limit=limit, pause=pause)
            except Exception as exc:  # noqa: BLE001
                results.append({"market": market, "source": label, "status": "FAIL",
                                "rows": 0, "note": f"{type(exc).__name__}: {exc}"})
                print(f"  [FAIL] {market} {label}: {exc}")
                continue
            all_rows += rows
            results.append({"market": market, "source": label,
                            "status": "OK" if rows else "EMPTY", "rows": len(rows),
                            "note": "theo dõi kênh, KHÔNG phải bảng thịnh hành"})
            print(f"  [{'OK' if rows else 'EMPTY'}] {market} {label}: {len(rows)} dòng")

    if all_rows:
        _label(all_rows)
        # Dòng cũ trong file được kéo bằng bản script chưa gán nhãn (14 cột) → gán bù cho nó,
        # đặt TRƯỚC dòng mới để dòng mới vẫn thắng khi trùng khoá.
        backfill = [r for r in tk.read_signals(out_csv) if not r.get("topic_primary")]
        if backfill:
            _label(backfill)
            print(f"  (gán nhãn chủ đề bù cho {len(backfill)} dòng cũ chưa có nhãn)")
        new, total = tk.write_signals(out_csv, backfill + all_rows,
                                      cols=tk.CLASSIFIED_COLS, key_cols=DEDUP_KEY)
        print(f"\nGhi: {out_csv}\n  +{new} dòng mới · {total} dòng trong file")

    tk.write_manifest(
        man_path, tool="youtube_trends_pull.py",
        command="python scripts/" + " ".join([Path(sys.argv[0]).name] + sys.argv[1:]),
        markets=markets, results=results, caveats=CAVEATS)
    print(f"Sổ tay: {man_path}")

    if all_rows and args.sample:
        print(f"\n== {min(args.sample, len(all_rows))} dòng mẫu "
              f"(kèm nhãn chủ đề đã ghi vào file) ==")
        for r in all_rows[:args.sample]:
            lab = {"topic_primary": r.get("topic_primary")
                   or tk.classify(r["item_raw"], r["context_text"])["topic_primary"]}
            print(f"  {r['market']} {r['source_detail']:<16} #{str(r['rank']):<4} "
                  f"{r['item_raw'][:44]:<46} views={str(r['volume_value']) or '-':<10} "
                  f"{r['date_utc']} [{lab['topic_primary']}]")

    return tk.report(results)


if __name__ == "__main__":
    raise SystemExit(main())
