#!/usr/bin/env python3
"""Đo TỶ TRỌNG CHỦ ĐỀ TRÊN BÁO CHÍ bằng GDELT — nguồn duy nhất trong bộ này có MẪU SỐ thật.

VÌ SAO CÓ SCRIPT NÀY
Mọi nguồn khác trong bộ market-trends chỉ đếm được thứ MÌNH thu về: 25 tiêu đề Google News,
50 dòng bảng trend, 200 bài Wikipedia. Cộng chúng lại chỉ ra "tỷ trọng trong tập mình tự thu"
— thay đổi số mục thu là tỷ trọng đổi theo, nên không so được kỳ này với kỳ trước.
GDELT khác về bản chất: nó tự giữ một kho bài báo lớn và trả về **phần trăm số bài trong kho có
nhắc tới truy vấn của mình, theo từng mốc thời gian**. Nghĩa là có mẫu số — thứ mà
`docs/plan-social-listening-trends.md` §0.4 chỉ ra là lỗ hổng chí tử của đề bài
("tỷ lệ người nhắc đến abc" không có mẫu số ở mọi nguồn khác).
Vì vậy chế độ QUÉT CHỦ ĐỀ (`--mode topics`) là tính năng chính: nó trả lời trực tiếp
"tuần này báo chí nước X nói về nhóm chủ đề nào nhiều nhất" bằng số có mẫu số, KHÔNG lọc theo
sản phẩm nào. Thị trường đang sốt World Cup thì bảng ra thể thao; đang nóng chiến sự thì ra
chiến sự. Việc nối tín hiệu về một sản phẩm là việc của tầng phân tích phía sau.

LẤY ĐƯỢC GÌ (4 đường, đã probe sống 21/08/2026)
  (a) timeline  `mode=timelinevol` — đường cong % bài báo theo mốc thời gian cho MỘT truy vấn,
                cắt được theo nước nguồn tin (`sourcecountry:`) và/hoặc ngôn ngữ (`sourcelang:`).
                Script tự gộp về NGÀY. Đây là chỉ số "share of voice trên báo chí".
  (b) artlist   `mode=artlist` — danh sách bài mẫu của cùng truy vấn (tiêu đề, tên miền, ngôn
                ngữ, nước nguồn tin). Có số rồi vẫn phải đọc chữ, nếu không thì không biết cái
                % đó thực chất là chuyện gì.
  (c) topics    QUÉT CHỦ ĐỀ. Lấy danh sách nhóm chủ đề từ `config/topic_taxonomy_universal.json`,
                tự dựng truy vấn đại diện cho từng nhóm (rút các nhánh chữ-thuần của mẫu regex,
                ghép bằng `OR`), chạy tuần tự qua hàng đợi 5 giây → bảng xếp hạng nhóm chủ đề.
  (d) raw       `mode=timelinevolraw` (bật bằng `--with-raw`) — SỐ BÀI tuyệt đối kèm MẪU SỐ.
                Mẫu số KHÔNG nằm ở một chuỗi riêng mà ở trường `norm` của từng điểm
                (`{"date":..., "value": 3, "norm": 1113}` — value = số bài khớp, norm = tổng số
                bài GDELT thu cùng mốc, TOÀN CẦU — xem CẢNH BÁO 4). Script tính lại
                `share = Σvalue / Σnorm` theo ngày (chính xác hơn cách gộp ở (a)) và gọi thêm
                ĐÚNG MỘT lượt `sourcecountry:XX` để có mẫu số của chính nước đó. Ghi vào
                `extra_json`: `share_exact_pct` · `raw_count` · `raw_total_world` ·
                `country_articles` · `share_in_country_pct`. Tốn gấp đôi lượt gọi → mặc định TẮT,
                nhưng đây là chế độ duy nhất cho con số SO ĐƯỢC GIỮA CÁC NƯỚC.
  Mã nước và mã ngôn ngữ KHÔNG đoán: script tra bảng chính thức của GDELT
  (`data.gdeltproject.org/api/v2/guides/LOOKUP-COUNTRIES.TXT` và `LOOKUP-LANGUAGES.TXT` — host
  này KHÔNG bị giới hạn tần suất) rồi khớp với `name_en`/`aliases` trong `config/markets.json`.
  Bảng tra được lưu cạnh dữ liệu để lần sau chạy được cả khi mất mạng.
  Kết quả khớp đo 21/08/2026: JP→JA · VN→VM · TW→TW · ID→ID · US→US. ISO-2 KHÁC mã GDELT ở JP
  và VN — dùng thẳng ISO-2 thì ra 0 dòng mà KHÔNG có lỗi nào, nên tuyệt đối không đoán mã.

KHÔNG LẤY ĐƯỢC / ĐÃ BỊ CHẶN (lỗi nguyên văn — đừng dò lại)
  * **Giới hạn tần suất là "XỔ SỐ THEO TẢI", không phải hình phạt theo thời gian.** Thông báo
    nguyên văn (HTTP 429, thân dài 444 ký tự, KHÔNG phải JSON):
      `Please limit requests to one every 5 seconds or contact kalev.leetaru5@gmail.com for
       larger queries. All high-traffic users should switch to our ngrams dataset: ...
       For trend analysis, please see our daily newsletter briefings: ...`
    Đo thật 21/08/2026 (9 lượt cùng một URL, giãn 25 giây, đổi cả User-Agent giữa các lượt):
    **6 lượt 200 / 3 lượt 429 xen kẽ nhau** — trong đó lượt 429 và lượt 200 ngay sau nó dùng
    ĐÚNG cùng URL và cùng header. Kết luận: 429 KHÔNG phải "đã bị khoá", mà là "lúc này máy chủ
    không nhận"; đổi User-Agent không giúp gì (curl, python trần, UA trình duyệt đều có cả 200
    lẫn 429). Vì vậy cách đúng là **kiên trì thưa thớt**: script chờ 9→9→12→12→15→20→30→45 giây
    rồi thử lại (8 lượt), thay vì nghỉ dài kiểu exponential. Trước đó đã thử nghỉ dài
    (30→60→120 giây, tổng 8 phút im lặng) và vẫn 429 ở mọi lượt — nghỉ dài KHÔNG phải cách gỡ.
    Hết dãy mà vẫn 429 thì ghi FAIL kèm nguyên văn, KHÔNG đập tiếp.
  * **`api.gdeltproject.org/api/v2/guides/LOOKUP-COUNTRIES.TXT` → `HTTP 404 Not Found`.**
    Bảng tra nằm ở host dữ liệu `data.gdeltproject.org/api/v2/guides/...` (cả http và https đều
    được, và host này không bị giới hạn tần suất).
  * **Truy vấn quá ngắn bị từ chối** — GDELT trả VĂN BẢN, không trả JSON. Xem CẢNH BÁO 6 (CJK).
  * **Sự cố mạng lẻ cũng phải thử lại, không được tính là "nguồn hỏng".** Đã gặp thật giữa lượt
    chạy: `URLError: <urlopen error [Errno 11001] getaddrinfo failed>` (DNS chưa phân giải).
    Script coi lỗi tầng mạng như lỗi tần suất: chờ theo cùng dãy rồi thử lại; lần chạy lại ngay
    sau đó ra 5/5 ngày. Bỏ luôn ở lần đầu thì một sự cố 2 giây biến thành một ô trống trong báo cáo.
  * **Không có số NGƯỜI ĐỌC.** GDELT đếm BÀI BÁO. Mọi con số ra từ script này là số/tỷ lệ bài,
    tuyệt đối không đọc thành "bao nhiêu người quan tâm".
  * **Không lùi quá ~3 tháng.** DOC 2.0 chỉ phục vụ cửa sổ gần đây; muốn chuỗi dài phải chạy
    định kỳ rồi tự tích luỹ file (file `gdelt_timeline.csv` được gộp qua các lượt chạy), hoặc
    chuyển sang bộ dữ liệu tải-về của GDELT — khác đường, khác khối lượng công, không nằm ở đây.

CẢNH BÁO ĐỌC SỐ — BẮT BUỘC HIỂU TRƯỚC KHI DÙNG
  1. **GDELT đo báo chí ĐƯỢC SỐ HOÁ VÀ ĐƯỢC GDELT THU, không đo toàn bộ báo chí.** Độ phủ lệch
     theo nước và theo ngôn ngữ (nước có nhiều báo mạng tiếng Anh được thu dày hơn hẳn).
     Phần trăm của nó là **% trong kho GDELT**, KHÔNG phải % báo chí của nước đó. Cấm viết
     "X% báo chí Nhật nói về ..." — phải viết "X% số bài GDELT thu được từ nguồn tin Nhật".
  2. **`sourcecountry` là nước của TRANG BÁO, không phải nước của sự kiện.** `sourcecountry:JA`
     + truy vấn "earthquake" = báo Nhật nói về động đất ở bất kỳ đâu, không phải động đất ở Nhật.
  3. **Truy vấn TIẾNG ANH vẫn chạm tới báo BẢN ĐỊA — dùng tiếng Anh là đúng, không phải sai.**
     Đo 21/08/2026: `typhoon sourcecountry:JA` trả 20/20 bài có trường `language` là **ngôn ngữ
     bản địa** (mã GDELT `jpn`), tên miền bản địa (okinawatimes.co.jp, nishinippon.co.jp,
     nikkan-gendai.com), tiêu đề gốc viết bằng chữ bản địa (`台風18号`).
     Nghĩa là GDELT so khớp trên bản DỊCH MÁY sang tiếng Anh của bài, không phải chỉ trên chữ
     gốc. Vì vậy `--sweep-script latin` (mặc định) là đường đo đúng cho mọi thị trường, kể cả
     JP/TW/KR/TH. `--sweep-script native` là đường CHẨN ĐOÁN, không phải đường đo chính — xem
     CẢNH BÁO 6.
  4. **CÁI BẪY LỚN NHẤT — mẫu số của `timelinevol` là TOÀN CẦU, không phải của nước đang cắt.**
     Đo 21/08/2026: `typhoon` và `typhoon sourcecountry:JA` trả `norm` ngày 19/08 GIỐNG NHAU
     (157.610). Nghĩa là `0,0063%` của JP KHÔNG đọc là "0,0063% báo Nhật nói về bão", mà là
     "0,0063% dòng bài TOÀN CẦU vừa từ nguồn Nhật vừa nói về bão". Hệ quả:
       - **So giữa hai nước bằng con số này là SAI** — số của US lớn hơn JP phần lớn chỉ vì
         GDELT thu được nhiều bài từ US hơn (ngày 19/08: `typhoon` toàn cầu 213 bài, riêng
         nguồn Nhật 10 bài).
       - **Xếp hạng chủ đề TRONG CÙNG một thị trường vẫn đúng** (mọi nhóm chia cùng một mẫu số).
       - Muốn số đọc được như "% báo nước đó": bật `--with-raw`. Script gọi thêm ĐÚNG MỘT lượt
         `sourcecountry:XX` để lấy lượng bài của chính nước đó rồi ghi `share_in_country_pct`
         (cùng `raw_count`, `country_articles`, `raw_total_world`) vào `extra_json`.
  4b. **Gộp giờ→ngày là phép XẤP XỈ.** `timelinevol` trả theo 15 phút / giờ / ngày tuỳ độ rộng
     cửa sổ; script lấy TRUNG BÌNH KHÔNG TRỌNG SỐ các mốc trong ngày. Đo thật (JP, `typhoon`,
     19/08/2026): trung bình không trọng số `0,0083%` so với tỷ lệ đúng
     `10 bài / 157.610 = 0,0063%` — lệch ~30%. Bật `--with-raw` để có `share_exact_pct`.
  5. **Hai truy vấn khác nhau KHÔNG so trực tiếp bằng % nếu độ rộng từ khoá khác nhau.** Nhóm
     chủ đề có 12 từ khoá tất nhiên ăn % cao hơn nhóm có 3 từ khoá. Bảng quét chủ đề chỉ đọc
     được theo THỜI GIAN (nhóm này tuần này so với chính nó tuần trước) và theo thứ hạng tương
     đối, KHÔNG đọc như "chính trị chiếm 4% tổng dư luận".
  6. **CJK: chữ ngắn bị TỪ CHỐI, chữ đủ dài thì gần như RỖNG — đo được, nguyên văn (21/08/2026):**
       - `台風 sourcecountry:JA`  (2 ký tự) → HTTP 200 + văn bản
         `Your search contained a keyword that was too short.`
       - `(台風 OR 地震) sourcecountry:JA` → HTTP 200 + văn bản
         `One or more of your OR clauses was too long or too short.`
       - `容疑者 sourcecountry:JA` (3 ký tự) → JSON hợp lệ nhưng **0 mốc dữ liệu**
       - `地震速報 sourcecountry:JA` (4 ký tự) → JSON hợp lệ, 245 mốc / **1 mốc khác 0** trong 3 ngày
     Nên: truy vấn chữ bản địa **không bị chặn hoàn toàn nhưng thưa tới mức không đo được**
     (khớp với CẢNH BÁO 3: kho đánh chỉ mục theo bản dịch tiếng Anh). Script tự bỏ token ngắn
     hơn `--sweep-min-len-cjk` (mặc định 3) để tránh làm hỏng cả mệnh đề OR, và mọi câu từ chối
     đều được ghi NGUYÊN VĂN vào manifest. **Kết luận vận hành: dùng `latin`; chỉ dùng `native`
     khi muốn tự kiểm tra lại điều này.**
  7. **`rank` chỉ có nghĩa ở chế độ quét chủ đề** (= thứ hạng nhóm chủ đề trong cùng thị trường,
     cùng cửa sổ; mọi ngày của một nhóm mang cùng hạng). Ở artlist, `rank` là thứ tự GDELT trả
     về, KHÔNG phải mức quan tâm.
  7b. **artlist là MẪU, không phải số đếm.** Trần cứng 250 bài/truy vấn (mặc định script lấy 75)
     và sắp theo `hybridrel` — chạm trần thì manifest ghi `CHẠM TRẦN`. Cấm cộng số dòng artlist
     để nói "có bao nhiêu bài"; việc đếm là của `--mode timeline --with-raw`.
  8. **Mốc thời gian là UTC.** Lệch tới ±1 ngày so với giờ địa phương — quy đổi trước khi đối
     chiếu với lịch đăng bài.
  9. **0 dòng là LỖI của phép đo, KHÔNG phải "báo chí không nói gì".** EMPTY/FAIL hiện đỏ cuối
     lượt chạy và trong manifest; mã thoát 1 khi cả lượt không ra dòng nào.

CÁCH DÙNG (mã thị trường đọc từ registry — `--markets` chỉ để hẹp lại)
    # xem kế hoạch gọi + ước lượng thời gian hàng đợi, KHÔNG chạm mạng
    python scripts/gdelt_pull.py --dry-run
    python scripts/gdelt_pull.py --mode topics --markets JP,VN --dry-run
    python scripts/gdelt_pull.py --list-topics                     # truy vấn sẽ dựng cho từng nhóm

    # nguồn còn sống không, mã nước có ra bài không (1 lượt gọi/thị trường, KHÔNG ghi dữ liệu)
    python scripts/gdelt_pull.py --check-sources --markets JP,VN

    # (a) đường cong % bài báo cho một truy vấn
    python scripts/gdelt_pull.py --mode timeline --query "world cup" --markets JP,VN
    python scripts/gdelt_pull.py --mode timeline --query "world cup" --query "olympic" --timespan 14d
    python scripts/gdelt_pull.py --mode timeline --query "typhoon" --from 2026-08-01 --to 2026-08-20
    python scripts/gdelt_pull.py --mode timeline --query "earthquake" --world      # không cắt theo nước
    python scripts/gdelt_pull.py --mode timeline --query "world cup" --markets US --with-raw
    python scripts/gdelt_pull.py --mode timeline --query "参議院選挙" --markets JP --by-lang

    # (b) bài mẫu để đọc định tính
    python scripts/gdelt_pull.py --mode artlist --query "world cup" --markets JP --maxrecords 50

    # (c) QUÉT CHỦ ĐỀ — bảng "tuần này báo chí nước này nói nhóm nào nhiều nhất"
    python scripts/gdelt_pull.py --mode topics --markets JP
    python scripts/gdelt_pull.py --mode topics --markets VN --with-raw   # + cột '% bài của nước'
    python scripts/gdelt_pull.py --mode topics --markets VN,ID --timespan 14d
    python scripts/gdelt_pull.py --mode topics --markets JP --sweep-script native   # chữ bản địa
    python scripts/gdelt_pull.py --mode topics --markets JP --sweep-script native --by-lang
    python scripts/gdelt_pull.py --mode topics --markets US --topics SPORT,POLITICS_GOV,TECH_AI

    # (a)+(b)+(c) trong một lượt
    python scripts/gdelt_pull.py --mode topics,artlist --markets VN --query "giá xăng"

ĐẦU RA (Raw Data/Market Trends/gdelt/)
    gdelt_timeline.csv              mỗi dòng = 1 truy vấn × 1 thị trường × 1 NGÀY (gộp qua các lượt
                                    chạy, khử trùng lặp). `volume_type=share_pct` LUÔN LUÔN, và
                                    `volume_value` là % gộp xấp xỉ; số bài tuyệt đối + hai mẫu số
                                    nằm trong `extra_json` khi bật --with-raw.
    gdelt_articles_<YYYYMMDD>.csv   mỗi dòng = 1 bài mẫu (volume_type=articles, mỗi dòng = 1 bài)
    manifest_gdelt_<YYYYMMDD-HHMMSS>.md   bản đồ năng lực lượt chạy: OK/EMPTY/FAIL + lỗi nguyên văn
    _lookup_countries.txt · _lookup_languages.txt   bảng tra chính thức của GDELT (cache)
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
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import registry  # noqa: E402
import trendkit as tk  # noqa: E402

SOURCE = "gdelt"
DOC_API = "https://api.gdeltproject.org/api/v2/doc/doc"
LOOKUP_COUNTRIES = "https://data.gdeltproject.org/api/v2/guides/LOOKUP-COUNTRIES.TXT"
LOOKUP_LANGUAGES = "https://data.gdeltproject.org/api/v2/guides/LOOKUP-LANGUAGES.TXT"

#: Giãn cách tối thiểu giữa 2 lượt gọi. GDELT công bố 5 giây; đo thực tế bị khoá dài khi chạy
#: sát mức đó, nên mặc định nới ra 6 giây (ghi đè bằng --pause).
MIN_GAP = 6.0
#: Chờ bao lâu sau mỗi lần gặp thông báo giới hạn (giây). Dãy NGẮN và NHIỀU LẦN, không phải
#: exponential dài: đo 21/08/2026 cho thấy 429 của GDELT là "xổ số theo tải", cùng một URL lúc
#: 200 lúc 429 (6/9 lượt thành công khi giãn 25 giây) — nên kiên trì thưa thớt ăn hơn là nghỉ dài.
THROTTLE_BACKOFF = (9, 9, 12, 12, 15, 20, 30, 45)
#: Dấu hiệu nhận ra thông báo giới hạn tần suất (GDELT trả VĂN BẢN, không trả JSON).
THROTTLE_MARKS = ("limit requests", "one every 5 seconds", "too many requests", "rate limit")
ARTLIST_CEILING = 250          # trần GDELT cho mode=artlist

#: Mã ngôn ngữ ISO-639-1 (thứ registry ghi trong `locale`) -> mã 3 ký tự mà GDELT dùng cho
#: `sourcelang:`. Đây là bảng tra ngôn ngữ học công khai (ISO 639-2/T), KHÔNG mang thông tin
#: sản phẩm/thị trường nào. Mọi mã ở đây đều được ĐỐI CHIẾU lại với bảng chính thức của GDELT
#: lúc chạy — mã nào không có trong bảng đó thì script báo rõ thay vì cắt bằng mã sai.
#: Lưu ý một sai lệch của chính GDELT: họ viết Azerbaijani là `axe` (chuẩn ISO là `aze`).
LANG_CODES = {
    "af": "afr", "ar": "ara", "az": "axe", "bg": "bul", "bn": "ben", "bo": "bod", "bs": "bos",
    "ca": "cat", "cs": "ces", "da": "dan", "de": "deu", "el": "ell", "en": "eng", "es": "spa",
    "et": "est", "fa": "fas", "fi": "fin", "fr": "fra", "gl": "glg", "gu": "guj", "he": "heb",
    "hi": "hin", "hr": "hrv", "hu": "hun", "hy": "hye", "id": "ind", "is": "isl", "it": "ita",
    "ja": "jpn", "ka": "kat", "kk": "kaz", "kn": "kan", "ko": "kor", "lt": "lit", "lv": "lav",
    "mk": "mkd", "ml": "mal", "mn": "mon", "mr": "mar", "ms": "msa", "ne": "nep", "nl": "nld",
    "nn": "nno", "no": "nor", "pa": "pan", "pl": "pol", "pt": "por", "ro": "ron", "ru": "rus",
    "si": "sin", "sk": "slk", "sl": "slv", "so": "som", "sq": "sqi", "sr": "srp", "sv": "swe",
    "sw": "swa", "ta": "tam", "te": "tel", "th": "tha", "tr": "tur", "uk": "ukr", "ur": "urd",
    "vi": "vie", "zh": "zho",
}

#: Dải ký tự nhận ra chữ BẢN ĐỊA của một ngôn ngữ, để tách token bản địa khỏi token tiếng Anh
#: trong mẫu regex của bộ luật chủ đề. Ngôn ngữ dùng chữ Latin trần (id, en, ms...) không có dải
#: riêng → chế độ `native` báo rõ là không tách được, KHÔNG lặng lẽ trả về token tiếng Anh.
SCRIPT_RANGES = {
    "ja": r"[぀-ヿ一-鿿]",
    "zh": r"[一-鿿]",
    "ko": r"[가-힯ᄀ-ᇿ]",
    "th": r"[฀-๿]",
    "hi": r"[ऀ-ॿ]", "mr": r"[ऀ-ॿ]", "ne": r"[ऀ-ॿ]",
    "bn": r"[ঀ-৿]", "ta": r"[஀-௿]", "te": r"[ఀ-౿]",
    "ru": r"[Ѐ-ӿ]", "uk": r"[Ѐ-ӿ]", "bg": r"[Ѐ-ӿ]",
    "ar": r"[؀-ۿ]", "fa": r"[؀-ۿ]", "ur": r"[؀-ۿ]",
    "he": r"[֐-׿]", "el": r"[Ͱ-Ͽ]", "hy": r"[԰-֏]",
    "ka": r"[Ⴀ-ჿ]",
    # tiếng Việt dùng chữ Latin nhưng có dấu riêng — dấu chính là thứ phân biệt với tiếng Anh
    "vi": r"[ăâđêôơưàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]",
}

CAVEATS = [
    "GDELT đo báo chí ĐƯỢC SỐ HOÁ VÀ ĐƯỢC GDELT THU — độ phủ lệch theo nước và theo ngôn ngữ. "
    "Mọi % ở đây là % TRONG KHO GDELT, KHÔNG phải % báo chí của nước đó.",
    "sourcecountry = nước của TRANG BÁO, không phải nước của sự kiện.",
    "Truy vấn tiếng Anh VẪN chạm tới báo bản địa (GDELT khớp trên bản dịch máy) — đo 21/08/2026: "
    "`typhoon sourcecountry:JA` trả 20/20 bài có `language` = ngôn ngữ bản địa (mã `jpn`). "
    "Ngược lại, truy vấn chữ bản địa thì hoặc bị từ chối vì quá ngắn, hoặc thưa tới mức không đo được.",
    "MẪU SỐ của timelinevol là TOÀN CẦU, không phải của nước đang cắt (đo: `norm` giống nhau ở "
    "`typhoon` và `typhoon sourcecountry:JA`) → CẤM so con số này giữa hai nước; xếp hạng chủ đề "
    "trong CÙNG một thị trường thì vẫn đúng. Muốn '% báo nước đó' thì bật --with-raw "
    "(cột share_in_country_pct trong extra_json).",
    "volume_type=share_pct gộp mốc→ngày bằng TRUNG BÌNH KHÔNG TRỌNG SỐ (xấp xỉ, đo lệch ~30% so "
    "với tỷ lệ đúng ở JP/typhoon 19/08). Muốn tỷ lệ ngày đúng nghĩa thì bật --with-raw.",
    "Không so % giữa hai truy vấn có độ rộng từ khoá khác nhau; bảng quét chủ đề chỉ đọc theo "
    "thời gian và theo thứ hạng tương đối.",
    "GDELT đếm BÀI BÁO, không đếm NGƯỜI. Không diễn giải thành 'bao nhiêu người quan tâm'.",
    "rank chỉ có nghĩa ở chế độ quét chủ đề (hạng nhóm trong cùng thị trường/cửa sổ).",
    "artlist là MẪU (trần 250 bài/truy vấn, sắp theo hybridrel) — cấm cộng số dòng artlist để "
    "nói 'có bao nhiêu bài'; việc đếm là của --mode timeline --with-raw.",
    "Mốc thời gian là UTC (lệch tới ±1 ngày so với giờ địa phương).",
    "0 dòng = LỖI của phép đo, KHÔNG phải 'báo chí không nói gì'.",
]


# ---------------------------------------------------------------- hàng đợi + gọi mạng


class Throttled(tk.FetchError):
    """GDELT trả thông báo giới hạn tần suất (đã chờ hết dãy backoff mà vẫn bị)."""


class Refused(tk.FetchError):
    """GDELT từ chối truy vấn (quá ngắn, sai cú pháp, mode lạ) — kèm nguyên văn."""


class Queue:
    """Hàng đợi tôn trọng giới hạn 1 truy vấn / 5 giây + trần lượt gọi cho cả lượt chạy."""

    def __init__(self, gap: float, limit: int = 0) -> None:
        self.gap = gap
        self.limit = limit
        self.used = 0
        self.waited = 0.0
        self._last = 0.0

    def take(self) -> None:
        if self.limit and self.used >= self.limit:
            raise Refused(f"chạm trần {self.limit} lượt gọi của lượt chạy (--max-requests)")
        if self._last:
            gap = self.gap - (time.monotonic() - self._last)
            if gap > 0:
                time.sleep(gap)
                self.waited += gap
        self.used += 1
        self._last = time.monotonic()


def _raw_get(url: str, timeout: int = 90) -> tuple[int, str]:
    """GET trần, trả (mã HTTP, thân phản hồi).

    Không dùng `tk.fetch` ở đây vì nó nuốt thân của phản hồi lỗi — mà thân đó CHÍNH LÀ thông báo
    giới hạn nguyên văn của GDELT, thứ bắt buộc phải ghi vào manifest.
    """
    req = urllib.request.Request(url, headers=tk.HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            if resp.headers.get("Content-Encoding") == "gzip":
                raw = gzip.decompress(raw)
            return resp.status, raw.decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        try:
            if exc.headers.get("Content-Encoding") == "gzip":
                raw = gzip.decompress(raw)
        except Exception:  # noqa: BLE001
            pass
        return exc.code, raw.decode("utf-8", "replace")
    except Exception as exc:  # noqa: BLE001
        raise tk.FetchError(f"{url} -> {type(exc).__name__}: {exc}") from exc


def _is_throttle(body: str) -> bool:
    head = body[:600].lower()
    return any(m in head for m in THROTTLE_MARKS)


def _flat(text: str, n: int = 320) -> str:
    return " ".join(text.split())[:n]


def call(params: dict, q: Queue, *, retries: int = len(THROTTLE_BACKOFF),
         timeout: int = 90) -> tuple[str, str]:
    """Gọi DOC API một lần (đã qua hàng đợi). Trả (thân phản hồi, url).

    Gặp thông báo giới hạn → chờ theo dãy backoff rồi thử lại. Hết dãy → Throttled.
    GDELT từ chối truy vấn → Refused (KHÔNG thử lại: thử lại chỉ tốn hạn mức và gia hạn hình phạt).
    """
    url = DOC_API + "?" + urllib.parse.urlencode(params)
    last = ""
    for i in range(retries + 1):
        q.take()
        try:
            code, body = _raw_get(url, timeout=timeout)
        except tk.FetchError as exc:
            # Lỗi tầng mạng (DNS chưa phân giải, kết nối bị reset, quá hạn chờ) cũng phải thử lại:
            # đo 21/08/2026 gặp `URLError: <urlopen error [Errno 11001] getaddrinfo failed>` giữa
            # lượt chạy, và nếu bỏ luôn thì một sự cố mạng 2 giây biến thành 'nguồn hỏng'.
            last = str(exc)
            if i < retries:
                wait = THROTTLE_BACKOFF[min(i, len(THROTTLE_BACKOFF) - 1)]
                print(f"      … lỗi mạng, chờ {wait}s rồi thử lại ({i + 1}/{retries}): "
                      f"{_flat(last, 110)}")
                time.sleep(wait)
                q.waited += wait
                continue
            raise
        if code == 200 and not _is_throttle(body):
            # GDELT từ chối truy vấn bằng HTTP 200 + một CÂU VĂN (không phải JSON, không phải mã
            # lỗi). Đo 21/08/2026: `台風` → "Your search contained a keyword that was too short.";
            # `(台風 OR 地震)` → "One or more of your OR clauses was too long or too short."
            # Không bắt ở đây thì câu đó chảy xuống tầng bóc JSON và hiện ra như lỗi phân tích cú pháp.
            if params.get("format", "json") == "json" and body.lstrip()[:1] not in ("{", "["):
                raise Refused(f"{url} -> GDELT từ chối truy vấn (HTTP 200, thân là văn bản): "
                              f"{_flat(body)}")
            return body, url
        if code == 429 or _is_throttle(body):
            last = f"HTTP {code} · GDELT giới hạn tần suất: {_flat(body)}"
            if i < retries:
                wait = THROTTLE_BACKOFF[min(i, len(THROTTLE_BACKOFF) - 1)]
                print(f"      … bị giới hạn tần suất, chờ {wait}s rồi thử lại ({i + 1}/{retries})")
                time.sleep(wait)
                q.waited += wait
                continue
            raise Throttled(f"{url} -> {last}")
        raise Refused(f"{url} -> HTTP {code} · GDELT từ chối: {_flat(body)}")
    raise Throttled(f"{url} -> {last}")


def call_json(params: dict, q: Queue, **kw) -> tuple[dict, str]:
    """Gọi + bóc JSON. GDELT thỉnh thoảng trả JSON có ký tự điều khiển chưa escape → tự vá."""
    body, url = call(dict(params, format="json"), q, **kw)
    if not body.strip():
        return {}, url
    try:
        return json.loads(body), url
    except json.JSONDecodeError as exc:
        cleaned = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", " ", body)
        try:
            return json.loads(cleaned), url
        except json.JSONDecodeError:
            raise Refused(f"{url} -> JSON hỏng: {exc}; đầu thân: {_flat(body, 200)}") from exc


# ---------------------------------------------------------------- bảng tra của GDELT


def _lookup_file(url: str, cache: Path, *, offline: bool = False) -> str:
    """Tải bảng tra chính thức của GDELT, lưu cache cạnh dữ liệu (lần sau chạy được khi mất mạng)."""
    if cache.exists() and cache.stat().st_size > 100:
        return cache.read_text(encoding="utf-8")
    if offline:
        raise tk.FetchError(f"{url} -> chưa có cache và đang ở chế độ không-gọi-mạng "
                            f"(--dry-run); chạy thật một lần để lưu bảng tra")
    raw = tk.fetch(url, retries=2, timeout=45).decode("utf-8", "replace")
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(raw, encoding="utf-8")
    return raw


def _pairs(text: str) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    for line in text.splitlines():
        if "\t" in line:
            code, name = line.split("\t", 1)
        else:
            parts = line.split(None, 1)
            if len(parts) != 2:
                continue
            code, name = parts
        code, name = code.strip(), name.strip()
        if code and name:
            out.append((code, name))
    return out


class Lookup:
    """Mã nước / mã ngôn ngữ của GDELT — tra từ bảng chính thức, KHÔNG đoán.

    Không khớp được thì báo rõ và bỏ thị trường đó (kèm ghi chú vào manifest), tuyệt đối không
    mượn mã ISO-2: ISO-2 khác mã GDELT ở nhiều nước (JP→JA, VN→VM, PH→RP, KR→KS, AU→AS...) và
    dùng sai thì ra 0 dòng mà không có lỗi nào.
    """

    def __init__(self, outdir: Path, *, offline: bool = False) -> None:
        self.countries: list[tuple[str, str]] = []
        self.languages: list[tuple[str, str]] = []
        self.note = ""
        try:
            self.countries = _pairs(_lookup_file(LOOKUP_COUNTRIES, outdir / "_lookup_countries.txt",
                                                 offline=offline))
            self.languages = _pairs(_lookup_file(LOOKUP_LANGUAGES, outdir / "_lookup_languages.txt",
                                                 offline=offline))
        except tk.FetchError as exc:
            self.note = f"không tải được bảng tra GDELT: {exc}"
            if not offline:
                print(f"   ⚠ {self.note}")

    def country(self, code: str) -> tuple[str, str]:
        """Trả (mã nước GDELT, cách suy ra). Chuỗi rỗng = không tra được."""
        declared = ((tk.sources_conf().get("markets") or {}).get(code) or {}).get("gdelt_sourcecountry")
        if declared:
            return str(declared).strip(), "khai trong config/market_sources.json"
        if not self.countries:
            return "", f"chưa có bảng tra ({self.note or 'chưa tải'})"
        try:
            rec = registry.market(code)
        except Exception as exc:  # noqa: BLE001
            return "", f"registry không có thị trường {code}: {exc}"
        names = [n.strip() for n in [rec.get("name_en") or "", *(rec.get("aliases") or [])] if n.strip()]
        for want in [n.lower() for n in names]:
            for gcode, gname in self.countries:
                gl = gname.lower()
                if gl == want or gl.startswith(want + ",") or gl.startswith(want + " ("):
                    return gcode, f"khớp bảng GDELT: {gcode} {gname}"
        for want in [n.lower() for n in names]:
            for gcode, gname in self.countries:
                if want in gname.lower():
                    return gcode, f"khớp một phần bảng GDELT: {gcode} {gname}"
        return "", f"tên '{names[0] if names else code}' không có trong bảng nước của GDELT"

    def language(self, lang: str) -> tuple[str, str]:
        """Trả (mã ngôn ngữ GDELT 3 ký tự, cách suy ra). Mã suy ra luôn được đối chiếu với bảng."""
        code = LANG_CODES.get((lang or "").lower())
        if not code:
            return "", f"chưa có mã GDELT cho ngôn ngữ '{lang}' (thêm vào LANG_CODES)"
        table = {c: n for c, n in self.languages}
        if code in table:
            return code, f"khớp bảng GDELT: {code} {table[code]}"
        if code == "eng":
            return "eng", ("mã của tiếng Anh KHÔNG có trong bảng ngôn ngữ của GDELT (bảng đó chỉ "
                           "liệt kê ngôn ngữ được dịch máy) — dùng 'eng', chưa xác thực")
        return "", (f"mã '{code}' không có trong bảng ngôn ngữ của GDELT "
                    f"({len(self.languages)} mã) — không cắt theo ngôn ngữ")


# ---------------------------------------------------------------- dựng truy vấn chủ đề


def taxonomy() -> dict:
    if not tk.TAXONOMY_CONF.exists():
        raise SystemExit(f"Thiếu bộ luật chủ đề: {tk.TAXONOMY_CONF}")
    return json.loads(tk.TAXONOMY_CONF.read_text(encoding="utf-8"))


_META = set("\\()[]{}?*+^$.|")


def split_top_level(pattern: str) -> list[str]:
    """Tách mẫu regex theo dấu `|` Ở TẦNG NGOÀI CÙNG.

    Tách thô theo mọi dấu `|` sẽ moi ruột các nhóm ngoặc thành từ rời: mẫu `(fc|utd|united|city)`
    biến thành từ khoá "united" — thứ khớp mọi bài có "United States". Vì vậy nhánh nào còn nằm
    trong ngoặc thì giữ nguyên cả cụm, rồi bị loại ở bước sau vì còn ký tự regex.
    Thà mất token còn hơn dựng truy vấn sai nghĩa.
    """
    out: list[str] = []
    buf: list[str] = []
    depth = 0
    i = 0
    while i < len(pattern):
        c = pattern[i]
        if c == "\\" and i + 1 < len(pattern):
            buf.append(pattern[i:i + 2])
            i += 2
            continue
        if c == "[":
            j = pattern.find("]", i + 1)
            j = len(pattern) - 1 if j < 0 else j
            buf.append(pattern[i:j + 1])
            i = j + 1
            continue
        if c == "(":
            depth += 1
        elif c == ")":
            depth = max(0, depth - 1)
        if c == "|" and depth == 0:
            out.append("".join(buf))
            buf = []
            i += 1
            continue
        buf.append(c)
        i += 1
    out.append("".join(buf))
    return [o.strip() for o in out if o.strip()]


def literal_terms(pattern: str) -> list[str]:
    """Các nhánh là CHỮ THUẦN (không còn ký tự regex) — chỉ những nhánh này dùng làm truy vấn."""
    terms: list[str] = []
    for piece in split_top_level(pattern):
        if any(ch in _META for ch in piece):
            continue
        t = re.sub(r"\s+", " ", piece).strip()
        if t and t not in terms:
            terms.append(t)
    return terms


def _len_no_space(text: str) -> int:
    return len(re.sub(r"\s+", "", text))


def pick_terms(pattern: str, *, script: str, lang: str, min_len: int, min_len_cjk: int,
               max_terms: int) -> tuple[list[str], str]:
    """Chọn token cho một nhóm chủ đề. Trả (danh sách token, ghi chú để đưa vào manifest)."""
    terms = literal_terms(pattern)
    if script == "latin":
        keep = [t for t in terms
                if re.fullmatch(r"[a-zA-Z][a-zA-Z' \-]*[a-zA-Z]", t) and len(t) >= min_len]
        return keep[:max_terms], (f"{len(keep)}/{len(terms)} nhánh chữ-thuần là chữ Latin "
                                  f">= {min_len} ký tự")
    rng = SCRIPT_RANGES.get(lang)
    if not rng:
        return [], (f"ngôn ngữ '{lang}' dùng chữ Latin trần — KHÔNG tách được token bản địa khỏi "
                    f"token tiếng Anh trong bộ luật chủ đề; dùng --sweep-script latin")
    pat = re.compile(rng)
    hits = [t for t in terms if pat.search(t)]
    keep = [t for t in hits if _len_no_space(t) >= min_len_cjk]
    dropped = [t for t in hits if _len_no_space(t) < min_len_cjk]
    note = f"{len(keep)}/{len(terms)} nhánh mang chữ '{lang}' và dài >= {min_len_cjk} ký tự"
    if dropped:
        note += (f"; bỏ {len(dropped)} token quá ngắn (GDELT từ chối cụm ngắn): "
                 f"{', '.join(dropped[:6])}")
    return keep[:max_terms], note


def _has_top_level_bool(q: str) -> bool:
    """Truy vấn có `OR`/`AND` ở TẦNG NGOÀI (không nằm trong ngoặc, không nằm trong dấu nháy)?"""
    depth, in_quote, i = 0, False, 0
    while i < len(q):
        ch = q[i]
        if ch == '"':
            in_quote = not in_quote
        elif not in_quote and ch == "(":
            depth += 1
        elif not in_quote and ch == ")":
            depth = max(0, depth - 1)
        elif not in_quote and depth == 0:
            if q[i:i + 4].upper() == " OR " or q[i:i + 5].upper() == " AND ":
                return True
        i += 1
    return False


def join_query(query: str, cut: str) -> str:
    """Ghép truy vấn của người dùng với toán tử cắt (`sourcecountry:` / `sourcelang:`).

    VÌ SAO PHẢI BỌC NGOẶC — bẫy đã cắn thật: GDELT TỪ CHỐI truy vấn khi một `OR` ở tầng ngoài
    đứng cạnh toán tử cắt. Đo 22/08/2026, cùng thời điểm, chỉ khác đúng một cặp ngoặc:
      * `typhoon OR earthquake sourcecountry:JA`   → HTTP 200 kèm văn bản từ chối, 0 bài
      * `(typhoon OR earthquake) sourcecountry:JA` → JSON bình thường, có bài
    Không bọc thì MỌI lệnh `--query "a OR b"` có cắt theo nước đều fail — mà fail lặng lẽ kiểu
    "nước này không có tin", đúng thứ nguyên tắc 2 của bộ công cụ cấm. Truy vấn do bộ luật chủ đề
    dựng (`build_query`) đã tự bọc ngoặc nên không bị.
    """
    q, c = (query or "").strip(), (cut or "").strip()
    if q and c and _has_top_level_bool(q):
        q = f"({q})"
    return f"{q} {c}".strip()


def build_query(terms: list[str], cut: str) -> str:
    parts = [f'"{t}"' if " " in t else t for t in terms]
    body = parts[0] if len(parts) == 1 else "(" + " OR ".join(parts) + ")"
    return f"{body} {cut}".strip()


# ---------------------------------------------------------------- bóc phản hồi


def series_of(js: dict) -> dict[str, list[tuple[str, float, float]]]:
    """Trả {tên chuỗi: [(mốc, giá trị, mẫu số)]}.

    MẪU SỐ KHÔNG PHẢI MỘT CHUỖI RIÊNG — nó nằm trong trường `norm` của từng điểm ở
    `mode=timelinevolraw`. Đo 21/08/2026: phản hồi chỉ có ĐÚNG MỘT chuỗi tên `Article Count`,
    mỗi điểm dạng `{"date": ..., "value": 0, "norm": 1113}` — `value` = số bài khớp,
    `norm` = tổng số bài GDELT thu được cùng mốc. Đây là chỗ mẫu số hiện nguyên hình.
    (`mode=timelinevol` không có `norm`; giá trị của nó đã là phần trăm.)
    """
    out: dict[str, list[tuple[str, float, float]]] = {}
    for s in (js.get("timeline") or []):
        name = str(s.get("series") or "?")
        pts: list[tuple[str, float, float]] = []
        for p in (s.get("data") or []):
            try:
                pts.append((str(p.get("date") or ""), float(p.get("value") or 0),
                            float(p.get("norm") or 0)))
            except (TypeError, ValueError):
                continue
        out[name] = pts
    return out


def _day_of(stamp: str) -> str:
    s = re.sub(r"[^0-9]", "", stamp or "")
    return f"{s[0:4]}-{s[4:6]}-{s[6:8]}" if len(s) >= 8 else ""


def _by_day(points: list[tuple[str, float, float]]) -> dict[str, list[tuple[float, float]]]:
    acc: dict[str, list[tuple[float, float]]] = defaultdict(list)
    for stamp, val, norm in points:
        day = _day_of(stamp)
        if day:
            acc[day].append((val, norm))
    return dict(sorted(acc.items()))


def daily_mean(points: list[tuple[str, float, float]]) -> dict[str, tuple[float, int]]:
    """Gộp mốc → ngày bằng TRUNG BÌNH KHÔNG TRỌNG SỐ (xem CẢNH BÁO 4)."""
    return {d: (sum(v for v, _ in vals) / len(vals), len(vals))
            for d, vals in _by_day(points).items() if vals}


def daily_exact_share(points: list[tuple[str, float, float]]) -> dict[str, tuple[float, float, float]]:
    """Gộp mốc → ngày CÓ TRỌNG SỐ: trả {ngày: (share %, tổng bài khớp, tổng bài trong kho)}.

    Đây là tỷ lệ ngày ĐÚNG NGHĨA: (Σ số bài khớp) / (Σ tổng số bài), khác với trung bình
    không trọng số của các mốc trong ngày (xem CẢNH BÁO 4). Chỉ tính được khi có `norm`.
    """
    out: dict[str, tuple[float, float, float]] = {}
    for day, vals in _by_day(points).items():
        cnt = sum(v for v, _ in vals)
        tot = sum(n for _, n in vals)
        if tot > 0:
            out[day] = (cnt / tot * 100.0, cnt, tot)
    return out


def articles_of(js: dict) -> list[dict]:
    arts = js.get("articles")
    return [a for a in arts if isinstance(a, dict)] if isinstance(arts, list) else []


def articles_from_csv(body: str) -> list[dict]:
    """Đường 2 cho artlist khi JSON hỏng: GDELT trả CSV cùng nội dung, tên cột khác hoa/thường."""
    out: list[dict] = []
    for r in csv.DictReader(io.StringIO(body)):
        low = {(k or "").strip().lower(): (v or "").strip() for k, v in r.items()}
        out.append({
            "url": low.get("url") or low.get("documentidentifier") or "",
            "title": low.get("title") or "",
            "seendate": low.get("date") or low.get("seendate") or "",
            "domain": low.get("domain") or "",
            "language": low.get("language") or "",
            "sourcecountry": low.get("sourcecountry") or "",
        })
    return [a for a in out if a.get("title") or a.get("url")]


# ---------------------------------------------------------------- dựng dòng dữ liệu


def _reason_first(note: str) -> str:
    """Đảo ghi chú dạng `<url> -> <lý do>` thành `<lý do> ← <url>`.

    VÌ SAO: manifest cắt mỗi ghi chú ở 300 ký tự, còn URL của GDELT dài 300-600 ký tự (cả 12
    từ khoá của nhóm chủ đề nằm ngay trong URL). Để URL đứng trước thì phần LÝ DO — thứ duy
    nhất người đọc cần — bị cắt mất, đúng chỗ mà luật "lỗi nguyên văn" phải giữ. Đo 22/08/2026:
    ô FAIL của `topic:SPORT` trong manifest chỉ còn một khúc URL, không thấy hỏng vì sao.
    """
    s = (note or "").strip()
    if " -> " in s and len(s) > 200:
        url, reason = s.split(" -> ", 1)
        return f"{reason} ← {url}"
    return s


def _res(market: str, source: str, status: str, rows: int, note: str = "") -> dict:
    # Nhãn nguồn mang dấu `|` (vd `topic:SPORT|country:JA`) — giữ nguyên trong CSV vì đó là khoá
    # truy ngược, nhưng phải đổi trước khi vào bảng Markdown của manifest, không thì vỡ cột.
    return {"market": market, "source": source.replace("|", " · "), "status": status,
            "rows": rows, "note": _reason_first(note)}


def _tagged(row: dict, *, item: str, context: str, topic_code: str = "",
            tax: dict | None = None) -> dict:
    """Gắn nhãn chủ đề. Quét chủ đề thì nhãn đã BIẾT — không đoán lại bằng bộ luật."""
    if topic_code:
        sens = (tax or {}).get("sensitive") or {}
        pause = set(((sens.get("pause_signal") or {}).get("topics")) or [])
        pol = set(((sens.get("polarising") or {}).get("topics")) or [])
        row.update({"topic_primary": topic_code, "topic_secondary": "", "is_noise": 0,
                    "pause_signal": 1 if topic_code in pause else 0,
                    "polarising": 1 if topic_code in pol else 0,
                    "taxonomy_version": tk.taxonomy_version()})
    else:
        row.update(tk.classify(item, context))
    return row


def timeline_rows(*, market: str, label: str, query: str, item: str,
                  days: dict[str, tuple[float, int]], resolution: str, lang: str, url: str,
                  extra: dict, topic_code: str = "", tax: dict | None = None,
                  volume_type: str = "share_pct", rank="") -> list[dict]:
    rows: list[dict] = []
    for day, (value, n) in days.items():
        ex = dict(extra)
        ex.update({"resolution": resolution, "points_in_day": n, "query": query})
        row = tk.signal(market, SOURCE, source_detail=label, date_utc=day, rank=rank,
                        item_raw=item, context_text=query, volume_value=round(value, 4),
                        volume_type=volume_type, lang=lang, url=url, extra=ex)
        rows.append(_tagged(row, item=item, context=query, topic_code=topic_code, tax=tax))
    return rows


def article_rows(arts: list[dict], *, market: str, label: str, query: str, url: str,
                 max_items: int) -> list[dict]:
    rows: list[dict] = []
    for i, a in enumerate(arts[:max_items], start=1):
        title = (a.get("title") or "").strip()
        rows.append(_tagged(
            tk.signal(market, SOURCE, source_detail=label,
                      date_utc=_day_of(a.get("seendate") or "") or tk.today_utc(),
                      rank=i, item_raw=title, context_text=title, volume_value=1,
                      volume_type="articles", lang=(a.get("language") or "").strip(),
                      url=(a.get("url") or "").strip(),
                      extra={"domain": (a.get("domain") or "").strip(),
                             "sourcecountry": (a.get("sourcecountry") or "").strip(),
                             "seendate": a.get("seendate") or "", "query": query,
                             "api_url": url}),
            item=title, context=title))
    return rows


# ---------------------------------------------------------------- cửa sổ thời gian


def window_params(timespan: str, day_from: date | None, day_to: date | None) -> tuple[dict, str]:
    if day_from and day_to:
        return ({"startdatetime": day_from.strftime("%Y%m%d") + "000000",
                 "enddatetime": day_to.strftime("%Y%m%d") + "235959"},
                f"{day_from.isoformat()}..{day_to.isoformat()}")
    return {"timespan": timespan}, timespan


def _day(value: str | None, flag: str) -> date | None:
    if not value:
        return None
    try:
        return date.fromisoformat(value.strip())
    except ValueError:
        raise SystemExit(f"{flag} phải là YYYY-MM-DD, nhận '{value}'.") from None


def _stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")


# ---------------------------------------------------------------- các chế độ


def country_baseline(cut: str, win: dict, q: Queue) -> tuple[dict[str, float], str]:
    """MẪU SỐ ĐÚNG của một nước: số bài mỗi ngày GDELT thu được từ nước đó.

    Cần hàm này vì `norm` của GDELT là TỔNG TOÀN CẦU, KHÔNG phải tổng của nước đang cắt.
    Đo 21/08/2026: `typhoon` và `typhoon sourcecountry:JA` trả `norm` ngày 19/08 GIỐNG NHAU
    (157.610) — nghĩa là phần trăm của `timelinevol` khi có cắt nước là "trên tổng toàn cầu",
    không phải "trên tổng báo của nước đó". Muốn số đọc được như 'báo nước này nói bao nhiêu %'
    thì phải chia cho chính lượng bài của nước đó, lấy bằng ĐÚNG MỘT lượt gọi: truy vấn chỉ có
    toán tử cắt, khi đó `value` chính là số bài của nước đó.
    """
    if not cut:
        return {}, "toàn cầu — mẫu số chính là `norm` của GDELT"
    try:
        js, url = call_json({"query": cut, "mode": "timelinevolraw", **win}, q)
    except tk.FetchError as exc:
        return {}, f"không lấy được mẫu số của nước: {exc}"
    pts = next(iter(series_of(js).values()), [])
    if not pts:
        return {}, f"mẫu số của nước rỗng — url: {url}"
    per_day = {d: sum(v for v, _ in vals) for d, vals in _by_day(pts).items()}
    return per_day, (f"mẫu số nước = {sum(per_day.values()):.0f} bài / {len(per_day)} ngày "
                     f"(truy vấn `{cut}`)")


def pull_timeline(*, market: str, cut: str, cut_label: str, query: str, item: str, win: dict,
                  win_label: str, lang: str, q: Queue, rows: list[dict], results: list[dict],
                  with_raw: bool, topic_code: str = "", tax: dict | None = None, rank="",
                  quiet: bool = False, baseline: dict[str, float] | None = None,
                  label_extra: str = "") -> float | None:
    """Kéo một đường cong. Trả trung bình % cả cửa sổ (None nếu hỏng) — dùng để xếp hạng."""
    full = join_query(query, cut)
    label = f"{'topic:' + topic_code if topic_code else 'timelinevol'}|{cut_label}"
    if label_extra:
        # `label_extra` đi vào source_detail để hai CÁCH ĐO khác nhau không đè lên nhau trong CSV
        # (quét chủ đề bằng token Latin và bằng chữ bản địa là hai phép đo khác nhau của cùng nhóm).
        label += f"|{label_extra}"
    try:
        js, url = call_json({"query": full, "mode": "timelinevol", **win}, q)
    except tk.FetchError as exc:
        results.append(_res(market, label, "FAIL", 0, str(exc)))
        print(f"   [FAIL] {market} {label}: {str(exc)[:190]}")
        return None

    ser = series_of(js)
    resolution = str(((js.get("query_details") or {}).get("date_resolution")) or "?")
    points = next(iter(ser.values()), [])
    if not points:
        results.append(_res(market, label, "EMPTY", 0,
                            f"GDELT trả chuỗi rỗng cho `{full}` — url: {url}"))
        print(f"   [EMPTY] {market} {label}: chuỗi rỗng")
        return None

    days = daily_mean(points)
    mean = sum(v for v, _ in days.values()) / len(days) if days else 0.0
    extra = {"mode": "timelinevol", "window": win_label, "cut": cut,
             "window_mean_pct": round(mean, 4), "n_days": len(days)}

    if with_raw:
        try:
            jsr, url_raw = call_json({"query": full, "mode": "timelinevolraw", **win}, q)
            serr = series_of(jsr)
            pts_raw = next(iter(serr.values()), [])
            if pts_raw and any(nm > 0 for _, _, nm in pts_raw):
                ex = daily_exact_share(pts_raw)
                extra.update({"raw_series": list(serr), "raw_url": url_raw,
                              "share_exact_pct": {d: round(s, 4) for d, (s, _c, _t) in ex.items()},
                              "raw_count": {d: c for d, (_s, c, _t) in ex.items()},
                              "raw_total_world": {d: t for d, (_s, _c, t) in ex.items()}})
                if baseline:
                    extra["country_articles"] = {d: baseline[d] for d in ex if d in baseline}
                    extra["share_in_country_pct"] = {
                        d: round(c / baseline[d] * 100.0, 4)
                        for d, (_s, c, _t) in ex.items() if baseline.get(d)}
            else:
                extra["raw_note"] = (f"timelinevolraw không có mẫu số (trường `norm`) — "
                                     f"chuỗi nhận được: {list(serr)}")
        except tk.FetchError as exc:
            extra["raw_note"] = f"timelinevolraw hỏng: {exc}"
            print(f"      ⚠ --with-raw hỏng: {str(exc)[:150]}")

    new = timeline_rows(market=market, label=label, query=full, item=item, days=days,
                        resolution=resolution, lang=lang, url=url, extra=extra,
                        topic_code=topic_code, tax=tax, rank=rank)
    rows.extend(new)
    results.append(_res(market, label, "OK", len(new),
                        f"{win_label} · mốc {resolution} → {len(days)} ngày · TB {mean:.4f}%"))
    if not quiet:
        print(f"   [OK] {market} {label}: {len(new)} ngày · TB {mean:.4f}% · mốc {resolution}")
    return mean


def pull_artlist(*, market: str, cut: str, cut_label: str, query: str, win: dict, win_label: str,
                 maxrecords: int, q: Queue, rows: list[dict], results: list[dict]) -> None:
    full = join_query(query, cut)
    label = f"artlist|{cut_label}"
    cap = min(maxrecords, ARTLIST_CEILING)
    params = {"query": full, "mode": "artlist", "maxrecords": cap, "sort": "hybridrel", **win}
    try:
        js, url = call_json(params, q)
        arts = articles_of(js)
    except Refused as exc:
        # đường 2 CHỈ dùng khi JSON hỏng (GDELT thỉnh thoảng trả JSON sai cú pháp). Nếu GDELT
        # từ chối chính truy vấn (quá ngắn, sai cú pháp) thì đổi định dạng cũng vô ích → đừng
        # tốn thêm một lượt gọi vào hạn mức.
        if "JSON hỏng" not in str(exc):
            results.append(_res(market, label, "FAIL", 0, str(exc)))
            print(f"   [FAIL] {market} {label}: {str(exc)[:190]}")
            return
        print("      … JSON không dùng được, thử lại bằng CSV")
        try:
            body, url = call(dict(params, format="csv"), q)
            arts = articles_from_csv(body)
        except tk.FetchError as exc2:
            results.append(_res(market, label, "FAIL", 0, f"{exc} || CSV: {exc2}"))
            print(f"   [FAIL] {market} {label}: {str(exc)[:190]}")
            return
    except tk.FetchError as exc:
        results.append(_res(market, label, "FAIL", 0, str(exc)))
        print(f"   [FAIL] {market} {label}: {str(exc)[:190]}")
        return

    new = article_rows(arts, market=market, label=label, query=full, url=url, max_items=cap)
    rows.extend(new)
    status = "OK" if new else "EMPTY"
    capped = len(new) >= cap
    note = (f"{win_label} · trần {cap} bài" if new
            else f"GDELT trả 0 bài cho `{full}` — url: {url}")
    if capped:
        note += (" · CHẠM TRẦN → đây là MẪU để đọc, KHÔNG phải toàn bộ; muốn ĐẾM thì dùng "
                 "--mode timeline (+ --with-raw)")
    results.append(_res(market, label, status, len(new), note))
    print(f"   [{status}] {market} {label}: {len(new)} bài"
          + (" (chạm trần — chỉ là mẫu, đừng cộng như số đếm)" if capped else ""))


def sweep_topics(*, market: str, cut: str, cut_label: str, lang: str, tax: dict,
                 topics: list[dict], script: str, min_len: int, min_len_cjk: int, max_terms: int,
                 win: dict, win_label: str, q: Queue, rows: list[dict], results: list[dict],
                 with_raw: bool, baseline: dict[str, float] | None = None
                 ) -> list[tuple[str, float, float | None]]:
    """Quét từng nhóm chủ đề tuần tự qua hàng đợi 5 giây.

    Trả [(mã nhóm, TB % trên mẫu số TOÀN CẦU, TB % trên mẫu số CỦA NƯỚC hoặc None)] đã xếp hạng.
    Cột thứ ba chỉ có khi bật `--with-raw` (xem CẢNH BÁO 4 — đây mới là số đọc được như
    "báo nước này dành bao nhiêu % số bài cho nhóm đó").
    """
    scored: list[tuple[str, float, float | None, list[dict]]] = []
    for t in topics:
        code = t["code"]
        terms, note = pick_terms(t.get("pattern", ""), script=script, lang=lang,
                                 min_len=min_len, min_len_cjk=min_len_cjk, max_terms=max_terms)
        if not terms:
            results.append(_res(market, f"topic:{code}|{cut_label}|{script}", "EMPTY", 0,
                                f"không dựng được truy vấn — {note}"))
            print(f"   [EMPTY] {market} topic:{code}: không dựng được truy vấn — {note}")
            continue
        query = build_query(terms, "")
        pending: list[dict] = []
        mean = pull_timeline(market=market, cut=cut, cut_label=cut_label, query=query, item=code,
                             win=win, win_label=win_label, lang=lang, q=q, rows=pending,
                             results=results, with_raw=with_raw, topic_code=code, tax=tax,
                             quiet=True, baseline=baseline, label_extra=script)
        if mean is None:
            continue
        try:
            ex0 = json.loads(pending[0]["extra_json"]) if pending else {}
        except json.JSONDecodeError:
            ex0 = {}
        sic = ex0.get("share_in_country_pct") or {}
        mean_loc = (sum(sic.values()) / len(sic)) if sic else None
        print(f"   [OK] {market} topic:{code:<18} TB {mean:8.4f}% (toàn cầu)"
              + (f" · {mean_loc:7.3f}% (trong nước)" if mean_loc is not None else "")
              + f" · {len(terms)} từ khoá")
        scored.append((code, mean, mean_loc, pending))

    scored.sort(key=lambda x: -x[1])
    for rank, (code, mean, mean_loc, pending) in enumerate(scored, start=1):
        for r in pending:
            r["rank"] = rank
            try:
                ex = json.loads(r["extra_json"]) if r.get("extra_json") else {}
            except json.JSONDecodeError:
                ex = {}
            ex["window_rank"] = rank
            r["extra_json"] = json.dumps(ex, ensure_ascii=False)
        rows.extend(pending)
    return [(c, m, ml) for c, m, ml, _ in scored]


def check_sources(*, markets: list[str], lk: Lookup, cuts: dict, tax: dict, q: Queue,
                  win: dict) -> list[dict]:
    """Thử nguồn còn sống + mã nước có ra bài thật hay không. KHÔNG ghi dòng dữ liệu nào."""
    results: list[dict] = []
    for m in markets:
        cut, cut_label, note = cuts[m]
        label = f"artlist|{cut_label}"
        if not cut and m != "WORLD":
            results.append(_res(m, "cut", "FAIL", 0, f"không có mã nước để cắt: {note}"))
            print(f"   [FAIL] {m}: {note}")
            continue
        # đường 1: truy vấn CHỈ có toán tử cắt (không nhét từ khoá nào → phép thử không mang định
        # kiến của người viết từ khoá, và kiểm luôn mã nước có ra bài thật hay không).
        # WORLD không có toán tử nào để làm truy vấn → nhảy thẳng sang đường 2.
        first = "" if cut else "WORLD không có toán tử cắt để làm truy vấn chỉ-toán-tử"
        try:
            if not cut:
                raise Refused(first)
            js, url = call_json({"query": cut, "mode": "artlist", "maxrecords": 5,
                                 "sort": "datedesc", **win}, q)
            arts = articles_of(js)
            doms = ", ".join(sorted({(a.get("domain") or "?") for a in arts})[:5])
            status = "OK" if arts else "EMPTY"
            results.append(_res(m, label, status, len(arts),
                                f"{note} · {len(arts)} bài · {doms}" if arts
                                else f"{note} · GDELT trả 0 bài — url: {url}"))
            print(f"   [{status}] {m} {cut_label}: {len(arts)} bài · {doms}")
            continue
        except tk.FetchError as exc:
            first = str(exc)
            print(f"   … {m} truy vấn chỉ-toán-tử không dùng được: {first[:150]}")
        # đường 2: dùng truy vấn của nhóm chủ đề đầu bảng (từ config, KHÔNG tự bịa từ khoá)
        t = (tax.get("topics") or [{}])[0]
        terms, _n = pick_terms(t.get("pattern", ""), script="latin", lang="en",
                               min_len=5, min_len_cjk=3, max_terms=6)
        if not terms:
            results.append(_res(m, label, "FAIL", 0, first))
            continue
        try:
            js, url = call_json({"query": build_query(terms, cut), "mode": "artlist",
                                 "maxrecords": 5, "sort": "datedesc", **win}, q)
            arts = articles_of(js)
            status = "OK" if arts else "EMPTY"
            results.append(_res(m, label, status, len(arts),
                                f"truy vấn chỉ-toán-tử bị từ chối ({_flat(first, 120)}); "
                                f"đường 2 (nhóm {t.get('code')}): {len(arts)} bài"))
            print(f"   [{status}] {m} {cut_label} (đường 2): {len(arts)} bài")
        except tk.FetchError as exc2:
            results.append(_res(m, label, "FAIL", 0, f"{first} || đường 2: {exc2}"))
            print(f"   [FAIL] {m} {cut_label}: {str(exc2)[:190]}")
    return results


# ---------------------------------------------------------------- in ra


def print_rank(market: str, scored: list[tuple[str, float, float | None]], tax: dict,
               win_label: str) -> None:
    labels = {t["code"]: t.get("label_vi", t["code"]) for t in (tax.get("topics") or [])}
    has_loc = any(ml is not None for _c, _m, ml in scored)
    print(f"\n== {market} · nhóm chủ đề báo chí nói nhiều nhất ({win_label})")
    if not scored:
        print("   (không nhóm nào ra số — xem manifest)")
        return
    print(f"   {'#':>3} {'nhóm':<20} {'% kho toàn cầu':>15}"
          + (f" {'% bài của nước':>15}" if has_loc else "") + "   nhãn")
    top = scored[0][1] or 1.0
    for i, (code, mean, mean_loc) in enumerate(scored, start=1):
        bar = "#" * max(1, int(round(mean / top * 18))) if mean > 0 else ""
        loc = f" {mean_loc:14.3f}%" if mean_loc is not None else (" " * 16 if has_loc else "")
        print(f"   {i:>3} {code:<20} {mean:14.4f}%{loc}   {bar} {labels.get(code, '')}")
    print("   ⚠ Cột '% kho toàn cầu' chỉ dùng để XẾP HẠNG TRONG CÙNG thị trường này — mẫu số của "
          "nó là toàn bộ kho GDELT, nên KHÔNG so được giữa hai nước (CẢNH BÁO 4).")
    if has_loc:
        print("   ⚠ Cột '% bài của nước' = số bài khớp / số bài GDELT thu từ nước đó → cột này mới "
              "so được giữa các nước.")
    print("   ⚠ Không đọc % giữa hai NHÓM như 'thị phần dư luận' — nhóm nhiều từ khoá thì % cao "
          "hơn. Đọc theo thứ hạng và theo thay đổi giữa các kỳ.")


def print_sample(rows: list[dict], n: int) -> None:
    if n <= 0 or not rows:
        return
    print(f"\n== {min(n, len(rows))} dòng mẫu (tự soi xem có phải rác không)")
    for r in rows[:n]:
        print(f"   {r['market']:<6} {r['date_utc']} {str(r['source_detail'])[:38]:<38} "
              f"{str(r['volume_value']):>9} {r['volume_type']:<10} "
              f"{r['topic_primary']:<18} {r['item_raw'][:56]}")


# ---------------------------------------------------------------- main


def main() -> int:
    ap = argparse.ArgumentParser(
        description="GDELT — tỷ trọng chủ đề trên báo chí theo ngày, có mẫu số. "
                    "Đo thị trường đang bận chuyện gì, KHÔNG lọc theo sản phẩm.",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    tk.add_common_args(ap)
    ap.add_argument("--mode", default=None,
                    help="timeline | artlist | topics (ngăn bằng phẩy). Mặc định: topics khi không "
                         "có --query, timeline khi có --query.")
    ap.add_argument("--query", action="append", default=[],
                    help="Truy vấn GDELT (dùng nhiều lần được). Cú pháp GDELT: OR, ngoặc, \"cụm\".")
    ap.add_argument("--timespan", default=None,
                    help="Cửa sổ kiểu GDELT: 24h, 7d, 14d, 1w, 1m... (mặc định: defaults.gdelt.timespan)")
    ap.add_argument("--from", dest="date_from", help="Ngày đầu cửa sổ (YYYY-MM-DD) — thay cho --timespan.")
    ap.add_argument("--to", dest="date_to", help="Ngày cuối cửa sổ (YYYY-MM-DD).")
    ap.add_argument("--sourcecountry", help="Ghi đè mã nước GDELT cho MỌI thị trường (vd JA).")
    ap.add_argument("--sourcelang", help="Ghi đè mã ngôn ngữ GDELT (vd jpn). Không truyền thì không cắt.")
    ap.add_argument("--by-lang", action="store_true",
                    help="Cắt thêm theo ngôn ngữ bản địa của thị trường (suy từ registry + bảng GDELT).")
    ap.add_argument("--world", action="store_true",
                    help="Không cắt theo nước — đo toàn kho GDELT (cột market ghi WORLD).")
    ap.add_argument("--with-raw", action="store_true",
                    help="Gọi thêm timelinevolraw để có SỐ BÀI + MẪU SỐ tuyệt đối (tốn gấp đôi lượt).")
    ap.add_argument("--maxrecords", type=int, default=75,
                    help=f"Số bài mẫu mỗi truy vấn ở chế độ artlist (trần GDELT {ARTLIST_CEILING}).")
    ap.add_argument("--topics", help="Hẹp lại nhóm chủ đề, ngăn bằng phẩy (mặc định: tất cả).")
    ap.add_argument("--sweep-script", choices=["latin", "native"], default="latin",
                    help="Dựng truy vấn chủ đề bằng token chữ Latin (latin) hay chữ bản địa (native).")
    ap.add_argument("--sweep-terms", type=int, default=12, help="Trần số từ khoá mỗi nhóm chủ đề.")
    ap.add_argument("--sweep-min-len", type=int, default=5, help="Độ dài tối thiểu token Latin.")
    ap.add_argument("--sweep-min-len-cjk", type=int, default=3,
                    help="Độ dài tối thiểu token chữ bản địa (GDELT từ chối cụm quá ngắn).")
    ap.add_argument("--max-requests", type=int, default=200,
                    help="Trần lượt gọi cả lượt chạy — chặn hàng đợi nở vô hạn (mặc định 200).")
    ap.add_argument("--sample", type=int, default=4, help="Số dòng mẫu in ra cuối lượt (0 = tắt).")
    ap.add_argument("--list-topics", action="store_true",
                    help="In nhóm chủ đề + truy vấn sẽ dựng rồi thoát (không gọi mạng).")
    args = ap.parse_args()

    tax = taxonomy()
    all_topics = tax.get("topics") or []
    if args.topics:
        want = [t.strip().upper() for t in args.topics.split(",") if t.strip()]
        known = {t["code"] for t in all_topics}
        bad = [w for w in want if w not in known]
        if bad:
            raise SystemExit(f"Nhóm chủ đề không có: {', '.join(bad)}. Xem --list-topics.")
        topics = [t for t in all_topics if t["code"] in want]
    else:
        topics = list(all_topics)

    if args.list_topics:
        print(f"Nhóm chủ đề (bộ luật {tax.get('version', '?')}, {len(all_topics)} nhóm) "
              f"— truy vấn dựng theo --sweep-script={args.sweep_script}")
        # Ngôn ngữ dùng để XEM TRƯỚC truy vấn: lấy theo thị trường đang chọn, KHÔNG gõ cứng một
        # ngôn ngữ nào — gõ cứng thì người mở thị trường mới sẽ xem trước bằng ngôn ngữ của thị
        # trường cũ rồi tưởng bộ luật chủ đề không có token nào cho mình.
        if args.sweep_script == "latin":
            probe_lang, probe_from = "en", "chữ Latin"
        else:
            picked = [m for m in tk.resolve_markets(args.markets, allow_guessed=True)
                      if m != "WORLD"]
            probe_lang = tk.market_conf(picked[0])["lang"] if picked else ""
            probe_from = (f"ngôn ngữ của {picked[0]} theo config/markets.json" if probe_lang
                          else "không có thị trường nào để lấy ngôn ngữ")
        for t in all_topics:
            terms, note = pick_terms(t.get("pattern", ""), script=args.sweep_script, lang=probe_lang,
                                     min_len=args.sweep_min_len, min_len_cjk=args.sweep_min_len_cjk,
                                     max_terms=args.sweep_terms)
            print(f"\n  {t['code']} — {t.get('label_vi', '')}")
            print(f"    {note}")
            print(f"    {build_query(terms, '') if terms else '(không dựng được truy vấn)'}")
        if args.sweep_script == "native":
            print(f"\n  (chế độ native ở đây xem trước bằng ngôn ngữ '{probe_lang or '?'}' — "
                  f"{probe_from}; lúc chạy thật, ngôn ngữ lấy theo locale của TỪNG thị trường. "
                  f"Đổi bằng --markets <MÃ>.)")
        return 0

    dflt = tk.defaults()
    gd = dflt.get("gdelt") or {}
    pause = args.pause if args.pause is not None else MIN_GAP
    if pause < 5.0:
        print(f"⚠ --pause {pause}s dưới mức GDELT công bố (5s) — rất dễ bị khoá dài. "
              f"Vẫn chạy theo yêu cầu.")
    timespan = args.timespan or str(gd.get("timespan") or "7d")
    day_from, day_to = _day(args.date_from, "--from"), _day(args.date_to, "--to")
    if bool(day_from) != bool(day_to):
        raise SystemExit("--from và --to phải đi cùng nhau.")
    if day_from and day_to and day_from > day_to:
        raise SystemExit(f"--from ({day_from}) sau --to ({day_to}).")
    win, win_label = window_params(timespan, day_from, day_to)

    queries = [qy.strip() for qy in args.query if qy.strip()]
    modes = [m.strip().lower()
             for m in (args.mode or ("timeline" if queries else "topics")).split(",") if m.strip()]
    bad = [m for m in modes if m not in ("timeline", "artlist", "topics")]
    if bad:
        raise SystemExit(f"--mode không có: {', '.join(bad)}. Chỉ có timeline, artlist, topics.")
    if ("timeline" in modes or "artlist" in modes) and not queries:
        raise SystemExit("Chế độ timeline/artlist cần --query. Không có truy vấn thì dùng --mode topics.")

    markets = ["WORLD"] if args.world else tk.resolve_markets(args.markets, allow_guessed=args.allow_guessed_locale or args.dry_run or args.check_sources)
    outdir = Path(args.out) if args.out else (tk.OUT_ROOT / SOURCE)
    if not args.dry_run:   # dry-run không được để lại dấu vết trên đĩa, kể cả thư mục rỗng
        outdir.mkdir(parents=True, exist_ok=True)
    csv_timeline = outdir / "gdelt_timeline.csv"
    csv_articles = outdir / f"gdelt_articles_{tk.today_utc().replace('-', '')}.csv"
    command = "python scripts/gdelt_pull.py " + " ".join(sys.argv[1:])

    lk = Lookup(outdir, offline=args.dry_run)
    cuts: dict[str, tuple[str, str, str]] = {}
    for m in markets:
        if m == "WORLD":
            cuts[m] = ("", "world", "không cắt theo nước — toàn kho GDELT")
            continue
        if args.sourcecountry:
            code, note = args.sourcecountry.strip(), "ghi đè bằng --sourcecountry"
        else:
            code, note = lk.country(m)
        parts = [f"sourcecountry:{code}"] if code else []
        labels = [f"country:{code}" if code else "country:?"]
        if args.sourcelang or args.by_lang:
            if args.sourcelang:
                lcode, lnote = args.sourcelang.strip(), "ghi đè bằng --sourcelang"
            else:
                lcode, lnote = lk.language(tk.market_conf(m)["lang"])
            if lcode:
                parts.append(f"sourcelang:{lcode}")
                labels.append(f"lang:{lcode}")
            note += f" · ngôn ngữ: {lnote}"
        cuts[m] = (" ".join(parts), "|".join(labels), note)

    per_query = ("timeline" in modes) * (2 if args.with_raw else 1) + ("artlist" in modes)
    n_calls = len(markets) * (len(queries) * per_query
                              + (len(topics) * (2 if args.with_raw else 1) if "topics" in modes else 0)
                              + (1 if args.with_raw else 0))  # 1 lượt lấy mẫu số của nước
    est = n_calls * pause

    if args.dry_run:
        print(f"== Kế hoạch gọi (KHÔNG tải gì) · {len(markets)} thị trường · ~{n_calls} lượt "
              f"· giãn cách {pause}s ⇒ ~{est / 60:.1f} phút hàng đợi")
        print(f"   Cửa sổ: {win_label} · chế độ: {', '.join(modes)}")
        print(f"   Ghi ra: {csv_timeline}")
        if "artlist" in modes:
            print(f"           {csv_articles}")
        for m in markets:
            cut, cut_label, note = cuts[m]
            print(f"   {m:<6} cắt: {(cut or '(không cắt)'):<34} [{note}]")
            for qy in queries:
                if "timeline" in modes:
                    print(f"          timelinevol  `{qy} {cut}`".rstrip())
                if "artlist" in modes:
                    print(f"          artlist      `{qy} {cut}` "
                          f"(trần {min(args.maxrecords, ARTLIST_CEILING)})")
            if "topics" in modes:
                lang = "en" if args.sweep_script == "latin" else (
                    tk.market_conf(m)["lang"] if m != "WORLD" else "en")
                for t in topics:
                    terms, note2 = pick_terms(t.get("pattern", ""), script=args.sweep_script,
                                              lang=lang, min_len=args.sweep_min_len,
                                              min_len_cjk=args.sweep_min_len_cjk,
                                              max_terms=args.sweep_terms)
                    shown = build_query(terms, cut) if terms else f"(không dựng được — {note2})"
                    print(f"          topic:{t['code']:<18} {shown[:150]}")
        return 0

    q = Queue(pause, args.max_requests)
    if args.check_sources:
        print(f"== GDELT --check-sources · {len(markets)} thị trường · 1 lượt gọi/thị trường "
              f"(cửa sổ 1d) · hàng đợi {pause}s/lượt · KHÔNG ghi dữ liệu")
        results = check_sources(markets=markets, lk=lk, cuts=cuts, tax=tax, q=q,
                                win={"timespan": "1d"})
        tk.write_manifest(outdir / f"manifest_check_sources_{_stamp()}.md",
                          tool="gdelt_pull.py --check-sources", command=command,
                          markets=markets, results=results,
                          caveats=CAVEATS + ["Chế độ --check-sources KHÔNG ghi dòng dữ liệu nào.",
                                             f"Đã dùng {q.used} lượt gọi."])
        return tk.report(results)

    print(f"== GDELT · {len(markets)} thị trường · chế độ {', '.join(modes)} · cửa sổ {win_label}")
    print(f"   Hàng đợi {pause}s/lượt · ước lượng ~{n_calls} lượt ⇒ ~{est / 60:.1f} phút "
          f"(429 của GDELT là xổ số theo tải → có thể lâu hơn vì phải thử lại)")

    rows_tl: list[dict] = []
    rows_art: list[dict] = []
    results: list[dict] = []
    ranks: dict[str, list[tuple[str, float, float | None]]] = {}

    for m in markets:
        cut, cut_label, note = cuts[m]
        conf = tk.market_conf(m) if m != "WORLD" else {"lang": "en"}
        print(f"\n-- {m} · cắt `{cut or '(không cắt)'}` [{note}]")
        if not cut and m != "WORLD":
            results.append(_res(m, "cut", "FAIL", 0,
                                f"không có mã nước GDELT cho {m}: {note} — khai "
                                f"gdelt_sourcecountry trong config/market_sources.json hoặc "
                                f"truyền --sourcecountry"))
            print("   [FAIL] không có mã nước GDELT — bỏ thị trường này")
            continue

        baseline: dict[str, float] = {}
        if args.with_raw:
            baseline, bnote = country_baseline(cut, win, q)
            # rows=0 CÓ Ý: đây là lượt lấy mẫu số, không sinh dòng dữ liệu nào. Ghi số ngày vào
            # đây thì một lượt chạy KHÔNG ra dòng dữ liệu nào vẫn báo xanh — phá luật "0 dòng là LỖI".
            results.append(_res(m, f"baseline|{cut_label}", "OK" if baseline else "EMPTY", 0,
                                f"{bnote} · {len(baseline)} ngày (lượt lấy mẫu số, không sinh dòng)"))
            print(f"   [{'OK' if baseline else 'EMPTY'}] {m} mẫu số nước: {bnote}")

        for qy in queries:
            if "timeline" in modes:
                pull_timeline(market=m, cut=cut, cut_label=cut_label, query=qy, item=qy, win=win,
                              win_label=win_label, lang=conf["lang"], q=q, rows=rows_tl,
                              results=results, with_raw=args.with_raw, tax=tax,
                              baseline=baseline)
            if "artlist" in modes:
                pull_artlist(market=m, cut=cut, cut_label=cut_label, query=qy, win=win,
                             win_label=win_label, maxrecords=args.maxrecords, q=q,
                             rows=rows_art, results=results)

        if "topics" in modes:
            lang = "en" if args.sweep_script == "latin" else conf["lang"]
            ranks[m] = sweep_topics(market=m, cut=cut, cut_label=cut_label, lang=lang, tax=tax,
                                    topics=topics, script=args.sweep_script,
                                    min_len=args.sweep_min_len,
                                    min_len_cjk=args.sweep_min_len_cjk,
                                    max_terms=args.sweep_terms, win=win, win_label=win_label,
                                    q=q, rows=rows_tl, results=results, with_raw=args.with_raw,
                                    baseline=baseline)

    if rows_tl:
        added, total = tk.write_signals(csv_timeline, rows_tl, cols=tk.CLASSIFIED_COLS)
        print(f"\n== Ghi {csv_timeline}: +{added} dòng mới / {total} dòng trong file "
              f"({len(rows_tl)} dòng kéo lượt này, phần chênh là dòng trùng đã gộp)")
    if rows_art:
        added, total = tk.write_signals(csv_articles, rows_art, cols=tk.CLASSIFIED_COLS,
                                        key_cols=tk.SIGNAL_KEY + ["url"])
        print(f"== Ghi {csv_articles}: +{added} dòng mới / {total} dòng trong file")

    tk.write_manifest(outdir / f"manifest_gdelt_{_stamp()}.md", tool="gdelt_pull.py",
                      command=command, markets=markets, results=results,
                      caveats=CAVEATS + [
                          f"Cửa sổ: {win_label}. Đã dùng {q.used}/{q.limit or '∞'} lượt gọi, "
                          f"chờ hàng đợi {q.waited:.0f}s.",
                          "Cắt theo nước: "
                          + " · ".join(f"{m}={cuts[m][0] or '(không cắt)'}" for m in markets),
                          f"File dữ liệu: {csv_timeline.as_posix()}"
                          + (f" · {csv_articles.as_posix()}" if rows_art else ""),
                      ])

    for m, scored in ranks.items():
        print_rank(m, scored, tax, win_label)
    print_sample(rows_tl + rows_art, args.sample)
    return tk.report(results)


if __name__ == "__main__":
    raise SystemExit(main())
